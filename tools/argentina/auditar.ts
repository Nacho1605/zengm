// Auditoría completa de un archivo de liga de BBGM Argentina. Uso:
//
//   node tools/argentina/auditar.ts ARCHIVO.json [RAIZ_DEL_JUEGO_OFICIAL]
//
// Revisa la configuración, los equipos, las selecciones de draft y todos los
// jugadores contra las reglas del juego y las normas del proyecto. Imprime cada
// control con OK o ALERTA, y al final un resumen.

import { readdirSync, readFileSync } from "node:fs";
import { nombresCompletos } from "./equipos-csv.ts";
import { ULTIMA_HISTORICA } from "./ultima-temporada.ts";

const [file, oficial = new URL("../..", import.meta.url).pathname] =
	process.argv.slice(2);
if (!file) {
	throw new Error("Uso: node auditar.ts ARCHIVO.json [RAIZ_DEL_JUEGO]");
}
const L = JSON.parse(readFileSync(file, "utf8"));
const ga = L.gameAttributes;
const SEASON: number = ga.season;
const T: any[] = L.teams;
const P: any[] = L.players;

const alertas: string[] = [];
let controles = 0;
const control = (titulo: string, problemas: string[], detalle = "") => {
	controles += 1;
	if (problemas.length === 0) {
		console.log(`  OK      ${titulo}${detalle ? ` (${detalle})` : ""}`);
	} else {
		console.log(
			`  ALERTA  ${titulo}: ${problemas.length}${detalle ? ` (${detalle})` : ""}`,
		);
		for (const p of problemas.slice(0, 8)) {
			console.log(`            - ${p}`);
		}
		if (problemas.length > 8) {
			console.log(`            … y ${problemas.length - 8} más`);
		}
		alertas.push(`${titulo} (${problemas.length})`);
	}
};
const valor = (v: any) =>
	Array.isArray(v) && v[0]?.start !== undefined ? v.at(-1).value : v;
const cuenta = (xs: any[], f: (x: any) => any) =>
	xs.reduce((m: Record<string, number>, x) => {
		const k = f(x);
		m[k] = (m[k] ?? 0) + 1;
		return m;
	}, {});

// OVR oficial (src/worker/core/player/ovr.basketball.ts)
const W: Record<string, [number, number]> = {
	hgt: [0.159, 47.5],
	stre: [0.0777, 50.2],
	spd: [0.123, 50.8],
	jmp: [0.051, 48.7],
	endu: [0.0632, 39.9],
	ins: [0.0126, 42.4],
	dnk: [0.0286, 49.5],
	ft: [0.0202, 47.0],
	tp: [0.0726, 47.1],
	oiq: [0.133, 46.8],
	diq: [0.159, 46.7],
	drb: [0.059, 54.8],
	pss: [0.062, 51.3],
	fg: [0.01, 47.0],
	reb: [0.01, 51.4],
};
const KEYS = Object.keys(W);
const ovr = (r: any) => {
	let x = 48.5;
	for (const k of KEYS) {
		x += W[k]![0] * (r[k] - W[k]![1]);
	}
	let f;
	if (x >= 68) {
		f = 8;
	} else if (x >= 50) {
		f = 4 + ((x - 50) * 4) / 18;
	} else if (x >= 42) {
		f = -5 + ((x - 42) * 9) / 8;
	} else if (x >= 31) {
		f = -5 - ((42 - x) * 5) / 11;
	} else {
		f = -10;
	}
	return Math.min(100, Math.max(0, Math.round(x + f)));
};

const activos = T.filter((t) => !t.disabled);
const tidsActivos = new Set(activos.map((t) => t.tid));
const tidsTodos = new Set(T.map((t) => t.tid));
const abbrev = (tid: number) =>
	T.find((t) => t.tid === tid)?.abbrev ??
	({ "-1": "libre", "-2": "prospecto", "-3": "retirado" } as any)[tid] ??
	String(tid);
const nombre = (p: any) =>
	`${p.firstName} ${p.lastName} (${abbrev(p.tid)}, ${p.born?.year})`;

// ---------------------------------------------------------------- Liga
console.log(`\nLIGA (${L.meta?.name ?? "-"}, versión ${L.version})`);
control(
	"Temporada y fase",
	[
		// Desde la v3.10.1 (24/12/2026), pretemporada 2027 con 2026 en la
		// historia. El año de inicio (startingSeason) siguió en 2026 hasta el
		// 29/12/2026; desde entonces, 1931 (cierre.ts; el usuario: "pasá el año
		// de inicio de liga a 1931"), y el juego muestra desde ahí los menús de
		// temporadas y los líderes
		...(SEASON !== 2027 ? [`temporada ${SEASON}`] : []),
		...(ga.phase !== 0 ? [`fase ${ga.phase}`] : []),
		...(ga.startingSeason !== 1931 ? [`startingSeason ${ga.startingSeason}`] : []),
	],
	`${SEASON}, pretemporada, inicio ${ga.startingSeason}`,
);
const divs = valor(ga.divs) as any[];
const confs = valor(ga.confs) as any[];
control(
	"Zonas y divisiones de los equipos",
	T.filter(
		(t) =>
			!divs.some((d) => d.did === t.did && d.cid === t.cid) ||
			!confs.some((c) => c.cid === t.cid),
	).map((t) => `${t.abbrev}: cid ${t.cid}, did ${t.did}`),
	`${confs.length} zonas, ${divs.length} divisiones`,
);
const porZona = cuenta(activos, (t) => t.cid);
control(
	"Activos por zona (el fixture necesita zonas iguales)",
	Object.values(porZona).every((n) => n === Object.values(porZona)[0])
		? []
		: [JSON.stringify(porZona)],
	JSON.stringify(porZona),
);
const numGames = valor(ga.numGames);
const numGamesConf = valor(ga.numGamesConf);
control(
	"Fixture",
	[
		...(numGamesConf !== null &&
		numGamesConf !== (Object.values(porZona)[0]! - 1) * 2
			? [`numGamesConf ${numGamesConf}`]
			: []),
		...(numGamesConf !== null && numGamesConf > numGames
			? ["numGamesConf > numGames"]
			: []),
		...(valor(ga.numGamesDiv) !== null ? ["numGamesDiv no es null"] : []),
	],
	`${numGames} partidos, ${numGamesConf} de zona`,
);
const series = valor(ga.numGamesPlayoffSeries) as number[];
const playoffTeams = 2 ** series.length - (valor(ga.numPlayoffByes) ?? 0);
control(
	"Playoffs",
	playoffTeams > activos.length ? [`${playoffTeams} clasificados`] : [],
	`${playoffTeams} clasificados, series ${JSON.stringify(series)}, por zona: ${valor(ga.playoffsByConf)}`,
);
const lotteryTeams = activos.length - playoffTeams;
control(
	"Lotería del draft",
	ga.draftType === "nba2019" &&
		ga.draftLotteryCustomChances?.length !== lotteryTeams
		? [
				`${ga.draftLotteryCustomChances?.length} probabilidades para ${lotteryTeams} equipos`,
			]
		: [],
	`${ga.draftType}, ${lotteryTeams} equipos en la lotería, ${ga.numDraftRounds} ronda`,
);
control(
	"Economía",
	[
		...(ga.minContract >= ga.maxContract ? ["mínimo ≥ máximo"] : []),
		...(ga.minPayroll >= ga.salaryCap ? ["planilla mínima ≥ tope"] : []),
		...(ga.luxuryPayroll < ga.salaryCap ? ["lujo < tope"] : []),
		...(ga.minContract * ga.maxRosterSize > ga.salaryCap
			? ["un plantel lleno de sueldos mínimos no entra en el tope"]
			: []),
	],
	`contratos $${ga.minContract / 1000}M–$${ga.maxContract / 1000}M, tope ${ga.salaryCapType} $${ga.salaryCap / 1000}M, lujo $${ga.luxuryPayroll / 1000}M (x${ga.luxuryTax}), mínimo $${ga.minPayroll / 1000}M`,
);
control(
	"Planteles",
	ga.minRosterSize > ga.maxRosterSize ||
		ga.minRosterSize < valor(ga.numPlayersOnCourt)
		? ["mínimo inválido"]
		: [],
	`${ga.minRosterSize}–${ga.maxRosterSize}, ${valor(ga.numPlayersOnCourt)} en cancha`,
);
control(
	"Partido",
	[
		...(valor(ga.numPeriods) !== 2 ? ["no son 2 tiempos"] : []),
		...(valor(ga.quarterLength) !== 45 ? ["los tiempos no son de 45"] : []),
		...(valor(ga.maxOvertimes) !== 0 ? ["hay alargue en la fase regular"] : []),
		...(valor(ga.pointsFormula) !== "3*W+T" ? ["puntos no son 3*G+E"] : []),
	],
	`2x45, empate posible, ${valor(ga.pointsFormula)}, alargue de playoffs ${ga.overtimeLengthPlayoffs}' + ${ga.shootoutRoundsPlayoffs} penales, local +${ga.homeCourtAdvantage}%`,
);
const lesiones = (ga.injuries ?? []) as any[];
control(
	"Lesiones",
	lesiones
		.filter((i) => !(i.frequency > 0) || !(i.games >= 0) || !i.name)
		.map((i) => i.name),
	`${lesiones.length} tipos, ritmo ${ga.injuryRate}`,
);
const premios = (ga.awards ?? []) as any[];
control(
	"Premios",
	premios.filter((a) => !a.name || !a.formula).map((a) => JSON.stringify(a)),
	`${premios.length} premios en español`,
);
control(
	"Partido de las Estrellas",
	ga.allStarGame === null ? ["desactivado"] : [],
	`al ${ga.allStarGame}, ${ga.allStarNum} por equipo, ${ga.allStarType}, volcadas ${ga.allStarDunk}, triples ${ga.allStarThree}`,
);
const user = valor(ga.userTid);
control(
	"Equipo del usuario",
	tidsActivos.has(user) ? [] : [`tid ${user} no está activo`],
	abbrev(user),
);
// Ascensos y descensos programados (eventos-programados.ts): los que
// descienden tienen que estar activos y los que ascienden, inactivos; después
// de cada temporada tienen que quedar 30 equipos activos; fase 0, 4 u 8
{
	const eventos: any[] = L.scheduledEvents ?? [];
	const problemas: string[] = [];
	const activosAhora = new Set(tidsActivos);
	const detalle: string[] = [];
	for (const season of [...new Set(eventos.map((e) => e.season))].sort()) {
		const delAnio = eventos.filter((e) => e.season === season);
		const bajan = delAnio.filter((e) => e.type === "contraction").map((e) => e.info.tid);
		const suben = delAnio
			.filter((e) => e.type === "expansionDraft")
			.flatMap((e) => e.info.teams.map((t: any) => t.tid));
		for (const tid of bajan) {
			if (!activosAhora.has(tid)) {
				problemas.push(`${season}: ${abbrev(tid)} desciende pero no está activo`);
			}
			activosAhora.delete(tid);
		}
		for (const tid of suben) {
			if (activosAhora.has(tid) || !T.some((t) => t.tid === tid)) {
				problemas.push(`${season}: ${abbrev(tid)} asciende pero no es un equipo inactivo`);
			}
			activosAhora.add(tid);
		}
		if (season < SEASON) {
			problemas.push(`${season}: temporada ya pasada`);
		}
		// El juego solo los procesa en la pretemporada, el sorteo del draft o
		// la agencia libre (core/phase/finalize.ts); en otra fase se pierden
		for (const e of delAnio) {
			if (![0, 4, 8].includes(e.phase)) {
				problemas.push(`${season}: ${e.type} en la fase ${e.phase}, que el juego no procesa (solo 0, 4 u 8)`);
			}
		}
		if (activosAhora.size !== 30) {
			problemas.push(`al terminar ${season} quedan ${activosAhora.size} equipos activos (no 30)`);
		}
		detalle.push(`${season}: bajan ${bajan.map(abbrev).join(", ") || "nadie"}; suben ${suben.map(abbrev).join(", ") || "nadie"}`);
	}
	control("Ascensos y descensos programados", problemas, detalle.join(" · ") || "ninguno");
}
const bio = ga.playerBioInfo;
control(
	"Biografías: frecuencias de países",
	Object.entries(bio?.frequencies ?? {})
		.filter(([, f]) => !((f as number) >= 0))
		.map(([c]) => c),
	`${Object.keys(bio?.frequencies ?? {}).length} países`,
);
console.log(
	`  INFO    muertes trágicas ${ga.tragicDeathRate}, cierre de pases ${ga.tradeDeadline}, traspasos IA x${ga.aiTradesFactor}, edades del draft ${JSON.stringify(ga.draftAges)}, contratos 1–${ga.maxContractLength} años, God Mode ${ga.godMode}`,
);

// ---------------------------------------------------------------- Equipos
console.log(`\nEQUIPOS (${T.length}: ${activos.length} activos)`);
const repetidos = (xs: any[]) =>
	xs.filter((x, i) => xs.indexOf(x) !== i).map(String);
control("tid únicos", repetidos(T.map((t) => t.tid)));
control("Abreviaturas únicas", repetidos(T.map((t) => t.abbrev)));
control(
	"Ciudad + apodo únicos",
	repetidos(T.map((t) => `${t.region} ${t.name}`)),
);
control(
	"Filas de temporada (activos con 2026, inactivos sin 2026)",
	T.filter(
		(t) =>
			(t.seasons ?? []).some((s: any) => s.season === SEASON) ===
			Boolean(t.disabled),
	).map((t) => t.abbrev),
);
// Títulos históricos (desde la v2.34.3, titulos.ts): antes de 2026, un solo
// campeón por temporada, partidos que cierran (ganados + empatados +
// perdidos, local + visitante; las tablas desde la v2.34.4; las de
// 1990-2025, sin local y visitante, desde el 11/12/2026), sin temporadas
// repetidas, y los anillos solo en temporadas con campeón
{
	const historicas = T.flatMap((t) => (t.seasons ?? []).filter((s: any) => s.season < SEASON).map((s: any) => ({ t, s })));
	// Rondas de playoffs de cada temporada (configuración con historia; desde
	// la v2.34.11, una final a un partido antes de 2026)
	const nGames = ga.numGamesPlayoffSeries;
	const rondasDe = (season: number) => {
		if (!Array.isArray(nGames) || !nGames[0] || typeof nGames[0] !== "object") {
			return (nGames as number[]).length;
		}
		let v = nGames[0].value;
		for (const x of nGames) {
			if (x.start === null || x.start <= season) {
				v = x.value;
			}
		}
		return v.length as number;
	};
	const campeones = new Map<number, string[]>();
	const problemas: string[] = [];
	// Tablas sin local y visitante (desde el 11/12/2026, 1990-2025: la fuente
	// no los trae): esas filas tienen local y visitante en cero
	const dirTablas = new URL("../../data/argentina/tablas-historicas/", import.meta.url);
	const sinLV = new Set(
		readdirSync(dirTablas)
			.filter((f) => /^\d+\.json$/.test(f))
			.map((f) => JSON.parse(readFileSync(new URL(f, dirTablas), "utf8")))
			.filter((x) => x.sinLocalVisitante === true)
			.map((x) => x.temporada as number),
	);
	for (const { t, s } of historicas) {
		if (s.playoffRoundsWon === rondasDe(s.season)) {
			campeones.set(s.season, [...(campeones.get(s.season) ?? []), t.abbrev]);
		}
		const lv = s.gpHome + s.wonHome + s.lostHome + s.tiedHome + s.wonAway + s.lostAway + s.tiedAway;
		if (
			s.won + s.lost + s.tied !== s.gp ||
			(sinLV.has(s.season)
				? lv !== 0
				: s.wonHome + s.wonAway !== s.won || s.lostHome + s.lostAway !== s.lost || s.tiedHome + s.tiedAway !== s.tied)
		) {
			problemas.push(`${t.abbrev} ${s.season}: los partidos no cierran`);
		}
	}
	for (const t of T) {
		const ss = (t.seasons ?? []).map((s: any) => s.season);
		if (new Set(ss).size !== ss.length) {
			problemas.push(`${t.abbrev}: temporadas repetidas`);
		}
	}
	for (const [s, eqs] of campeones) {
		if (eqs.length !== 1) {
			problemas.push(`${s}: ${eqs.length} campeones (${eqs.join(", ")})`);
		}
	}
	// La final de cada temporada histórica la gana su campeón
	const tidAbbrev = new Map(T.map((t) => [t.tid, t.abbrev]));
	for (const ps of L.playoffSeries ?? []) {
		if (ps.season >= SEASON) {
			continue;
		}
		const fin = ps.series.at(-1)?.[0];
		const ganador = fin && (fin.home.won > (fin.away?.won ?? -1) ? fin.home : fin.away);
		if (!ganador || campeones.get(ps.season)?.[0] !== tidAbbrev.get(ganador.tid)) {
			problemas.push(`${ps.season}: la final no la gana el campeón`);
		}
	}
	for (const s of campeones.keys()) {
		if ((L.playoffSeries ?? []).filter((ps: any) => ps.season === s).length !== 1) {
			problemas.push(`${s}: sin final (o con más de una)`);
		}
	}
	for (const p of P) {
		for (const a of p.awards ?? []) {
			if (a.type === "Won Championship" && a.season < SEASON && !campeones.has(a.season)) {
				problemas.push(`${p.firstName} ${p.lastName}: anillo en ${a.season}, sin campeón`);
			}
		}
	}
	control(
		`Títulos históricos (${campeones.size} temporadas con campeón; uno por temporada, con su final)`,
		problemas,
	);
}
// Cara a cara histórico (desde la v2.34.12, cara-a-cara.ts): en cada
// temporada pasada, los ganados, empatados y perdidos de cada club en el
// cara a cara dan los de su fila de temporada; la final, entre clubes que
// existen. Desde la v3.1, más los partidos que solo cuentan en la fila de
// temporada (contra clubes que no están en el archivo, o perdidos por ambos;
// de data/argentina/partidos-historicos/)
{
	const problemas: string[] = [];
	const tids = new Set(T.map((t) => t.tid));
	let partidos = 0;
	const tidDe = new Map(T.map((t) => [t.abbrev, t.tid]));
	const fuera = new Map<string, number[]>();
	const dirP = new URL("../../data/argentina/partidos-historicos/", import.meta.url);
	for (const f of readdirSync(dirP).filter((f) => f.endsWith(".json"))) {
		const { temporada: s, partidos: ps } = JSON.parse(readFileSync(new URL(f, dirP), "utf8"));
		for (const p of ps) {
			if ((p.tipo !== "Liga" && !p.temporadaRegular) || p.estado === "Anulado" || p.campeonato === false) {
				continue;
			}
			if (p.estado !== "Perdido por ambos" && p.estado !== "Resultado distinto para cada club" && p.local !== null && p.visitante !== null) {
				continue;
			}
			const [gl, gv] = p.goles;
			for (const [club, local] of [
				[p.local, true],
				[p.visitante, false],
			] as const) {
				if (club === null) {
					continue;
				}
				const pc = p.resultadoPorClub?.[club];
				const r =
					p.estado === "Perdido por ambos"
						? 2
						: p.estado === "Resultado distinto para cada club"
							? pc[0] > pc[1] ? 0 : pc[0] === pc[1] ? 1 : 2
							: p.ganador ? (p.ganador === club ? 0 : 2) : gl === gv ? 1 : (gl > gv) === local ? 0 : 2;
				const k = `${s}|${tidDe.get(club)}`;
				const x = fuera.get(k) ?? [0, 0, 0];
				x[r] += 1;
				fuera.set(k, x);
			}
		}
	}
	for (const h of L.headToHeads ?? []) {
		if (h.season >= SEASON) {
			continue;
		}
		const suma = new Map<number, number[]>();
		for (const [a, filas] of Object.entries<any>(h.regularSeason ?? {})) {
			for (const [b, x] of Object.entries<any>(filas)) {
				if (!tids.has(Number(a)) || !tids.has(Number(b)) || Number(a) >= Number(b)) {
					problemas.push(`${h.season}: par ${a}-${b} mal armado`);
				}
				const sa = suma.get(Number(a)) ?? [0, 0, 0];
				const sb = suma.get(Number(b)) ?? [0, 0, 0];
				suma.set(Number(a), [sa[0] + x.won, sa[1] + x.tied, sa[2] + x.lost]);
				suma.set(Number(b), [sb[0] + x.lost, sb[1] + x.tied, sb[2] + x.won]);
				partidos += x.won + x.tied + x.lost;
			}
		}
		for (const [k, x] of fuera) {
			const [s, tid] = k.split("|").map(Number);
			if (s === h.season && !suma.has(tid)) {
				suma.set(tid, [0, 0, 0]);
			}
		}
		for (const [tid, [w0, e0, l0]] of suma) {
			const f = fuera.get(`${h.season}|${tid}`) ?? [0, 0, 0];
			const [w, e, l] = [w0 + f[0], e0 + f[1], l0 + f[2]];
			const r = T.find((t) => t.tid === tid)?.seasons?.find((s: any) => s.season === h.season);
			if (!r || r.won !== w || r.tied !== e || r.lost !== l) {
				problemas.push(`${h.season} tid ${tid}: el cara a cara no da su temporada`);
			}
		}
		for (const [a, filas] of Object.entries<any>(h.playoffs ?? {})) {
			for (const b of Object.keys(filas)) {
				if (!tids.has(Number(a)) || !tids.has(Number(b))) {
					problemas.push(`${h.season}: final con un club que no existe`);
				}
			}
		}
	}
	control(
		`Cara a cara histórico (${(L.headToHeads ?? []).length} temporadas, ${partidos} partidos de liga; da la fila de cada temporada)`,
		problemas,
	);
}
control(
	"Colores (3, en hexadecimal)",
	T.filter(
		(t) =>
			t.colors?.length !== 3 ||
			t.colors.some((c: string) => !/^#[\dA-Fa-f]{6}$/.test(c)),
	).map((t) => `${t.abbrev} ${JSON.stringify(t.colors)}`),
);
control(
	"Camiseta válida",
	T.filter(
		(t) =>
			!["jersey", "jersey2", "jersey3", "jersey4", "jersey5"].includes(
				t.jersey,
			),
	).map((t) => `${t.abbrev} ${t.jersey}`),
);
control(
	"Logo",
	T.filter((t) => !t.imgURL).map((t) => t.abbrev),
	`${T.filter((t) => t.imgURL).length} con logo`,
);
control(
	"Logos con parámetros de rastreo (utm)",
	T.filter((t) => /utm_/.test(`${t.imgURL} ${t.imgURLSmall}`)).map(
		(t) => t.abbrev,
	),
);
control(
	"Población y estadio",
	T.filter((t) => !(t.pop > 0) || !(t.stadiumCapacity > 0)).map(
		(t) => `${t.abbrev} pop ${t.pop}, estadio ${t.stadiumCapacity}`,
	),
);
control(
	"Presupuestos (niveles de 1 a 100)",
	T.filter((t) =>
		["scouting", "coaching", "health", "facilities"].some(
			(k) => !(t.budget?.[k] >= 1 && t.budget?.[k] <= 100),
		),
	).map((t) => t.abbrev),
	`niveles: ${JSON.stringify(Object.keys(cuenta(T, (t) => t.budget?.coaching)))}`,
);
const hypes = activos.map(
	(t) => t.seasons.find((s: any) => s.season === SEASON)?.hype,
);
control(
	"Hype y estrategia de los activos",
	activos
		.filter(
			(t, i) =>
				!(hypes[i] >= 0 && hypes[i] <= 1) ||
				!["contending", "rebuilding"].includes(t.strategy),
		)
		.map((t) => t.abbrev),
	`hype ${Math.min(...hypes)}–${Math.max(...hypes)}, ${JSON.stringify(cuenta(activos, (t) => t.strategy))}`,
);

// ---------------------------------------------------------------- Picks
console.log(`\nSELECCIONES DE DRAFT (${L.draftPicks.length})`);
const dp: any[] = L.draftPicks;
control(
	"De equipos activos",
	dp
		.filter((d) => !tidsActivos.has(d.tid) || !tidsActivos.has(d.originalTid))
		.map((d) => `${d.season} ${abbrev(d.originalTid)}`),
);
const esperado = activos.length * ga.numDraftRounds;
const porAnio = cuenta(dp, (d) => d.season);
control(
	"Una por equipo y por año",
	Object.entries(porAnio)
		.filter(([, n]) => n !== esperado)
		.map(([s, n]) => `${s}: ${n}`),
	JSON.stringify(porAnio),
);
control("dpid únicos", repetidos(dp.map((d) => d.dpid)));

// ---------------------------------------------------------------- Jugadores
const porTid = cuenta(P, (p) => (p.tid >= 0 ? "equipo" : p.tid));
console.log(
	`\nJUGADORES (${P.length}: ${porTid.equipo} en equipos, ${porTid[-1]} libres, ${porTid[-2]} prospectos, ${porTid[-3]} retirados)`,
);
control("pid numérico y único", [
	...P.filter((p) => typeof p.pid !== "number").map(nombre),
	...repetidos(P.map((p) => p.pid)),
]);
control(
	"tid válido",
	P.filter((p) => p.tid >= 0 && !tidsActivos.has(p.tid)).map(nombre),
);
const POS = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"];
control(
	"Posición fija válida (y la misma en el último rating)",
	P.filter(
		(p) =>
			p.tid !== -3 && (!POS.includes(p.pos) || p.ratings.at(-1).pos !== p.pos),
	).map(nombre),
);
const vivos = P.filter((p) => p.tid !== -3);
control(
	"Ratings completos y entre 0 y 100",
	vivos
		.filter((p) =>
			KEYS.some((k) => {
				const v = p.ratings.at(-1)[k];
				return typeof v !== "number" || v < 0 || v > 100;
			}),
		)
		.map(nombre),
);
const ovrMal = vivos.filter(
	(p) => ovr(p.ratings.at(-1)) !== p.ratings.at(-1).ovr,
);
control(
	"OVR guardado = OVR oficial",
	ovrMal.map(
		(p) => `${nombre(p)}: ${p.ratings.at(-1).ovr} vs ${ovr(p.ratings.at(-1))}`,
	),
);
control(
	"Ratings de la temporada 2026 (activos y libres)",
	P.filter((p) => p.tid >= -1 && p.ratings.at(-1).season !== SEASON).map(
		nombre,
	),
);
control(
	"Altura y peso",
	vivos.filter((p) => !(p.hgt > 0) || !(p.weight > 0)).map(nombre),
);
const enEquipos = P.filter((p) => p.tid >= 0);
control(
	"Contrato vigente de los jugadores con equipo",
	enEquipos
		.filter((p) => {
			const c = p.contracts?.at(-1);
			return (
				!c ||
				c.endedEarly ||
				c.start > SEASON ||
				c.start + c.amounts.length - 1 < SEASON
			);
		})
		.map(nombre),
);
control(
	"Montos de contratos dentro de la escala",
	enEquipos
		.filter((p) =>
			p.contracts
				.at(-1)
				.amounts.some((a: number) => a < ga.minContract || a > ga.maxContract),
		)
		.map(nombre),
);
control(
	"Prospectos sin contrato",
	P.filter(
		(p) => p.tid === -2 && (p.contracts ?? []).some((c: any) => !c.endedEarly),
	).map(nombre),
);
const lesionados = vivos.filter((p) => p.injury?.gamesRemaining > 0);
control(
	"Lesiones actuales",
	vivos
		.filter(
			(p) =>
				!p.injury ||
				p.injury.gamesRemaining > 0 === (p.injury.type === "Healthy"),
		)
		.map(nombre),
	lesionados.map((p) => `${p.lastName} ${p.injury.gamesRemaining}`).join(", "),
);
const flags = new Set(
	[
		...readFileSync(
			`${oficial}/src/ui/components/CountryFlag.tsx`,
			"utf8",
		).matchAll(/^\t"?([^\n":]+?)"?: "[a-z-]+",$/gm),
	].map((m) => m[1]),
);
const pais = (p: any) =>
	String(p.born?.loc ?? "")
		.split(", ")
		.at(-1);
control(
	"País con bandera",
	[
		...new Set(
			vivos
				.filter((p) => !flags.has(pais(p)) && !bio?.countries?.[pais(p)]?.flag)
				.map((p) => pais(p)),
		),
	],
	`${new Set(vivos.map(pais)).size} países`,
);
control(
	"Draft: club existente y año no posterior a la temporada",
	vivos
		.filter(
			(p) =>
				(p.draft.round > 0 && !tidsTodos.has(p.draft.tid)) ||
				(p.tid !== -2 && p.draft.year > SEASON),
		)
		.map(nombre),
);
control(
	"Parientes que existen",
	P.flatMap((p) =>
		(p.relatives ?? [])
			.filter((r: any) => !P.some((q) => q.pid === r.pid))
			.map((r: any) => `${nombre(p)} → ${r.name}`),
	),
);
const camisetas: string[] = [];
for (const t of activos) {
	const nums = enEquipos
		.filter((p) => p.tid === t.tid)
		.map((p) => p.jerseyNumber)
		.filter(Boolean);
	for (const n of repetidos(nums)) {
		camisetas.push(`${t.abbrev} #${n}`);
	}
}
control("Camisetas repetidas en un equipo", camisetas);
const tamanos = activos.map((t) => [
	t.abbrev,
	enEquipos.filter((p) => p.tid === t.tid),
]);
control(
	"Planteles dentro del mínimo y del máximo",
	tamanos
		.filter(
			([, ps]: any) =>
				ps.length < ga.minRosterSize || ps.length > ga.maxRosterSize,
		)
		.map(([a, ps]: any) => `${a} ${ps.length}`),
);
control(
	"Al menos 2 arqueros por equipo",
	tamanos
		.filter(([, ps]: any) => ps.filter((p: any) => p.pos === "C").length < 2)
		.map(
			([a, ps]: any) => `${a} ${ps.filter((p: any) => p.pos === "C").length}`,
		),
);
control(
	"Arqueros sin tiro (ins, dnk, fg y tp ≤ 5)",
	vivos
		.filter(
			(p) =>
				p.pos === "C" &&
				["ins", "dnk", "fg", "tp"].some((k) => p.ratings.at(-1)[k] > 5),
		)
		.map(nombre),
);
const hgtMal = vivos.filter(
	(p) =>
		Math.abs(
			p.ratings.at(-1).hgt -
				Math.max(
					0,
					Math.min(100, Math.round(((p.hgt * 2.54 - 156) * 100) / 44)),
				),
		) > 3,
);
control("Rating de altura según la regla de tres (±3)", hgtMal.map(nombre));
const edades = enEquipos.map((p) => SEASON - p.born.year);
control(
	"Edades (15 a 40 en equipos)",
	enEquipos
		.filter((p) => SEASON - p.born.year > 40 || SEASON - p.born.year < 15)
		.map(nombre),
	`de ${Math.min(...edades)} a ${Math.max(...edades)}`,
);
const sinFoto = enEquipos.filter((p) => !p.imgURL);
control(
	"Foto",
	sinFoto.map(nombre),
	`${enEquipos.length - sinFoto.length} de ${enEquipos.length} con foto`,
);
const homonimos = Object.entries(
	cuenta(
		vivos.filter((p) => p.tid !== -2),
		(p) =>
			`${p.firstName} ${p.lastName}`
				.normalize("NFD")
				.replace(/[̀-ͯ]/g, "")
				.toLowerCase(),
	),
).filter(([, n]) => n > 1);
control(
	"Mismo nombre en dos jugadores (no prospectos)",
	homonimos.map(([n]) => {
		const ps = vivos.filter(
			(p) =>
				p.tid !== -2 &&
				`${p.firstName} ${p.lastName}`
					.normalize("NFD")
					.replace(/[̀-ͯ]/g, "")
					.toLowerCase() === n,
		);
		return `${n}: ${ps.map((p) => `${abbrev(p.tid)} ${p.born.year}`).join(", ")}`;
	}),
);
const prospectos = P.filter((p) => p.tid === -2);
const porClase = cuenta(prospectos, (p) => p.draft.year);
// Como el juego (draft/genPlayersWithoutSaving.ts): toma al menos las 2 rondas
// de fábrica del básquet aunque el draft tenga 1, así que pide 70 con 30 equipos
const minimoClase = Math.max(
	Math.round((ga.numDraftRounds * activos.length * 7) / 6),
	Math.round((2 * activos.length * 7) / 6),
);
control(
	`Clases de draft con al menos ${minimoClase} prospectos`,
	Object.entries(porClase)
		.filter(([, n]) => n < minimoClase)
		.map(([y, n]) => `${y}: ${n}`),
	`${Object.keys(porClase)[0]}–${Object.keys(porClase).at(-1)}, ${JSON.stringify([...new Set(Object.values(porClase))])} por clase`,
);
control(
	"Retirados: año de retiro no posterior a la temporada",
	P.filter((p) => p.tid === -3 && !(p.retiredYear <= SEASON)).map(nombre),
	`${P.filter((p) => p.tid === -3 && p.hof).length} en el Salón de la Fama`,
);
// Salón de la Fama propio (desde la v3.5.17, salon-de-la-fama.ts): solo
// retirados, cada uno con su premio de inducción (uno solo)
control(
	"Salón de la Fama: retirados, con un premio de inducción cada uno",
	P.filter((p) => {
		const n = (p.awards ?? []).filter((a: any) => a.type === "Inducted into the Hall of Fame").length;
		return p.hof ? p.tid !== -3 || n !== 1 : n > 0;
	}).map(nombre),
	`${P.filter((p) => p.hof).length} miembros`,
);
// Números de camiseta por puesto (desde la v3.5.17, camisetas.json): sin el
// 0 ni el 00 (el usuario: "quedan prohibidos"), los 9 puestos, y el número de
// cada puesto, el más probable
{
	const jn = ga.jerseyNumbers;
	const PRIMERO: Record<string, string> = { C: "1", FC: "2", PF: "6", GF: "3", G: "5", SG: "8", PG: "10", SF: "7", F: "9" };
	const problemas: string[] = [];
	if (!jn) {
		problemas.push("sin jerseyNumbers");
	} else {
		for (const [lista, pesos] of [["default", jn.default], ...Object.entries(jn.positions ?? {})] as [string, Record<string, number>][]) {
			for (const k of ["0", "00"]) {
				if ((pesos[k] ?? 0) > 0) {
					problemas.push(`${lista}: el ${k} puede salir`);
				}
			}
		}
		for (const [pos, n] of Object.entries(PRIMERO)) {
			const pesos = jn.positions?.[pos];
			const max = pesos ? Math.max(...Object.values(pesos as Record<string, number>)) : undefined;
			if (!pesos || pesos[n] !== max) {
				problemas.push(`${pos}: el ${n} no es el más probable`);
			}
		}
	}
	const mas50 = jn
		? Object.values(jn.positions ?? {}).map((w: any) => {
				const tot = Object.values(w as Record<string, number>).reduce((a, b) => a + b, 0);
				return Object.entries(w as Record<string, number>).filter(([k]) => Number(k) > 50).reduce((a, [, v]) => a + v, 0) / tot;
			})
		: [];
	control(
		"Camisetas por puesto: sin 0 ni 00 y el número de cada puesto primero",
		problemas,
		mas50.length ? `del 51 al 99, a lo sumo ${(100 * Math.max(...mas50)).toFixed(1)} % en un puesto` : "",
	);
}
control(
	"Estadísticas de 2026 en blanco (pretemporada)",
	vivos
		.filter((p) =>
			(p.stats ?? []).some((s: any) => s.season === SEASON && s.gp > 0),
		)
		.map(nombre),
);

// Premios a mano (desde la v3.5.2, premios-a-mano.ts): antes de la temporada,
// solo anillos, Salón de la Fama (con hof) y los de premios/a-mano.json; cada
// premio de la gala en la página de la temporada, con el mismo ganador. Desde
// el 12/12/2026, también los lugares 2 a 5 de las votaciones (premios-lugares.ts:
// en la página de la temporada, en ese lugar) y los títulos de líder de
// rebotes, quites y tapones de 1931-1989 (lideres.ts: uno por año, al que el
// juego pone en negrita, y nadie con los tres el mismo año; desde la v3.8.0,
// 1931-1997: los anuarios de El Gráfico; 1992 desde el 19/12/2026)
{
	const QUEDAN = new Set(["Won Championship", "Inducted into the Hall of Fame"]);
	const aMano = JSON.parse(
		readFileSync(new URL("../../data/argentina/premios/a-mano.json", import.meta.url), "utf8"),
	).temporadas as Record<string, { premio: string; ganadores: unknown[] }[]>;
	const esperado = new Map<number, number>();
	for (const [s, premios] of Object.entries(aMano)) {
		esperado.set(Number(s), premios.reduce((n, x) => n + x.ganadores.length, 0));
	}
	const problemas: string[] = [];
	const hay = new Map<number, number>();
	let total = 0;
	let lugares = 0;
	const LIDER: Record<string, string> = { "League Rebounding Leader": "trb", "League Steals Leader": "stl", "League Blocks Leader": "blk" };
	const titulos = new Map<string, any[]>();
	// (desde el 30/12/2026, el ZPOY de cada zona: dos premios con el mismo
	// nombre corto en la página de la temporada, uno por zona)
	const zonaDe = (x: any) => (x.group?.type === "conf" ? x.group.cid : null);
	const mismo = (x: any, a: any) => x.shortName === a.shortName && zonaDe(x) === zonaDe(a);
	for (const p of P) {
		for (const a of p.awards ?? []) {
			if (a.season < SEASON && LIDER[a.type]) {
				const k = `${a.season}|${a.type}`;
				titulos.set(k, [...(titulos.get(k) ?? []), p]);
				continue;
			}
			if (a.season < SEASON && a.type === undefined && a.numTeams === undefined && (a.rank ?? 1) > 1) {
				const e = (L.awards ?? []).find((x: any) => x.season === a.season);
				const premio = e?.awards.find((x: any) => mismo(x, a));
				if (premio?.winner?.[a.rank - 1]?.pid !== p.pid) {
					problemas.push(`${nombre(p)}: ${a.name} ${a.season}, lugar ${a.rank}: no está en ese lugar en la página de la temporada`);
				}
				lugares += 1;
				continue;
			}
			if (a.season >= SEASON || QUEDAN.has(a.type)) {
				if (a.type === "Inducted into the Hall of Fame" && !p.hof) {
					problemas.push(`${nombre(p)}: Salón de la Fama sin hof`);
				}
				continue;
			}
			// Las Estrellas (desde el 08/12/2026, estrellas.ts) se controlan aparte
			if (a.type === "All-Star") {
				continue;
			}
			hay.set(a.season, (hay.get(a.season) ?? 0) + 1);
			total += 1;
			if (a.type === undefined) {
				const e = (L.awards ?? []).find((x: any) => x.season === a.season);
				const premio = e?.awards.find((x: any) => mismo(x, a));
				if (e && !(premio?.winner.flat().some((w: any) => w.pid === p.pid))) {
					problemas.push(`${nombre(p)}: ${a.name} ${a.season}, no está en la página de la temporada`);
				}
			}
		}
	}
	for (const s of new Set([...hay.keys(), ...esperado.keys()])) {
		if ((hay.get(s) ?? 0) !== (esperado.get(s) ?? 0)) {
			problemas.push(`${s}: ${hay.get(s) ?? 0} premios en los jugadores, ${esperado.get(s) ?? 0} en a-mano.json`);
		}
	}
	for (const e of L.awards ?? []) {
		for (const a of e.season < SEASON ? e.awards : []) {
			for (const w of a.winner.flat()) {
				const p = P.find((x) => x.pid === w.pid);
				if (!p?.awards.some((x: any) => x.season === e.season && mismo(x, a))) {
					problemas.push(`${e.season} ${a.name}: el ganador (pid ${w.pid}) no lo tiene en su ficha`);
				}
			}
		}
	}
	// Títulos de líder: uno por estadística y año (1931-1997; 1992 desde el 19/12/2026), al líder del
	// juego (por partido, con 58/82 de los partidos de su club; con dos clubes,
	// de los de la temporada) y nadie con los tres el mismo año
	{
		const gpClub = new Map<string, number>();
		for (const t of L.teams) {
			for (const r of t.seasons ?? []) {
				gpClub.set(`${t.tid}|${r.season}`, r.gp ?? 0);
			}
		}
		const filas = new Map<number, Map<any, any[]>>();
		for (const p of P) {
			for (const r of p.stats ?? []) {
				if (!r.playoffs && r.gp > 0 && r.season >= 1931 && r.season <= ULTIMA_HISTORICA) {
					const m = filas.get(r.season) ?? new Map<any, any[]>();
					m.set(p, [...(m.get(p) ?? []), r]);
					filas.set(r.season, m);
				}
			}
		}
		// numGames con historia desde la v3.7.4 (43 antes de 2026, 32 desde
		// 2026): el de cada año
		const numGamesEn = (s: number) => {
			if (!Array.isArray(ga.numGames)) {
				return ga.numGames;
			}
			let r = ga.numGames[0].value;
			for (const x of ga.numGames) {
				if (x.start === null || x.start <= s) {
					r = x.value;
				}
			}
			return r;
		};
		for (const [s, m] of filas) {
			const dueños = new Map<any, number>();
			for (const [tipo, stat] of Object.entries(LIDER)) {
				let max = -Infinity;
				let lideres: any[] = [];
				for (const [p, rs] of m) {
					const gp = rs.reduce((a: number, r: any) => a + r.gp, 0);
					const gpEquipo = rs.length > 1 ? numGamesEn(s) : (gpClub.get(`${rs[0].tid}|${s}`) ?? numGamesEn(s));
					const v = rs.reduce((a: number, r: any) => a + (stat === "trb" ? (r.orb ?? 0) + (r.drb ?? 0) : (r[stat] ?? 0)), 0) / gp;
					if (gp / gpEquipo < 58 / 82 || !(v > 0)) {
						continue;
					}
					if (v > max) {
						max = v;
						lideres = [p];
					} else if (v === max) {
						lideres.push(p);
					}
				}
				const tienen = titulos.get(`${s}|${tipo}`) ?? [];
				if (tienen.length !== 1 || lideres.length !== 1 || tienen[0] !== lideres[0]) {
					problemas.push(`${s} ${tipo}: el título lo tiene ${tienen.map(nombre).join(" y ") || "nadie"}; el líder del juego es ${lideres.map(nombre).join(" y ") || "nadie"}`);
				}
				for (const p of tienen) {
					dueños.set(p, (dueños.get(p) ?? 0) + 1);
					if (dueños.get(p) === 3) {
						problemas.push(`${s}: ${nombre(p)} con los tres títulos de líder`);
					}
				}
			}
		}
		for (const k of titulos.keys()) {
			if (!filas.has(Number(k.split("|")[0]))) {
				problemas.push(`${k}: título de líder fuera de 1931-1997`);
			}
		}
	}
	control(
		"Premios: antes de la temporada, solo anillos, Salón de la Fama y los de a mano",
		problemas,
		`${total} a mano en ${esperado.size} temporadas; ${lugares} lugares 2 a 5 de las votaciones; ${[...titulos.values()].flat().length} títulos de líder (rebotes, quites y tapones)`,
	);

	// Estrellas (All-Star) antes de la temporada (desde el 08/12/2026,
	// estrellas.ts; el usuario: "Vamos a darles All-Star a todos los BDO, FMVP,
	// TOTS-A, TOTS-M, TOTS-D, Golden Boot, Golden Glove y Playmaker Award.
	// (Salvo el 1948 FMVP...) Luego, rellenaremos cada año con la fórmula
	// tradicional hasta llegar al límite"): en cada temporada con premios a
	// mano, 2 × allStarNum, uno por jugador, con todos los ganadores de esos
	// premios (hasta el 10/12/2026, menos Veiga, FMVP 1948; desde entonces el
	// FMVP de 1948 es Cerviño, sin excepciones) y solo jugadores que jugaron
	// ese año
	const pe: string[] = [];
	const LIMITE = 2 * ga.allStarNum;
	const DAN = new Set(["MVP", "FMVP", "TOTSA", "TOTSM", "TOTSD", "GoldenBoot", "GoldenGlove", "PlaymakerAward", "PMK"]);
	const porTemp = new Map<number, number>();
	const arqueros = new Map<number, number>();
	let estrellas = 0;
	for (const p of P) {
		const suyas = (p.awards ?? []).filter((a: any) => a.type === "All-Star" && a.season < SEASON).map((a: any) => a.season);
		estrellas += suyas.length;
		if (new Set(suyas).size !== suyas.length) {
			pe.push(`${nombre(p)}: dos Estrellas en un año`);
		}
		for (const s of suyas) {
			porTemp.set(s, (porTemp.get(s) ?? 0) + 1);
			if (!(p.stats ?? []).some((r: any) => r.season === s && !r.playoffs && r.gp > 0)) {
				pe.push(`${nombre(p)}: Estrella ${s} sin partidos ese año`);
			}
		}
		// (desde el 25/12/2026 el All-Star es de mitad de temporada: los
		// premiados de fin de año pueden no ser Estrellas; ESTRELLAS=fin arma
		// como antes y este control vuelve a pedirlo)
		for (const a of process.env.ESTRELLAS === "fin" ? (p.awards ?? []) : []) {
			if (a.season < SEASON && DAN.has(a.shortName) && (a.numTeams !== undefined || (a.rank ?? 1) === 1)) {
				if (!suyas.includes(a.season)) {
					pe.push(`${nombre(p)}: ${a.shortName} ${a.season} sin Estrella`);
				}
			}
		}
		const arq = suyas.filter((s: number) => (p.ratings ?? []).find((r: any) => r.season === s)?.pos === "C");
		for (const s of arq) {
			arqueros.set(s, (arqueros.get(s) ?? 0) + 1);
		}
	}
	// (2026 tiene premios a mano desde el 29/12/2026 y, desde el 30/12/2026,
	// también All-Star; ESTRELLAS_2026=no, como hasta la v3.11.8: sin él)
	for (const s of [...esperado.keys()].filter((s) => s < (process.env.ESTRELLAS_2026 === "no" ? 2026 : 2027))) {
		if ((porTemp.get(s) ?? 0) !== LIMITE) {
			pe.push(`${s}: ${porTemp.get(s) ?? 0} Estrellas (tienen que ser ${LIMITE})`);
		}
		if (process.env.ESTRELLAS !== "fin" && process.env.ESTRELLAS !== "cuenta" && (arqueros.get(s) ?? 0) !== 4) {
			pe.push(`${s}: ${arqueros.get(s) ?? 0} arqueros Estrellas (tienen que ser 4)`);
		}
	}
	for (const s of porTemp.keys()) {
		if (!esperado.has(s)) {
			pe.push(`${s}: Estrellas en una temporada sin premios a mano`);
		}
	}
	control("Estrellas antes de la temporada: 2 × allStarNum por año, 4 arqueros (a mitad de temporada desde el 25/12/2026)", pe, `${estrellas} en ${porTemp.size} temporadas`);
}

// College con los nombres de equipos.csv (desde la v3.5.3, colleges.ts):
// ninguno en una de las formas que se cambian (colleges.json) ni con el nombre
// de hoy de un equipo ("Núñez Millionaires"); con club de draft, nunca vacío
// (salvo los retirados que el usuario dejó vacíos a propósito, desde la
// v3.7.3.6: "college" vacío en historicos/desde-juego.json)
{
	const vaciosAProposito = new Set(
		(
			Object.entries(
				JSON.parse(
					readFileSync(
						new URL("../../data/argentina/historicos/desde-juego.json", import.meta.url),
						"utf8",
					),
				).jugadores,
			) as [string, any][]
		)
			.filter(([, x]) => x.college === "")
			.map(([k]) => k),
	);
	const mapa = JSON.parse(
		readFileSync(new URL("../../data/argentina/colleges.json", import.meta.url), "utf8"),
	);
	const oficiales = new Set(Object.values(nombresCompletos()));
	const viejos = new Set<string>([
		...Object.keys(mapa.club),
		...Object.keys(mapa.texto),
		...T.map((t) => `${t.region} ${t.name}`.trim()),
	]);
	const problemas: string[] = [];
	let deClub = 0;
	for (const p of P) {
		const c: string = p.college ?? "";
		if (oficiales.has(c)) {
			deClub += 1;
		} else if (viejos.has(c)) {
			problemas.push(`${nombre(p)}: "${c}"`);
		} else if (
			c === "" &&
			p.draft?.tid >= 0 &&
			!(
				p.tid === -3 &&
				(vaciosAProposito.has([p.firstName, p.lastName].filter(Boolean).join(" ")) ||
					vaciosAProposito.has(
						`${[p.firstName, p.lastName].filter(Boolean).join(" ")} (${p.born?.year})`,
					))
			)
		) {
			problemas.push(`${nombre(p)}: sin College, con club de draft`);
		}
	}
	control(
		"College: con los nombres de equipos.csv",
		problemas,
		`${deClub} con el nombre oficial de un club del archivo`,
	);
}

// ---------------------------------------------------------------- Resumen
console.log(
	`\nRESUMEN: ${controles} controles, ${alertas.length} con alertas${alertas.length ? `: ${alertas.join("; ")}` : ""}`,
);
