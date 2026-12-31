// Lugares 2.º a 5.º de cada premio individual de 1931 a 1989 (desde el
// 12/12/2026; propuesta #1, aceptada por el usuario: en la liga real, la
// columna de premios muestra también los puestos de cada votación, como
// "MVP-3" o "DPOY-2"; el juego guarda los cinco primeros de cada premio).
//
// El ganador es el de premios/a-mano.json (premios-a-mano.ts, que corre antes);
// acá se suman los cuatro que le siguen, con la medida de cada temporada:
// - BDO, Golden Glove, DPOY, ROY, SUB y los de puesto (STR, WNG, N10, MID, FB,
//   CB): el OVR de la temporada (el puntaje de la revisión de premios, ya en el
//   archivo), entre los de su puesto (los mismos puestos que premios-valores.ts)
//   y con un tercio de los partidos del año, como las Estrellas; desempate por
//   titularidades. ROY: debutantes (primera temporada en la liga; en 1931, la
//   primera de la liga, los de 21 años o menos) con un cuarto de los partidos.
//   SUB: los de rotación (desde el 25/12/2026 (2), desde 1967 la regla del
//   juego, titulares en menos de la mitad de sus partidos; antes, entre un sexto
//   y el 60 % de los partidos de su club, sin el titular que se perdió partidos)
//   con un sexto de los partidos. Desde el 26/12/2026, los candidatos del ROY y
//   el SUB son los de premios-elegibles.py (reglas del usuario: debutantes de
//   1931 y SUB con menos de 2/5 de titular o la mitad desde el banco).
// - MIP: lo que subió el OVR contra su temporada anterior (desde el 26/12/2026, contra el
//   promedio de sus últimas temporadas; candidatos de premios-elegibles.py).
// - Golden Boot: los goles reales del año (los de las tandas, de los anuarios).
// - Playmaker: las asistencias del año (las de los pases de gol reales hasta
//   1966; después, las estimadas).
// - FMVP: los jugadores de los dos finalistas en esos playoffs, con la cuenta
//   del FMVP de la gala (game score, quites, tapones y asistencias, por el peso
//   de su puesto; el campeón, ×1,75).
//
// Variedad de clubes (desde el 12/12/2026, el usuario): como mucho 2 del mismo
// club entre los cinco de cada premio (FMVP: 3); Golden Boot y Playmaker, sin
// tope. Con un tercer argumento escribe el informe (cada premio, el ganador y
// sus cuatro menciones).
//
// Cada lugar va como en el juego: en la página de la temporada, en "winner"
// (los cinco, en orden), y en la ficha del jugador, con "rank" (2 a 5). El juego
// (y el GOAT) cuenta como ganado solo el lugar 1; el visualizador los muestra
// como votos. Va después de las Estrellas, que cuentan los premios ganados.
//
// Menciones de la segunda revisión (desde el 13/12/2026; el usuario: "Acepto
// TODOS tus cambios"): premios/lugares-revision2.json, que escribe
// premios-revision2.py (los números de los partidos, la lista mundial y mis
// listas anteriores, no solo el OVR), manda sobre la medida de abajo: sus
// lugares van primero, en su orden (sin el ganador, con el tope por club); si
// trae menos de cuatro (el FMVP trae los del campeón) o un premio no está (MIP
// 1931, FB antes de 1962), se completa con la medida de siempre. Si cambia un
// ganador, volver a correr premios-revision2.py con el archivo armado.
//
// Sin lugares en el FMVP desde la v3.7.3.5 (14/12/2026; el usuario: "eliminar
// por completo las votaciones del FMVP, tiene que haber uno solo"): queda solo
// el ganador. Lo de abajo sobre el FMVP (y sus menciones en
// premios/lugares-revision2.json, que quedan guardadas) vale hasta la v3.7.3.4.
//
// 1990-1997 desde el 19/12/2026 (el usuario: "recuerda colocar las votaciones
// de cada uno de los premios"): premios/lugares-1990-1997.json, que escribe
// premios-lugares-1990-1997.py con el puntaje de la propuesta de esos años
// (OVR, promedio de El Gráfico, campeón y rankings), va primero, como la
// segunda revisión en 1931-1989.
//
// Uso (lo corre armar-v2.sh): node tools/argentina/premios-lugares.ts ENTRADA.json SALIDA.json [INFORME.md]

import { existsSync, readdirSync, readFileSync, writeFileSync } from "node:fs";
import { cortoInterno, cortoVista } from "./premios-cortos.ts";
import { PUESTOS } from "./premios-valores.ts";
import { carreraConUsuario, claveHistorico } from "./historicos-usuario.ts";
import { ULTIMA_HISTORICA } from "./ultima-temporada.ts";

const [entrada, salida, informeArchivo] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node premios-lugares.ts ENTRADA.json SALIDA.json [INFORME.md]");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const L = JSON.parse(readFileSync(entrada, "utf8"));
const ga = Array.isArray(L.gameAttributes) ? Object.fromEntries(L.gameAttributes.map((x: any) => [x.key, x.value])) : L.gameAttributes;
const GALA: any[] = ga.awards;
const HASTA = ULTIMA_HISTORICA; // (hasta el 19/12/2026, 1989)
// (30/12/2026) 2026, la temporada de los de hoy que ya está en la historia (el
// juego arranca en 2027): solo los lugares 2 a 5 del ZPOY de cada zona (el
// usuario: "Otorgar, además, como corresponde, los #2 al #5 del ZPOY en
// 2026"), del mismo orden de la temporada que todas las votaciones. Sin medida
// para 2026, el orden es el de antes de la medida: el OVR del año y las
// titularidades, con cada ganador de 2026 arriba de los de su premio y los de
// los equipos ideales arriba de los de su línea que no entraron. Los otros
// premios de 2026 siguen solo con el ganador. El SUB, con la regla de las
// titularidades reales (2026 las tiene: las capturas), y los debutantes, los
// del All-Rookie y el ROY (los que debutaron en 2026, el "debut" del plantel:
// los otros no llegan a los primeros de su zona). ZPOY_2026=no, sin esos lugares.
const ACTUAL: number | undefined = process.env.ZPOY_2026 === "no" ? undefined : 2026;
const LUGARES = 5;

const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();
const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const tidDe = new Map<string, number>(L.teams.map((t: any) => [t.abbrev, t.tid]));
// Las menciones de la segunda revisión (premios/lugares-revision2.json) y las
// de 1990-1997 (premios/lugares-1990-1997.json) ya no se usan desde el
// 25/12/2026 (revisión de coherencia; quedan guardadas): las votaciones salen
// del orden de cada temporada (abajo, "Un solo orden por temporada")
// Partidos de cada club en cada temporada (para las titularidades)
const GCLUB = new Map<string, number>();
for (const t of L.teams) {
	for (const ts of t.seasons ?? []) {
		const g = (ts.won ?? 0) + (ts.lost ?? 0) + (ts.tied ?? 0) + (ts.otl ?? 0);
		if (g > 0) {
			GCLUB.set(`${ts.season}|${t.tid}`, g);
		}
	}
}
const porPid = new Map<number, any>(L.players.map((p: any) => [p.pid, p]));
// El ZPOY de cada zona (desde el 30/12/2026; el usuario: "Tenemos que calcular
// el ZPOY histórico tanto para Metropolitano como para Federal del mismo modo
// que calculamos todos los premios. Naturalmente, ZPOY Metropolitano
// coincidirá en muchas oportunidades con el MVP – pero igualmente hay que
// hacer la revisión"): de 1967 a 1998, los años con las dos zonas y jugadores
// cargados. La zona de cada jugador es la de su club de más partidos ese año
// (la de hoy del club: titulos.ts, desde la v3.7.3.2). El ganador sale del
// mismo orden de la temporada que todas las votaciones: el primero de su zona
// con la mitad de los partidos (los de los equipos ideales y los premiados
// cuentan siempre), así el MVP es siempre el de su zona. Si a-mano.json no
// tiene el de una zona, con ZPOY_PROPUESTA=LISTA.txt se escribe la propuesta
// (para premios-lista.ts) y con ZPOY_DETALLE=ARCHIVO.json, los diez primeros de
// cada zona con su puntaje (para el informe). Con el ganador cargado, se suma
// como los demás: primero entre los de su zona en el orden, y sus lugares 2 a 5
// son los que siguen en su zona.
const CID = new Map<string, number>();
for (const t of L.teams) {
	for (const r of t.seasons ?? []) {
		CID.set(`${r.season}|${t.tid}`, r.cid);
	}
}
const confsDe = (s: number): any[] => {
	const h = ga.confs as any[];
	if (!Array.isArray(h) || h.length === 0 || !("value" in h[0])) {
		return h ?? [];
	}
	let v = h[0].value;
	for (const x of h) {
		if (x.start === null || x.start <= s) {
			v = x.value;
		}
	}
	return v;
};
const nombreZona = (s: number, cid: number) => confsDe(s).find((c: any) => c.cid === cid)?.name ?? `zona ${cid}`;
const propuestasZpoy: { s: number; cid: number; a: any; tid: number }[] = [];
const detalleZpoy: Record<string, any> = {};
const libresZpoy: Record<string, number[]> = {};
const tapadosZpoy: Record<string, Record<number, number>> = {};
const SIN_ZPOY = process.env.ZPOY === "no";
const contradicciones: string[] = [];
const vueltasTotal: [number, number][] = [];
// Votaciones que fija el usuario (30/12/2026 (4)): premios/lugares-usuario.json
const ARCHIVO_LUGARES_USUARIO = new URL("../../data/argentina/premios/lugares-usuario.json", import.meta.url);
const LUGARES_USUARIO: Record<string, Record<string, any[]>> | undefined = existsSync(ARCHIVO_LUGARES_USUARIO)
	? JSON.parse(readFileSync(ARCHIVO_LUGARES_USUARIO, "utf8")).temporadas
	: undefined;
const fijados: string[] = [];
const clavesUsadas = new Set<string>();
// Ventaja de cada puesto en las votaciones del MVP y del ZPOY (en desvíos de la
// medida), calibrada con premios-calibracion/votos-mvp-puestos.py sobre los MVP
// del usuario de 1931-1998 (30/12/2026 (4))
// (31/12/2026 (2)) El MVP va primero sin bajar a nadie, y el ZPOY de la otra
// zona, arriba de los suyos también en la votación del MVP. En todos los años (el
// usuario: "No importa si mueven votaciones de otros años. Cada input es una
// retroalimentación constante a la historia de la liga"). LUGARES_MVP=mitad, como
// antes.
const MVP_PRIMERO = process.env.LUGARES_MVP !== "mitad";
// Olimpia de Plata de cada año calendario (de las listas del usuario): el que
// cubre la temporada, desde 1986 el del año en que empieza y el del año en que
// termina, va arriba de sus compañeros de club en la votación del MVP (1989:
// Alfaro Moreno, detrás de Bochini, el MVP que eligió el usuario, y no de Insúa,
// con el tope de 2 por club)
const OLIMPIA: Record<string, [string, string]> = JSON.parse(readFileSync(new URL("premios/olimpia-de-plata.json", dir), "utf8")).anios;
const K_VOTO_MVP: Record<string, number> = { C: 0.47, FC: -0.41, PF: -0.41, GF: -0.47, G: -0.16, SG: -0.03, PG: 1.03, SF: -0.97, F: 0.53 };
// (ORDEN_SALIDA=ARCHIVO.json: el orden de cada temporada, la medida y el de las votaciones, por pid)
const ordenSalida: Record<number, Record<number, [number, number]>> = {};
// (MEDIDA_ARCHIVO=ARCHIVO.json, otra; la de antes del 30/12/2026 (4), premios/medida-1931-1998-hasta-2026-12-30.json)
const ARCHIVO_MEDIDA = process.env.MEDIDA_ARCHIVO ?? new URL("../../data/argentina/premios/medida-1931-1998.json", import.meta.url);
const ORDEN_MEDIDA: Record<string, Record<string, number>> | undefined = process.env.MEDIDA === "no" || !existsSync(ARCHIVO_MEDIDA)
	? undefined
	: JSON.parse(readFileSync(ARCHIVO_MEDIDA, "utf8")).temporadas;
// (26/12/2026) Candidatos del ROY, el SUB y el MIP con las reglas del usuario,
// los mismos de las revisiones: premios/elegibles-1931-1998.json, que escribe
// premios-elegibles.py con el archivo de la vuelta anterior (los pid de los
// históricos no cambian si no cambian las tandas). ELEGIBLES=no, como antes.
const ARCHIVO_ELEGIBLES = new URL("../../data/argentina/premios/elegibles-1931-1998.json", import.meta.url);
const ELEGIBLES: Record<string, Record<string, Set<number>>> | undefined =
	process.env.ELEGIBLES === "no" || !existsSync(ARCHIVO_ELEGIBLES)
		? undefined
		: Object.fromEntries(
				Object.entries(JSON.parse(readFileSync(ARCHIVO_ELEGIBLES, "utf8")).temporadas as Record<string, Record<string, number[]>>).map(([t, v]) => [
					t,
					Object.fromEntries(Object.entries(v).map(([k, xs]) => [k, new Set(xs)])),
				]),
			);
// (31/12/2026 (2)) y el orden de esas tres votaciones: año → premio → [pid,
// puntaje] del primero al último, con una sola regla para todos los años (el
// usuario: "Solo busco que sigan un criterio linear e idéntico para cada uno de
// los años"). El ganador es el primero: si a-mano.json tiene a otro, el armado
// frena (volver a pasar la lista que escribe premios-elegibles.py)
const ORDEN_TRES: Record<string, Record<string, [number, number][]>> =
	process.env.ELEGIBLES === "no" || !existsSync(ARCHIVO_ELEGIBLES) ? {} : (JSON.parse(readFileSync(ARCHIVO_ELEGIBLES, "utf8")).orden ?? {});

// Lo de cada jugador en cada temporada (temporada regular)
type Anio = { p: any; gp: number; gs: number; min: number; ast: number; ovr: number; pos: string; tid: number; tids: Set<number>; porTid: Map<number, number> };
const porTemporada = new Map<number, Map<any, Anio>>();
const primera = new Map<any, number>();
for (const p of L.players) {
	for (const r of p.stats ?? []) {
		if (r.playoffs || !(r.gp > 0)) {
			continue;
		}
		primera.set(p, Math.min(primera.get(p) ?? Infinity, r.season));
		if (r.season > HASTA && r.season !== ACTUAL) {
			continue;
		}
		const m = porTemporada.get(r.season) ?? new Map<any, Anio>();
		porTemporada.set(r.season, m);
		const rat = (p.ratings ?? []).find((x: any) => x.season === r.season);
		const a = m.get(p) ?? { p, gp: 0, gs: 0, min: 0, ast: 0, ovr: rat?.ovr ?? 0, pos: rat?.pos ?? p.pos, tid: r.tid, tids: new Set<number>(), porTid: new Map<number, number>() };
		a.porTid.set(r.tid, (a.porTid.get(r.tid) ?? 0) + r.gp);
		a.gp += r.gp;
		a.gs += r.gs ?? 0;
		a.min += r.min ?? 0;
		a.ast += r.ast ?? 0;
		a.tid = r.tid;
		a.tids.add(r.tid);
		m.set(p, a);
	}
}

// Goles reales de cada histórico en cada temporada (tandas), al jugador del
// archivo: por nombre, con una fila en ese club esa temporada (y, si hay dos,
// por el año de nacimiento que tiene en el archivo)
const DESDE_JUEGO = JSON.parse(readFileSync(new URL("historicos/desde-juego.json", dir), "utf8")).jugadores;
const porNombre = new Map<string, any[]>();
for (const p of L.players) {
	const k = norm(nombreDe(p));
	porNombre.set(k, [...(porNombre.get(k) ?? []), p]);
}
const goles = new Map<number, Map<any, number>>();
let sinJugador = 0;
for (const f of readdirSync(new URL("historicos/", dir)).filter((x) => /^tanda-\d+\.json$/.test(x))) {
	for (const e of JSON.parse(readFileSync(new URL(`historicos/${f}`, dir), "utf8")).jugadores) {
		const nac = DESDE_JUEGO[claveHistorico(e)]?.nacimiento ?? e.nacimiento;
		for (const c of carreraConUsuario(e)) {
			if (!(c.goles > 0) || c.temporada > HASTA) {
				continue;
			}
			const tid = tidDe.get(c.club);
			let ps = (porNombre.get(norm([e.nombre, e.apellido].filter(Boolean).join(" "))) ?? []).filter((p) =>
				porTemporada.get(c.temporada)?.get(p)?.tids.has(tid!),
			);
			if (ps.length > 1) {
				ps = ps.filter((p) => p.born.year === nac);
			}
			if (ps.length !== 1) {
				// (los en pausa ya no están en el archivo)
				sinJugador += 1;
				continue;
			}
			const m = goles.get(c.temporada) ?? new Map<any, number>();
			goles.set(c.temporada, m);
			m.set(ps[0], (m.get(ps[0]) ?? 0) + c.goles);
		}
	}
}

// El peso del puesto en la cuenta del FMVP de la gala ("1.2 * (...)")
const FMVP = GALA.find((a) => cortoInterno(a.shortName) === "FMVP");
const pesoFmvp = (pos: string) => Number((FMVP?.formulaByPos?.[pos] ?? FMVP?.formula ?? "1 *").match(/^\s*([\d.]+)\s*\*/)?.[1] ?? 1);
const cuentaFmvp = (r: any, pos: string, gano: boolean) => {
	const g = r.gp;
	const gmsc = r.pts + 0.4 * r.fg - 0.7 * r.fga - 0.4 * (r.fta - r.ft) + 0.7 * r.orb + 0.3 * r.drb + r.stl + 0.7 * r.ast + 0.7 * r.blk - 0.4 * r.pf - r.tov;
	return (pesoFmvp(pos) * (gmsc + 0.4 * (r.stl + r.blk) + 0.3 * r.ast) * (1 + 0.75 * (gano ? 1 : 0)) * Math.min(1, r.min / g / 45)) / g;
};

const porOvr = (a: Anio, b: Anio) => b.ovr - a.ovr || b.gs - a.gs || b.gp - a.gp || a.p.pid - b.p.pid;
// Variedad de clubes (desde el 12/12/2026; el usuario: "también busco un poco
// de variedad ahí – en este caso, de equipos/clubes de los jugadores
// premiados"): entre los cinco de cada premio (el ganador y los lugares 2 a 5)
// hay como mucho 2 del mismo club; en el FMVP, que sale de los dos finalistas,
// 3. El Golden Boot y el Playmaker van por los números (goles y asistencias),
// sin tope
const TOPE_CLUB = (sn: string) => (sn === "FMVP" ? 3 : 2);
const SIN_TOPE = new Set(["Golden Boot", "Playmaker Award"]);
const abbrev = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
// Para el informe: cómo se mide cada premio
const MEDIDA: Record<string, string> = {
	BDO: "el orden de la temporada, entre los de los equipos ideales y los arqueros",
	ZPOY: "el orden de la temporada, los de su zona (la de su club de más partidos), desde 1967",
	"Golden Boot": "goles reales del año (anuarios)",
	"Playmaker Award": "asistencias del año",
	"Golden Glove": "el orden de la temporada, arqueros",
	DPOY: "el orden de la temporada, arqueros, centrales, laterales y volantes centrales (de campo, de los equipos ideales)",
	ROY: "la regla única de premios-elegibles.py, debutantes (los del All-Rookie, arriba)",
	SUB: "la regla única de premios-elegibles.py, suplentes fuera de los equipos ideales",
	MIP: "la regla única de premios-elegibles.py, la mejora contra el promedio de sus últimas temporadas (hasta 3)",
};
type Lugar = Anio & { dato?: string };
// El nombre del premio en el informe (el BDO, con el del juego)
const etiqueta = (sn: string) => (sn === "BDO" ? "MVP (Balón de Oro)" : cortoVista(sn));
let agregados = 0;
let temporadasConLugares = 0;
let afueraPorClub = 0;
let premiosConCambio = 0;
const cortos: string[] = [];
// ganadores de ROY, SUB o MIP que no son los de la regla única (31/12/2026 (2))
const fueraDeRegla: string[] = [];
const faltan: string[] = [];
const informe: string[] = [];
for (const e of L.awards ?? []) {
	const s: number = e.season;
	if (s > HASTA && s !== ACTUAL) {
		continue;
	}
	const deAnio = porTemporada.get(s);
	if (!deAnio) {
		continue;
	}
	const todos = [...deAnio.values()];
	const maxGp = Math.max(...todos.map((a) => a.gp));
	const con = (fraccion: number) => (a: Anio) => a.gp >= Math.ceil(maxGp * fraccion);
	// Un solo orden por temporada (desde el 25/12/2026; el usuario: "Tiene que
	// haber consistencia y coherencia a lo largo de todo el archivo"): el OVR
	// del año más las titularidades (4 × (la parte de los partidos de su club
	// que jugó de titular − 0,8)), y arriba de eso, lo justo para que cada
	// ganador quede primero entre los de su premio y cada integrante de un
	// equipo ideal quede arriba de los de su línea que no entraron (con la
	// mitad de los partidos; los que quedaron afuera por el tope de 2 del club,
	// no). Todas las votaciones salen de ese orden: el que va arriba de otro en
	// una, va arriba en todas. La línea de cada época, como premios-coherencia.py
	const principal = (a: Anio) => [...a.porTid].sort((x, y) => y[1] - x[1])[0][0];
	const share = new Map<Anio, number>(todos.map((a) => [a, Math.min(1, a.gs / (GCLUB.get(`${s}|${principal(a)}`) ?? maxGp))]));
	// (desde el 25/12/2026 (2), la medida del 17/12 de premios-coherencia.py:
	// fórmula del juego + lectura de los partidos, en desvíos; premios/
	// medida-1931-1998.json. Sin medida para el año o el jugador, como antes:
	// OVR y titularidades)
	const med = ORDEN_MEDIDA?.[String(s)];
	const S = new Map<Anio, number>(
		todos.map((a) => [a, med ? (med[String(a.p.pid)] ?? -9) : a.ovr + 4 * (share.get(a)! - 0.8)]),
	);
	const lineasDe = (pos: string): string =>
		(s <= 1961
			? { FC: "D", PF: "D", GF: "M", G: "M", SG: "M", PG: "A", SF: "A", F: "A" }
			: s <= 1966
				? { FC: "D", PF: "D", GF: "D", G: "M", SG: "M", PG: "MA", SF: "A", F: "A" }
				: { FC: "D", PF: "D", GF: "D", G: "M", SG: "M", PG: "M", SF: "A", F: "A" })[pos] ?? "";
	const DEFENSIVOS = new Set(["C", "FC", "PF", "GF", "G"]);
	const eleg = ELEGIBLES?.[String(s)];
	const debuta = (a: Anio) =>
		s === ACTUAL
			? (equipos.get("All-Rookie") ?? []).includes(a) || ganadores.get("ROY") === a
			: eleg
				? eleg.ROY.has(a.p.pid)
				: primera.get(a.p) === s && (s > 1931 || a.p.born.year >= s - 21);
	// (desde el 25/12/2026 (2), como premios-coherencia.py: desde 1967, la regla
	// del juego, titular en menos de la mitad de sus partidos; antes, sin el
	// titular que se perdió partidos, el 60 % o más el año anterior y el
	// siguiente, o sin año siguiente)
	const cuota = (t: number) => {
		const b = porTemporada.get(t);
		return (a: Anio) => {
			const x = b?.get(a.p);
			if (!x) return undefined;
			const tp = [...x.porTid].sort((u, v) => v[1] - u[1])[0][0];
			return x.gp / Math.max(1, GCLUB.get(`${t}|${tp}`) ?? x.gp);
		};
	};
	const antes = cuota(s - 1);
	const despues = cuota(s + 1);
	const falto = (a: Anio) => {
		const u = antes(a);
		const v = despues(a);
		return u !== undefined && u >= 0.6 && (v === undefined || v >= 0.6);
	};
	// (titularidades reales: 1970-1989 (formaciones de los anuarios; en 1967-1969 casi no registran entradas desde el banco: 0, 1 y 0 suplentes por la regla del juego), 1992 (las fichas de El Gráfico de cada fecha) y desde 1998 (las hojas "Sem." y las ediciones semanales); en 1990-1991 y 1993-1997 son estimadas por los partidos del año (anuario_eg.py) y no distinguen al suplente: ahí, como antes de 1967, por partidos)
	const deRotacion = (a: Anio) =>
		eleg ? eleg.SUB.has(a.p.pid) : !((s >= 1970 && s <= 1989) || s === 1992 || s >= 1998)
			? a.gp >= maxGp / 6 && a.gp <= 0.6 * (GCLUB.get(`${s}|${principal(a)}`) ?? maxGp) && !falto(a)
			: (a.gs === 0 || a.gp > 2 * a.gs) && a.gp >= maxGp / 6;
	const porP = new Map<any, Anio>(todos.map((a) => [a.p, a]));
	const ganadores = new Map<string, Anio>();
	const equipos = new Map<string, Anio[]>();
	for (const x of e.awards ?? []) {
		const sn = cortoInterno(x.shortName);
		if (x.numTeams !== undefined) {
			equipos.set(sn, ((x.winner?.[0] ?? []) as any[]).map((w) => porP.get(porPid.get(w.pid))).filter(Boolean) as Anio[]);
		} else if (Array.isArray(x.winner) && x.winner.length === 1) {
			const a = porP.get(porPid.get(x.winner[0].pid));
			if (a) {
				ganadores.set(x.group?.type === "conf" ? `${sn}|${x.group.cid}` : sn, a);
			}
		}
	}
	const LINEA_EQUIPO: Record<string, string> = { "TOTS-D": "D", "TOTS-M": "M", "TOTS-A": "A" };
	// (la zona de cada uno ese año: la de su club de más partidos)
	const zonaDe = (a: Anio) => CID.get(`${s}|${principal(a)}`);
	const enEquipo = new Set<Anio>(["TOTS-D", "TOTS-M", "TOTS-A"].flatMap((k) => equipos.get(k) ?? []));
	const destacados = new Set<Anio>([...enEquipo, ...(equipos.get("All-Rookie") ?? []), ...ganadores.values()]);
	const conjunto = (sn: string): ((a: Anio) => boolean) | undefined => {
		if (sn === "BDO") return () => true;
		// (el ZPOY de cada zona: los de su zona)
		if (sn.startsWith("ZPOY|")) return (a) => zonaDe(a) === Number(sn.split("|")[1]);
		if (sn === "DPOY") return (a) => DEFENSIVOS.has(a.pos);
		if (sn === "ROY") return debuta;
		if (sn === "SUB") return (a) => deRotacion(a) && !enEquipo.has(a);
		const ps = PUESTOS(sn, s);
		return ps ? (a) => ps.pos.includes(a.pos) : undefined;
	};
	const arriba: [Anio, Anio, string][] = [];
	for (const [sn, w] of ganadores) {
		const en = conjunto(sn);
		if (!en || ["MIP", "FMVP", "Golden Boot", "Playmaker Award"].includes(sn)) {
			continue;
		}
		for (const a of todos) {
			if (a !== w && en(a)) {
				arriba.push([w, a, sn]);
			}
		}
	}
	for (const [sn, miembros] of equipos) {
		const li = LINEA_EQUIPO[sn];
		const club = new Map<number, number>();
		for (const m of miembros) {
			club.set(principal(m), (club.get(principal(m)) ?? 0) + 1);
		}
		for (const a of todos) {
			if (miembros.includes(a)) {
				continue;
			}
			const cabe = li ? a.pos !== "C" && lineasDe(a.pos).includes(li) && !enEquipo.has(a) && con(1 / 2)(a) : sn === "All-Rookie" && debuta(a) && con(1 / 3)(a);
			if (cabe) {
				// (arriba de él, los que podría reemplazar sin pasar el tope por
				// club, como premios-coherencia.py: si su club ya tiene 2, esos
				// dos; desde el 26/12/2026 (2), en el TOTS-D y el TOTS-M, un solo
				// club con dos, el usuario: "deben haber jugadores de cuatro
				// equipos diferentes en el quinteto")
				// (las dos partes por separado: pasados del tope y clubes con dos
				// de más; el cambio no puede empeorar ninguna)
				const viol = (c: Map<number, number>) => {
					const vs = [...c.values()].filter((n) => n > 0);
					return [vs.reduce((t, n) => t + Math.max(0, n - 2), 0), li === "D" || li === "M" ? Math.max(0, vs.filter((n) => n >= 2).length - 1) : 0];
				};
				// (desde el 26/12/2026 (3), también tres centrales y dos
				// laterales en el TOTS-D desde 1962, el usuario: "todos los
				// TOTS-D deben tener tres centrales (independientemente del
				// lado) y dos laterales")
				const comp = (ms: Anio[]) => {
					if (li !== "D" || s < 1962) return 0;
					const nc = ms.filter((x) => x.pos === "FC" || x.pos === "PF").length;
					const nl = ms.filter((x) => x.pos === "GF").length;
					return Math.max(0, nc - 3) + Math.max(0, nl - 2);
				};
				const base = viol(club);
				const baseComp = comp(miembros);
				for (const m of miembros) {
					const c = new Map(club);
					c.set(principal(m), (c.get(principal(m)) ?? 0) - 1);
					c.set(principal(a), (c.get(principal(a)) ?? 0) + 1);
					const v = viol(c);
					if (v[0] <= base[0] && v[1] <= base[1] && comp([...miembros.filter((x) => x !== m), a]) <= baseComp) {
						arriba.push([m, a, sn]);
					}
				}
			}
		}
	}
	// Las reglas, con el menor cambio posible (30/12/2026 (4); el usuario: "No
	// me parece necesario que el #2 del MVP sea el #1 ZPOY Federal en los años
	// en los que genuinamente no lo merezca"): el orden más cercano a la medida
	// (mínimos cuadrados) que cumple todas las reglas, con el algoritmo de
	// Hildreth: cada regla que no se cumple acerca a los dos lo justo, la mitad
	// cada uno, y se deshace lo que deja de hacer falta. Si el que no tiene
	// premio está arriba de los de un equipo ideal que podría reemplazar, baja
	// él tanto como suben ellos, y nadie pasa a otro que ninguna regla le pide
	// pasar. Los empates, por la medida. Antes (LUGARES_METODO=subir), el de
	// abajo subía arriba del otro y podía pasar a muchos: en 1992, los cuatro del
	// TOTS-A subieron arriba de González (VEL, sin premio, segundo en la medida)
	// y Guerra, ZPOY Federal, quedó segundo en el MVP.
	const S0 = new Map(S);
	const SUBIR = process.env.LUGARES_METODO === "subir";
	const MAX_VUELTAS = SUBIR ? 200 : 20000;
	let vueltas = 0;
	if (SUBIR) {
		for (let cambio = true; cambio && vueltas < MAX_VUELTAS; vueltas++) {
			cambio = false;
			for (const [a, b] of arriba) {
				if (S.get(a)! <= S.get(b)!) {
					S.set(a, S.get(b)! + 0.01);
					cambio = true;
				}
			}
		}
	} else {
		const idx = new Map<Anio, number>(todos.map((a, i) => [a, i]));
		const x = Float64Array.from(todos, (a) => S.get(a)!);
		// (31/12/2026 (2)) El MVP va arriba de todos sin bajar a nadie: en su
		// votación es siempre el primero. Con la mitad de la distancia cada uno,
		// un MVP que eligió el usuario con poca medida (Chilavert 1997, 24
		// partidos) achataba a los mejores del año y Francescoli, el primero por
		// la medida, quedaba afuera de los cinco.
		const bdo = ganadores.get("BDO");
		if (bdo && MVP_PRIMERO) {
			x[idx.get(bdo)!] = Math.max(...x) + 1;
		}
		const pi = Int32Array.from(arriba, ([a]) => idx.get(a)!);
		const pj = Int32Array.from(arriba, ([, b]) => idx.get(b)!);
		const lam = new Float64Array(arriba.length);
		const MARGEN = 0.01;
		for (; vueltas < MAX_VUELTAS; vueltas++) {
			let mov = 0;
			for (let c = 0; c < pi.length; c++) {
				const i = pi[c]!;
				const j = pj[c]!;
				const d = Math.max(-lam[c]!, (MARGEN - (x[i]! - x[j]!)) / 2);
				if (d !== 0) {
					lam[c]! += d;
					x[i]! += d;
					x[j]! -= d;
					if (Math.abs(d) > mov) mov = Math.abs(d);
				}
			}
			if (mov < 1e-9) break;
		}
		for (const [a, i] of idx) {
			S.set(a, Math.round(x[i]! * 1000) / 1000);
		}
		// (sin cumplir, después de redondear: solo si dos reglas se contradicen)
		if (vueltas < MAX_VUELTAS && arriba.some(([a, b]) => S.get(a)! <= S.get(b)!)) {
			vueltas = MAX_VUELTAS;
		}
	}
	vueltasTotal.push([s, vueltas]);
	if (process.env.ORDEN_SALIDA) {
		ordenSalida[s] = Object.fromEntries(todos.map((a) => [a.p.pid, [Math.round(S0.get(a)! * 1000) / 1000, S.get(a)!]]));
	}
	if (vueltas >= MAX_VUELTAS) {
		// El ciclo: cada uno tiene que ir arriba del siguiente, y el último arriba del primero
		const de = new Map<Anio, [Anio, string][]>();
		for (const [a, b, r] of arriba) {
			de.set(a, [...(de.get(a) ?? []), [b, r]]);
		}
		let ciclo: string[] = [];
		const buscar = (inicio: Anio) => {
			const camino: [Anio, string][] = [];
			const visto = new Set<Anio>();
			const ir = (x: Anio): boolean => {
				for (const [y, r] of de.get(x) ?? []) {
					if (y === inicio) {
						camino.push([y, r]);
						return true;
					}
					if (!visto.has(y)) {
						visto.add(y);
						camino.push([y, r]);
						if (ir(y)) return true;
						camino.pop();
					}
				}
				return false;
			};
			return ir(inicio) ? [nombreDe(inicio.p), ...camino.map(([y, r]) => `(${r}) ${nombreDe(y.p)}`)] : undefined;
		};
		for (const [a] of arriba.filter(([a, b]) => S.get(a)! <= S.get(b)!)) {
			const c = buscar(a);
			if (c && (ciclo.length === 0 || c.length < ciclo.length)) ciclo = c;
		}
		contradicciones.push(`${s}: ${ciclo.join(" > ")}`);
	}
	const porOrden = (a: Anio, b: Anio) => S.get(b)! - S.get(a)! || (SUBIR ? 0 : S0.get(b)! - S0.get(a)!) || b.gs - a.gs || b.gp - a.gp || a.p.pid - b.p.pid;
	// (30/12/2026 (4)) La votación del MVP y la del ZPOY, con la ventaja de cada
	// puesto: el orden de la temporada es parejo entre puestos (cada uno contra
	// los de su puesto) y así un lateral del campeón podía quedar segundo en el
	// MVP (1996, Raúl Cardozo); con la ventaja, los lugares 2 a 5 se reparten por
	// puesto como los MVP del usuario de 1931-1998 (suavizados: PG 34 %, F 28 %,
	// SF 11 %, arqueros y centrales 8 %, G y SG 4 %, laterales 2 %; sin ventaja
	// quedaban PG 17 %, F 16 %, SF 29 %, centrales 16 % y laterales 7 %).
	// VOTO_MVP_PUESTOS=no, sin ella.
	const conVentaja = med !== undefined && !SUBIR && process.env.VOTO_MVP_PUESTOS !== "no";
	const ventaja = (a: Anio) => (conVentaja ? (K_VOTO_MVP[a.pos] ?? 0) : 0);
	// (31/12/2026 (2)) El ZPOY de cada zona va arriba de los de su zona también
	// en la votación del MVP: con la ventaja de cada puesto podía quedar debajo
	// (1988: Rubén Paz, SF, ZPOY Metropolitano, detrás de Perazzo, Meza y
	// Fillol). Como en el orden de la temporada, con el menor cambio: él y los de
	// su zona que lo pasaban quedan en el promedio, él primero. (En la zona del
	// MVP no hace falta: el ZPOY es él.) Solo mira a los que pueden recibir
	// votos: los equipos ideales y los arqueros.
	const votoMvp = new Map<Anio, number>(todos.map((a) => [a, S.get(a)! + ventaja(a)]));
	const recibeVotos = (a: Anio) => enEquipo.has(a) || (a.pos === "C" && con(1 / 2)(a));
	const arribaDe = (w: Anio, son: (a: Anio) => boolean) => {
		const rivales = todos
			.filter((a) => a !== w && a !== ganadores.get("BDO") && recibeVotos(a) && son(a))
			.sort((a, b) => votoMvp.get(b)! - votoMvp.get(a)! || porOrden(a, b));
		let suma = votoMvp.get(w)!;
		let n = 0;
		while (n < rivales.length && votoMvp.get(rivales[n]!)! >= suma / (n + 1)) {
			suma += votoMvp.get(rivales[n]!)!;
			n += 1;
		}
		if (n > 0) {
			votoMvp.set(w, suma / (n + 1) + 0.001);
			rivales.slice(0, n).forEach((a, i) => votoMvp.set(a, suma / (n + 1) - 0.00001 * i));
		}
	};
	if (conVentaja && MVP_PRIMERO) {
		// (el Olimpia de Plata, primero: los ZPOY, después, mandan; si él mismo es el
		// ZPOY, ya va arriba de los suyos)
		const zpoy = new Set([...ganadores].filter(([k]) => k.startsWith("ZPOY|")).map(([, w]) => w));
		for (const y of s >= 1986 ? [s - 1, s] : [s]) {
			const o = OLIMPIA[String(y)];
			const w = o && todos.find((a) => nombreDe(a.p) === o[0] && abbrev.get(principal(a)) === o[1]);
			if (w && w !== ganadores.get("BDO") && !zpoy.has(w) && recibeVotos(w)) {
				// (sube sin bajar a nadie, como el MVP)
				const suyos = todos.filter((a) => a !== w && a !== ganadores.get("BDO") && recibeVotos(a) && principal(a) === principal(w));
				votoMvp.set(w, Math.max(votoMvp.get(w)!, ...suyos.map((a) => votoMvp.get(a)! + 0.001)));
			}
		}
		for (const [k, w] of ganadores) {
			if (k.startsWith("ZPOY|") && w !== ganadores.get("BDO")) {
				arribaDe(w, (a) => zonaDe(a) === Number(k.split("|")[1]));
			}
		}
	}
	const porVotoMvp = (a: Anio, b: Anio) => votoMvp.get(b)! - votoMvp.get(a)! || porOrden(a, b);
	// El ZPOY: el primero de cada zona en el orden (con la mitad de los
	// partidos; los destacados cuentan siempre); si no está cargado, propuesta
	const ordenZona = (cid: number) => {
		const cs = todos.filter((a) => zonaDe(a) === cid);
		const minimo = (a: Anio) => con(1 / 2)(a) || destacados.has(a);
		return [...cs.filter(minimo).sort(porVotoMvp), ...cs.filter((a) => !minimo(a)).sort(porVotoMvp)];
	};
	if (!SIN_ZPOY && confsDe(s).length >= 2) {
		// (los que pueden ser el mejor de su zona sin contradecir los otros
		// premios: nadie de su zona arriba de ellos en el orden, ni directo ni
		// por medio de otro; con ZPOY_LIBRES=ARCHIVO.json, para elegir el ZPOY
		// con la medida del MVP entre ellos)
		const encima = new Map<Anio, Anio[]>();
		for (const [a, b] of arriba) {
			if (!encima.has(b)) encima.set(b, []);
			encima.get(b)!.push(a);
		}
		// (el que lo tapa: el primero de su zona que queda arriba de él)
		const tapa = (x: Anio): Anio | undefined => {
			const visto = new Set<Anio>([x]);
			const cola = [x];
			while (cola.length > 0) {
				for (const a of encima.get(cola.shift()!) ?? []) {
					if (visto.has(a)) continue;
					if (zonaDe(a) === zonaDe(x) && a !== ganadores.get(`ZPOY|${zonaDe(x)}`)) return a;
					visto.add(a);
					cola.push(a);
				}
			}
			return undefined;
		};
		const libre = (x: Anio) => tapa(x) === undefined;
		for (const c of confsDe(s)) {
			const orden = ordenZona(c.cid);
			libresZpoy[`${s}|${c.cid}`] = todos.filter((a) => zonaDe(a) === c.cid && libre(a)).map((a) => a.p.pid);
			if (process.env.ZPOY_LIBRES) {
				tapadosZpoy[`${s}|${c.cid}`] = Object.fromEntries(
					todos.filter((a) => zonaDe(a) === c.cid && !libre(a) && con(1 / 2)(a)).map((a) => [a.p.pid, tapa(a)!.p.pid]),
				);
			}
			const premiosDe = (a: Anio) =>
				(a.p.awards ?? []).filter((w: any) => w.season === s && w.type === undefined && (w.numTeams !== undefined || (w.rank ?? 1) === 1)).map((w: any) => cortoInterno(w.shortName));
			detalleZpoy[`${s}|${c.cid}`] = orden.slice(0, 10).map((a) => ({
				pid: a.p.pid,
				nombre: nombreDe(a.p),
				nac: a.p.born?.year,
				club: abbrev.get(principal(a)),
				pos: a.pos,
				ovr: a.ovr,
				S: Math.round(S.get(a)! * 1000) / 1000,
				gp: a.gp,
				gs: a.gs,
				mitad: con(1 / 2)(a),
				premios: premiosDe(a),
				cargado: ganadores.get(`ZPOY|${c.cid}`) === a,
			}));
			if (!ganadores.has(`ZPOY|${c.cid}`) && orden[0]) {
				propuestasZpoy.push({ s, cid: c.cid, a: orden[0].p, tid: principal(orden[0]) });
			}
		}
	}
	let alguno = false;
	const lineas: string[] = [];
	for (const x of e.awards ?? []) {
		if (x.numTeams !== undefined || !Array.isArray(x.winner) || x.winner.length !== 1) {
			continue;
		}
		const sn = cortoInterno(x.shortName);
		// El FMVP, sin votación (desde la v3.7.3.5); en 2026, solo el ZPOY
		if (sn === "FMVP" || (s === ACTUAL && sn !== "ZPOY")) {
			continue;
		}
		const ganador = L.players.find((p: any) => p.pid === x.winner[0].pid);
		let orden: Lugar[] = [];
		let candidatos: Anio[];
		let datoDe: (a: Anio) => string | undefined = () => undefined;
		// (los ganadores y los de los equipos ideales y el All-Rookie cuentan
		// siempre, aunque no lleguen a los partidos mínimos: así el orden de la
		// temporada se respeta en todas las votaciones)
		// (en el ROY, los del All-Rookie: el SUB de pocos partidos no se cuela)
		const suyos = sn === "ROY" ? new Set<Anio>([...(equipos.get("All-Rookie") ?? []), ...(ganadores.has("ROY") ? [ganadores.get("ROY")!] : [])]) : destacados;
		const ordenar = (cs: Anio[], minimo0: (a: Anio) => boolean, cmp = porOvr) => {
			const minimo = (a: Anio) => minimo0(a) || suyos.has(a);
			return [...cs.filter(minimo).sort(cmp), ...cs.filter((a) => !minimo(a)).sort(cmp)];
		};
		const deLaRegla = (k: string) => (ORDEN_TRES[String(s)]?.[k] ?? []).map(([pid]) => deAnio.get(porPid.get(pid))).filter(Boolean) as Anio[];
		if (["ROY", "SUB", "MIP"].includes(sn) && ORDEN_TRES[String(s)]?.[sn] && deLaRegla(sn)[0]?.p !== ganador) {
			const quien = deLaRegla(sn)[0];
			fueraDeRegla.push(`${s} ${sn}: ${nombreDe(ganador)} (por la regla, ${quien ? nombreDe(quien.p) : "nadie"})`);
		}
		switch (sn) {
			case "BDO":
				// (las menciones, de los equipos ideales y los arqueros: el que no
				// entró a ningún equipo no queda entre los cinco del año)
				orden = ordenar(todos.filter((a) => enEquipo.has(a) || (a.pos === "C" && con(1 / 2)(a))), con(1 / 2), porVotoMvp);
				break;
			case "DPOY":
				orden = ordenar(todos.filter((a) => DEFENSIVOS.has(a.pos) && (enEquipo.has(a) || (a.pos === "C" && con(1 / 2)(a)))), con(1 / 2), porOrden);
				break;
			case "ZPOY":
				orden = ordenZona(x.group?.cid);
				break;
			case "Golden Glove":
				orden = ordenar(todos.filter((a) => a.pos === "C"), con(1 / 2), porOrden);
				break;
			case "Golden Boot": {
				const gs = goles.get(s) ?? new Map();
				orden = todos.filter((a) => (gs.get(a.p) ?? 0) > 0).sort((a, b) => gs.get(b.p)! - gs.get(a.p)! || a.gp - b.gp || porOvr(a, b));
				datoDe = (a) => `${gs.get(a.p) ?? 0} goles`;
				break;
			}
			case "Playmaker Award":
				orden = todos.filter((a) => a.ast > 0).sort((a, b) => b.ast - a.ast || porOvr(a, b));
				datoDe = (a) => `${a.ast} asist.`;
				break;
			case "ROY":
				candidatos = todos.filter(debuta);
				orden = ordenar(candidatos, con(1 / 3), porOrden);
				if (ORDEN_TRES[String(s)]?.ROY) {
					// (los otros cuatro del All-Rookie primero, en el orden de la regla)
					const o = deLaRegla("ROY");
					const ar = new Set(equipos.get("All-Rookie") ?? []);
					orden = [...o.filter((a) => ar.has(a)), ...orden.filter((a) => ar.has(a) && !o.includes(a)), ...o.filter((a) => !ar.has(a))];
				}
				break;
			case "SUB":
				candidatos = todos.filter((a) => deRotacion(a) && !enEquipo.has(a));
				orden = ORDEN_TRES[String(s)]?.SUB ? deLaRegla("SUB") : ordenar(candidatos, con(1 / 6), porOrden);
				datoDe = (a) => `${a.gs} de titular en ${a.gp} PJ`;
				break;
			case "MIP": {
				// (desde el 26/12/2026, contra el promedio de sus últimas temporadas,
				// hasta 3; el usuario: "el Most Improved evalúa 'las últimas
				// temporadas' y no solo 'la última'")
				const antes = (a: Anio) => {
					const prev = (a.p.ratings ?? []).filter((r: any) => r.season < s && porTemporada.get(r.season)?.has(a.p)).slice(-3);
					return prev.length ? Math.round(10 * (a.ovr - prev.reduce((t: number, r: any) => t + r.ovr, 0) / prev.length)) / 10 : undefined;
				};
				candidatos = todos.filter((a) => con(1 / 3)(a) && (antes(a) ?? 0) > 0 && (!eleg || eleg.MIP.has(a.p.pid)));
				// (desde el 31/12/2026 (2), el orden de premios-elegibles.py: el que más
				// mejoró contra sus últimas temporadas)
				orden = ORDEN_TRES[String(s)]?.MIP ? deLaRegla("MIP") : candidatos.sort((a, b) => antes(b)! - antes(a)! || porOvr(a, b));
				// (la mejora de la regla, la misma que ordena)
				const mejoraDe = new Map((ORDEN_TRES[String(s)]?.MIP ?? []).map(([pid, m]) => [pid, m]));
				datoDe = (a) => {
					const m = mejoraDe.get(a.p.pid) ?? antes(a);
					return m !== undefined ? `${m > 0 ? "+" : ""}${m}` : undefined;
				};
				break;
			}
			case "FMVP": {
				const serie = (L.playoffSeries ?? []).find((ps: any) => ps.season === s)?.series?.at(-1)?.[0];
				if (!serie) {
					faltan.push(`${s} FMVP: sin final en el archivo`);
					continue;
				}
				const campeon = serie.home.won > serie.away.won ? serie.home.tid : serie.away.tid;
				const finalistas = [serie.home.tid, serie.away.tid];
				const filas = L.players.flatMap((p: any) =>
					(p.stats ?? [])
						.filter((r: any) => r.season === s && r.playoffs && finalistas.includes(r.tid) && r.gp > 0)
						.map((r: any) => ({ p, r, v: cuentaFmvp(r, (p.ratings ?? []).find((q: any) => q.season === s)?.pos ?? p.pos, r.tid === campeon) })),
				);
				filas.sort((a: any, b: any) => b.v - a.v || a.p.pid - b.p.pid);
				const ppg = new Map<any, string>(filas.map((f: any) => [f.p, `${(f.r.pts / f.r.gp).toFixed(1)} pts/p en ${f.r.gp} PJ`]));
				orden = filas.map((f: any) => ({ ...(deAnio.get(f.p) ?? { p: f.p, ovr: (f.p.ratings ?? []).find((q: any) => q.season === s)?.ovr ?? 0 }), tid: f.r.tid }) as any);
				datoDe = (a) => ppg.get(a.p);
				break;
			}
			default: {
				const ps = PUESTOS(sn, s);
				if (!ps) {
					faltan.push(`${s} ${sn}: premio sin medida`);
					continue;
				}
				orden = ordenar(
					todos.filter((a) => ps.pos.includes(a.pos)),
					con(1 / 2),
					porOrden,
				);
			}
		}
		// Los cuatro que siguen, con la variedad de clubes
		const tope = SIN_TOPE.has(sn) ? Infinity : TOPE_CLUB(sn);
		const porClub = new Map<number, number>([[x.winner[0].tid, 1]]);
		const lugares: Lugar[] = [];
		const afuera: Lugar[] = [];
		for (const a of orden) {
			if (lugares.length >= LUGARES - 1) {
				break;
			}
			if (a.p === ganador) {
				continue;
			}
			// (en el ZPOY, el club de su zona: el de más partidos)
			const club = x.group ? principal(a) : a.tid;
			const n = porClub.get(club) ?? 0;
			if (n >= tope) {
				afuera.push(a);
				continue;
			}
			porClub.set(club, n + 1);
			lugares.push(a);
		}
		// Los que fija el usuario (premios/lugares-usuario.json, desde el 30/12/2026
		// (4)): mandan sobre el orden de la temporada
		// (31/12/2026) en ese archivo el Balón de Oro va como "MVP" (o "BDO"); una
		// clave que no es de ningún premio del año frena el armado (abajo)
		const claves = x.group ? [`${sn} ${nombreZona(s, x.group.cid)}`] : sn === "BDO" ? ["MVP", "BDO"] : [sn];
		const clave = claves.find((c) => LUGARES_USUARIO?.[String(s)]?.[c]);
		const fijos = (clave === undefined ? undefined : LUGARES_USUARIO![String(s)]![clave]) as { nombre: string; club?: string }[] | undefined;
		if (clave !== undefined) {
			clavesUsadas.add(`${s} ${clave}`);
		}
		if (fijos) {
			const tidDe = new Map<string, number>([...abbrev].map(([t, ab]) => [ab as string, t as number]));
			const quienEs = (g: { nombre: string; club?: string }) => {
				const cs = todos.filter((a) => norm(nombreDe(a.p)) === norm(g.nombre) && (!g.club || a.porTid.has(tidDe.get(g.club) ?? -99)));
				if (cs.length !== 1) {
					throw new Error(`premios/lugares-usuario.json, ${s} ${sn}: ${cs.length === 0 ? "no encuentro a" : "hay dos"} ${g.nombre} (${g.club ?? "sin club"})`);
				}
				return cs[0]!;
			};
			const [primero, ...resto] = fijos.map(quienEs);
			if (primero!.p !== ganador) {
				throw new Error(`premios/lugares-usuario.json, ${s} ${sn}: el primero (${nombreDe(primero!.p)}) no es el ganador (${nombreDe(ganador)})`);
			}
			lugares.splice(0, lugares.length, ...resto);
			afuera.splice(0, afuera.length);
			fijados.push(`${s} ${x.group ? `${sn} ${nombreZona(s, x.group.cid)}` : sn}`);
		}
		afueraPorClub += afuera.length;
		premiosConCambio += afuera.length > 0 ? 1 : 0;
		if (lugares.length < LUGARES - 1) {
			cortos.push(`${s} ${sn}: ${lugares.length + 1} lugares`);
		}
		const index = GALA.findIndex((a) => a.shortName === x.shortName);
		lugares.forEach((a, i) => {
			x.winner.push({ pid: a.p.pid, tid: x.group ? principal(a) : a.tid });
			a.p.awards ??= [];
			a.p.awards.push({ season: s, name: x.name, shortName: x.shortName, index, rank: i + 2, ...(x.actAs ? { actAs: x.actAs } : {}), ...(x.group ? { group: x.group } : {}) });
			agregados += 1;
		});
		alguno ||= lugares.length > 0;
		// El renglón del informe
		const ovrDe = (p: any) => (p.ratings ?? []).find((r: any) => r.season === s)?.ovr;
		const quien = (a: { p: any; tid: number }) => {
			const anio = deAnio.get(a.p);
			const dato = anio ? datoDe(anio) : undefined;
			return `${nombreDe(a.p)} (${abbrev.get(a.tid)}, ${ovrDe(a.p) ?? "?"}${dato ? `; ${dato}` : ""})`;
		};
		lineas.push(
			`- **${x.group ? `${etiqueta(sn)} ${nombreZona(s, x.group.cid)}` : etiqueta(sn)}**: ${quien({ p: ganador, tid: x.winner[0].tid })} · ${lugares.map((a, i) => `${i + 2}. ${quien(x.group ? { p: a.p, tid: principal(a) } : a)}`).join(" · ")}` +
				(afuera.length ? ` — *afuera por club: ${afuera.map(quien).join(", ")}*` : ""),
		);
	}
	temporadasConLugares += alguno ? 1 : 0;
	if (lineas.length) {
		informe.push(`## ${s}`, "", ...lineas, "");
	}
}
for (const p of L.players) {
	// (por temporada, sin mover los de antes: los lugares quedan al final de su año)
	p.awards?.sort((a: any, b: any) => a.season - b.season);
}
if (fueraDeRegla.length > 0) {
	throw new Error(`ROY, SUB o MIP que no son los de la regla única (volver a pasar la lista de premios-elegibles.py --lista):\n${fueraDeRegla.join("\n")}`);
}
// (25/12/2026) LUGARES_TOLERANTE=si: avisa en lugar de frenar (para medir los
// premios de antes de la revisión de coherencia; el orden de esos años queda
// con el último ascenso)
if (process.env.LUGARES_TOLERANTE === "si" && faltan.length + contradicciones.length > 0) {
	console.log(`AVISO, lugares de los premios:\n${[...faltan, ...contradicciones.map((c) => `orden imposible ${c}`)].join("\n")}`);
} else if (faltan.length > 0 || contradicciones.length > 0) {
	throw new Error(`Lugares de los premios:\n${[...faltan, ...contradicciones.map((c) => `orden imposible (dos premios se contradicen) ${c}`)].join("\n")}`);
}
writeFileSync(salida, JSON.stringify(L));
const resumen = `Lugares 2 a ${LUGARES} de los premios individuales 1931-${HASTA}${ACTUAL ? ` y del ZPOY de ${ACTUAL}` : ""}: ${agregados} en ${temporadasConLugares} temporadas (un solo orden por temporada desde el 25/12/2026)${cortos.length ? `; con menos de ${LUGARES} candidatos: ${cortos.join(", ")}` : ""}; variedad de clubes: ${afueraPorClub} quedaron afuera por club en ${premiosConCambio} premios; ${sinJugador} filas con goles de las tandas sin su jugador en el archivo (los en pausa y los homónimos sin forma de separarlos)`;
console.log(resumen);
if (process.env.ORDEN_SALIDA) {
	writeFileSync(process.env.ORDEN_SALIDA, JSON.stringify(ordenSalida));
}
const clavesSinUsar = Object.entries(LUGARES_USUARIO ?? {}).flatMap(([s, v]) => Object.keys(v).map((k) => `${s} ${k}`)).filter((k) => !clavesUsadas.has(k));
if (clavesSinUsar.length > 0 && ACTUAL !== undefined) {
	throw new Error(`premios/lugares-usuario.json: votaciones que no son de ningún premio de ese año: ${clavesSinUsar.join(", ")}`);
}
if (fijados.length > 0) {
	console.log(`Votaciones que fija el usuario (premios/lugares-usuario.json): ${fijados.join(", ")}`);
}
if (vueltasTotal.length > 0) {
	const peor = vueltasTotal.reduce((m, v) => (v[1] > m[1] ? v : m));
	console.log(`Orden de cada temporada con las reglas: ${process.env.LUGARES_METODO === "subir" ? "subiendo al de abajo (como antes del 30/12/2026 (4))" : "el más cercano a la medida"}; hasta ${peor[1]} vueltas (${peor[0]})`);
}
// El ZPOY sin cargar (desde el 30/12/2026): la propuesta, para premios-lista.ts
if (propuestasZpoy.length > 0) {
	const conNac = (p: any) => ((porNombre.get(norm(nombreDe(p))) ?? []).length > 1 ? ` (${p.born.year})` : "");
	const lineasZ: string[] = [
		"(Propuesta de ZPOY de premios-lugares.ts: el primero de cada zona en el orden de la temporada, el mismo de todas las votaciones, con la mitad de los partidos; los de los equipos ideales y los premiados cuentan siempre. La zona, la de su club de más partidos ese año.)",
	];
	let anio = 0;
	for (const z of propuestasZpoy.sort((a, b) => a.s - b.s || a.cid - b.cid)) {
		if (z.s !== anio) {
			lineasZ.push(`PREMIOS ${z.s}`);
			anio = z.s;
		}
		lineasZ.push(`ZPOY ${nombreZona(z.s, z.cid)}: ${nombreDe(z.a)}${conNac(z.a)} (${abbrev.get(z.tid)})`);
	}
	if (process.env.ZPOY_PROPUESTA) {
		writeFileSync(process.env.ZPOY_PROPUESTA, `${lineasZ.join("\n")}\n`);
	}
	console.log(`ZPOY sin cargar: ${propuestasZpoy.length} (${[...new Set(propuestasZpoy.map((z) => z.s))].length} temporadas)${process.env.ZPOY_PROPUESTA ? `; propuesta en ${process.env.ZPOY_PROPUESTA}` : " (ZPOY_PROPUESTA=LISTA.txt la escribe)"}`);
}
if (process.env.ZPOY_LIBRES) {
	writeFileSync(process.env.ZPOY_LIBRES, JSON.stringify({ libres: libresZpoy, tapados: tapadosZpoy }));
}
if (process.env.ZPOY_DETALLE) {
	writeFileSync(process.env.ZPOY_DETALLE, JSON.stringify(detalleZpoy));
}
// El informe (con un tercer argumento): cada premio, el ganador (el de la
// lista del usuario) y los cuatro que le siguen
if (informeArchivo) {
	const md = [
		`# Premios individuales 1931-${HASTA}: ganadores y menciones (lugares 2 a 5)`,
		"",
		`Archivo: ${entrada.split("/").at(-1)}. El primero de cada renglón es el ganador, el de tu lista (premios/a-mano.json); después, del 2.º al 5.º, las menciones que puse yo: desde el 25/12/2026, del orden de la temporada (OVR del año y titularidades, con cada ganador primero en su premio y los de los equipos ideales arriba de los que no entraron), así el que va arriba de otro en una votación va arriba en todas. Entre paréntesis: club, OVR del año y, en algunos premios, el dato con el que se ordena.`,
		"",
		"Cómo se ordenan las menciones:",
		"",
		...Object.entries(MEDIDA).map(([k, v]) => `- ${etiqueta(k)}: ${v}.`),
		"- STR, WNG, N10, MID, FB y CB: el orden de la temporada, los de ese puesto.",
		"- El orden de la temporada: OVR del año y titularidades, con cada ganador primero en su premio y los de cada equipo ideal arriba de los de su línea que no entraron; el que va arriba de otro en una votación va arriba en todas.",
		"- Con la mitad de los partidos del año como mínimo (ROY y MIP, un tercio, como el All-Rookie; SUB, un sexto); si no alcanzan, siguen los demás.",
		"",
		`Variedad de clubes: entre los cinco de cada premio, como mucho 2 del mismo club (FMVP: 3, porque salen de los dos finalistas). Golden Boot y Playmaker, sin tope: van por goles y asistencias. "Afuera por club": los que entraban por la medida y dejaron el lugar al siguiente de otro club. En total, ${afueraPorClub} afuera en ${premiosConCambio} premios.`,
		"",
		...informe,
	];
	writeFileSync(informeArchivo, md.join("\n"));
	console.log(`Informe: ${informeArchivo}`);
}
