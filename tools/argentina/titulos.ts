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
//
// Desde la v2.34.4 (pedido del usuario: la página de cada temporada daba
// "Invalid season", y mandó la tabla de 1932):
// - Una entrada de premios (sin premios) para cada temporada con campeón o
//   con tabla (el resumen de la temporada la necesita para abrirse).
// - Desde la v2.35, la final en puntos del motor (conversion/escala.ts).
// - Desde la v2.34.11, una final por temporada con campeón (playoffs de una
//   ronda antes de 2026; finales-historicas.json, resultados inventados salvo
//   los reales).
// - Desde la v2.34.8, las tablas 1932-1966 de la planilla del usuario
//   (tablas-desde-xlsx.py) y sin notas en las temporadas (pedido del usuario).
// - Las tablas de data/argentina/tablas-historicas/ (una por temporada):
//   partidos, ganados, empatados y perdidos de cada club, en total, de local
//   y de visitante. Se controlan contra los totales de la captura y los
//   puntos (2 por victoria hasta 1995, 3 desde 1995/96).
// - Desde el 12/12/2026, las semillas de cada llave histórica salen de la
//   tabla del año (puntos que muestra el juego), no del lugar en la llave: hay
//   sorpresas, y el mejor récord de la llave es la semilla 1. La final de 1991,
//   la real (ida y vuelta, penales: "penales" en finales-historicas.json).
// - Desde el 12/12/2026, semifinales en 1986-2025 (semifinales-historicas.json,
//   que escribe semifinales.py): dos rondas de playoffs esos años.
// - Desde el 14/12/2026, llaves de 8 en 1931-1966 y 1986-2025
//   (llaves-de-8-historicas.json, que escribe llaves-de-8.py; el usuario:
//   "¿Podemos ampliar TODOS los playoffs de 1931 hasta 2025 a ocho equipos
//   por postemporada?"): cuartos, semifinales y la final de
//   finales-historicas.json; tres rondas esos años, como 1967-1984 (1985, la
//   llave real de 16, cuatro). semifinales-historicas.json ya no se lee aquí.
// - Desde la v3.7.3.5 (14/12/2026; el usuario: "Volver a revisar los cruces
//   en playoffs porque siguen habiendo cosas raras (como #3 vs. #7...)" y
//   "cambiar todos los playoffs a 'mejor de 3'"), todas las temporadas de 1931
//   a 2025 salen de llaves-de-8-historicas.json: 8 clubes, cuartos naturales
//   (1-8, 4-5, 3-6 y 2-7), series al mejor de 3 (también desde 2026). La final
//   y la llave de 1967-1985 quedan en finales-historicas.json y
//   playoffs-historicos.json, que lee llaves-de-8.py.
// - Las temporadas anteriores al archivo van en una sola zona, "Primera
//   División" (conferencias y divisiones con historia en la configuración;
//   desde 2026, las de siempre), y con los puntos de su época.

import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { partidoEnPuntos } from "./conversion/escala.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node titulos.ts ENTRADA.json SALIDA.json");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const league = JSON.parse(readFileSync(entrada, "utf8"));
const { temporadas } = JSON.parse(readFileSync(new URL("campeones.json", dir), "utf8"));
const ga = league.gameAttributes;
const season: number = Array.isArray(ga) ? ga.find((x: any) => x.key === "season").value : ga.season;

// Zona única y puntos de cada época antes de 2026 (configuración con
// historia: el valor "start: null" vale para los años anteriores)
// historico: lista de { start, value } para los años anteriores al archivo
const conHistoria = (clave: string, historico: { start: number | null; value: any }[], valor2026?: any) => {
	if (Array.isArray(ga)) {
		throw new Error("gameAttributes en formato de lista: no previsto");
	}
	const actual = ga[clave];
	const lista = Array.isArray(actual) && actual[0] && "start" in actual[0] ? actual : [{ start: null, value: actual }];
	const desde2026 = lista.find((x: any) => x.start === season) ?? { start: season, value: lista.at(-1).value };
	ga[clave] = [...historico, valor2026 === undefined ? desde2026 : { start: season, value: valor2026 }];
};
// Desde la v2.34.11: antes de 2026 los playoffs son una final a un partido,
// campeón contra subcampeón (finales-historicas.json; pedido del usuario: su
// analizador toma el campeón de la llave de playoffs). Campeón = 1 ronda
// ganada, subcampeón = 0
// Desde la v3.1: de 1967 a 1985, llaves de 8 clubes en tres rondas
// (playoffs-historicos.json; pedido del usuario del 02/12)
// Desde el 14/12/2026, llaves de 8 (tres rondas) en todas las temporadas de
// 1931 a 2025, salvo 1985 (llaves-de-8-historicas.json; hasta entonces, una
// ronda hasta 1966 y dos desde 1986)
conHistoria(
	"numGamesPlayoffSeries",
	[
		// Desde la v3.7.3.5 (14/12/2026; el usuario: "cambiar todos los playoffs
		// a 'mejor de 3' en vez de a un solo partido"), de 1931 a 2025 llaves de
		// 8 en tres rondas al mejor de 3 (llaves-de-8-historicas.json). Hasta la
		// v3.7.3.4: [1, 1, 1], 1985 [1, 1, 1, 1] (la llave real de 16 de la
		// ronda de ganadores del Nacional, del 13/12) y 1986 [1, 1, 1]
		{ start: null, value: [3, 3, 3] },
	],
	// Y desde 2026 (los que juega el juego): cuatro rondas al mejor de 3 (hasta
	// la v3.7.3.4, a un partido: [1, 1, 1, 1])
	[3, 3, 3, 3],
);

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
const fila = (t: any, s: number, playoffRoundsWon: number) => ({
	tid: t.tid,
	// Antes de 2026, todos en la zona única "Primera División"
	cid: 0,
	did: 0,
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
	// Sin "note": el usuario no quiere notas en las temporadas (01/12: "se ve
	// extraño en el display"); el torneo queda en campeones.json
});

const campeones = new Map<number, any>(temporadas.map((x: any) => [x.temporada, x]));
const t2 = (abbrev: string, s: number, n: number) =>
	equipo(abbrev).seasons.some((r: any) => r.season === s && r.playoffRoundsWon === n);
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
		t.seasons.push(fila(t, s, ganadas));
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

// Puntos de un cruce de eliminación (llaves de 1967-1985 y semifinales desde
// 1986). Cada partido del cruce pasa por la escala; si los goles empatan el
// cruce (definido por goles de visitante o penales), el último partido lo gana
// en puntos el que pasó, y si aun así no le da, otra semilla. Desde la v3.2,
// el cruce muestra el PROMEDIO de sus partidos (en la escala de un partido;
// el que pasó, redondeado para arriba): antes se sumaban y un cruce de ida y
// vuelta quedaba con el doble (el usuario, 02/12: "224 a 217, un partido que
// hubiera terminado 4 a 2 en el global")
const puntosDeCruce = (c: any, prefijo: string, s: number) => {
	const perdedor = c.ganador === c.local ? c.visitante : c.local;
	const golesCruce: Record<string, number> = { [c.local]: 0, [c.visitante]: 0 };
	for (const p of c.partidos) {
		golesCruce[p.local] += p.goles[0];
		golesCruce[p.visitante] += p.goles[1];
	}
	let pts: Record<string, number> = {};
	for (let k = 0; k < 100; k++) {
		const suma: Record<string, number> = { [c.local]: 0, [c.visitante]: 0 };
		c.partidos.forEach((p: any, j: number) => {
			let gana: "L" | "V" | undefined = p.ganador ? (p.ganador === p.local ? "L" : "V") : undefined;
			if (j === c.partidos.length - 1 && !gana && golesCruce[c.ganador]! <= golesCruce[perdedor]!) {
				gana = c.ganador === p.local ? "L" : "V";
			}
			const [x, y] = partidoEnPuntos(p.goles[0], p.goles[1], `${prefijo}|${j}${k ? `|${k}` : ""}`, gana);
			suma[p.local] += x;
			suma[p.visitante] += y;
		});
		const n = c.partidos.length;
		pts = { [c.ganador]: Math.ceil(suma[c.ganador]! / n), [perdedor]: Math.floor(suma[perdedor]! / n) };
		if (pts[c.ganador]! > pts[perdedor]!) {
			break;
		}
	}
	if (!(pts[c.ganador]! > pts[perdedor]!)) {
		throw new Error(`Cruce de ${s}: en puntos no gana ${c.ganador}`);
	}
	return { pts, perdedor };
};

// Llaves de playoffs de 1931 a 2025 (desde el 14/12/2026, después de la
// v3.7.3.4; el usuario: "Volver a revisar los cruces en playoffs porque siguen
// habiendo cosas raras... También, cambiar todos los playoffs a 'mejor de 3'
// en vez de a un solo partido"): todas de 8 clubes, con cuartos naturales
// (1-8, 4-5, 3-6 y 2-7), semifinales y final, cada cruce una serie al mejor
// de 3 (llaves-de-8-historicas.json, que arma llaves-de-8.py con
// finales-historicas.json, playoffs-historicos.json y los partidos reales).
// Cada serie: "won" = partidos ganados (el que pasa, 2); sin "pts" (con
// series de más de un partido el juego no los muestra). Antes: una final a un
// partido (v2.34.11), llaves de 1967-1985 (v3.1, playoffs-historicos.json),
// semifinales de 1986-2025 (v3.7.3.0) y llaves de 8 a un partido en
// 1931-1966 y 1986-2025 (v3.7.3.4)
const { finales } = JSON.parse(readFileSync(new URL("finales-historicas.json", dir), "utf8"));
const { llaves } = JSON.parse(readFileSync(new URL("playoffs-historicos.json", dir), "utf8"));
const conLlave = new Map<number, any>(llaves.map((ll: any) => [ll.temporada, ll]));
league.playoffSeries ??= [];
const conFinal = new Set<number>();
const { llaves: llaves8 } = JSON.parse(readFileSync(new URL("llaves-de-8-historicas.json", dir), "utf8"));
// Rondas ganadas de los 8 de cada llave (cuartos 0, semifinal 1, subcampeón
// 2, campeón 3)
const ganadasEnLlave8 = new Map<number, Map<string, number>>();
let seriesN = 0;
let juegosN = 0;
let juegosReales = 0;
for (const ll8 of llaves8) {
	const s: number = ll8.temporada;
	const x = campeones.get(s);
	const fin = ll8.rondas.at(-1)?.[0];
	if (!x || !fin || fin.ganador !== x.campeon || !(x.subcampeon ?? []).includes(fin.ganador === fin.local ? fin.visitante : fin.local)) {
		throw new Error(`Llave de ${s}: la final no es entre el campeón y un subcampeón de campeones.json`);
	}
	if (rondas(s) !== ll8.rondas.length || conFinal.has(s) || league.playoffSeries.some((p: any) => p.season === s)) {
		throw new Error(`Llave de ${s}: repetida o con otras rondas (${rondas(s)})`);
	}
	// Semilla provisoria (la pone abajo la tabla del año; llaves-de-8.py ya
	// las calcula igual, con los campeones de torneo entre los 4 primeros)
	const semillaDe = new Map<string, number>(ll8.equipos.map((e: any) => [e.abbrev, e.semilla]));
	const ocho: string[] = ll8.equipos.map((e: any) => e.abbrev);
	const enCuartos = ll8.rondas[0].flatMap((c: any) => [c.local, c.visitante]);
	if (new Set(ocho).size !== 8 || ll8.rondas.length !== 3 || ll8.rondas.some((r: any[], i: number) => r.length !== 2 ** (2 - i)) || enCuartos.slice().sort().join() !== ocho.slice().sort().join()) {
		throw new Error(`Llave de ${s}: mal armada`);
	}
	// Cuartos naturales: 1-8, 4-5, 3-6 y 2-7 (en ese orden, o 1-8, 3-6, 4-5 y
	// 2-7 si los de la final caían del mismo lado)
	const pares = ll8.rondas[0].map((c: any) => [semillaDe.get(c.local), semillaDe.get(c.visitante)].sort((a: any, b: any) => a - b).join("-")).join(",");
	if (pares !== "1-8,4-5,3-6,2-7" && pares !== "1-8,3-6,4-5,2-7") {
		throw new Error(`Llave de ${s}: cuartos que no son 1-8, 4-5, 3-6 y 2-7 (${pares})`);
	}
	const ganadas = new Map<string, number>(ocho.map((a) => [a, 0]));
	const series = ll8.rondas.map((ronda: any[], r: number) =>
		ronda.map((c: any, i: number) => {
			if (r > 0) {
				const antes = [ll8.rondas[r - 1][2 * i].ganador, ll8.rondas[r - 1][2 * i + 1].ganador].sort().join();
				if ([c.local, c.visitante].sort().join() !== antes) {
					throw new Error(`Llave de ${s}, ronda ${r + 1}: no juegan los que ganaron la anterior`);
				}
			}
			const perdedor = c.ganador === c.local ? c.visitante : c.local;
			// Al mejor de 3: el que pasa gana 2 partidos; el otro, 0 o 1
			const ganados = (a: string) => c.juegos.filter((j: any) => j.ganador === a).length;
			if (![c.local, c.visitante].includes(c.ganador) || ganados(c.ganador) !== 2 || ganados(perdedor) > 1 || c.juegos.length !== 2 + ganados(perdedor) || c.juegos.some((j: any) => [j.local, j.visitante].sort().join() !== [c.local, c.visitante].sort().join() || ![j.local, j.visitante].includes(j.ganador))) {
				throw new Error(`Llave de ${s}: la serie ${c.local}-${c.visitante} no es al mejor de 3`);
			}
			ganadas.set(c.ganador, ganadas.get(c.ganador)! + 1);
			seriesN += 1;
			juegosN += c.juegos.length;
			juegosReales += c.juegos.filter((j: any) => j.real).length;
			const lado = (abbrev: string) => ({
				tid: equipo(abbrev).tid,
				cid: 0,
				seed: semillaDe.get(abbrev),
				won: ganados(abbrev),
			});
			// Local: el de mejor semilla (como en el juego)
			const [h, a] = semillaDe.get(c.local)! < semillaDe.get(c.visitante)! ? [c.local, c.visitante] : [c.visitante, c.local];
			return { home: lado(h), away: lado(a), gids: [] };
		}),
	);
	ganadasEnLlave8.set(s, ganadas);
	league.playoffSeries.push({ season: s, currentRound: series.length - 1, byConf: false, series });
	conFinal.add(s);
}
for (const s of campeones.keys()) {
	if (!conFinal.has(s)) {
		throw new Error(`${s}: temporada con campeón y sin final ni llave`);
	}
}
league.playoffSeries.sort((a: any, b: any) => a.season - b.season);

// Tablas de posiciones de temporadas pasadas. Un archivo por temporada: una
// tabla ("filas") o, si hubo varios torneos (desde la v2.34.7, 1936),
// "torneos" con una tabla cada uno; la temporada suma todos. "final": el
// partido que definió al campeón (1936: la Copa de Oro, entre los campeones)
const dirTablas = new URL("tablas-historicas/", dir);
// 1988/89 (temporada 1989): 3 puntos por victoria (desde la v3.1; el punto
// de los penales en los empates, que también se daba, el juego no lo puede
// mostrar)
const PUNTOS_VICTORIA = (s: number) => (s >= 1996 || s === 1989 ? 3 : 2);
const claves = ["pj", "g", "e", "p", "gf", "gc", "pts"] as const;
const leerTabla = (f: string) => {
	const tabla = JSON.parse(readFileSync(new URL(f, dirTablas), "utf8"));
	const s: number = tabla.temporada;
	const pv = PUNTOS_VICTORIA(s);
	if (tabla.puntosPorVictoria !== undefined && tabla.puntosPorVictoria !== pv) {
		throw new Error(`${f}: ${tabla.puntosPorVictoria} puntos por victoria, la regla dice ${pv}`);
	}
	const torneos: any[] = tabla.torneos ?? [tabla];
	// "sinLocalVisitante" (desde el 11/12/2026, tablas de 1990-2025 de RSSSF y
	// de las capturas del usuario): la fuente no trae local y visitante; las
	// filas de temporada quedan con local y visitante en cero
	const sinLV = tabla.sinLocalVisitante === true;
	const cero = () => ({ pj: 0, g: 0, e: 0, p: 0, gf: 0, gc: 0, pts: 0 });
	const sumaClub = new Map<string, any>();
	for (const tor of torneos) {
		const nombre = tor.nombre ? `${f} (${tor.nombre})` : f;
		const suma = { general: [0, 0, 0, 0, 0, 0, 0], local: [0, 0, 0, 0, 0, 0, 0], visitante: [0, 0, 0, 0, 0, 0, 0] };
		for (const r0 of tor.filas) {
			const r = sinLV ? { ...r0, local: cero(), visitante: cero() } : r0;
			if (sinLV && (r0.local || r0.visitante)) {
				throw new Error(`${nombre} ${r0.club}: "sinLocalVisitante" y la fila trae local o visitante`);
			}
			// "descuento": puntos descontados por el torneo (1941, 1948, 1958);
			// el juego no los puede mostrar (calcula los puntos con ganados y
			// empatados)
			const desc = r.descuento ?? 0;
			for (const parte of ["general", "local", "visitante"] as const) {
				const x = r[parte];
				if (x.g + x.e + x.p !== x.pj || pv * x.g + x.e - (parte === "general" ? desc : 0) !== x.pts) {
					throw new Error(`${nombre} ${r.club} (${parte}): no cierran partidos o puntos`);
				}
				claves.forEach((k, i) => (suma[parte][i] += x[k]));
			}
			for (const k of sinLV ? [] : claves) {
				if (r.local[k] + r.visitante[k] !== r.general[k] + (k === "pts" ? desc : 0)) {
					throw new Error(`${nombre} ${r.club}: local + visitante no da el total (${k})`);
				}
			}
			// Clubes que no están en el archivo (desde la v3.1, abbrev null): entran
			// en los controles de la tabla, pero no tienen fila de temporada
			if (r.abbrev === null) {
				continue;
			}
			const acc = sumaClub.get(r.abbrev) ?? { abbrev: r.abbrev, general: {}, local: {}, visitante: {} };
			for (const parte of ["general", "local", "visitante"] as const) {
				for (const k of claves) {
					acc[parte][k] = (acc[parte][k] ?? 0) + r[parte][k];
				}
			}
			sumaClub.set(r.abbrev, acc);
		}
		for (const parte of ["general", "local", "visitante"] as const) {
			if (tor.totales?.[parte] && suma[parte].join() !== tor.totales[parte].join()) {
				throw new Error(`${nombre}: los totales ${parte} no dan los de la captura`);
			}
		}
		// "perdidoPorAmbos" (desde la v3.1; 1988/89, Newell's-Central): el
		// partido que el tribunal dio por perdido a los dos, 0-1: una derrota y
		// un gol en contra de más para cada uno
		const n: number = tor.perdidoPorAmbos ?? 0;
		// "desbalance" (desde el 11/12/2026, tablas de RSSSF): lo que la
		// fuente explica en una nota (un partido dado por perdido a uno solo,
		// goles de un fallo) o un error de la página; siempre con "nota"
		const db = tor.desbalance ?? {};
		if (tor.desbalance && !tor.nota) {
			throw new Error(`${nombre}: "desbalance" sin "nota"`);
		}
		const dG = db.ganadosMenosPerdidos ?? 0;
		const dGF = db.golesMenosRecibidos ?? 0;
		if (suma.general[1] - suma.general[3] !== -2 * n + dG || suma.general[4] - suma.general[5] !== -2 * n + dGF) {
			throw new Error(`${nombre}: ganados y perdidos, o goles a favor y en contra, no son iguales`);
		}
		// Lo de local de unos es lo de visitante de otros. "desbalanceLocalVisitante"
		// (desde la v3.7.2, tablas de la planilla de RSSSF): lo que no se
		// corresponde por un partido con un resultado distinto para cada club
		// (Colón-Unión 1999, Almagro-Boca 2005, San Lorenzo-Huracán 1997: 0-0
		// para los dos), en el orden de la cuenta de abajo; siempre con "nota"
		const [, lg, le, lp, lgf, lgc] = suma.local;
		const [, vg, ve, vp, vgf, vgc] = suma.visitante;
		const dlv: number[] = tor.desbalanceLocalVisitante ?? [0, 0, 0, 0, 0];
		if (tor.desbalanceLocalVisitante && !tor.nota) {
			throw new Error(`${nombre}: "desbalanceLocalVisitante" sin "nota"`);
		}
		const lv = [lg + n - vp, lp - (vg + n), le - ve, lgf + n - vgc, lgc - (vgf + n)];
		if (!sinLV && lv.some((x, i) => x !== dlv[i])) {
			throw new Error(`${nombre}: local y visitante no se corresponden`);
		}
		if (tor.campeon) {
			const max = Math.max(...tor.filas.map((r: any) => r.general.pts));
			if (tor.filas.find((r: any) => r.abbrev === tor.campeon)?.general.pts !== max) {
				throw new Error(`${nombre}: su campeón (${tor.campeon}) no es el de más puntos`);
			}
		}
	}
	return { tabla, s, torneos, filas: [...sumaClub.values()] };
};
const tablas: string[] = [];
// Diferencia de gol y goles a favor de cada club en el año (desempate de las
// semillas, abajo)
const golesDelAnio = new Map<string, [number, number]>(); // "TEMPORADA|CLUB"
for (const f of readdirSync(dirTablas).filter((f) => f.endsWith(".json")).sort()) {
	const { tabla, s, torneos, filas } = leerTabla(f);
	const n = rondas(s);
	for (const r of filas) {
		golesDelAnio.set(`${s}|${r.abbrev}`, [r.general.gf - r.general.gc, r.general.gf]);
		const t = equipo(r.abbrev);
		t.seasons ??= [];
		let row = t.seasons.find((x: any) => x.season === s);
		if (!row) {
			row = fila(t, s, -1);
			t.seasons.push(row);
			t.seasons.sort((a: any, b: any) => a.season - b.season);
		}
		const { general: G, local: L, visitante: V } = r;
		Object.assign(row, {
			gp: G.pj,
			gpHome: L.pj,
			won: G.g,
			tied: G.e,
			lost: G.p,
			wonHome: L.g,
			tiedHome: L.e,
			lostHome: L.p,
			wonAway: V.g,
			tiedAway: V.e,
			lostAway: V.p,
		});
	}
	// El campeón de la lista: el de más puntos o, si hubo una final, el que la
	// ganó
	const max = Math.max(...filas.map((r: any) => r.general.pts));
	const campeon = campeones.get(s)?.campeon;
	if (campeon && conLlave.has(s)) {
		// 1967-1985: el campeón es el que ganó la llave de playoffs-historicos.json
		// (las rondas ganadas de cada club de la llave, abajo, con las llaves de 8)
		if (conLlave.get(s).campeon !== campeon) {
			throw new Error(`${f}: el campeón de la lista (${campeon}) no ganó la llave de playoffs-historicos.json`);
		}
	} else if (campeon && tabla.final) {
		if (tabla.final.ganador !== campeon) {
			throw new Error(`${f}: el campeón de la lista (${campeon}) no ganó la final`);
		}
	} else if (campeon && tabla.campeonesDeTorneo) {
		// Varios torneos en el año (desde el 11/12/2026, 1990-2025): el campeón
		// de la temporada es uno de los campeones de sus torneos (el de más
		// puntos en el año, regla de 1967-1985, o el que decidió el usuario)
		if (!tabla.campeonesDeTorneo.includes(campeon)) {
			throw new Error(`${f}: el campeón de la lista (${campeon}) no ganó ninguno de los torneos del año`);
		}
	} else if (campeon && filas.find((r: any) => r.abbrev === campeon)?.general.pts !== max) {
		throw new Error(`${f}: el campeón de la lista (${campeon}) no es el de más puntos`);
	}
	if (campeon && !t2(campeon, s, n)) {
		throw new Error(`${f}: ${campeon} no quedó campeón`);
	}
	tablas.push(`${s} (${filas.length} clubes${torneos.length > 1 ? `, ${torneos.length} torneos` : ""}${tabla.final ? " y final" : ""})`);
}
// Las rondas ganadas de los 8 de cada llave de 8 (desde el 14/12/2026; desde
// la v3.7.3.5, todas las temporadas de 1931 a 2025): el
// campeón y el subcampeón de la final ya las tienen (3 y 2: se controla); los
// demás, 0 (cuartos) o 1 (semifinal). Un segundo subcampeón de la lista que no
// jugó la final (1939) queda con lo que ganó en la llave
for (const [s, ganadas] of ganadasEnLlave8) {
	const cf = llaves8.find((x: any) => x.temporada === s).rondas.at(-1)[0];
	const fi = { campeon: cf.ganador, subcampeon: cf.ganador === cf.local ? cf.visitante : cf.local };
	for (const [abbrev, n] of ganadas) {
		const row = equipo(abbrev).seasons?.find((x: any) => x.season === s);
		if (!row?.gp) {
			throw new Error(`Llave de 8 de ${s}: ${abbrev} no jugó la temporada`);
		}
		if (abbrev === fi.campeon || abbrev === fi.subcampeon) {
			if (row.playoffRoundsWon !== n) {
				throw new Error(`Llave de 8 de ${s}: ${abbrev} ganó ${n} rondas y su fila dice ${row.playoffRoundsWon}`);
			}
		} else {
			row.playoffRoundsWon = n;
		}
	}
	// Un subcampeón de la lista fuera de la llave seguiría como finalista
	for (const sub of campeones.get(s).subcampeon ?? []) {
		if (!ganadas.has(sub)) {
			throw new Error(`Llave de 8 de ${s}: el subcampeón ${sub} no está en la llave`);
		}
	}
}

// Una entrada de premios (sin premios) por temporada con campeón o con
// tabla: sin ella, la página de la temporada da "Invalid season". El mejor
// récord: el de más puntos de la tabla (si empatan, el campeón); sin tabla,
// ninguno (-7, "no existe", como hace el juego)
const mejorDe = new Map<number, number>();
for (const f of readdirSync(dirTablas).filter((f) => f.endsWith(".json"))) {
	const { s, filas } = leerTabla(f);
	// (leerTabla ya deja afuera a los clubes que no están en el archivo)
	const max = Math.max(...filas.map((r: any) => r.general.pts));
	const arriba = filas.filter((r: any) => r.general.pts === max).map((r: any) => r.abbrev);
	const c = campeones.get(s)?.campeon;
	mejorDe.set(s, equipo(arriba.includes(c) ? c : arriba[0]).tid);
}
const conPagina = [...new Set([...campeones.keys(), ...mejorDe.keys()])].sort((a, b) => a - b);
const yaHay = new Set((league.awards ?? []).map((a: any) => a.season));
league.awards ??= [];
for (const s of conPagina) {
	if (yaHay.has(s)) {
		continue;
	}
	const mejor = mejorDe.get(s);
	league.awards.push({
		season: s,
		bestRecord: mejor ?? -7,
		bestRecordConfs: mejor === undefined ? {} : { "0": mejor },
		bestRecordDivs: mejor === undefined ? {} : { "0": mejor },
		awards: [],
	});
}
league.awards.sort((a: any, b: any) => a.season - b.season);

// Semillas de las llaves históricas por la tabla del año (desde el 12/12/2026;
// el usuario: "No hay nunca un upset... Las semillas no coinciden con las
// tablas anuales... El mejor récord casi nunca es Seed #1 y eso es
// incorrecto"). Hasta entonces la semilla era el lugar en la llave (el
// campeón 1, el subcampeón 2, los de semifinales 3 y 4...): el mejor siempre
// ganaba. Ahora: los clubes de la llave, ordenados por los puntos del año que
// muestra el juego (ganados y empatados de su fila de temporada, con los
// puntos de su época), después el mejor récord de la temporada (con empate,
// el campeón, como el juego), la diferencia de gol y los goles a favor del año
// (las tablas) y, si siguen iguales, como estaban. Los cruces y los
// resultados no cambian; en cada cruce, local el de mejor semilla (como en el
// juego). playoffs-historicos.json guarda el lugar en la llave ("semilla"),
// que ya no es la semilla que se ve
let resembradas = 0;
let sorpresas = 0;
for (const ps of league.playoffSeries) {
	const s: number = ps.season;
	if (s >= season) {
		continue;
	}
	const antes = new Map<number, number>();
	for (const ronda of ps.series) {
		for (const c of ronda) {
			antes.set(c.home.tid, c.home.seed);
			antes.set(c.away.tid, c.away.seed);
		}
	}
	const clave = (tid: number) => {
		const t = league.teams.find((x: any) => x.tid === tid);
		const row = t.seasons?.find((x: any) => x.season === s);
		if (!row?.gp) {
			throw new Error(`Llave de ${s}: ${t.abbrev} sin partidos en la tabla del año`);
		}
		const [dif, gf] = golesDelAnio.get(`${s}|${t.abbrev}`) ?? [0, 0];
		// Con los mismos puntos, primero el mejor récord de la temporada (el que
		// muestra el juego: con empate, el campeón)
		return [PUNTOS_VICTORIA(s) * row.won + row.tied, mejorDe.get(s) === tid ? 1 : 0, dif, gf, -antes.get(tid)!];
	};
	const claves = new Map([...antes.keys()].map((tid) => [tid, clave(tid)]));
	const orden = [...antes.keys()].sort((a, b) => {
		const [x, y] = [claves.get(a)!, claves.get(b)!];
		for (let i = 0; i < x.length; i++) {
			if (x[i] !== y[i]) {
				return y[i]! - x[i]!;
			}
		}
		return 0;
	});
	// Desde la v3.7.3.5: los campeones de un torneo del año, entre los cuatro
	// primeros (llaves-de-8.py, regla 2); llaves-de-8.py ya las da así: acá se
	// controla
	const campeonesTorneo = new Set<number>(
		(llaves8.find((x: any) => x.temporada === s)?.equipos ?? []).filter((e: any) => e.campeonDeTorneo).map((e: any) => equipo(e.abbrev).tid),
	);
	const sinTitulo = orden.filter((tid) => !campeonesTorneo.has(tid));
	const arriba = new Set([...campeonesTorneo, ...sinTitulo.slice(0, Math.max(0, 4 - campeonesTorneo.size))]);
	const ordenFinal = [...orden.filter((tid) => arriba.has(tid)), ...orden.filter((tid) => !arriba.has(tid))];
	const nueva = new Map(ordenFinal.map((tid, i) => [tid, i + 1]));
	if (ordenFinal.some((tid) => nueva.get(tid) !== antes.get(tid))) {
		resembradas += 1;
		throw new Error(`Llave de ${s}: las semillas de llaves-de-8-historicas.json no son las de la tabla del año (con los campeones de torneo entre los 4 primeros)`);
	}
	for (const ronda of ps.series) {
		ronda.forEach((c: any, i: number) => {
			c.home.seed = nueva.get(c.home.tid);
			c.away.seed = nueva.get(c.away.tid);
			if (c.away.seed < c.home.seed) {
				ronda[i] = { ...c, home: c.away, away: c.home };
			}
			if (ronda[i].away.won > ronda[i].home.won) {
				sorpresas += 1;
			}
		});
	}
}

// Conferencias Metropolitano y Federal de 1967 a 2025 (desde el 12/12/2026,
// después de la v3.7.3.1; el usuario: "divide los equipos en dos
// conferencias (Metropolitano/Federal) para las temporadas 1967–2025"): cada
// fila de temporada de esos años lleva la conferencia del club (la de hoy,
// que tienen los 201 clubes del archivo: 0 Metropolitano, Capital y
// Conurbano; 1 Federal, el resto), con una sola división por conferencia (una
// tabla por zona; las regiones de 2026 quedan para 2026). Antes de 1967, la
// zona única "Primera División". Los cruces de las llaves llevan la
// conferencia de cada club (la llave no es por conferencia: byConf, false), y
// la entrada de premios de cada año, el mejor récord de cada conferencia (el
// de más puntos; con empate, el campeón, la diferencia de gol y los goles a
// favor; el mejor del año, siempre el de su conferencia)
// Desde la v3.7.4 (17/12/2026; el usuario: "A pesar de estar divididas por
// conferencias, las temporadas previas a 2026 no están divididas por
// divisiones"), cada fila lleva también la división (región) de hoy del club,
// la de las 10 de 2026 (Capital Federal, Conurbano, Buenos Aires, Córdoba...),
// y la configuración de cada año de 1967 a 2025 lista solo las divisiones con
// algún club ese año (la tabla del juego muestra todas las de la lista, aunque
// estén vacías); los años seguidos con las mismas, en una sola entrada. El
// mejor récord de cada división va a la entrada de premios del año (el de la
// conferencia o el del año, si es de esa división). Hasta la v3.7.3.10, una
// división por conferencia (Metropolitano y Federal)
const CONFERENCIAS_DESDE = 1967;
const confDe = new Map<number, number>(league.teams.map((t: any) => [t.tid, t.cid]));
if ([...confDe.values()].some((c) => c !== 0 && c !== 1)) {
	throw new Error("Conferencias: hay un club sin conferencia 0 o 1");
}
const divs2026: { did: number; cid: number; name: string }[] = (() => {
	const v = ga.divs;
	const lista = Array.isArray(v) && v[0] && "start" in v[0] ? (v.find((x: any) => x.start === season) ?? v.at(-1)).value : v;
	return lista;
})();
const cidDeDiv = new Map<number, number>(divs2026.map((d) => [d.did, d.cid]));
const divDe = new Map<number, number>(league.teams.map((t: any) => [t.tid, t.did]));
for (const t of league.teams) {
	if (cidDeDiv.get(t.did) !== t.cid) {
		throw new Error(`Divisiones: ${t.abbrev} tiene la división ${t.did}, que no es de su conferencia (${t.cid})`);
	}
}
const conConferencia = (s: number) => s >= CONFERENCIAS_DESDE && s < season;
let filasConConferencia = 0;
const divisionesDelAnio = new Map<number, Set<number>>();
for (const t of league.teams) {
	for (const row of t.seasons ?? []) {
		if (conConferencia(row.season)) {
			row.cid = t.cid;
			row.did = t.did;
			filasConConferencia += 1;
			divisionesDelAnio.set(row.season, (divisionesDelAnio.get(row.season) ?? new Set()).add(t.did));
		}
	}
}
for (const ps of league.playoffSeries) {
	if (conConferencia(ps.season)) {
		for (const ronda of ps.series) {
			for (const c of ronda) {
				c.home.cid = confDe.get(c.home.tid);
				c.away.cid = confDe.get(c.away.tid);
			}
		}
	}
}
let premiosConConferencia = 0;
for (const a of league.awards) {
	if (!conConferencia(a.season) || a.bestRecord === -7) {
		continue;
	}
	const s: number = a.season;
	const mejores: Record<string, number> = {};
	const mejoresDiv: Record<string, number> = {};
	for (const cid of [0, 1]) {
		const filas = league.teams
			.filter((t: any) => t.cid === cid)
			.map((t: any) => ({ t, row: t.seasons?.find((x: any) => x.season === s) }))
			.filter((x: any) => x.row?.gp > 0);
		if (filas.length === 0) {
			throw new Error(`Conferencias: ${s} sin clubes en la conferencia ${cid}`);
		}
		const clave = ({ t, row }: any) => {
			const [dif, gf] = golesDelAnio.get(`${s}|${t.abbrev}`) ?? [0, 0];
			return [PUNTOS_VICTORIA(s) * row.won + row.tied, campeones.get(s)?.campeon === t.abbrev ? 1 : 0, dif, gf];
		};
		filas.sort((x: any, y: any) => {
			const [p, q] = [clave(x), clave(y)];
			for (let i = 0; i < p.length; i++) {
				if (p[i] !== q[i]) {
					return q[i]! - p[i]!;
				}
			}
			return 0;
		});
		mejores[String(cid)] = confDe.get(a.bestRecord) === cid ? a.bestRecord : filas[0].t.tid;
		// Desde la v3.7.4, el de cada división de la conferencia: el de la
		// conferencia si es de esa división; si no, el primero de la división
		for (const did of [...(divisionesDelAnio.get(s) ?? [])].filter((d) => cidDeDiv.get(d) === cid)) {
			const deDiv = filas.filter((x: any) => x.t.did === did);
			if (deDiv.length > 0) {
				mejoresDiv[String(did)] = divDe.get(mejores[String(cid)]!) === did ? mejores[String(cid)]! : deDiv[0].t.tid;
			}
		}
	}
	a.bestRecordConfs = mejores;
	a.bestRecordDivs = mejoresDiv;
	premiosConConferencia += 1;
}
console.log(
	`Conferencias Metropolitano y Federal desde ${CONFERENCIAS_DESDE}: ${filasConConferencia} filas de temporada de clubes; mejor récord por conferencia en ${premiosConConferencia} temporadas`,
);
const CONFERENCIAS = [
	{ cid: 0, name: "Metropolitano", abbrev: "Metropolitano" },
	{ cid: 1, name: "Federal", abbrev: "Federal" },
];
conHistoria("confs", [
	{ start: null, value: [{ cid: 0, name: "Primera División", abbrev: "Primera" }] },
	{ start: CONFERENCIAS_DESDE, value: CONFERENCIAS },
]);
// Divisiones de cada año desde 1967: las de 2026 que tienen algún club ese
// año (en el orden de 2026); los años seguidos con las mismas, juntos
const divsPorAnio: { start: number | null; value: any }[] = [
	{ start: null, value: [{ did: 0, cid: 0, name: "Primera División" }] },
];
for (let s = CONFERENCIAS_DESDE; s < season; s++) {
	const hay = divisionesDelAnio.get(s);
	if (!hay || hay.size === 0) {
		throw new Error(`Divisiones: ${s} sin clubes`);
	}
	const value = divs2026.filter((d) => hay.has(d.did)).map((d) => ({ ...d }));
	if (JSON.stringify(value) !== JSON.stringify(divsPorAnio.at(-1)!.value)) {
		divsPorAnio.push({ start: s, value });
	}
}
conHistoria("divs", divsPorAnio);
console.log(
	`Divisiones de hoy en las temporadas de ${CONFERENCIAS_DESDE} a ${season - 1}: ${divsPorAnio.length - 1} tramos con distinto juego de divisiones (solo las que tienen clubes cada año)`,
);
// Partidos por temporada (desde la v3.7.4, 17/12/2026; el usuario: "son 43,
// pero no sé si se acomodan a la realidad activa de la Liga Argentina en
// 2026/27, que, si no me equivoco, es de 32"): desde 2026, 32 (28 contra los
// de la zona, numGamesConf, y 4 contra la otra); antes, 43, como hasta la
// v3.7.3.10 (el juego lo usa para el mínimo de partidos de los líderes de
// cada año y las herramientas para los títulos de líder: así la historia no
// cambia)
// (desde la v3.10.1, con la temporada en 2027: 2026, con sus 32, va en la
// historia)
conHistoria("numGames", [{ start: null, value: 43 }, ...(season > 2026 ? [{ start: 2026, value: 32 }] : [])], 32);
conHistoria("pointsFormula", [
	{ start: null, value: "2*W+T" },
	{ start: 1989, value: "3*W+T" },
	{ start: 1990, value: "2*W+T" },
	{ start: 1996, value: "3*W+T" },
]);

// Anillos, según las carreras cargadas
const LIGA =
	/^(Apertura|Clausura|Inicial|Final|Transición|Primera División|Superliga|Liga Profesional|Liga|Partidos definición|Playoff Torneo (Apertura|Clausura))( \(.*\))?$/;
// "09/10", "2009/10" o "2009-10" → 2010 (desde la v2.34.5 también con guion)
const anioTemporada = (t: string) => {
	const m = t.match(/^(\d{2}|\d{4})[/-](\d{2})$/);
	if (!m) {
		return Number(t);
	}
	const inicio = m[1]!.length === 4 ? Number(m[1]) : 2000 + Number(m[1]);
	const fin = Math.floor(inicio / 100) * 100 + Number(m[2]);
	return fin < inicio ? fin + 100 : fin;
};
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
		// "Liga" (tablas por temporada): solo la de Primera ("division" 1.ª)
		if (!r.pj || !LIGA.test(r.competicion) || (r.division && r.division !== "1.ª")) {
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
console.log(
	`Llaves de 8 al mejor de 3: ${llaves8.length} temporadas, ${seriesN} series, ${juegosN} partidos (${juegosReales} reales); finales: ${llaves8.filter((x: any) => !x.rondas.at(-1)[0].inventado).length} con partidos reales`,
);
console.log(`Anillos: ${anillos.length ? anillos.join(", ") : "ninguno (nadie con carrera cargada jugó con un campeón)"}`);
console.log(`Tablas históricas: ${tablas.length ? tablas.join(", ") : "ninguna"}; páginas de temporada: ${conPagina.length}; zona única y puntos de época antes de ${season}`);
console.log(`Semillas por la tabla del año: ${resembradas} llaves cambian; ${sorpresas} cruces los gana la peor semilla`);
writeFileSync(salida, JSON.stringify(league));
