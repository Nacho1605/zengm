// Paso a la pretemporada 2027 (desde la v3.10.1, 24/12/2026; el usuario:
// "actualizaremos el archivo al año 2027, sin ALD/ERC y con GOD/MAD en
// Primera División" y "Sí, River campeón y subcampeón Belgrano, con todos los
// partidos cargados. Armá la 3.10.1"). Uso (lo corre armar-v2.sh después de
// historicos.ts y antes de titulos.ts, así los pasos que siguen ven a 2026
// como un año más de la historia: tabla, partidos, llave y campeón, como
// 2025):
//
//   node tools/argentina/paso-2027.ts ENTRADA.json SALIDA.json
//
// Lo que hace, con el plan de TRASPASO §7.9 (propuesto el 28/11):
// 1. Temporada 2027, pretemporada (fase 0).
// 2. Clubes: sin la fila de 2026 de la temporada en curso (titulos.ts la
//    escribe como las de la historia, con la tabla real, para los 30 que
//    jugaron 2026, ALD y ERC incluidos); fila de 2027 para los 30 activos
//    (la de 2026 que tenían, con la temporada cambiada: GOD y MAD, la que les
//    dio ascensos.ts); lo mismo con las estadísticas del club.
// 3. Jugadores en un club o libres: una fila de ratings de 2027 igual a la de
//    2026 (sin la evolución del juego: el OVR es el que está en la escalera;
//    como el juego en una "temporada repetida").
// 4. Contratos que vencían en 2026 (de los que están en un club): un año más,
//    con el mismo sueldo.
// 5. Lesiones al 24/01/2027 (el arranque del Apertura 2027): a cada una, las
//    semanas entre la fecha de su plantel (la primera de "fuente"; los libres,
//    el 01/12/2026, la lectura de la planilla) y el 24/01/2027 (1 partido = 1
//    semana).
// 6. Camadas: los juveniles reales de la de 2026 (siguen en reserva) pasan a
//    la de 2027 con los inventados de 2026; la de 2027 queda en 70 sin los
//    inventados más flojos (como recortar-camadas.ts; nunca un real).
// 7. Selecciones de draft: sin las de 2026 (el draft de 2026 ya pasó); una de
//    2031 por club activo (quedan 2027-2031, cinco años como antes).
// 8. Anillo de 2026 ("Won Championship") a los que jugaron en River en 2026
//    (plantel con partidos y salidas-2026.json): los demás anillos los da
//    titulos.ts con las carreras cargadas, y los de hoy no la tienen.

import { readdirSync, readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node paso-2027.ts ENTRADA.json SALIDA.json");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const leer = (ruta: string) => JSON.parse(readFileSync(new URL(ruta, dir), "utf8"));
const league = JSON.parse(readFileSync(entrada, "utf8"));
const ga = league.gameAttributes;
const VIEJA = 2026;
const NUEVA = 2027;
if (Array.isArray(ga) || ga.season !== VIEJA || ga.phase !== 0) {
	throw new Error(`Se espera la pretemporada ${VIEJA}`);
}
const norm = (s: string) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
const nombre = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");

// 1
ga.season = NUEVA;

// 2
let filas = 0;
for (const t of league.teams) {
	const fila = (t.seasons ?? []).find((s: any) => s.season === VIEJA);
	const stats = (t.stats ?? []).filter((s: any) => s.season === VIEJA && !s.playoffs);
	t.seasons = (t.seasons ?? []).filter((s: any) => s.season !== VIEJA);
	t.stats = (t.stats ?? []).filter((s: any) => s.season !== VIEJA);
	if (t.disabled) {
		continue;
	}
	if (!fila) {
		throw new Error(`${t.abbrev}: activo sin fila de ${VIEJA}`);
	}
	t.seasons.push({ ...structuredClone(fila), season: NUEVA });
	t.seasons.sort((a: any, b: any) => a.season - b.season);
	for (const s of stats) {
		t.stats.push({ ...structuredClone(s), season: NUEVA });
	}
	filas += 1;
}
console.log(`Temporada ${NUEVA}: ${filas} clubes activos con su fila de ${NUEVA}; las filas de ${VIEJA}, para titulos.ts`);

// 3 y 4
let ratings = 0;
let renovados = 0;
for (const p of league.players) {
	if (p.tid < -1) {
		continue;
	}
	const r = p.ratings.at(-1);
	if (r.season !== VIEJA) {
		throw new Error(`${nombre(p)}: su última fila de ratings es de ${r.season}`);
	}
	p.ratings.push({ ...structuredClone(r), season: NUEVA });
	ratings += 1;
	if (p.tid >= 0) {
		const c = p.contracts?.at(-1);
		if (!c || c.endedEarly) {
			throw new Error(`${nombre(p)}: en un club sin contrato abierto`);
		}
		if (c.start + c.amounts.length - 1 < NUEVA) {
			c.amounts.push(c.amounts.at(-1));
			renovados += 1;
		}
	}
}
console.log(`Ratings de ${NUEVA} (iguales a los de ${VIEJA}): ${ratings} jugadores; contratos de fin de ${VIEJA} renovados un año: ${renovados}`);

// 5
const ARRANQUE = Date.UTC(NUEVA, 0, 24);
const fecha = (txt: string) => {
	const m = txt.match(/(\d{2})\/(\d{2})\/(\d{4})/);
	if (!m) {
		throw new Error(`Sin fecha: ${txt.slice(0, 80)}`);
	}
	return Date.UTC(Number(m[3]), Number(m[2]) - 1, Number(m[1]));
};
const semanasDe = new Map<string, number>();
for (const f of readdirSync(new URL("planteles/", dir)).filter((x) => x.endsWith(".json"))) {
	const pl = leer(`planteles/${f}`);
	const semanas = Math.floor((ARRANQUE - fecha(pl.fuente)) / (7 * 864e5));
	for (const j of pl.jugadores) {
		semanasDe.set(`${norm(`${j.nombre} ${j.apellido}`)}|${j.nac.slice(-4)}`, semanas);
	}
}
const SEMANAS_LIBRES = Math.floor((ARRANQUE - Date.UTC(VIEJA, 11, 1)) / (7 * 864e5));
const lesiones: string[] = [];
for (const p of league.players) {
	if (p.tid < -1 || !(p.injury?.gamesRemaining > 0)) {
		continue;
	}
	const s = semanasDe.get(`${norm(nombre(p))}|${p.born.year}`) ?? SEMANAS_LIBRES;
	const antes = p.injury.gamesRemaining;
	const quedan = Math.max(0, antes - s);
	p.injury = quedan > 0 ? { ...p.injury, gamesRemaining: quedan } : { type: "Healthy", gamesRemaining: 0 };
	lesiones.push(`${nombre(p)} ${antes}→${quedan}`);
}
console.log(`Lesiones al 24/01/${NUEVA} (${lesiones.length}): ${lesiones.join(", ")}`);

// 6
const reales = new Set<string>();
for (const f of readdirSync(new URL("planteles/", dir)).filter((x) => x.endsWith(".json"))) {
	for (const j of leer(`planteles/${f}`).jugadores) {
		if (j.prospecto) {
			reales.add(`${norm(`${j.nombre} ${j.apellido}`)}|${j.nac.slice(-4)}`);
		}
	}
}
const esReal = (p: any) => reales.has(`${norm(nombre(p))}|${p.born.year}`);
const activos = league.teams.filter((t: any) => !t.disabled).length;
const MINIMO = Math.round((2 * activos * 7) / 6);
let pasan = 0;
for (const p of league.players) {
	if (p.tid === -2 && p.draft.year === VIEJA) {
		p.draft.year = NUEVA;
		for (const r of p.ratings) {
			if (r.season === VIEJA) {
				r.season = NUEVA;
			}
		}
		pasan += 1;
	}
}
const camada = league.players.filter((p: any) => p.tid === -2 && p.draft.year === NUEVA);
const realesCamada = camada.filter(esReal).length;
if (realesCamada !== reales.size) {
	throw new Error(`Juveniles reales: ${reales.size} en los planteles, ${realesCamada} en la camada ${NUEVA}`);
}
// Del más flojo al mejor con el OVR de antes de la suba del draft (desde el
// 29/12/2026 (11): ovrSinSuba, de cargar-plantel.ts; la suba escalonada deja
// iguales a algunos que eran distintos)
const ovrDe = (p: any) => p.ovrSinSuba ?? p.ratings.at(-1).ovr;
const inventados = camada
	.filter((p: any) => !esReal(p))
	.sort((a: any, b: any) => ovrDe(a) - ovrDe(b) || (b.pid ?? 1e9) - (a.pid ?? 1e9));
const sobran = Math.max(0, camada.length - MINIMO);
const fuera = new Set(inventados.slice(0, sobran));
const pidsFuera = new Set([...fuera].map((p: any) => p.pid));
league.players = league.players.filter((p: any) => !fuera.has(p));
for (const p of league.players) {
	if (p.relatives?.some((r: any) => pidsFuera.has(r.pid))) {
		p.relatives = p.relatives.filter((r: any) => !pidsFuera.has(r.pid));
	}
}
// el OVR sin la suba no queda en el archivo
for (const p of league.players) {
	delete p.ovrSinSuba;
}
console.log(
	`Camada ${NUEVA}: ${pasan} de la de ${VIEJA} (${realesCamada} juveniles reales) más los ${camada.length - pasan} inventados que tenía = ${camada.length}; salen ${fuera.size} inventados (OVR sin la suba ${inventados[0] ? ovrDe(inventados[0]) : "-"} a ${inventados[sobran - 1] ? ovrDe(inventados[sobran - 1]) : "-"}); quedan ${camada.length - fuera.size}`,
);

// 7
const antes = league.draftPicks.length;
league.draftPicks = league.draftPicks.filter((d: any) => d.season !== VIEJA);
const quitadas = antes - league.draftPicks.length;
const ultima = Math.max(...league.draftPicks.map((d: any) => d.season));
const rondas = Math.max(...league.draftPicks.filter((d: any) => d.season === ultima).map((d: any) => d.round));
let dpid = Math.max(...league.draftPicks.map((d: any) => d.dpid)) + 1;
for (const t of league.teams.filter((x: any) => !x.disabled)) {
	for (let round = 1; round <= rondas; round++) {
		league.draftPicks.push({ tid: t.tid, originalTid: t.tid, round, pick: 0, season: ultima + 1, dpid });
		dpid += 1;
	}
}
console.log(`Selecciones de draft: salen las ${quitadas} de ${VIEJA}, entran ${activos * rondas} de ${ultima + 1}`);

// 8
const riv = leer("planteles/RIV.json");
const salidas = leer("salidas-2026.json").jugadores.filter((s: any) => s.club === "RIV" && (s.pj ?? 0) > 0);
const vivos = league.players.filter((p: any) => p.tid >= -1);
const anillos: string[] = [];
const sinAnillo: string[] = [];
const darAnillo = (p: any) => {
	p.awards ??= [];
	if (!p.awards.some((a: any) => a.season === VIEJA && a.type === "Won Championship")) {
		p.awards.push({ season: VIEJA, type: "Won Championship" });
		p.awards.sort((a: any, b: any) => a.season - b.season);
	}
	anillos.push(nombre(p));
};
for (const j of riv.jugadores.filter((x: any) => (x.pj ?? 0) > 0)) {
	const ps = vivos.filter((p: any) => norm(nombre(p)) === norm(`${j.nombre} ${j.apellido}`) && p.born.year === Number(j.nac.slice(-4)));
	if (ps.length !== 1) {
		throw new Error(`Anillo: ${j.nombre} ${j.apellido} (RIV): ${ps.length} en el archivo`);
	}
	darAnillo(ps[0]);
}
for (const s of salidas) {
	const ps = vivos.filter((p: any) => norm(nombre(p)) === norm(`${s.nombre} ${s.apellido}`) && Math.abs(VIEJA - p.born.year - s.edad) <= 1);
	if (ps.length === 1) {
		darAnillo(ps[0]);
	} else {
		sinAnillo.push(`${s.nombre} ${s.apellido} (${ps.length})`);
	}
}
console.log(`Anillo de ${VIEJA} (River): ${anillos.length}; de las salidas, sin jugador en el archivo: ${sinAnillo.join(", ") || "ninguno"}`);

writeFileSync(salida, JSON.stringify(league));
