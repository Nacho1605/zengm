// Conversión de goles a puntos del motor (fase 3; desde la v2.35). Lee
// data/argentina/conversion/escala.json (la escribe calibrar.py, con los
// criterios explicados ahí). La usan cara-a-cara.ts (los partidos de
// 1932-1966), titulos.ts (las finales) y libres.ts (las carreras de los
// retirados). Todo el azar es con semilla fija: armar dos veces da el mismo
// archivo.
import { readFileSync } from "node:fs";

const escala = JSON.parse(readFileSync(new URL("../../../data/argentina/conversion/escala.json", import.meta.url), "utf8"));
const P = escala.partidos;
const J = escala.jugadores;

// Partidos reales (13/12/2026; el usuario: "¿Es posible hacer que cada
// temporada tenga los resultados y partidos exactos y que no estén ajustados a
// 43 partidos por año? ¿Podríamos hacer esto sin modificar sustantivamente la
// lista de goleadores y tratando de mantener un techo razonable de PPG tanto
// en temporada regular como en playoffs?"; a prueba con cuatro borradores, y
// después: "Sigamos con gol -15% y techo 45"). Desde entonces, por defecto:
// - partidos reales: los de los anuarios, sin ×43/34 ni el tope de 43 del año
//   (los goles ya no bajan: el tope era lo que los recortaba); historicos.ts
//   saca de la temporada regular las eliminatorias, finales y desempates
//   (historicos/fuera-de-tabla.json);
// - el gol, un 15 % menos (×0,85; también en los playoffs);
// - techo suave de los puntos por partido de una temporada (y de una fila de
//   playoffs): lo que pasa de 45 cuenta la mitad.
// Con variables, otra cosa: PARTIDOS=43 (×43/34 con tope de 43, como hasta el
// borrador v.3.7.3.2.2), GOL=N (el gol ×N; 1 = sin rebaja), TECHO_PPG=N (el
// techo desde N; "no" = sin techo). PARTIDOS=43 GOL=1 TECHO_PPG=no arma como
// el borrador v.3.7.3.2.2.
const PARTIDOS = process.env.PARTIDOS ?? "reales";
if (PARTIDOS !== "reales" && PARTIDOS !== "43") {
	throw new Error(`PARTIDOS=${PARTIDOS}: vale "reales" o "43"`);
}
const REALES = PARTIDOS === "reales";
const FACTOR_PARTIDOS: number = REALES ? 1 : J.factorPartidos;
const MAX_PARTIDOS: number = REALES ? Infinity : J.maxPartidosTemporada;
const GOL = process.env.GOL === undefined ? 0.85 : Number(process.env.GOL);
const TECHO = process.env.TECHO_PPG === "no" ? undefined : process.env.TECHO_PPG === undefined ? 45 : Number(process.env.TECHO_PPG);
if (!(GOL > 0) || (TECHO !== undefined && !(TECHO > 0))) {
	throw new Error(`GOL=${process.env.GOL} o TECHO_PPG=${process.env.TECHO_PPG}: tienen que ser números positivos (TECHO_PPG=no, sin techo)`);
}
export const PUNTOS_POR_GOL: number = J.puntosPorGol * GOL;
export const CONFIG_PARTIDOS = { reales: REALES, gol: GOL, techo: TECHO };
// Los puntos de una temporada (o de una fila de playoffs) con el techo suave
export const techoPPG = (pts: number, gp: number) => {
	if (TECHO === undefined || !(gp > 0) || pts / gp <= TECHO) {
		return pts;
	}
	return Math.round(gp * (TECHO + (pts / gp - TECHO) / 2));
};

// Azar con semilla: FNV-1a del texto y mulberry32
const azar = (texto: string) => {
	let h = 0x811c9dc5;
	for (let i = 0; i < texto.length; i++) {
		h ^= texto.charCodeAt(i);
		h = Math.imul(h, 0x01000193) >>> 0;
	}
	let a = h || 1;
	return () => {
		a = (a + 0x6d2b79f5) >>> 0;
		let t = a;
		t = Math.imul(t ^ (t >>> 15), t | 1);
		t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
		return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	};
};

// Valor del motor en la proporción u (0 a 1) de sus partidos
const cuantil = (tabla: number[], u: number) => {
	const i = u * (tabla.length - 1);
	const a = Math.floor(i);
	const b = Math.min(a + 1, tabla.length - 1);
	return tabla[a]! + (tabla[b]! - tabla[a]!) * (i - a);
};

// Franja del fútbol: entre qué proporciones de partidos cae el valor x
const franja = (cuentas: number[], x: number, desde = 0) => {
	const n = cuentas.slice(desde).reduce((s, c) => s + c, 0);
	const k = Math.min(x, cuentas.length - 1);
	let lo = 0;
	for (let i = desde; i < k; i++) {
		lo += cuentas[i]!;
	}
	return [lo / n, (lo + cuentas[k]!) / n] as const;
};

// Un partido de fútbol en puntos del motor. "ganador" (opcional, "L" o "V"):
// el resultado oficial cuando no es el de la cancha (partido dado por ganado);
// entonces cuenta como una victoria por un gol con los goles de la cancha.
export const partidoEnPuntos = (gl: number, gv: number, semilla: string, ganador?: "L" | "V"): [number, number] => {
	const r = azar(semilla);
	let gana: "L" | "V" | "E" = gl > gv ? "L" : gv > gl ? "V" : "E";
	let dif = Math.abs(gl - gv);
	if (ganador && ganador !== gana) {
		gana = ganador;
		dif = 1;
	}
	const [t0, t1] = franja(P.futbolTotales, gl + gv);
	let total = Math.round(cuantil(P.motorTotales, t0 + r() * (t1 - t0)));
	let margen = 0;
	if (gana === "E") {
		total -= total % 2;
	} else {
		const [d0, d1] = franja(P.futbolDiferencias, dif, 1);
		margen = Math.max(1, Math.round(cuantil(P.motorDiferencias, d0 + r() * (d1 - d0))));
		if ((total - margen) % 2 !== 0) {
			total += 1;
		}
		margen = Math.min(margen, total - 2);
	}
	const alto = (total + margen) / 2;
	const bajo = (total - margen) / 2;
	return gana === "V" ? [bajo, alto] : [alto, bajo];
};

// Peso de un gol según la división ("1.ª" o sin dato, completo; el ascenso,
// menos)
export const golesPorDivision = (division?: string) => {
	if (!division) {
		return 1;
	}
	const v = J.golesPorDivision[division];
	if (v === undefined) {
		throw new Error(`División sin peso en la escala: ${division}`);
	}
	return v;
};

// Una temporada de un jugador (fútbol) en la escala del motor: partidos y
// titularidades (×43/34, hasta 43), minutos (los de un titular del motor, en
// proporción a sus minutos por partido), puntos (cada gol vale K, más una base
// por partido según el puesto) y asistencias (como en el motor, por puesto).
// Desde la v3.0, libres.ts no le pasa las asistencias: van por ranking
// (carrera.ts, asistenciasEnMotor), y el resto de la temporada sale de
// completarTemporada. Desde la v3.4, si los partidos llegan al tope (más de 34
// en el año: los de dos campeonatos, como 1967-1985), los goles bajan en la
// misma proporción, así el promedio por partido es el real (Héctor Scotta
// 1975, 60 goles en 57 partidos: daba 77,6 puntos por partido, más que Erico;
// las asistencias de libres.ts ya iban por partido)
// Desde la v3.5.14: "goles" pueden ser los efectivos (goles-efectivos.ts, con
// decimales) y "base", los puntos de base de la temporada (puntos-base.ts, con
// el OVR, la titularidad y azar); sin "base", la de siempre (fija por puesto)
export const temporadaEnMotor = (
	pos: string,
	x: { pj: number; gs?: number; min?: number; goles?: number | null; asist?: number | null; base?: number; tope?: number },
) => {
	const g = pos;
	if (!(g in J.basePorPartido)) {
		throw new Error(`Puesto sin escala: ${pos}`);
	}
	const sinTope = x.pj * FACTOR_PARTIDOS;
	// "tope": los partidos que le tocan a esta fila del tope del año, si jugó
	// en dos o más clubes (repartoTopeAnual, abajo)
	const tope = x.tope ?? MAX_PARTIDOS;
	const gp = Math.min(Math.round(sinTope), tope);
	// Desde la v3.5.14, los goles se reparten en los partidos del motor que
	// quedan (gp / sinTope, también sin llegar al tope): con 1 partido real
	// (1,26 → 1) el gol valía un 26 % más por partido, y con 2 (2,53 → 3), menos
	const proporcion = x.base === undefined ? (Math.round(sinTope) > tope ? gp / sinTope : 1) : sinTope > 0 ? gp / sinTope : 1;
	const minPorPJ = x.min !== undefined && x.pj > 0 ? x.min / x.pj : J.minutosPorPJFutbol[g];
	const fila: Record<string, number> = {
		gp,
		min: Math.round(gp * J.minutosTitular[g] * Math.min(minPorPJ, 90) / 90),
		pts: Math.round(PUNTOS_POR_GOL * (x.goles ?? 0) * proporcion + (x.base ?? J.basePorPartido[g] * gp)),
	};
	if (x.gs !== undefined) {
		fila.gs = Math.min(Math.round((x.gs * gp) / Math.max(x.pj, 1)), gp);
	}
	if (x.asist !== undefined && x.asist !== null) {
		const a = J.asistencias[g];
		fila.ast = Math.round(Math.max(a.pisoPorPartido * gp, a.porAsistencia * x.asist + a.base * gp));
	}
	return fila;
};

// Tope de partidos del año entero (desde el 10/12/2026; el usuario: "Aplica el
// tope de 43 para el año entero"): el que jugó en dos o más clubes el mismo año
// (1967-1985: el Metropolitano en uno y el Nacional en otro; Luque 1975, Unión
// 34 partidos y River 20, daba 43 + 25 = 68) no pasa de 43 sumando sus clubes.
// Si la suma pasa, los 43 se reparten según los partidos reales de cada club
// (al mayor resto, al menos 1 a cada uno) y cada fila los usa como su tope:
// los goles bajan en la misma proporción, como en el que jugó todo el año en un
// club. Devuelve el tope de cada fila (undefined: sin cambios)
export const repartoTopeAnual = (pjs: number[]): (number | undefined)[] => {
	const max = MAX_PARTIDOS;
	const con = pjs.map((pj) => Math.min(Math.round(pj * FACTOR_PARTIDOS), max));
	if (pjs.filter((pj) => pj > 0).length < 2 || con.reduce((a, b) => a + b, 0) <= max) {
		return pjs.map(() => undefined);
	}
	const total = pjs.reduce((a, b) => a + b, 0);
	const partes = pjs.map((pj) => (pj * max) / total);
	const tope = partes.map((x, i) => (pjs[i]! > 0 ? Math.max(1, Math.floor(x)) : 0));
	let resto = max - tope.reduce((a, b) => a + b, 0);
	const orden = partes.map((x, i) => i).filter((i) => pjs[i]! > 0).sort((a, b) => partes[b]! - Math.floor(partes[b]!) - (partes[a]! - Math.floor(partes[a]!)) || a - b);
	for (let k = 0; resto > 0; k = (k + 1) % orden.length) {
		tope[orden[k]!]! += 1;
		resto -= 1;
	}
	return tope;
};
