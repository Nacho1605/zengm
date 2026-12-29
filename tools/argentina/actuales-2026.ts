// Estadísticas de Liga 2026 de los jugadores de hoy (desde la v3.10.2,
// 24/12/2026; el usuario: "Sí, cargá las estadísticas de 2026 de los jugadores
// de hoy, pero con mucho cuidado de que las mismas sean, efectivamente, solo de
// Liga argentina" y, con las dos opciones a la vista, "Estimalo restando
// copas"). Uso (lo corre armar-v2.sh después del cara a cara):
//
//   node tools/argentina/actuales-2026.ts ENTRADA.json SALIDA.json [INFORME.md]
//
// De dónde salen: el Rendimiento de Transfermarkt de cada plantel (capturas
// del usuario, del 21 al 30/11/2026) y de los que se fueron a mitad de año
// (salidas-2026.json), de los 30 clubes de la Liga 2026 (Godoy Cruz y Madryn
// jugaron la Primera Nacional: sus números no se cargan, como todo el ascenso
// desde el 10/12). Ese Rendimiento suma todas las competencias (Liga, Copa
// Argentina, Libertadores, Sudamericana) y llega hasta la captura. Así se
// deja solo la Liga, club por club:
// - partidos del club en las capturas = sus minutos / 990 (11 × 90);
// - la temporada regular de 2026 es la fase de zonas (32 partidos, la tabla
//   del juego): cada número de cada jugador (partidos, titularidades, minutos,
//   asistencias) se multiplica por 32 / esos partidos, sin redondear hasta el
//   final (al mayor resto, con el total del club); los minutos y las
//   titularidades por partido quedan como los suyos;
// - goles: los del club en la fase de zonas (RSSSF) menos un 3 % de goles en
//   contra, repartidos en proporción a los de cada uno (sin pasar los suyos);
//   los de 10 goles o más de la tabla de goleadores de la Liga (dato del
//   usuario del 23/11), con los suyos de Liga en esa proporción (fijos);
// - nadie queda con más que en las capturas.
// Las eliminatorias del Apertura y el Clausura y el Trofeo de Campeones no
// van en la temporada regular: son la llave de 8 de 2026 (la del juego), que
// tiene sus partidos (conversion/playoffs.ts, como los años de antes, con los
// que estaban en el club en noviembre).
// Después, a la escala del motor como las carreras de los retirados de la
// planilla (libres.ts): puntos por gol, puntos de base con el OVR y la
// titularidad, techo suave desde 45 y las demás columnas del juego
// (completarTemporada), con los goles reales (sin los "goles efectivos": son
// para carreras con pocos datos). Las avanzadas las calcula avanzadas.ts, como
// las de los retirados.
//
// Quedan sin fila: los que se fueron de un club y no están en el archivo (los
// del exterior o retirados), los que tienen más de un jugador posible y los
// juveniles de reserva (camada 2027: el juego los trata como prospectos).

import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { asistenciasHistoricas, type FilaAst } from "./conversion/asistencias-historicas.ts";
import { asistenciasEnMotor, completarTemporada } from "./conversion/carrera.ts";
import { techoPPG, temporadaEnMotor } from "./conversion/escala.ts";
import { golesNormales, playoffsDeClub, type Jugador as JugadorPlayoff, type Partido } from "./conversion/playoffs.ts";
import { puntosBase } from "./conversion/puntos-base.ts";
import { juegosEnPuntos, llavesHistoricas } from "./conversion/series.ts";

const [entrada, salida, informe] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node actuales-2026.ts ENTRADA.json SALIDA.json [INFORME.md]");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const leer = (ruta: string) => JSON.parse(readFileSync(new URL(ruta, dir), "utf8"));
const league = JSON.parse(readFileSync(entrada, "utf8"));
const S = 2026;
if (league.gameAttributes.season !== S + 1) {
	throw new Error(`Se espera la temporada ${S + 1}`);
}
const norm = (s: string) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();
const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const tidDe = new Map<string, number>(league.teams.map((t: any) => [t.abbrev, t.tid]));
const fecha = (txt: string) => Date.UTC(Number(txt.slice(6, 10)), Number(txt.slice(3, 5)) - 1, Number(txt.slice(0, 2)));
const OWN = 0.03;
const MIN_PARTIDO = 990;

// La fase de zonas de cada club (la tabla de 2026)
const zona = new Map<string, { pj: number; gf: number }>();
for (const t of leer("tablas-historicas/2026.json").torneos) {
	for (const f of t.filas) {
		const z = zona.get(f.abbrev) ?? { pj: 0, gf: 0 };
		z.pj += f.general.pj;
		z.gf += f.general.gf;
		zona.set(f.abbrev, z);
	}
}
const partidos = leer("partidos-historicos/2026.json").partidos;
const ligaHasta = (club: string, dia: number) => partidos.filter((p: any) => (p.local === club || p.visitante === club) && fecha(p.dia) <= dia).length;

// Tramos: un jugador en un club
type Tramo = {
	club: string;
	origen: "plantel" | "salida";
	nombre: string;
	nac?: number;
	edad?: number;
	n?: string | number | null;
	pj: number;
	min: number;
	goles: number;
	asist: number;
	entro: number;
	// Liga (fase de zonas), con decimales y después enteros
	e: { pj: number; min: number; gs: number; goles: number; asist: number };
	fijo?: number;
	liga?: { pj: number; gs: number; entro: number; min: number; goles: number; asist: number };
	p?: any;
};
const tramos: Tramo[] = [];
const fuera: string[] = [];
for (const f of readdirSync(new URL("planteles/", dir)).filter((x) => x.endsWith(".json")).sort()) {
	const pl = leer(`planteles/${f}`);
	if (!zona.has(pl.equipo)) {
		fuera.push(pl.equipo);
		continue;
	}
	for (const j of pl.jugadores) {
		tramos.push({
			club: pl.equipo,
			origen: "plantel",
			nombre: [j.nombre, j.apellido].filter(Boolean).join(" "),
			nac: Number(j.nac.slice(-4)),
			n: j.n,
			pj: j.pj ?? 0,
			min: j.min ?? 0,
			goles: j.goles ?? 0,
			asist: j.asist ?? 0,
			entro: j.entro ?? 0,
			e: { pj: 0, min: 0, gs: 0, goles: 0, asist: 0 },
		});
	}
}
for (const s of leer("salidas-2026.json").jugadores) {
	if (!zona.has(s.club)) {
		continue;
	}
	tramos.push({
		club: s.club,
		origen: "salida",
		nombre: [s.nombre, s.apellido].filter(Boolean).join(" "),
		edad: s.edad,
		// La camiseta en ese club (desde el 29/12/2026, los dorsales que dio
		// el usuario para los premiados de 2026: "Villa – INR 22...")
		n: s.n,
		pj: s.pj ?? 0,
		min: s.min ?? 0,
		goles: s.goles ?? 0,
		asist: s.asist ?? 0,
		entro: s.entro ?? 0,
		e: { pj: 0, min: 0, gs: 0, goles: 0, asist: 0 },
	});
}
if (new Set(tramos.map((t) => t.club)).size !== zona.size) {
	throw new Error(`Clubes con Rendimiento: ${new Set(tramos.map((t) => t.club)).size} de ${zona.size}`);
}

// Al mayor resto, con el total dado y un tope por elemento
const enteros = (v: number[], total: number, tope: number[]) => {
	const b = v.map((x, i) => Math.min(Math.floor(x), tope[i]!));
	let falta = total - b.reduce((a, x) => a + x, 0);
	const orden = v.map((x, i) => [x - Math.floor(x), i] as const).sort((a, c) => c[0] - a[0]);
	while (falta > 0) {
		const antes = falta;
		for (const [, i] of orden) {
			if (falta > 0 && b[i]! < tope[i]!) {
				b[i]! += 1;
				falta -= 1;
			}
		}
		if (falta === antes) {
			break;
		}
	}
	return b;
};

// Goleadores de la Liga (10 o más, al 23/11/2026)
const goleadores = leer("tablas-2026.json").goleadores.lista as { jugador: string; equipo: string; goles: number }[];
const DIA_GOLEADORES = Date.UTC(S, 10, 23);
const sinGoleador: string[] = [];

type Club = { club: string; T: number; f: number; pjLiga: number; gfZona: number; objetivo: number; cargados: number; capturas: number };
const clubes: Club[] = [];
for (const [club, z] of [...zona].sort()) {
	const ts = tramos.filter((t) => t.club === club);
	const T = ts.reduce((a, t) => a + t.min, 0) / MIN_PARTIDO;
	const f = Math.min(1, z.pj / T);
	for (const t of ts) {
		t.e = { pj: t.pj * f, min: t.min * f, gs: (t.pj - t.entro) * f, goles: t.goles * f, asist: t.asist * f };
	}
	// Los goleadores, fijos
	const L = ligaHasta(club, DIA_GOLEADORES);
	for (const g of goleadores.filter((x) => x.equipo === club)) {
		const t = ts.find((x) => norm(x.nombre) === norm(g.jugador));
		if (!t) {
			sinGoleador.push(`${g.jugador} (${club})`);
			continue;
		}
		t.fijo = Math.min(t.goles, (g.goles * z.pj) / L);
	}
	// Partidos: al mayor resto con el total del club; los demás números, con
	// los suyos por partido
	const pjs = enteros(
		ts.map((t) => t.e.pj),
		Math.round(ts.reduce((a, t) => a + t.e.pj, 0)),
		ts.map((t) => t.pj),
	);
	ts.forEach((t, i) => {
		const pj = pjs[i]!;
		const gs = pj > 0 ? Math.min(pj, Math.round(((t.pj - t.entro) / t.pj) * pj)) : 0;
		t.liga = { pj, gs, entro: pj - gs, min: pj > 0 ? Math.min(Math.round((t.min / t.pj) * pj), 90 * pj) : 0, goles: 0, asist: 0 };
	});
	// Goles: el objetivo del club, los fijos y el resto en proporción
	const objetivo = Math.round(z.gf * (1 - OWN));
	const juegan = ts.filter((t) => t.liga!.pj > 0);
	const fijos = juegan.filter((t) => t.fijo !== undefined);
	const libres = juegan.filter((t) => t.fijo === undefined);
	let resto = objetivo - fijos.reduce((a, t) => a + t.fijo!, 0);
	const valor = new Map<Tramo, number>(fijos.map((t) => [t, t.fijo!]));
	let abiertos = libres.filter((t) => t.goles > 0);
	for (let vuelta = 0; vuelta < 20 && abiertos.length && resto > 1e-9; vuelta++) {
		const base = abiertos.reduce((a, t) => a + t.e.goles, 0);
		const k = base > 0 ? resto / base : 0;
		const llenos: Tramo[] = [];
		for (const t of abiertos) {
			const v = (valor.get(t) ?? 0) + t.e.goles * k;
			if (v >= t.goles) {
				resto -= t.goles - (valor.get(t) ?? 0);
				valor.set(t, t.goles);
				llenos.push(t);
			}
		}
		if (!llenos.length) {
			for (const t of abiertos) {
				valor.set(t, (valor.get(t) ?? 0) + t.e.goles * k);
			}
			resto = 0;
		}
		abiertos = abiertos.filter((t) => !llenos.includes(t));
	}
	const golesLiga = enteros(
		juegan.map((t) => valor.get(t) ?? 0),
		Math.min(objetivo, Math.round(juegan.reduce((a, t) => a + (valor.get(t) ?? 0), 0))),
		juegan.map((t) => t.goles),
	);
	juegan.forEach((t, i) => (t.liga!.goles = golesLiga[i]!));
	const asist = enteros(
		juegan.map((t) => t.e.asist),
		Math.round(juegan.reduce((a, t) => a + t.e.asist, 0)),
		juegan.map((t) => t.asist),
	);
	juegan.forEach((t, i) => (t.liga!.asist = asist[i]!));
	clubes.push({
		club,
		T,
		f,
		pjLiga: z.pj,
		gfZona: z.gf,
		objetivo,
		cargados: golesLiga.reduce((a, x) => a + x, 0),
		capturas: ts.reduce((a, t) => a + t.goles, 0),
	});
}

// Cada tramo, con su jugador del archivo
const vivos = league.players.filter((p: any) => p.tid >= -2);
const porNombre = new Map<string, any[]>();
for (const p of vivos) {
	const k = norm(nombreDe(p));
	porNombre.set(k, [...(porNombre.get(k) ?? []), p]);
}
// Los que se fueron, con otro nombre en el archivo: el apodo (a mano) o el
// nombre de pila incompleto (Juan Nardoni → Juan Ignacio Nardoni: todas sus
// palabras en el del archivo, el mismo apellido y la edad ±1, uno solo)
const ALIAS: Record<string, string> = {
	// Ramón Ábila, el "Wanchope" (ERC 2026, 37 años; en el archivo, 1990)
	"ramon abila": "wanchope abila",
	// Lucas Román, el "Pocho" (ATU 2026, 22 años; en el archivo, 2005; el
	// usuario, 24/12/2026: "Sí, Pocho Román es Lucas Román")
	"lucas roman": "pocho roman",
};
const vivosLibres = vivos.filter((p: any) => p.tid >= -1);
const noEstan: string[] = [];
const dudosos: string[] = [];
const juveniles: string[] = [];
const porApodo: string[] = [];
for (const t of tramos.filter((x) => x.liga && x.liga.pj > 0)) {
	const edadOk = (p: any) => Math.abs(S - p.born.year - t.edad!) <= 1;
	let cand = (porNombre.get(ALIAS[norm(t.nombre)] ?? norm(t.nombre)) ?? []).filter((p: any) =>
		t.origen === "plantel" ? p.born.year === t.nac : p.tid >= -1 && edadOk(p),
	);
	if (t.origen === "plantel" && cand.length !== 1) {
		throw new Error(`${t.nombre} (${t.club}): del plantel, ${cand.length} en el archivo`);
	}
	if (t.origen === "salida" && cand.length === 0) {
		const palabras = norm(t.nombre).split(" ");
		const otros = vivosLibres.filter((p: any) => {
			const q = norm(nombreDe(p)).split(" ");
			return q.at(-1) === palabras.at(-1) && palabras.every((w) => q.includes(w)) && edadOk(p);
		});
		if (otros.length === 1) {
			cand = otros;
		}
	}
	if (t.origen === "salida" && cand.length === 1 && norm(nombreDe(cand[0])) !== norm(t.nombre)) {
		porApodo.push(`${t.nombre} (${t.club}) = ${nombreDe(cand[0])}`);
	}
	const txt = `${t.nombre} (${t.club}, ${t.liga!.pj} PJ)`;
	if (cand.length === 0) {
		noEstan.push(txt);
	} else if (cand.length > 1) {
		dudosos.push(txt);
	} else if (cand[0].tid === -2) {
		juveniles.push(txt);
	} else {
		t.p = cand[0];
	}
}
const porJugador = new Map<any, Tramo[]>();
let vaciasReemplazadas = 0;
for (const t of tramos.filter((x) => x.p)) {
	porJugador.set(t.p, [...(porJugador.get(t.p) ?? []), t]);
}
for (const [p, ts] of porJugador) {
	if (new Set(ts.map((t) => t.club)).size !== ts.length) {
		throw new Error(`${nombreDe(p)}: dos veces en el mismo club`);
	}
	// Las filas vacías de 2026 que traían los libres de la base (los datos de
	// 2023: el club de entonces, 0 partidos, todo en cero) se reemplazan por la
	// de verdad; una fila con números, nunca
	const viejas = (p.stats ?? []).filter((r: any) => r.season === S);
	if (viejas.some((r: any) => r.playoffs || r.gp > 0 || r.min > 0 || r.pts > 0)) {
		throw new Error(`${nombreDe(p)}: ya tenía filas de ${S} con números`);
	}
	if (viejas.length) {
		p.stats = p.stats.filter((r: any) => r.season !== S);
		p.statsTids = [...new Set(p.stats.map((r: any) => r.tid))];
		vaciasReemplazadas += 1;
	}
}

// Asistencias (desde el 29/12/2026; el usuario: "Pasalas a la cuenta de los
// históricos"): las de Liga por partido, relativas al promedio de los de campo
// de 2026, por el promedio de campo del motor (conversion/asistencias-historicas.ts),
// como los pases de gol de 1931-1966. Hasta entonces, por ranking dentro de
// cada puesto (asistenciasEnMotor): el orden entre puestos se daba vuelta (el
// mejor pasador de un puesto de pocas asistencias quedaba arriba del de uno de
// muchas). Los arqueros, como antes
const posDe = (p: any) => p.ratings.find((r: any) => r.season === S)?.pos;
const asistencias26 = asistenciasHistoricas(
	[...porJugador].flatMap(([p, ts]) =>
		ts
			.filter((t) => posDe(p) !== "C" && t.liga!.pj > 0)
			.map(
				(t): FilaAst => ({
					clave: t,
					temporada: S,
					pos: posDe(p),
					pj: t.liga!.pj,
					goles: t.liga!.goles,
					pases: t.liga!.asist,
					semilla: `${nombreDe(p)}|${S}|${t.club}|asistencias`,
				}),
			),
	),
);

// Temporada regular, a la escala del motor (como libres.ts)
const filaDe = new Map<Tramo, any>();
let filas = 0;
let maxPJ = { pj: 0, quien: "" };
for (const [p, ts] of porJugador) {
	const r26 = p.ratings.find((r: any) => r.season === S);
	if (!r26) {
		throw new Error(`${nombreDe(p)}: sin ratings de ${S}`);
	}
	const pos = r26.pos;
	// Primero los clubes de los que se fue, al final el de noviembre
	const orden = [...ts].sort((a, b) => (a.origen === b.origen ? 0 : a.origen === "salida" ? -1 : 1));
	const nuevas = orden.map((t) => {
		const l = t.liga!;
		const deGoles = temporadaEnMotor(pos, { pj: l.pj, gs: l.gs, min: l.min, goles: l.goles, base: 0 });
		const semilla = `${nombreDe(p)}|${S}|${t.club}`;
		const pts = techoPPG(
			deGoles.pts + puntosBase(pos, { gp: deGoles.gp, titularidad: l.gs / l.pj, ovr: r26.ovr }, nombreDe(p), semilla),
			deGoles.gp,
		);
		const a26 = asistencias26.apg.get(t);
		const ast = Math.round((a26 ? a26.apg : asistenciasEnMotor(pos, l.asist / l.pj)) * deGoles.gp);
		const fila: any = {
			playoffs: false,
			season: S,
			tid: tidDe.get(t.club)!,
			...completarTemporada(pos, { gp: deGoles.gp, pts, min: deGoles.min, gs: deGoles.gs!, ast }, r26, semilla),
		};
		if (t.n !== undefined && t.n !== null && t.n !== "") {
			fila.jerseyNumber = String(t.n);
		}
		filaDe.set(t, fila);
		return fila;
	});
	p.stats = [...(p.stats ?? []), ...nuevas];
	p.statsTids = [...new Set([...(p.statsTids ?? []), ...nuevas.map((x) => x.tid)])];
	filas += nuevas.length;
	const pj = ts.reduce((a, t) => a + t.liga!.pj, 0);
	if (pj > maxPJ.pj) {
		maxPJ = { pj, quien: nombreDe(p) };
	}
}

// La llave de 8 de 2026 (la del juego): cada partido de cada serie, con los
// que estaban en el club en noviembre
const llave = llavesHistoricas().find((x) => x.temporada === S);
if (!llave) {
	throw new Error(`Sin la llave de ${S} (llaves-de-8.py)`);
}
const partidosPO = new Map<string, Partido[]>();
llave.rondas.forEach((ronda: any[], r: number) =>
	ronda.forEach((c: any, i: number) => {
		for (const j of juegosEnPuntos(S, r, i, c)) {
			partidosPO.set(j.local, [...(partidosPO.get(j.local) ?? []), { gf: j.goles[0], gc: j.goles[1], margen: j.pts[0] - j.pts[1] }]);
			partidosPO.set(j.visitante, [...(partidosPO.get(j.visitante) ?? []), { gf: j.goles[1], gc: j.goles[0], margen: j.pts[1] - j.pts[0] }]);
		}
	}),
);
const porClubPO = new Map<string, { p: any; j: JugadorPlayoff }[]>();
for (const [p, ts] of porJugador) {
	const t = ts.find((x) => x.origen === "plantel" && partidosPO.has(x.club));
	if (!t) {
		continue;
	}
	const l = t.liga!;
	porClubPO.set(t.club, [
		...(porClubPO.get(t.club) ?? []),
		{
			p,
			j: {
				semilla: nombreDe(p),
				pos: p.ratings.find((r: any) => r.season === S).pos,
				ratings: p.ratings.find((r: any) => r.season === S),
				aereo: 1,
				pj: l.pj,
				titular: l.gs,
				entro: l.entro,
				goles: l.goles,
				fila: filaDe.get(t),
			},
		},
	]);
}
const normales = golesNormales([...porClubPO.values()].flat().map((x) => x.j));
let filasPO = 0;
let golesPO = 0;
let golesPartidosPO = 0;
for (const [club, ps] of [...porClubPO].sort()) {
	const hechas = playoffsDeClub(S, club, partidosPO.get(club)!, ps.map((x) => x.j), normales, true);
	golesPartidosPO += partidosPO.get(club)!.reduce((a, x) => a + x.gf, 0);
	for (const { p, j } of ps) {
		const h = hechas.get(j);
		if (!h) {
			continue;
		}
		p.stats.push(h.fila);
		filasPO += 1;
		golesPO += h.goles;
		if (h.fila.pts > 61 * h.fila.gp) {
			throw new Error(`Playoffs ${S}: ${nombreDe(p)} con más de 61 puntos por partido`);
		}
	}
}
if (golesPO !== golesPartidosPO || porClubPO.size !== partidosPO.size) {
	throw new Error(`Playoffs ${S}: ${golesPO} goles repartidos de ${golesPartidosPO}; ${porClubPO.size} clubes de ${partidosPO.size}`);
}

// Controles: nadie con más que en las capturas
for (const t of tramos.filter((x) => x.liga)) {
	const l = t.liga!;
	if (l.pj > t.pj || l.min > t.min || l.goles > t.goles || l.asist > t.asist || l.gs > l.pj) {
		throw new Error(`${t.nombre} (${t.club}): más que en las capturas`);
	}
}

const totalCaptura = clubes.reduce((a, c) => a + c.capturas, 0);
const totalCargado = clubes.reduce((a, c) => a + c.cargados, 0);
const totalZona = clubes.reduce((a, c) => a + c.gfZona, 0);
console.log(
	`Liga ${S} de los jugadores de hoy: ${porJugador.size} jugadores con ${filas} filas de temporada regular (${clubes.length} clubes; ${fuera.join(" y ")} jugaron la Primera Nacional: sin filas) y ${filasPO} de playoffs (la llave de 8, ${golesPO} goles); goles de Liga ${totalCargado} (fase de zonas ${totalZona}, menos un ${OWN * 100} % en contra) de ${totalCaptura} en las capturas; el que más partidos jugó, ${maxPJ.quien} (${maxPJ.pj})`,
);
console.log(`  Con otro nombre en el archivo: ${porApodo.join(", ") || "ninguno"}`);
console.log(`  Filas vacías de ${S} de la base (libres con el club de 2023 y 0 partidos) reemplazadas por la de verdad: ${vaciasReemplazadas}`);
console.log(`  Sin fila: ${noEstan.length} que se fueron y no están en el archivo; ${dudosos.length} con dos jugadores posibles${dudosos.length ? ` (${dudosos.join(", ")})` : ""}; ${juveniles.length} juveniles de la camada ${S + 1}${juveniles.length ? ` (${juveniles.join(", ")})` : ""}`);
if (sinGoleador.length) {
	console.log(`  Goleadores sin su jugador en el club: ${sinGoleador.join(", ")}`);
}

if (informe) {
	const md = [
		`# Liga ${S} de los jugadores de hoy (estimada, sin las copas)`,
		"",
		`Armado por \`tools/argentina/actuales-2026.ts\` (v3.10.2). El usuario, 24/12/2026: "Estimalo restando copas".`,
		"",
		"Por club: partidos en las capturas (minutos / 990: Liga, copas y hasta la fecha de la captura), la parte de la fase de zonas (32 / esos partidos), goles de la fase de zonas (RSSSF), los que se reparten (menos un 3 % en contra) y los de las capturas (todas las competencias).",
		"",
		"| Club | Partidos en las capturas | Parte de Liga | Goles de la zona | Repartidos | En las capturas |",
		"|---|---|---|---|---|---|",
		...clubes.map((c) => `| ${c.club} | ${c.T.toFixed(1)} | ${(c.f * 100).toFixed(0)} % | ${c.gfZona} | ${c.cargados} | ${c.capturas} |`),
		"",
		`Total: ${totalCargado} goles de Liga (zona ${totalZona}) de ${totalCaptura} en las capturas; ${porJugador.size} jugadores, ${filas} filas de temporada regular y ${filasPO} de playoffs.`,
		"",
		`## Sin fila (${noEstan.length + dudosos.length + juveniles.length})`,
		"",
		`- Se fueron y no están en el archivo (${noEstan.length}; sus goles quedan en el total del club, sin jugador): ${noEstan.join(", ") || "ninguno"}.`,
		"",
		`Con otro nombre en el archivo: ${porApodo.join(", ") || "ninguno"}.`,
		`- Dos jugadores posibles (${dudosos.length}): ${dudosos.join(", ") || "ninguno"}.`,
		`- Juveniles de la camada ${S + 1} (${juveniles.length}): ${juveniles.join(", ") || "ninguno"}.`,
		...(sinGoleador.length ? ["", `Goleadores de la tabla sin su jugador en el club: ${sinGoleador.join(", ")}.`] : []),
		"",
	].join("\n");
	writeFileSync(informe, md);
}
writeFileSync(salida, JSON.stringify(league));
