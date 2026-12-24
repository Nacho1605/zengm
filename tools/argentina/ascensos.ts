// Equipos que suben y bajan en el archivo (desde el 24/12/2026; el usuario:
// "se confirmó el ascenso de MAD, por lo que actualizaremos el archivo al año
// 2027, sin ALD/ERC y con GOD/MAD en Primera División. Tenemos que cargar los
// planteles" y "Todos los jugadores de ALD y ERC pasan a Agencia Libre"). Uso
// (lo corre armar-v2.sh después de cargar-plantel.ts):
//
//   node tools/argentina/ascensos.ts ENTRADA.json SALIDA.json
//
// - Los que bajan quedan inactivos, sin su fila de la temporada actual (de la
//   tabla y de las estadísticas del club). Sus planteles se siguen cargando
//   en el mismo lugar del orden (así no cambia ningún pick), con
//   "agenciaLibre": sus jugadores quedan libres.
// - Los que suben quedan activos, con la fila de la temporada actual de uno
//   de los que bajan (mismo rid), con sus datos (región, nombre, escudo,
//   colores, población, estadio, conferencia y división). Hype: GOD, el
//   promedio de RIE, BAN y CCO, los de su nivel (once 55,7 a 56,3, con GOD en
//   56,1); MAD, el de ALD (53,7, con MAD en 53,1). Estrategia: reconstrucción
//   (como los de la mitad de abajo de la tabla).
// - Antes de esto, los eventos programados bajaban a ERC y ALD y subían a GOD
//   y COL al terminar 2026 (eventos-programados.ts): ya no.
// - Las selecciones de draft de los que bajan pasan a los que suben.

import { readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node ascensos.ts ENTRADA.json SALIDA.json");
}
const league = JSON.parse(readFileSync(entrada, "utf8"));
const ga = Array.isArray(league.gameAttributes) ? Object.fromEntries(league.gameAttributes.map((x: any) => [x.key, x.value])) : league.gameAttributes;
const SEASON: number = ga.season;
const SUBEN = ["GOD", "MAD"];
const BAJAN = ["ALD", "ERC"];
const HYPE_COMO: Record<string, string[]> = { GOD: ["RIE", "BAN", "CCO"], MAD: ["ALD"] };

const equipo = (ab: string) => {
	const t = league.teams.find((x: any) => x.abbrev === ab);
	if (!t) throw new Error(`No existe ${ab}`);
	return t;
};
const fila = (t: any) => t.seasons.find((s: any) => s.season === SEASON);
const hype = Object.fromEntries(
	Object.entries(HYPE_COMO).map(([ab, como]) => [ab, Math.round((como.reduce((a, x) => a + fila(equipo(x)).hype, 0) / como.length) * 100) / 100]),
);

const filas: any[] = [];
const stats: any[] = [];
for (const ab of BAJAN) {
	const t = equipo(ab);
	if (t.disabled) throw new Error(`${ab} ya está inactivo`);
	const quedan = league.players.filter((p: any) => p.tid === t.tid);
	if (quedan.length) {
		throw new Error(`${ab}: ${quedan.length} jugadores siguen en el club (su plantel tiene que llevar "agenciaLibre")`);
	}
	filas.push(fila(t));
	stats.push(...(t.stats ?? []).filter((s: any) => s.season === SEASON));
	t.seasons = t.seasons.filter((s: any) => s.season !== SEASON);
	t.stats = (t.stats ?? []).filter((s: any) => s.season !== SEASON);
	t.disabled = true;
	console.log(`Baja: ${ab} (${t.region} ${t.name}), inactivo; sus jugadores, libres`);
}
SUBEN.forEach((ab, i) => {
	const t = equipo(ab);
	if (!t.disabled) throw new Error(`${ab} ya está activo`);
	if (t.seasons.some((s: any) => s.season === SEASON)) throw new Error(`${ab} ya tiene fila de ${SEASON}`);
	const base = filas[i];
	t.seasons.push({
		...structuredClone(base),
		tid: t.tid,
		cid: t.cid,
		did: t.did,
		region: t.region,
		name: t.name,
		abbrev: t.abbrev,
		imgURL: t.imgURL,
		imgURLSmall: t.imgURLSmall,
		colors: t.colors,
		jersey: t.jersey,
		pop: t.pop,
		stadiumCapacity: t.stadiumCapacity,
		hype: hype[ab],
	});
	t.seasons.sort((a: any, b: any) => a.season - b.season);
	const st = stats.filter((s: any) => s.playoffs === false || s.playoffs === undefined)[i];
	if (st) {
		t.stats = [...(t.stats ?? []), { ...structuredClone(st), tid: t.tid }];
	}
	t.disabled = false;
	t.strategy = "rebuilding";
	const n = league.players.filter((p: any) => p.tid === t.tid).length;
	console.log(`Sube: ${ab} (${t.region} ${t.name}), activo, hype ${hype[ab]}, ${n} jugadores`);
});
// Las selecciones de draft de los que bajan pasan a los que suben (ALD a GOD,
// ERC a MAD; mismo dpid), como en el draft de expansión del juego
SUBEN.forEach((ab, i) => {
	const de = equipo(BAJAN[i]!).tid;
	const a = equipo(ab).tid;
	let n = 0;
	for (const d of league.draftPicks ?? []) {
		if (d.originalTid === de || d.tid === de) {
			if (d.originalTid === de) d.originalTid = a;
			if (d.tid === de) d.tid = a;
			n += 1;
		}
	}
	console.log(`Selecciones de draft: ${n} de ${BAJAN[i]} pasan a ${ab}`);
});
const activos = league.teams.filter((t: any) => !t.disabled);
const porConf = activos.reduce((a: Record<number, number>, t: any) => ({ ...a, [t.cid]: (a[t.cid] ?? 0) + 1 }), {});
if (activos.length !== 30) throw new Error(`${activos.length} equipos activos (tienen que ser 30)`);
console.log(`Activos: ${activos.length}; por conferencia: ${JSON.stringify(porConf)}`);
writeFileSync(salida, JSON.stringify(league));
