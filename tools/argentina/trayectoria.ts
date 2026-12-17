// Trayectoria real de los retirados (desde la v3.7.3.6; el usuario, 14/12/2026:
// "Cargá la trayectoria real de los históricos (draft, pases como 'firmó como
// libre', retiro y Salón de la Fama)"). Último paso de armar-v2.sh. Uso:
//
//   node tools/argentina/trayectoria.ts ENTRADA.json SALIDA.json
//
// Hasta acá el archivo no tenía eventos (el registro del juego) ni
// "transactions" de los retirados: el visualizador del usuario mostraba
// "not logged in this file" en "Career path" y "Transactions and events".
// Con los datos que ya están en el archivo (nada inventado), a cada retirado:
// - draft: el evento "draft" (como lo escribe el juego al elegir un jugador:
//   "The X selected Y with the Nth pick in the AAAA draft", N = pick +
//   (ronda − 1) × 30) y la transacción "draft" con su pickNum; los sin draft
//   (los del exterior), nada;
// - cada cambio de club (de una fila de temporada regular a la siguiente; las
//   filas de playoffs no cuentan): "firmó como libre" (evento y transacción
//   "freeAgent", sin contrato: no hay datos de sueldos). Entre temporadas va
//   en la pretemporada de la nueva (fase 0; así ninguno queda en 1930); dentro
//   de la misma temporada, en la temporada regular (fase 1). El primer club
//   también, si no es el del draft (o si no tuvo draft). Volver al mismo club
//   después de unos años sin filas no cuenta como pase (puede ser una
//   temporada sin partidos en el club);
// - retiro: el evento "retired" ("Y retired.") en su año de retiro, con su
//   último club;
// - Salón de la Fama: el evento "hallOfFame" en el año de su inducción (el
//   premio "Inducted into the Hall of Fame" que pone salon-de-la-fama.ts),
//   con todos sus clubes;
// - muerte trágica (desde el 17/12/2026): el evento "tragedy" de los de
//   historicos/tragedias.json, en su año de muerte, con su club y sin evento
//   de retiro: murieron en actividad (ver más abajo).
// Si el draft es del mismo año que su debut con otro club (los drafts de
// antes de 1931 que pasaron a 1931), el draft va en la pretemporada, antes
// de la firma: así el orden se lee bien.
// Los eventos van en orden cronológico (eid creciente desde el más alto que
// ya hubiera, también los que nombran las transacciones de los activos). Los
// links usan /l/1/: el juego los corrige al número de la liga al mostrarlos
// (helpers.correctLinkLid). Los activos no se tocan.
import { readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node trayectoria.ts ENTRADA.json SALIDA.json");
}
const L = JSON.parse(readFileSync(entrada, "utf8"));

const RETIRADO = -3;
const PRETEMPORADA = 0;
const TEMPORADA_REGULAR = 1;
const DRAFT = 5;
const POR_RONDA = 30;
const PRIMERA = 1931;
const ULTIMA = 2025;

const equipos = new Map<number, any>(L.teams.map((t: any) => [t.tid, t]));
const infoEquipo = (tid: number, temporada: number) => {
	const t = equipos.get(tid);
	if (!t) {
		throw new Error(`Equipo ${tid} no existe`);
	}
	const s = (t.seasons ?? []).find((x: any) => x.season === temporada);
	return { abbrev: s?.abbrev ?? t.abbrev, name: s?.name ?? t.name };
};
const urlEquipo = (tid: number, temporada: number) => {
	const { abbrev, name } = infoEquipo(tid, temporada);
	return `<a href="/l/1/roster/${abbrev}_${tid}/${temporada}">${name}</a>`;
};
const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const urlJugador = (p: any) => `<a href="/l/1/player/${p.pid}">${nombreDe(p)}</a>`;
const ordinal = (n: number) => {
	const r100 = n % 100;
	if (r100 >= 11 && r100 <= 13) {
		return `${n}th`;
	}
	return `${n}${{ 1: "st", 2: "nd", 3: "rd" }[n % 10] ?? "th"}`;
};

// eid: después del más alto que ya hubiera (eventos o transacciones)
let eidMax = 0;
for (const e of L.events ?? []) {
	eidMax = Math.max(eidMax, e.eid ?? 0);
}
for (const p of L.players) {
	for (const t of p.transactions ?? []) {
		eidMax = Math.max(eidMax, t.eid ?? 0);
	}
}

type Nuevo = {
	evento: any;
	orden: number; // dentro de la temporada
	p: any;
	transaccion?: any;
};
const nuevos: Nuevo[] = [];
const cuenta = { draft: 0, freeAgent: 0, mitad: 0, retired: 0, hallOfFame: 0, jugadores: 0 };
const problemas: string[] = [];

for (const p of L.players) {
	if (p.tid !== RETIRADO) {
		continue;
	}
	const filas = (p.stats ?? []).filter((s: any) => !s.playoffs && s.tid >= 0);
	if (filas.length === 0) {
		problemas.push(`${nombreDe(p)} (pid ${p.pid}): retirado sin filas de temporada`);
		continue;
	}
	cuenta.jugadores += 1;
	const debut = filas[0].season;
	const d = p.draft;
	const conDraft = d && d.round > 0 && d.tid >= 0;
	let club: number | null = null;
	if (conDraft) {
		const pickNum = d.pick + (d.round - 1) * POR_RONDA;
		const antesDelDebut = d.year >= debut && d.tid !== filas[0].tid;
		const fase = antesDelDebut ? PRETEMPORADA : DRAFT;
		nuevos.push({
			evento: {
				type: "draft",
				text: `The ${urlEquipo(d.tid, d.year)} selected ${urlJugador(p)} with the ${ordinal(pickNum)} pick in the <a href="/l/1/draft_history/${d.year}">${d.year} draft</a>.`,
				pids: [p.pid],
				tids: [d.tid],
				season: d.year,
				score: pickNum === 1 ? 20 : pickNum <= 5 ? 10 : 0,
			},
			orden: antesDelDebut ? -0.5 : DRAFT,
			p,
			transaccion: { season: d.year, phase: fase, tid: d.tid, type: "draft", pickNum },
		});
		cuenta.draft += 1;
		club = d.tid;
	}
	let temporadaAnterior: number | null = null;
	for (const f of filas) {
		if (f.tid !== club) {
			const mitad = temporadaAnterior === f.season;
			const fase = mitad ? TEMPORADA_REGULAR : PRETEMPORADA;
			nuevos.push({
				evento: {
					type: "freeAgent",
					text: `The ${urlEquipo(f.tid, f.season)} signed ${urlJugador(p)}.`,
					pids: [p.pid],
					tids: [f.tid],
					season: f.season,
					phase: fase,
					score: 0,
				},
				orden: fase,
				p,
				transaccion: { season: f.season, phase: fase, tid: f.tid, type: "freeAgent" },
			});
			cuenta.freeAgent += 1;
			if (mitad) {
				cuenta.mitad += 1;
			}
			club = f.tid;
		}
		temporadaAnterior = f.season;
	}
	const ultima = filas.at(-1);
	if (typeof p.retiredYear === "number") {
		nuevos.push({
			evento: {
				type: "retired",
				text: `${urlJugador(p)} retired.`,
				pids: [p.pid],
				tids: [ultima.tid],
				season: p.retiredYear,
				// Como el juego: 10 si se retira desde un club
				score: p.retiredYear - ultima.season <= 1 ? 10 : 0,
			},
			orden: 4,
			p,
		});
		cuenta.retired += 1;
	} else {
		problemas.push(`${nombreDe(p)} (pid ${p.pid}): sin año de retiro`);
	}
	const induccion = (p.awards ?? []).find((a: any) => a.type === "Inducted into the Hall of Fame");
	if (p.hof && induccion) {
		const clubes = [...new Set(filas.map((f: any) => f.tid))];
		nuevos.push({
			evento: {
				type: "hallOfFame",
				text: `${urlJugador(p)} was inducted into the <a href="/l/1/hall_of_fame">Hall of Fame</a>.`,
				pids: [p.pid],
				tids: clubes,
				season: induccion.season,
				score: 20,
			},
			orden: 4.5,
			p,
		});
		cuenta.hallOfFame += 1;
	} else if (p.hof) {
		problemas.push(`${nombreDe(p)} (pid ${p.pid}): en el Salón de la Fama sin año de inducción`);
	}
}

// Muertes trágicas (el usuario, 17/12/2026: Félix Orte y Eliseo Mouriño;
// historicos/tragedias.json): el evento "tragedy" del juego, el que lee la
// página Tragic Deaths (con el texto de la causa), en su año de muerte. Desde
// el 17/12 (sigue; el usuario: "como si hubieran fallecido en activo en
// Primera División – es decir, nunca se retiraron oficialmente"), mueren en
// su última temporada, con su club: el evento lleva ese club y no hay evento
// de retiro (como en el juego, que al matar a un jugador lo retira sin
// avisarlo). Frena si la muerte no es su último año (retiro y última fila).
const tragedias = JSON.parse(
	readFileSync(new URL("../../data/argentina/historicos/tragedias.json", import.meta.url), "utf8"),
).tragedias;
let cuentaTragedias = 0;
for (const t of tragedias) {
	const candidatos = L.players.filter(
		(p: any) => p.tid === RETIRADO && nombreDe(p) === t.nombre && p.born?.year === t.nacimiento,
	);
	if (candidatos.length !== 1) {
		problemas.push(`Tragedia de ${t.nombre} (${t.nacimiento}): ${candidatos.length} retirados con ese nombre y nacimiento`);
		continue;
	}
	const p = candidatos[0];
	const ultima = (p.stats ?? []).filter((s: any) => !s.playoffs && s.tid >= 0).at(-1);
	if (typeof p.diedYear !== "number" || p.retiredYear !== p.diedYear || ultima?.season !== p.diedYear) {
		problemas.push(
			`Tragedia de ${t.nombre} (pid ${p.pid}): muerte ${p.diedYear}, retiro ${p.retiredYear} y última temporada ${ultima?.season}; tienen que coincidir`,
		);
		continue;
	}
	const retiro = nuevos.findIndex((n) => n.p === p && n.evento.type === "retired");
	if (retiro >= 0) {
		nuevos.splice(retiro, 1);
		cuenta.retired -= 1;
	}
	nuevos.push({
		evento: {
			type: "tragedy",
			text: t.texto.replace("JUGADOR", urlJugador(p)),
			pids: [p.pid],
			tids: [ultima.tid],
			season: p.diedYear,
			score: 20,
		},
		orden: 4.5,
		p,
	});
	cuentaTragedias += 1;
}

// Orden cronológico: temporada, momento dentro de la temporada, pid
nuevos.sort(
	(a, b) =>
		a.evento.season - b.evento.season || a.orden - b.orden || a.p.pid - b.p.pid,
);
const eventos = L.events ?? [];
for (const n of nuevos) {
	if (n.evento.season < PRIMERA || n.evento.season > ULTIMA) {
		problemas.push(
			`${nombreDe(n.p)} (pid ${n.p.pid}): ${n.evento.type} en ${n.evento.season}, fuera de ${PRIMERA}-${ULTIMA}`,
		);
	}
	eidMax += 1;
	n.evento.eid = eidMax;
	eventos.push(n.evento);
	if (n.transaccion) {
		n.transaccion.eid = eidMax;
		n.p.transactions ??= [];
		n.p.transactions.push(n.transaccion);
	}
}
if (problemas.length) {
	throw new Error(`Trayectoria:\n${problemas.join("\n")}`);
}
L.events = eventos;
writeFileSync(salida, JSON.stringify(L));
console.log(
	`Trayectoria de los retirados: ${cuenta.jugadores} jugadores; ${nuevos.length} eventos ` +
		`(draft ${cuenta.draft}; firmó como libre ${cuenta.freeAgent}, ${cuenta.mitad} a mitad de temporada; ` +
		`retiro ${cuenta.retired}; Salón de la Fama ${cuenta.hallOfFame}; muertes trágicas ${cuentaTragedias}); eid ${eidMax - nuevos.length + 1} a ${eidMax}`,
);
