// Estadísticas avanzadas de las temporadas guardadas de 1931-1989 calculadas
// como las calcula el juego (desde el 10/12/2026; el usuario: "Armá la
// herramienta para calcularlas como el juego", después de la revisión de
// data/argentina/fase3/estadisticas-avanzadas-retirados-2026-12-10.md).
//
// Uso: node tools/argentina/conversion/avanzadas.ts ENTRADA.json SALIDA.json
// (en armar-v2.sh, paso "avanzadas", después de los premios y antes de las
// Estrellas, que usan el EWA y las WS; puesto-oficial.ts sigue retocando el
// EWA después, a propósito).
//
// Las fórmulas son las del juego, copiadas de src/worker/util/advStats.basketball.ts
// (PER, EWA, AST%, BLK%, DRB%, ORB%, STL%, TRB%, USG%, ORtg, DRtg, OWS,
// DWS, OBPM, DBPM, VORP, +/- cada 100 y On/Off) y de
// src/worker/core/team/processStats.basketball.ts (posesiones, ritmo, ORtg y
// DRtg del club), con sus mismas rarezas (el 5 de los jugadores en cancha del
// básquet en el ritmo, el 48 del BPM, los 82 partidos del VORP). El PER, desde
// el 29/12/2026 (11), como el juego oficial de hoy (sin el 5: ver
// calculatePER).
// Los números de caja de cada fila no se tocan: solo se rehacen las avanzadas
// y el +/-.
//
// Cada temporada (y los playoffs de cada temporada, aparte, como en el juego)
// se arma como la arma el juego:
// - el club: la suma de las filas de todos sus jugadores ese año (de los
//   anuarios están todos);
// - los partidos del club: sus minutos / 990 (11 jugadores × 90'). Los
//   minutos de los históricos son los del motor por titularidad (unos 57 por
//   partido de titular) y no hay suplentes como en el motor: un club suma el
//   68 % de los minutos de sus partidos. Con los partidos así, el PER, el ritmo
//   y las WS quedan en la escala del motor (PER medio 15 por minuto desde el
//   29/12/2026, como el juego oficial de hoy; antes, 6,9: ver calculatePER);
// - los rivales: los clubes con los que jugó según el cara a cara guardado
//   (headToHeads: cuántos partidos con cada uno), con lo que cada rival hace
//   por partido;
// - los puntos en contra: los propios menos la diferencia real del club en el
//   cara a cara (los partidos reales convertidos), pasada a la escala de los
//   puntos de los jugadores; la liga suma 0;
// - el +/-: la diferencia del club repartida por los minutos de cada jugador
//   (suma 11 veces la diferencia, como en el juego) más lo propio de cada uno,
//   que sale de su BPM contra el de sus compañeros con la relación que tienen
//   en el motor (sin azar); el On/Off, con la fórmula del juego y los minutos
//   de los partidos del club (ver "El +/- y el On/Off" más abajo).
// Un solo cambio a una fórmula del juego: qAst (en el ORtg y las OWS), que
// con 11 en cancha se dispara en los goleadores (ver calculateRatings).
//
// Las temporadas de después de 1989 (las 12 carreras modernas de la planilla
// de libres) quedan como estaban: sus clubes no tienen a todos los jugadores.
// Desde la v3.8.0, con los anuarios de El Gráfico, hasta 1997 (1992 desde el
// 19/12/2026); después de 1997, como estaban.

import { readFileSync, writeFileSync } from "node:fs";
import { ULTIMA_HISTORICA } from "../ultima-temporada.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	console.error("Uso: node tools/argentina/conversion/avanzadas.ts ENTRADA.json SALIDA.json");
	process.exit(1);
}

const DESDE = 1931;
// (desde la v3.8.0, hasta 1997, con los anuarios de El Gráfico; 1991-92 desde
// el 19/12/2026, de las fichas de partido de la revista: hasta entonces, sin 1992)
const HASTA = ULTIMA_HISTORICA;
const SIN = new Set<number>();
// (desde la v3.10.2, 24/12/2026: también 2026, la Liga de los jugadores de hoy
// de actuales-2026.ts; el juego usa el PER del año anterior para valorar a los
// jugadores, como en cualquier liga que sigue)
const TAMBIEN = new Set<number>([2026]);

const league = JSON.parse(readFileSync(entrada, "utf8"));
const ga = league.gameAttributes;
const attr = (k: string) => (Array.isArray(ga) ? ga.find((x: any) => x.key === k)?.value : ga[k]);
const valor = (v: any) => (Array.isArray(v) ? v.at(-1).value : v);

const numPlayersOnCourt: number = valor(attr("numPlayersOnCourt")) ?? 5;
const numPeriods: number = valor(attr("numPeriods")) ?? 4;
const quarterLength: number = valor(attr("quarterLength")) ?? 12;
if (valor(attr("elam"))) {
	throw new Error("Con el final Elam el largo del partido cambia: no previsto");
}
// helpers.effectiveGameLength()
const gameLength = numPeriods * quarterLength;
// defaultGameAttributes (básquet): 4 × 12' y 82 partidos
const gameLengthFactor = gameLength / (4 * 12);
const NUM_GAMES_DEFAULT = 82;
const MIN_PARTIDO = numPlayersOnCourt * gameLength;
// El PER como el juego viejo (dividido por los 5 en cancha del básquet): PER_VIEJO=si
const PER_VIEJO = process.env.PER_VIEJO === "si";

// helpers.ratio
const ratio = (a: number, b: number) => (b > 0 ? a / b : 0);

type Caja = {
	min: number;
	fg: number;
	fga: number;
	tp: number;
	tpa: number;
	ft: number;
	fta: number;
	orb: number;
	drb: number;
	trb: number;
	ast: number;
	tov: number;
	stl: number;
	blk: number;
	pf: number;
	pts: number;
	pm: number;
};
const CAMPOS = ["min", "fg", "fga", "tp", "tpa", "ft", "fta", "orb", "drb", "ast", "tov", "stl", "blk", "pf", "pts"] as const;

type Fila = {
	p: any;
	s: any;
	pos: string;
	stats: Caja;
};

const caja = (s: any): Caja => {
	const c: any = {};
	for (const k of CAMPOS) {
		c[k] = s[k] ?? 0;
	}
	c.trb = (s.trb ?? 0) + c.orb + c.drb;
	c.pm = s.pm ?? 0;
	return c;
};

// El puesto de esa temporada (el juego usa el de los ratings del momento)
const puestoDe = (p: any, season: number) => {
	let pos = p.pos;
	for (const r of p.ratings ?? []) {
		if (r.season === season && r.pos) {
			pos = r.pos;
		}
	}
	return pos;
};

// Filas por temporada y tipo
const grupos = new Map<string, Fila[]>();
for (const p of league.players) {
	for (const s of p.stats ?? []) {
		if ((s.season < DESDE || s.season > HASTA || SIN.has(s.season)) && !TAMBIEN.has(s.season)) {
			continue;
		}
		const clave = `${s.season}|${s.playoffs ? 1 : 0}`;
		if (!grupos.has(clave)) {
			grupos.set(clave, []);
		}
		grupos.get(clave)!.push({ p, s, pos: puestoDe(p, s.season), stats: caja(s) });
	}
}

const h2hPorTemporada = new Map<number, any>();
for (const h of league.headToHeads ?? []) {
	h2hPorTemporada.set(h.season, h);
}

// Redondeo a enteros que conserva la suma (mayor resto); con "pesos", solo
// reciben o pierden la unidad los de peso positivo (minutos)
const enterosConSuma = (valores: number[], total: number, pesos?: number[]) => {
	const base = valores.map(Math.floor);
	let falta = total - base.reduce((a, b) => a + b, 0);
	const orden = valores
		.map((v, i) => [v - Math.floor(v), i] as const)
		.filter(([, i]) => !pesos || pesos[i]! > 0)
		.sort((a, b) => b[0] - a[0] || (pesos ? pesos[b[1]]! - pesos[a[1]]! : 0));
	for (let j = 0; falta > 0 && orden.length > 0; j = (j + 1) % orden.length, falta--) {
		base[orden[j]![1]]! += 1;
	}
	for (let j = orden.length - 1; falta < 0 && orden.length > 0; j = (j - 1 + orden.length) % orden.length, falta++) {
		base[orden[j]![1]]! -= 1;
	}
	return base;
};

// On/Off cada 100 por punto de BPM en el motor (las 37.007 temporadas de las
// ligas simuladas, conversion/motor-temporadas.json.gz, filas de 500 minutos
// o más: pendiente 1,14, correlación 0,27)
const PENDIENTE_ONOFF_BPM = 1.14;
let qAstFuera = 0;

// DWS del fútbol (desde el 29/12/2026; el usuario: "Cómo se otorgan las DWS y
// qué valor real se les da"). La fórmula del juego reparte la defensa del club
// con el DRtg de cada jugador, que mezcla el del club (80 %) con sus propias
// "paradas" (robos, tapones y rebotes defensivos) contra las posesiones del
// club. Está hecha para 5 en cancha: con 11, las paradas de cada uno son una
// parte chica de las del club, su DRtg sale mucho peor que el del club y las
// DWS de casi todos quedaban bajas, y negativas en casi la mitad de los
// delanteros, enganches y punteros (1931-1998, titulares: la mitad que en el
// motor; en el motor, con sus suplentes, la parte de los minutos de cada uno es
// otra). Ahora, en 1931-1998 (2026 y lo que juegue el juego, con la del juego):
// - las DWS del club, con la fórmula del juego aplicada al club, con lo que
//   le hicieron de verdad (en contra por partido en el cara a cara, los
//   partidos reales convertidos, contra el promedio de la liga): un club de
//   defensa promedio suma 0,25 por partido; negativas solo si le hicieron un
//   8 % más que el promedio, o peor;
// - se reparten por los minutos de cada uno, por lo que vale la defensa de su
//   puesto (las DWS de los titulares del motor cada 34 partidos: arquero 1,29,
//   central 0,84 y 0,75, pivote 0,54, lateral 0,45, mediocentro 0,36,
//   delantero 0,33, puntero 0,22, enganche 0,21) y por sus paradas por minuto
//   contra las de su puesto ese año (la raíz, entre 0,6 y 1,6);
// - el DRtg de cada uno sale de sus DWS, con la misma fórmula del juego al
//   revés (así los dos dicen lo mismo).
const PESO_DWS: Record<string, number> = { C: 1.29, FC: 0.84, PF: 0.75, GF: 0.45, G: 0.54, SG: 0.36, PG: 0.21, SF: 0.22, F: 0.33 };
let dwsFutbol = 0;

const r1 = (v: number) => Math.round(v * 10) / 10;
const r2 = (v: number) => Math.round(v * 100) / 100;

const resumen: string[] = [];
let filasHechas = 0;
let sinCaraACara = 0;

for (const [clave, filas] of [...grupos].sort()) {
	const [seasonTxt, poTxt] = clave.split("|");
	const season = Number(seasonTxt);
	const playoffs = poTxt === "1";

	// --- El club: la suma de sus jugadores -------------------------------
	const tids = [...new Set(filas.map((f) => f.s.tid as number))].sort((a, b) => a - b);
	const tm = new Map<number, any>();
	for (const tid of tids) {
		const t: any = { tid, stats: {} };
		for (const k of [...CAMPOS, "trb"]) {
			t.stats[k] = 0;
		}
		t.gpFilas = 0;
		tm.set(tid, t);
	}
	for (const f of filas) {
		const t = tm.get(f.s.tid)!;
		for (const k of [...CAMPOS, "trb"] as const) {
			t.stats[k] += f.stats[k];
		}
		t.gpFilas = Math.max(t.gpFilas, f.s.gp ?? 0);
	}
	for (const t of tm.values()) {
		// partidos del club en la escala de los minutos (11 × 90' cada uno)
		t.stats.gp = t.stats.min / MIN_PARTIDO;
	}

	// --- Los rivales según el cara a cara ---------------------------------
	const h2h = h2hPorTemporada.get(season)?.[playoffs ? "playoffs" : "regularSeason"] ?? {};
	const partidos = new Map<number, Map<number, number>>(); // tid → rival → partidos
	const dif = new Map<number, number>(); // diferencia en el cara a cara
	const ptsH = new Map<number, number>();
	const contraH = new Map<number, number>(); // en contra en el cara a cara (29/12/2026)
	const pjH = new Map<number, number>();
	const suma = (m: Map<number, number>, k: number, v: number) => m.set(k, (m.get(k) ?? 0) + v);
	for (const [a, rivales] of Object.entries<any>(h2h)) {
		for (const [b, r] of Object.entries<any>(rivales)) {
			const ta = Number(a);
			const tb = Number(b);
			const n = (r.won ?? 0) + (r.lost ?? 0) + (r.tied ?? 0) + (r.otl ?? 0) + (r.otw ?? 0);
			for (const [x, y] of [[ta, tb], [tb, ta]] as const) {
				if (!partidos.has(x)) {
					partidos.set(x, new Map());
				}
				suma(partidos.get(x)!, y, n);
				suma(pjH, x, n);
			}
			suma(dif, ta, r.pts - r.oppPts);
			suma(dif, tb, r.oppPts - r.pts);
			suma(ptsH, ta, r.pts);
			suma(ptsH, tb, r.oppPts);
			suma(contraH, ta, r.oppPts);
			suma(contraH, tb, r.pts);
		}
	}

	// Diferencia del club en la escala de los puntos de sus jugadores: la del
	// cara a cara por partido, por sus partidos (los de las filas), por la
	// relación entre los puntos de los jugadores y los del cara a cara en la
	// liga; centrada para que la liga sume 0
	let ptsJug = 0;
	let ptsCara = 0;
	for (const t of tm.values()) {
		const pj = pjH.get(t.tid) ?? 0;
		if (pj > 0) {
			ptsJug += t.stats.pts;
			ptsCara += ((ptsH.get(t.tid) ?? 0) * t.gpFilas) / pj;
		}
	}
	const rho = ptsCara > 0 ? ptsJug / ptsCara : 0;
	const movCrudo = new Map<number, number>();
	let sumaMov = 0;
	let sumaGp = 0;
	for (const t of tm.values()) {
		const pj = pjH.get(t.tid) ?? 0;
		const m = pj > 0 ? (rho * (dif.get(t.tid) ?? 0) * t.gpFilas) / pj : 0;
		if (pj === 0) {
			sinCaraACara += 1;
		}
		movCrudo.set(t.tid, m);
		sumaMov += m;
		sumaGp += t.gpFilas;
	}
	const movLista = [...tm.values()].map((t) => movCrudo.get(t.tid)! - (sumaMov * t.gpFilas) / (sumaGp || 1));
	const movEnteros = enterosConSuma(movLista, 0);
	[...tm.values()].forEach((t, i) => {
		t.stats.oppPts = t.stats.pts - movEnteros[i]!;
	});

	// La defensa real de cada club (29/12/2026, para las DWS del fútbol): lo
	// que le hicieron por partido en el cara a cara (los partidos reales
	// convertidos), contra el promedio de la liga; sin cara a cara, 1
	{
		let pts = 0;
		let pj = 0;
		for (const t of tm.values()) {
			pts += ptsH.get(t.tid) ?? 0;
			pj += pjH.get(t.tid) ?? 0;
		}
		const media = pj > 0 ? pts / pj : 0;
		for (const t of tm.values()) {
			const n = pjH.get(t.tid) ?? 0;
			t.defensaReal = n > 0 && media > 0 ? (contraH.get(t.tid) ?? 0) / n / media : 1;
		}
	}

	// Lo que hace cada rival por partido (en partidos de 990 minutos)
	const OPP = ["fg", "fga", "tp", "tpa", "ft", "fta", "orb", "drb", "trb", "tov", "stl", "blk", "ast", "pf"] as const;
	const porPartido = (t: any, k: string) => ratio(t.stats[k], t.stats.gp);
	for (const t of tm.values()) {
		const rivales = [...(partidos.get(t.tid) ?? new Map())].filter(([o]) => tm.has(o) && o !== t.tid);
		let pesos = rivales;
		if (pesos.length === 0) {
			// sin cara a cara: el resto de la liga por igual
			pesos = [...tm.keys()].filter((o) => o !== t.tid).map((o) => [o, 1] as [number, number]);
		}
		const total = pesos.reduce((a, [, n]) => a + n, 0);
		for (const k of OPP) {
			let x = 0;
			for (const [o, n] of pesos) {
				x += n * porPartido(tm.get(o), k);
			}
			const key = `opp${k[0]!.toUpperCase()}${k.slice(1)}`;
			t.stats[key] = total > 0 ? (t.stats.gp * x) / total : 0;
		}
	}

	// processStats.basketball.ts: posesiones, ritmo, ORtg y DRtg del club
	for (const t of tm.values()) {
		const ts = t.stats;
		ts.poss =
			0.5 *
			(ts.fga +
				0.4 * ts.fta -
				1.07 * ratio(ts.orb, ts.orb + ts.oppDrb) * (ts.fga - ts.fg) +
				ts.tov +
				(ts.oppFga + 0.4 * ts.oppFta - 1.07 * ratio(ts.oppOrb, ts.oppOrb + ts.drb) * (ts.oppFga - ts.oppFg) + ts.oppTov));
		ts.pace = ts.min > 0 ? (gameLength * ts.poss) / (ts.min / 5) : 0;
		ts.ortg = 100 * ratio(ts.pts, ts.poss);
		ts.drtg = 100 * ratio(ts.oppPts, ts.poss);
	}

	// --- La liga ----------------------------------------------------------
	const teams = [...tm.values()];
	const LIGA = ["gp", "ft", "pf", "ast", "fg", "pts", "fga", "orb", "tov", "fta", "trb", "pace", "poss", "drtg", "ortg"];
	const lg: any = {};
	for (const t of teams) {
		for (const k of LIGA) {
			const v = k === "pace" ? t.stats.pace * t.stats.gp : t.stats[k];
			lg[k] = (lg[k] ?? 0) + v;
		}
	}
	lg.pace /= lg.gp;
	if (!(lg.gp > 0)) {
		continue;
	}

	const players = filas.map((f) => ({ tid: f.s.tid, ratings: { pos: f.pos }, stats: f.stats }));
	const teamsByTid: Record<number, any> = Object.fromEntries(teams.map((t) => [t.tid, t]));

	const out: Record<string, number[]> = {
		...calculatePER(players, teamsByTid, lg),
		...calculatePercentages(players, teamsByTid),
		...calculateRatings(players, teamsByTid, lg, season <= HASTA),
		...calculateBPM(players, teamsByTid, lg),
	};

	// --- El +/- y el On/Off -----------------------------------------------
	// +/-: la diferencia del club repartida por los minutos de cada uno (en
	// el juego cada punto cuenta para los 11 que están en cancha: el club
	// suma 11 veces su diferencia) más lo propio de cada uno, que sale de su
	// BPM contra el de sus compañeros, con la relación que tienen en el motor
	// (1,14 de On/Off cada 100 por punto de BPM). Lo propio suma 0 en el club.
	// On/Off: la fórmula del juego, con los minutos de los partidos del club
	// (90 por partido): los minutos que en el motor jugarían los suplentes
	// cuentan como fuera de la cancha. El +/- cada 100: la del juego.
	const pm100: number[] = [];
	const onOff100: number[] = [];
	const indices = new Map<number, number[]>();
	filas.forEach((f, i) => {
		if (!indices.has(f.s.tid)) {
			indices.set(f.s.tid, []);
		}
		indices.get(f.s.tid)!.push(i);
	});
	for (const [tid, idx] of indices) {
		const t = tm.get(tid)!;
		const mov = t.stats.pts - t.stats.oppPts;
		const tmin = t.stats.min;
		const k = (100 / t.stats.pace) * gameLength;
		const minPartidos = gameLength * t.gpFilas;
		const bpm = idx.map((i) => out.obpm![i]! + out.dbpm![i]!);
		const bpmClub = idx.reduce((a, i, j) => a + bpm[j]! * filas[i]!.stats.min, 0) / (tmin || 1);
		const fuera = (min: number) => Math.max(minPartidos - min, 0);
		const propio = idx.map((i, j) => {
			const min = filas[i]!.stats.min;
			if (min <= 0) {
				return 0;
			}
			const meta = PENDIENTE_ONOFF_BPM * (bpm[j]! - bpmClub);
			return meta / (k * (1 / min + 1 / (fuera(min) + 1e-6)));
		});
		const propioClub = propio.reduce((a, b) => a + b, 0);
		const crudo = idx.map((i, j) => {
			const min = filas[i]!.stats.min;
			const parte = tmin > 0 ? (numPlayersOnCourt * mov * min) / tmin : 0;
			return parte + propio[j]! - (tmin > 0 ? (propioClub * min) / tmin : 0);
		});
		const enteros = enterosConSuma(
			crudo,
			numPlayersOnCourt * mov,
			idx.map((i) => filas[i]!.stats.min),
		);
		idx.forEach((i, j) => {
			const min = filas[i]!.stats.min;
			const pm = enteros[j]!;
			filas[i]!.stats.pm = pm;
			const d = pm - (tmin > 0 ? (numPlayersOnCourt * mov * min) / tmin : 0);
			pm100[i] = k * (pm / (min + 1e-6));
			onOff100[i] = min > 0 ? k * d * (1 / (min + 1e-6) + 1 / (fuera(min) + 1e-6)) : 0;
		});
	}
	out.pm100 = pm100;
	out.onOff100 = onOff100;

	// --- A las filas (advStatsSave: lo que da NaN no se escribe) -----------
	const R1 = ["per", "ewa", "astp", "blkp", "drbp", "orbp", "stlp", "trbp", "usgp", "drtg", "ortg", "pm100", "onOff100", "obpm", "dbpm"];
	const R2 = ["dws", "ows", "vorp"];
	filas.forEach((f, i) => {
		f.s.pm = f.stats.pm;
		for (const [k, v] of Object.entries<number[]>(out)) {
			const x = v[i]!;
			if (Number.isNaN(x)) {
				continue;
			}
			f.s[k] = R2.includes(k) ? r2(x) : R1.includes(k) ? r1(x) : x;
		}
		filasHechas += 1;
	});

	if (season % 10 === 0 && !playoffs) {
		const minT = filas.reduce((a, f) => a + f.stats.min, 0);
		const perMedio = filas.reduce((a, f, i) => a + out.per[i]! * f.stats.min, 0) / minT;
		resumen.push(`${season}: ${teams.length} clubes, ${filas.length} filas, PER medio ${perMedio.toFixed(1)}`);
	}
}

console.log(`Avanzadas como el juego: ${filasHechas} filas de ${DESDE}-${HASTA} y ${[...TAMBIEN].join(", ")} (temporada y playoffs)`);
for (const r of resumen) {
	console.log(`  ${r}`);
}
console.log(`  DWS del fútbol (1931-${HASTA}): ${dwsFutbol} filas, la defensa del club repartida por puesto, minutos y paradas (ver PESO_DWS)`);
if (qAstFuera > 0) {
	console.log(`  qAst (parte de sus goles asistidos) llevada a 0-1 en ${qAstFuera} filas`);
}
if (sinCaraACara > 0) {
	console.log(`  Aviso: ${sinCaraACara} clubes sin cara a cara (diferencia 0, rivales: el resto de la liga)`);
}

writeFileSync(salida, JSON.stringify(league));

// =========================================================================
// Fórmulas del juego (src/worker/util/advStats.basketball.ts), tal cual
// =========================================================================

function getEWA(per: number, min: number, pos: string) {
	const prls: Record<string, number> = { PG: 11, G: 10.75, SG: 10.5, GF: 10.5, SF: 10.5, F: 11, PF: 11.5, FC: 11.05, C: 10.6 };
	const prl = prls[pos] ?? 10.75;
	const va = (min * (per - prl)) / 67 / gameLengthFactor;
	return (va / 30) * 0.8;
}

function calculatePER(players: any[], teamsByTid: Record<number, any>, league: any) {
	const paceAdj: Record<number, number> = {};
	for (const t of Object.values<any>(teamsByTid)) {
		paceAdj[t.tid] = t.stats.pace === 0 ? 1 : league.pace / t.stats.pace;
	}
	const aPER: number[] = [];
	league.aPER = 0;
	let minutos = 0;
	const factor = 2 / 3 - (0.5 * (league.ast / league.fg)) / (2 * (league.fg / league.ft));
	const vop = league.pts / (league.fga - league.orb + league.tov + 0.44 * league.fta);
	const drbp = (league.trb - league.orb) / league.trb;
	// Sin faltas en la liga, el término de las faltas daría 0 × ∞ (el juego no
	// lo prevé): vale 0
	const faltas = league.pf > 0 ? league.ft / league.pf - 0.44 * (league.fta / league.pf) * vop : 0;
	for (const [i, p] of players.entries()) {
		const t = teamsByTid[p.tid]!;
		let uPER;
		if (p.stats.min > 10) {
			uPER =
				(1 / p.stats.min) *
				(p.stats.tp +
					(2 / 3) * p.stats.ast +
					(2 - factor * (t.stats.ast / t.stats.fg)) * p.stats.fg +
					p.stats.ft * 0.5 * (1 + (1 - t.stats.ast / t.stats.fg) + (2 / 3) * (t.stats.ast / t.stats.fg)) -
					vop * p.stats.tov -
					vop * drbp * (p.stats.fga - p.stats.fg) -
					vop * 0.44 * (0.44 + 0.56 * drbp) * (p.stats.fta - p.stats.ft) +
					vop * (1 - drbp) * (p.stats.trb - p.stats.orb) +
					vop * drbp * p.stats.orb +
					vop * p.stats.stl +
					vop * drbp * p.stats.blk -
					p.stats.pf * faltas);
		} else {
			uPER = 0;
		}
		aPER[i] = paceAdj[t.tid]! * uPER;
		league.aPER += aPER[i]! * p.stats.min;
		minutos += p.stats.min;
	}
	// Desde el 29/12/2026 (11), como el juego oficial de hoy (versión
	// 2026.12.29): el aPER de la liga es el promedio por minuto de todos los que
	// jugaron (también los de 10 minutos o menos, que suman 0), así el PER medio
	// queda en 15 con cualquier cantidad de jugadores en cancha. Antes, como el
	// juego viejo: league.aPER /= league.gp * 5 * gameLength, con el 5 del
	// básquet; con los 11 del fútbol, el PER medio daba 15 × 5/11 = 6,8 y el
	// EWA, casi siempre negativo. Las ligas simuladas del usuario (2027 → 2040 y
	// 2027 → 2068) ya traen el PER nuevo (15 de promedio) desde 2027: la
	// historia quedaba en otra escala (PER_VIEJO=si arma como antes).
	league.aPER /= PER_VIEJO ? league.gp * 5 * gameLength : minutos;
	const PER = aPER.map((num) => num * (15 / league.aPER));
	const EWA: number[] = [];
	for (const [i, p] of players.entries()) {
		EWA[i] = getEWA(PER[i]!, p.stats.min, p.ratings.pos);
	}
	return { per: PER, ewa: EWA };
}

function calculateBPM(players: any[], teamsByTid: Record<number, any>, league: any) {
	const teams = Object.values<any>(teamsByTid);
	const posNum: Record<string, number> = { PG: 1, G: 1.5, SG: 2, GF: 2.5, SF: 3, F: 3.5, PF: 4, FC: 4.5, C: 5 };
	const teamAverages: Record<number, any> = {};
	const numTeams = teams.filter((t) => t.stats.gp > 0).length;
	for (const t of teams) {
		const off_rate = t.stats.ortg - league.ortg / numTeams;
		const def_rate = league.drtg / numTeams - t.stats.drtg;
		const team_rate = off_rate + def_rate;
		const pace = t.stats.pace;
		const avg_lead = (team_rate * pace) / 200;
		const lead_bonus = (0.35 / 2) * avg_lead;
		teamAverages[t.tid] = {
			tmRate: team_rate + lead_bonus,
			ofRate: off_rate + lead_bonus,
			ptsTSA: t.stats.pts / (t.stats.fga + 0.44 * t.stats.fta),
			teamThresh: 0,
			trim1t: 0,
			trim1c: 0,
			trim2t: 0,
			trim2c: 0,
			teamBPM: 0,
			teamOBPM: 0,
			teamAdjBPM: 0,
			teamAdjOBPM: 0,
		};
	}
	const playerPoss: number[] = [];
	const playerMin: number[] = [];
	const playerPos: number[] = [];
	const playerRole: number[] = [];
	const adjPts: number[] = [];
	const threshPts: number[] = [];
	for (const [i, p] of players.entries()) {
		const t = teamsByTid[p.tid]!;
		const team_pts_tsa = teamAverages[p.tid].ptsTSA;
		const ps = p.stats;
		const tsa = ps.fga + ps.fta * 0.44;
		const pts_tsa = ps.pts / (tsa + 1e-6);
		const adj_pts = (pts_tsa - team_pts_tsa + 1) * tsa;
		const poss = 1e-6 + (ps.min * t.stats.pace) / 48;
		const thresh_pts = tsa * (pts_tsa - (team_pts_tsa - 0.33));
		teamAverages[p.tid].teamThresh += thresh_pts;
		playerPoss[i] = poss;
		adjPts[i] = adj_pts;
		threshPts[i] = thresh_pts;
	}
	for (const [i, p] of players.entries()) {
		const t = teamsByTid[p.tid]!;
		const ps = p.stats;
		const prl = Object.hasOwn(posNum, p.ratings.pos) ? posNum[p.ratings.pos]! : 3;
		const minp = t.stats.min > 0 ? (ps.min + 1e-9) / (t.stats.min / numPlayersOnCourt) : 0;
		const trbp = t.stats.trb > 0 ? ps.trb / t.stats.trb / minp : 0;
		const stlp = t.stats.stl > 0 ? ps.stl / t.stats.stl / minp : 0;
		const pfp = t.stats.pf > 0 ? ps.pf / t.stats.pf / minp : 0;
		const astp = t.stats.ast > 0 ? ps.ast / t.stats.ast / minp : 0;
		const blkp = t.stats.blk > 0 ? ps.blk / t.stats.blk / minp : 0;
		const thsp = threshPts[i]! / teamAverages[p.tid].teamThresh / minp;
		const est_pos1 = 2.13 + 8.668 * trbp - 2.486 * stlp + 0.992 * pfp - 3.536 * astp + 1.667 * blkp;
		const min_adj1 = (est_pos1 * ps.min + prl * 50) / (50 + ps.min);
		const trim1 = Math.max(1, Math.min(min_adj1, 5));
		teamAverages[p.tid].trim1t += trim1;
		teamAverages[p.tid].trim1c += 1;
		playerPos[i] = min_adj1;
		playerMin[i] = minp;
		const orole = 6 - 6.642 * astp - 8.544 * thsp;
		const orole_min1 = (orole * ps.min + 4 * 50) / (50 + ps.min);
		const otrim1 = Math.max(1, Math.min(orole_min1, 5));
		teamAverages[p.tid].trim2t += otrim1;
		teamAverages[p.tid].trim2c += 1;
		playerRole[i] = orole_min1;
	}
	for (const [i, p] of players.entries()) {
		const trim2 = playerPos[i]! - (teamAverages[p.tid].trim1t / teamAverages[p.tid].trim1c - 3);
		playerPos[i] = Math.max(1, Math.min(trim2, 5));
		const orole2 = playerRole[i]! - (teamAverages[p.tid].trim2t / teamAverages[p.tid].trim2c - 3);
		playerRole[i] = Math.max(1, Math.min(orole2, 5));
	}
	const coeffsBPM1 = [0.86, -0.56, -0.246, 0.389, 0.58, -0.964, 0.613, 0.116, 0.0, 1.369, 1.327, -0.367];
	const coeffsBPM5 = [0.86, -0.78, -0.343, 0.389, 1.034, -0.964, 0.181, 0.181, 0.0, 1.008, 0.703, -0.367];
	const coeffsORBPM1 = [0.605, -0.33, -0.145, 0.477, 0.476, -0.579, 0.606, -0.112, 0.0, 0.177, 0.725, -0.439];
	const coeffsORBPM5 = [0.605, -0.472, -0.208, 0.477, 0.476, -0.882, 0.422, 0.103, 0.0, 0.294, 0.097, -0.439];
	const BPM: number[] = [];
	const OBPM: number[] = [];
	for (const [i, p] of players.entries()) {
		const role = playerRole[i]!;
		const pos = playerPos[i]!;
		const poss = playerPoss[i]!;
		const adj = adjPts[i]!;
		const ps = p.stats;
		const pts100 = (adj / poss) * 100;
		const fga100 = (ps.fga / poss) * 100;
		const fta100 = (ps.fta / poss) * 100;
		const tp100 = (ps.tp / poss) * 100;
		const ast100 = (ps.ast / poss) * 100;
		const stl100 = (ps.stl / poss) * 100;
		const blk100 = (ps.blk / poss) * 100;
		const pf100 = (ps.pf / poss) * 100;
		const to100 = (ps.tov / poss) * 100;
		const orb100 = (ps.orb / poss) * 100;
		const drb100 = (ps.drb / poss) * 100;
		const trb100 = (ps.trb / poss) * 100;
		const minp = playerMin[i]!;
		const coeffsBPM: number[] = [];
		const coeffsORBPM: number[] = [];
		const interBPM = pos < 3 ? ((3 - pos) / 2) * -0.818 : ((pos - 3) / 2) * 0 + ((5 - pos) / 2) * 0 + 1.387 * (role - 3);
		const interORBPM = pos < 3 ? ((3 - pos) / 2) * -1.698 : ((pos - 3) / 2) * 0 + ((5 - pos) / 2) * 0 + 0.43 * (role - 3);
		for (let j = 0; j < coeffsBPM1.length; j++) {
			const posB = j === 1 || j === 2 ? role : pos;
			coeffsBPM[j] = ((5 - posB) / 4) * coeffsBPM1[j]! + ((posB - 1) / 4) * coeffsBPM5[j]!;
			coeffsORBPM[j] = ((5 - posB) / 4) * coeffsORBPM1[j]! + ((posB - 1) / 4) * coeffsORBPM5[j]!;
		}
		const scoring = pts100 * coeffsBPM[0]! + fga100 * coeffsBPM[1]! + fta100 * coeffsBPM[2]! + tp100 * coeffsBPM[3]!;
		const scoring2 = pts100 * coeffsORBPM[0]! + fga100 * coeffsORBPM[1]! + fta100 * coeffsORBPM[2]! + tp100 * coeffsORBPM[3]!;
		const ballhandle = ast100 * coeffsBPM[4]! + to100 * coeffsBPM[5]!;
		const ballhandle2 = ast100 * coeffsORBPM[4]! + to100 * coeffsORBPM[5]!;
		const defense =
			orb100 * coeffsBPM[6]! + drb100 * coeffsBPM[7]! + trb100 * coeffsBPM[8]! + stl100 * coeffsBPM[9]! + blk100 * coeffsBPM[10]! + pf100 * coeffsBPM[11]!;
		const defense2 =
			orb100 * coeffsORBPM[6]! +
			drb100 * coeffsORBPM[7]! +
			trb100 * coeffsORBPM[8]! +
			stl100 * coeffsORBPM[9]! +
			blk100 * coeffsORBPM[10]! +
			pf100 * coeffsORBPM[11]!;
		const rawBPM = scoring + ballhandle + defense + interBPM;
		const rawOBPM = scoring2 + ballhandle2 + defense2 + interORBPM;
		BPM[i] = rawBPM;
		OBPM[i] = rawOBPM;
		teamAverages[p.tid].teamBPM += rawBPM * minp;
		teamAverages[p.tid].teamOBPM += rawOBPM * minp;
	}
	for (const t of teams) {
		teamAverages[t.tid].teamAdjBPM = (teamAverages[t.tid].tmRate - teamAverages[t.tid].teamBPM) / numPlayersOnCourt;
		teamAverages[t.tid].teamAdjOBPM = (teamAverages[t.tid].ofRate - teamAverages[t.tid].teamOBPM) / numPlayersOnCourt;
	}
	const DBPM: number[] = [];
	const VORP: number[] = [];
	for (const [i, p] of players.entries()) {
		BPM[i]! += teamAverages[p.tid].teamAdjBPM;
		OBPM[i]! += teamAverages[p.tid].teamAdjOBPM;
		DBPM[i] = BPM[i]! - OBPM[i]!;
		const t = teamsByTid[p.tid]!;
		VORP[i] = ((BPM[i]! + 2) * playerMin[i]! * t.stats.gp) / NUM_GAMES_DEFAULT;
	}
	return { obpm: OBPM, dbpm: DBPM, vorp: VORP };
}

function calculatePercentages(players: any[], teamsByTid: Record<number, any>) {
	const astp: number[] = [];
	const blkp: number[] = [];
	const drbp: number[] = [];
	const orbp: number[] = [];
	const stlp: number[] = [];
	const trbp: number[] = [];
	const usgp: number[] = [];
	const limpio = (v: number) => (Number.isNaN(v) || v === Infinity ? 0 : v);
	for (const [i, p] of players.entries()) {
		const t = teamsByTid[p.tid]!;
		const tmin5 = t.stats.min / numPlayersOnCourt;
		astp[i] = limpio((100 * p.stats.ast) / ((p.stats.min / tmin5) * t.stats.fg - p.stats.fg));
		blkp[i] = limpio((100 * (p.stats.blk * tmin5)) / (p.stats.min * (t.stats.oppFga - t.stats.oppTpa)));
		drbp[i] = limpio((100 * (p.stats.drb * tmin5)) / (p.stats.min * (t.stats.drb + t.stats.oppOrb)));
		orbp[i] = limpio((100 * (p.stats.orb * tmin5)) / (p.stats.min * (t.stats.orb + t.stats.oppDrb)));
		stlp[i] = limpio((100 * (p.stats.stl * tmin5)) / (p.stats.min * t.stats.poss));
		trbp[i] = limpio((100 * (p.stats.trb * tmin5)) / (p.stats.min * (t.stats.trb + t.stats.oppTrb)));
		usgp[i] = limpio(
			(100 * ((p.stats.fga + 0.44 * p.stats.fta + p.stats.tov) * tmin5)) /
				(p.stats.min * (t.stats.fga + 0.44 * t.stats.fta + t.stats.tov)),
		);
	}
	return { astp, blkp, drbp, orbp, stlp, trbp, usgp };
}


function calculateRatings(players: any[], teamsByTid: Record<number, any>, league: any, futbol = false) {
	const drtg: number[] = [];
	const dws: number[] = [];
	const ortg: number[] = [];
	const ows: number[] = [];
	for (let i = 0; i < players.length; i++) {
		const p = players[i];
		const t = teamsByTid[p.tid]!;
		// Defensive rating
		const dorPct = t.stats.oppOrb / (t.stats.oppOrb + t.stats.drb);
		const dfgPct = t.stats.oppFg / t.stats.oppFga;
		const fmwt = (dfgPct * (1 - dorPct)) / (dfgPct * (1 - dorPct) + (1 - dfgPct) * dorPct);
		const stops1 = p.stats.stl + p.stats.blk * fmwt * (1 - 1.07 * dorPct) + p.stats.drb * (1 - fmwt);
		const stops2 =
			(((t.stats.oppFga - t.stats.oppFg - t.stats.blk) / t.stats.min) * fmwt * (1 - 1.07 * dorPct) +
				(t.stats.oppTov - t.stats.stl) / t.stats.min) *
				p.stats.min +
			(p.stats.pf / t.stats.pf) * 0.4 * t.stats.oppFta * (1 - t.stats.oppFt / t.stats.oppFta) ** 2;
		const stops = stops1 + stops2;
		const stopPct = (stops * t.stats.min) / (t.stats.poss * p.stats.min);
		const dPtsPerscPoss = t.stats.oppPts / (t.stats.oppFg + (1 - (1 - t.stats.oppFt / t.stats.oppFta) ** 2) * t.stats.oppFta * 0.4);
		drtg[i] = t.stats.drtg + 0.2 * (100 * dPtsPerscPoss * (1 - stopPct) - t.stats.drtg);

		// Defensive win shares
		const marginalDefense = (p.stats.min / t.stats.min) * t.stats.poss * (1.08 * (league.pts / league.poss) - drtg[i]! / 100);
		const marginalPtsPerWin = 0.32 * (league.pts / league.gp) * (t.stats.pace / league.pace);
		dws[i] = marginalDefense / marginalPtsPerWin;

		// Offensive rating
		const ftRatio = p.stats.fta > 0 ? p.stats.ft / p.stats.fta : 0;
		// Único cambio a las fórmulas del juego: qAst es la parte de los goles
		// del jugador que fueron asistidos (Basketball-Reference), y el juego
		// la calcula con un 5 fijo (los jugadores en cancha del básquet). Con
		// 11, a un goleador que hace casi 5/11 de los goles de su club mientras
		// juega se le divide por casi cero (Provvidente 1935: ORtg 211 y 234 WS
		// en 8 partidos). Se la deja entre 0 y 1, lo que es por definición
		const qAstJuego =
			(p.stats.min / (t.stats.min / numPlayersOnCourt)) * (1.14 * ((t.stats.ast - p.stats.ast) / t.stats.fg)) +
			(((t.stats.ast / t.stats.min) * p.stats.min * 5 - p.stats.ast) / ((t.stats.fg / t.stats.min) * p.stats.min * 5 - p.stats.fg)) *
				(1 - p.stats.min / (t.stats.min / numPlayersOnCourt));
		const qAst = Number.isNaN(qAstJuego) ? qAstJuego : Math.max(0, Math.min(1, qAstJuego));
		if (qAst !== qAstJuego && p.stats.min > 0) {
			qAstFuera += 1;
		}
		const fgPart = p.stats.fg * (1 - 0.5 * ((p.stats.pts - p.stats.ft) / (2 * p.stats.fga)) * qAst);
		const astPart = 0.5 * ((t.stats.pts - t.stats.ft - (p.stats.pts - p.stats.ft)) / (2 * (t.stats.fga - p.stats.fga))) * p.stats.ast;
		const ftPart = (1 - (1 - ftRatio) ** 2) * 0.4 * p.stats.fta;
		const teamScoringPoss = t.stats.fg + (1 - (1 - t.stats.ft / t.stats.fta) ** 2) * t.stats.fta * 0.4;
		const teamOrbPct = t.stats.orb / (t.stats.orb + t.stats.oppDrb);
		const teamPlayPct = teamScoringPoss / (t.stats.fga + t.stats.fta * 0.4 + t.stats.tov);
		const teamOrbWeight = ((1 - teamOrbPct) * teamPlayPct) / ((1 - teamOrbPct) * teamPlayPct + teamOrbPct * (1 - teamPlayPct));
		const orbPart = p.stats.orb * teamOrbWeight * teamPlayPct;
		const scPoss = (fgPart + astPart + ftPart) * (1 - (t.stats.orb / teamScoringPoss) * teamOrbWeight * teamPlayPct) + orbPart;
		const fgxPoss = (p.stats.fga - p.stats.fg) * (1 - 1.07 * teamOrbPct);
		const ftxPoss = (1 - ftRatio) ** 2 * 0.4 * p.stats.fta;
		const totPoss = scPoss + fgxPoss + ftxPoss + p.stats.tov;
		const pProdFgPart = 2 * (p.stats.fg + 0.5 * p.stats.tp) * (1 - 0.5 * ((p.stats.pts - p.stats.ft) / (2 * p.stats.fga)) * qAst);
		const pProdAstPart =
			2 *
			((t.stats.fg - p.stats.fg + 0.5 * (t.stats.tp - p.stats.tp)) / (t.stats.fg - p.stats.fg)) *
			0.5 *
			((t.stats.pts - t.stats.ft - (p.stats.pts - p.stats.ft)) / (2 * (t.stats.fga - p.stats.fga))) *
			p.stats.ast;
		const pProdOrbPart =
			p.stats.orb * teamOrbWeight * teamPlayPct * (t.stats.pts / (t.stats.fg + (1 - (1 - t.stats.ft / t.stats.fta) ** 2) * 0.4 * t.stats.fta));
		const pProd = (pProdFgPart + pProdAstPart + p.stats.ft) * (1 - (t.stats.orb / teamScoringPoss) * teamOrbWeight * teamPlayPct) + pProdOrbPart;
		ortg[i] = 100 * (pProd / totPoss);

		// Offensive win shares
		const marginalOffense = pProd - 0.92 * (league.pts / league.poss) * totPoss;
		ows[i] = marginalOffense / marginalPtsPerWin;

		if (Number.isNaN(drtg[i]) || drtg[i] === Infinity) {
			drtg[i] = 0;
		}
		if (Number.isNaN(dws[i]) || dws[i] === Infinity || p.stats.min < 10) {
			dws[i] = 0;
		}
		if (Number.isNaN(ortg[i]) || ortg[i] === Infinity) {
			ortg[i] = 0;
		}
		if (Number.isNaN(ows[i]) || ows[i] === Infinity || p.stats.min < 10) {
			ows[i] = 0;
		}
	}
	if (futbol) {
		const paradas = players.map((p) => {
			const t = teamsByTid[p.tid]!;
			const dorPct = t.stats.oppOrb / (t.stats.oppOrb + t.stats.drb);
			const dfgPct = t.stats.oppFg / t.stats.oppFga;
			const fmwt = (dfgPct * (1 - dorPct)) / (dfgPct * (1 - dorPct) + (1 - dfgPct) * dorPct);
			const v = p.stats.stl + p.stats.blk * fmwt * (1 - 1.07 * dorPct) + p.stats.drb * (1 - fmwt);
			return Number.isFinite(v) ? v : 0;
		});
		const delPuesto = new Map<string, { paradas: number; min: number }>();
		players.forEach((p, i) => {
			const r = delPuesto.get(p.ratings.pos) ?? { paradas: 0, min: 0 };
			r.paradas += paradas[i]!;
			r.min += p.stats.min;
			delPuesto.set(p.ratings.pos, r);
		});
		const peso = players.map((p, i) => {
			if (p.stats.min < 10) {
				return 0;
			}
			const r = delPuesto.get(p.ratings.pos)!;
			const ref = r.min > 0 ? r.paradas / r.min : 0;
			const mio = paradas[i]! / p.stats.min;
			const f = ref > 0 ? Math.min(Math.max(Math.sqrt(mio / ref), 0.6), 1.6) : 1;
			return (PESO_DWS[p.ratings.pos] ?? 0.5) * p.stats.min * f;
		});
		const pesoClub = new Map<number, number>();
		players.forEach((p, i) => pesoClub.set(p.tid, (pesoClub.get(p.tid) ?? 0) + peso[i]!));
		players.forEach((p, i) => {
			const t = teamsByTid[p.tid]!;
			const total = pesoClub.get(p.tid)!;
			const marginalPtsPerWin = 0.32 * (league.pts / league.gp) * (t.stats.pace / league.pace);
			// (con lo que le hicieron de verdad: el DRtg del club sale de sus
			// puntos menos su diferencia, y sus puntos llevan los de base de sus
			// jugadores, más altos en los clubes de más OVR; así los grandes
			// parecían recibir más. Fillol, Carrizo y Chilavert quedaban con
			// DWS negativas en su carrera)
			const dwsClub = (t.stats.poss * (league.pts / league.poss) * (1.08 - (t.defensaReal ?? 1))) / marginalPtsPerWin;
			if (!(total > 0) || !Number.isFinite(dwsClub) || peso[i] === 0) {
				if (peso[i] === 0) {
					dws[i] = 0;
				}
				return;
			}
			dws[i] = (dwsClub * peso[i]!) / total;
			const parte = (p.stats.min / t.stats.min) * t.stats.poss;
			drtg[i] = 100 * (1.08 * (league.pts / league.poss) - (dws[i]! * marginalPtsPerWin) / parte);
			dwsFutbol += 1;
		});
	}
	return { drtg, dws, ortg, ows };
}
