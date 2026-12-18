// Puntos "de base" de una temporada (los que no salen de los goles), desde la
// v3.5.14.
//
// El usuario, 06/12, con la carrera de Amadeo Carrizo: "en solo una de sus
// veintitrés temporadas Carrizo no tiene 2.7 PPG". Hasta la v3.5.13 cada
// partido sumaba la base fija de su puesto (escala.json, basePorPartido: 2,7
// el arquero), así que el que no hace goles tenía siempre el mismo promedio.
// En el motor no es así (37.007 temporadas de las 4 ligas simuladas,
// motor-temporadas.json.gz; arqueros de 25 partidos o más: de 0,7 a 4,2 entre
// el 5 % y el 95 %, desvío 39 % del promedio), y lo que más pesa es:
// - el OVR: +20 % por cada desvío de OVR de su puesto (regresión del motor,
//   arqueros: 0,199 en logaritmo);
// - ser titular: el que entra desde el banco hace un 36 % menos por partido
//   (0,445 en logaritmo);
// - lo propio del jugador (estable en su carrera) y lo de cada año: el resto
//   del desvío del motor (0,38 en logaritmo, menos el azar de los partidos),
//   repartido en 0,2 del jugador y 0,29 de la temporada.
// Y después, el azar de los partidos: los puntos salen de a 2, como canastas
// al azar (Poisson) con ese promedio. Con semilla fija por jugador y temporada:
// armar dos veces da lo mismo. El promedio de un titular típico queda en la
// base de su puesto, como antes.
import { readFileSync } from "node:fs";

const dir = new URL("../../../data/argentina/", import.meta.url);
const BASE_ESCALA: Record<string, number> = JSON.parse(readFileSync(new URL("conversion/escala.json", dir), "utf8")).jugadores.basePorPartido;
// Defensores y volantes de marca (desde el 12/12/2026, después de la
// v3.7.3.1; el usuario: "Los defensores centrales quedan con menos PPG que los
// arqueros a pesar de que los arqueros tienen 0 goles por partido... hay algo
// errado en la lógica comparativa"). La base de cada puesto es lo que el motor
// le da de puntos por partido menos lo que valen sus goles típicos de 2026
// (calibrar.py); con 54 puntos por gol, a los centrales (1,29) y a los
// laterales (1,50) les quedaba menos que al arquero (2,70), que no hace goles.
// Ahora la base de un central, un lateral o un pivote es la del arquero (o la
// suya, si es más) y un 10 % más (el usuario: "aumentá levemente los minutos,
// goles y asistencias"): sin goles, suma un poco más que el arquero, y los
// goles van encima. Desde el mismo día, también los mediocentros (SG; el
// usuario: "Dales el mismo empujón a los mediocentros"): con los demás
// arriba, quedaban últimos (11 de los 30 peores en VORP). Los demás puestos,
// como antes.
export const DEFENSIVOS = new Set(["FC", "PF", "GF", "G", "SG"]);
export const SUBA_BASE_DEFENSIVOS = 1.1;
const BASE: Record<string, number> = Object.fromEntries(
	Object.entries(BASE_ESCALA).map(([pos, b]) => [pos, DEFENSIVOS.has(pos) ? Math.max(b, BASE_ESCALA.C!) * SUBA_BASE_DEFENSIVOS : b]),
);

const BETA_OVR = 0.199;
const BETA_TITULAR = 0.445;
const SIGMA_JUGADOR = 0.2;
const SIGMA_TEMPORADA = 0.29;

// Azar con semilla: FNV-1a del texto y mulberry32 (como escala.ts)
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
const normalEstandar = (r: () => number) => {
	const u = Math.max(r(), 1e-12);
	return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * r());
};
const poisson = (r: () => number, lambda: number) => {
	if (lambda <= 0) {
		return 0;
	}
	const u = r();
	let p = Math.exp(-lambda);
	let F = p;
	let k = 0;
	while (u > F && k < 1000) {
		k += 1;
		p *= lambda / k;
		F += p;
	}
	return k;
};

// OVR de referencia de cada puesto: las temporadas de 15 partidos o más de
// los históricos de las tandas 1 a 3, con el OVR de la tanda. Desde la
// v3.8.0, fija (conversion/puntos-base-referencia.json, la de las tandas de
// la v3.7.4.2): con las temporadas de El Gráfico (1990-1997) la media de cada
// puesto se corría unas centésimas y cambiaban los puntos de base de casi
// todos los retirados de 1931-1989. Así, sumar temporadas o retocar el OVR de
// uno no mueve a los demás. Hasta la v3.7.4.2 se calculaba con las tandas de
// cada armado (con REFERENCIA_PUNTOS=tandas, como antes).
let referencia: Map<string, { media: number; desvio: number }> | undefined;
const ovrReferencia = (pos: string) => {
	if (!referencia && process.env.REFERENCIA_PUNTOS !== "tandas") {
		const fija = JSON.parse(readFileSync(new URL("conversion/puntos-base-referencia.json", dir), "utf8")).puestos as Record<string, { media: number; desvio: number }>;
		referencia = new Map(Object.entries(fija).map(([p, v]) => [p, { media: v.media, desvio: v.desvio }]));
	}
	if (!referencia) {
		const xs = new Map<string, number[]>();
		for (const k of [1, 2, 3]) {
			const t = JSON.parse(readFileSync(new URL(`historicos/tanda-${k}.json`, dir), "utf8"));
			for (const e of t.jugadores) {
				const pj = new Map<number, number>();
				for (const f of e.carrera) {
					pj.set(f.temporada, (pj.get(f.temporada) ?? 0) + f.pj);
				}
				for (const s of e.temporadas ?? []) {
					if ((pj.get(s.temporada) ?? 0) >= 15) {
						xs.set(e.pos, [...(xs.get(e.pos) ?? []), s.ovr]);
					}
				}
			}
		}
		referencia = new Map();
		for (const [p, v] of xs) {
			const media = v.reduce((a, b) => a + b, 0) / v.length;
			const desvio = Math.sqrt(v.reduce((a, b) => a + (b - media) ** 2, 0) / v.length) || 1;
			referencia.set(p, { media, desvio });
		}
	}
	return referencia.get(pos) ?? { media: 55, desvio: 10 };
};

// Puntos de base de una temporada: gp partidos (escala del motor), proporción
// de titularidades, OVR de esa temporada
export const puntosBase = (pos: string, x: { gp: number; titularidad: number; ovr: number }, semillaJugador: string, semillaTemporada: string) => {
	const B = BASE[pos];
	if (B === undefined) {
		throw new Error(`Puesto sin base: ${pos}`);
	}
	const ref = ovrReferencia(pos);
	const z = Math.min(Math.max((x.ovr - ref.media) / ref.desvio, -3), 3);
	const zj = normalEstandar(azar(`${semillaJugador}|base`));
	const r = azar(`${semillaTemporada}|base`);
	const zt = normalEstandar(r);
	const varianza = BETA_OVR ** 2 + SIGMA_JUGADOR ** 2 + SIGMA_TEMPORADA ** 2;
	const factor = Math.exp(
		BETA_OVR * z + BETA_TITULAR * (Math.min(Math.max(x.titularidad, 0), 1) - 1) + SIGMA_JUGADOR * zj + SIGMA_TEMPORADA * zt - varianza / 2,
	);
	return 2 * poisson(r, (x.gp * B * factor) / 2);
};
