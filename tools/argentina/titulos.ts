// Títulos históricos de la Primera División (desde la v2.34.3, pedido del
// usuario del 01/12/2026; ver data/argentina/titulos-historicos-2026-12-01.md).
// Uso (lo corre armar-v2.sh después de libres.ts, que carga las carreras):
//
//   node tools/argentina/titulos.ts ENTRADA.json SALIDA.json
//
// Lee data/argentina/campeones.json (la lista del usuario: campeón y
// subcampeón de cada temporada, con el año en que termina) y:
// - Agrega a cada club una fila de esa temporada (teams[].seasons): el
//   campeón con todas las rondas de playoff ganadas (así lo cuenta el juego en
//   la historia del club y en la de la liga) y el subcampeón con una menos. Sin
//   partidos ni puntos (la lista no los trae).
// - Da el anillo ("Won Championship") a los jugadores que jugaron el torneo de
//   liga de esa temporada con el campeón, según su carrera cargada
//   (data/argentina/carreras/): Apertura, Clausura, Inicial, Final,
//   Transición, Primera División, Superliga, Liga Profesional, el desempate y
//   los playoffs del torneo. Los partidos de copa no cuentan (con la regla del
//   año calendario, una copa de la segunda mitad del año caería en la
//   temporada anterior).
// Un club que no está en el archivo frena el armado (en la lista no hay).

import { readdirSync, readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node titulos.ts ENTRADA.json SALIDA.json");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const league = JSON.parse(readFileSync(entrada, "utf8"));
const { temporadas } = JSON.parse(readFileSync(new URL("campeones.json", dir), "utf8"));
const ga = league.gameAttributes;
const season: number = Array.isArray(ga) ? ga.find((x: any) => x.key === "season").value : ga.season;

// Rondas de playoff de una temporada (el valor vigente ese año; para los años
// anteriores al archivo, el primero de la historia)
const numGames = Array.isArray(ga) ? ga.find((x: any) => x.key === "numGamesPlayoffSeries").value : ga.numGamesPlayoffSeries;
const rondas = (s: number) => {
	if (!Array.isArray(numGames) || numGames.length === 0 || !("value" in numGames[0])) {
		return (numGames as number[]).length;
	}
	let valor = numGames[0].value;
	for (const x of numGames) {
		if (x.start === null || x.start <= s) {
			valor = x.value;
		}
	}
	return valor.length as number;
};

const porAbbrev = new Map(league.teams.map((t: any) => [t.abbrev, t]));
const equipo = (abbrev: string) => {
	const t = porAbbrev.get(abbrev);
	if (!t) {
		throw new Error(`No existe el club ${abbrev}`);
	}
	return t as any;
};

// Fila de temporada histórica: los datos del club, sin partidos ni finanzas
const fila = (t: any, s: number, playoffRoundsWon: number, torneo?: string) => ({
	tid: t.tid,
	cid: t.cid,
	did: t.did,
	region: t.region,
	name: t.name,
	abbrev: t.abbrev,
	imgURL: t.imgURL,
	...(t.imgURLSmall ? { imgURLSmall: t.imgURLSmall } : {}),
	colors: t.colors,
	jersey: t.jersey,
	season: s,
	gp: 0,
	gpHome: 0,
	att: 0,
	cash: 10000,
	won: 0,
	lost: 0,
	tied: 0,
	otl: 0,
	wonHome: 0,
	lostHome: 0,
	tiedHome: 0,
	otlHome: 0,
	wonAway: 0,
	lostAway: 0,
	tiedAway: 0,
	otlAway: 0,
	wonDiv: 0,
	lostDiv: 0,
	tiedDiv: 0,
	otlDiv: 0,
	wonConf: 0,
	lostConf: 0,
	tiedConf: 0,
	otlConf: 0,
	lastTen: [],
	streak: 0,
	playoffRoundsWon,
	hype: 0.5,
	pop: t.pop,
	stadiumCapacity: t.stadiumCapacity,
	revenues: { luxuryTaxShare: 0, merch: 0, sponsor: 0, ticket: 0, nationalTv: 0, localTv: 0 },
	expenses: { salary: 0, luxuryTax: 0, minTax: 0, scouting: 0, coaching: 0, health: 0, facilities: 0 },
	expenseLevels: { coaching: 0, facilities: 0, health: 0, scouting: 0 },
	payrollEndOfSeason: -1,
	ownerMood: { money: 0, playoffs: 0, wins: 0 },
	numPlayersTradedAway: 0,
	...(torneo ? { note: torneo } : {}),
});

const campeonDe = new Map<number, number>(); // temporada -> tid
const titulos = new Map<string, number>();
let filas = 0;
for (const x of temporadas) {
	const s: number = x.temporada;
	if (s >= season) {
		throw new Error(`${s}: solo temporadas anteriores a ${season}`);
	}
	const n = rondas(s);
	const agregar = (abbrev: string, ganadas: number) => {
		const t = equipo(abbrev);
		t.seasons ??= [];
		if (t.seasons.some((r: any) => r.season === s)) {
			throw new Error(`${abbrev} ya tiene la temporada ${s}`);
		}
		t.seasons.push(fila(t, s, ganadas, x.torneo));
		t.seasons.sort((a: any, b: any) => a.season - b.season);
		filas += 1;
	};
	agregar(x.campeon, n);
	for (const sub of x.subcampeon ?? []) {
		agregar(sub, n - 1);
	}
	campeonDe.set(s, equipo(x.campeon).tid);
	titulos.set(x.campeon, (titulos.get(x.campeon) ?? 0) + 1);
}

// Anillos, según las carreras cargadas
const LIGA =
	/^(Apertura|Clausura|Inicial|Final|Transición|Primera División|Superliga|Liga Profesional|Partidos definición|Playoff Torneo (Apertura|Clausura))( \(.*\))?$/;
const anioTemporada = (t: string) => (t.includes("/") ? 2000 + Number(t.slice(-2)) : Number(t));
const porPid = new Map(league.players.map((p: any) => [p.pid, p]));
const anillos: string[] = [];
for (const f of readdirSync(new URL("carreras/", dir)).filter((f) => f.endsWith(".json")).sort()) {
	const c = JSON.parse(readFileSync(new URL(`carreras/${f}`, dir), "utf8"));
	const p: any = porPid.get(c.pid);
	if (!p) {
		continue;
	}
	const temporadasLiga = new Set<number>();
	for (const r of c.filas) {
		if (!r.pj || !LIGA.test(r.competicion)) {
			continue;
		}
		const s = anioTemporada(r.temporada);
		const t = porAbbrev.get(r.club) as any;
		if (t && campeonDe.get(s) === t.tid) {
			temporadasLiga.add(s);
		}
	}
	let nuevos = 0;
	for (const s of [...temporadasLiga].sort()) {
		p.awards ??= [];
		if (!p.awards.some((a: any) => a.season === s && a.type === "Won Championship")) {
			p.awards.push({ season: s, type: "Won Championship" });
			anillos.push(`${p.firstName} ${p.lastName} (${s})`);
			nuevos += 1;
		}
	}
	if (nuevos) {
		p.awards.sort((a: any, b: any) => a.season - b.season);
	}
}

console.log(
	`Títulos históricos: ${temporadas.length} temporadas (${filas} filas de campeón y subcampeón); ` +
		[...titulos].sort((a, b) => b[1] - a[1]).map(([e, n]) => `${e} ${n}`).join(", "),
);
console.log(`Anillos: ${anillos.length ? anillos.join(", ") : "ninguno (nadie con carrera cargada jugó con un campeón)"}`);
writeFileSync(salida, JSON.stringify(league));
