// Asistencias de los históricos de los anuarios (desde la v3.5.6). Pedido del
// usuario (06/12/2026), con la planilla de pases de gol 1932-1966: "1. Armalas
// con los pases de gol reales ... 3. Para el período 1967-1989 se hará un
// análisis de asistencias por posición en conjunto con el ya realizado
// análisis de goles por partido y se adjuntarán para esos jugadores
// estadísticas inventadas estimadas".
//
// - 1932-1966: los pases de gol reales (historicos/pases-de-gol-1932-1966.json).
//   Por partido, con los de menos de 15 partidos acercados al promedio de su
//   puesto ese año (como si sumaran hasta 5 partidos promedio: 5 con ninguno,
//   nada desde 15; así el orden de los titulares es el de sus pases). La cobertura del anuario
//   cambia de un año a otro (43 a 65 % de los goles), así que cada año se
//   mide contra su propio promedio: las asistencias por partido en el motor son
//   los pases por partido del jugador, divididos por el promedio de los de
//   campo de ese año y multiplicados por el promedio de los de campo del motor
//   (motorCampo). Así se respeta la proporción entre jugadores (el que más
//   pases dio queda arriba también en el total) y no pesa el puesto: en esos
//   años los pases de gol los daban sobre todo los punteros y los insiders.
//   Arriba del 75 % del récord del motor (13,3 por partido) se frena de a
//   poco, sin pasarlo (el orden no cambia).
// - 1967-1989 (sin pases en los anuarios): estimadas. Con 1932-1966 se ajusta,
//   por puesto, cuánto asiste un jugador según cuántos goles hace (los dos
//   relativos al promedio de su temporada): asistencias = a + b × goles, más un
//   desvío al azar (semilla fija) del tamaño del que tienen los datos reales,
//   y la misma escala.
// - Los arqueros no pasan por acá (quedan con las de carrera.ts).
import { readFileSync } from "node:fs";
import { motorCampo } from "./carrera.ts";
import { DEFENSIVOS } from "./puntos-base.ts";
// Defensores y volantes de marca (desde el 12/12/2026, después de la
// v3.7.3.1; el usuario: "aumentá levemente los minutos, goles y
// asistencias"): un 20 % más y, como mínimo, lo que da el 10 % de abajo de su
// puesto en el motor (escala.json, pisoPorPartido: de 0,14 a 0,19 por
// partido): en los anuarios casi ningún defensor tiene pases de gol, y en el
// motor casi todos dan alguna asistencia
export const SUBA_ASISTENCIAS_DEFENSIVOS = 1.2;
const PISO_MOTOR: Record<string, number> = Object.fromEntries(
	Object.entries(JSON.parse(readFileSync(new URL("../../../data/argentina/conversion/escala.json", import.meta.url), "utf8")).jugadores.asistencias).map(
		([pos, a]: [string, any]) => [pos, a.pisoPorPartido],
	),
);

export const K_PARTIDOS = 5;
export const SIN_ACERCAR = 15;
const k = (pj: number) => K_PARTIDOS * Math.max(0, 1 - pj / SIN_ACERCAR);
export const ULTIMO_REAL = 1966;
export const SUBA_ASISTENCIAS = 1.15;
const LINEA: Record<string, string> = { FC: "CEN", PF: "CEN", GF: "LAT", G: "MED", SG: "MED", PG: "OFE", SF: "OFE", F: "DEL" };

export type FilaAst = { clave: unknown; temporada: number; pos: string; pj: number; goles: number; pases?: number; semilla: string };
type Ajuste = { a: number; b: number; sd: number; n: number; de: string };

// Azar con semilla: FNV-1a y mulberry32 (como carrera.ts); casi normal con la
// suma de 4 uniformes
const normal = (texto: string) => {
	let h = 0x811c9dc5;
	for (let i = 0; i < texto.length; i++) {
		h ^= texto.charCodeAt(i);
		h = Math.imul(h, 0x01000193) >>> 0;
	}
	let a = h || 1;
	let suma = 0;
	for (let k = 0; k < 4; k++) {
		a = (a + 0x6d2b79f5) >>> 0;
		let t = a;
		t = Math.imul(t ^ (t >>> 15), t | 1);
		t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
		suma += ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	}
	return (suma - 2) / Math.sqrt(4 / 12);
};

export const asistenciasHistoricas = (filas: FilaAst[]) => {
	const campo = filas.filter((f) => f.pos !== "C" && f.pj > 0);
	const porTemporada = new Map<number, FilaAst[]>();
	for (const f of campo) {
		porTemporada.set(f.temporada, [...(porTemporada.get(f.temporada) ?? []), f]);
	}
	// Por partido, acercado al promedio de su puesto ese año (de su línea, si
	// el puesto tiene menos de 10 jugadores esa temporada), y relativo al
	// promedio de la temporada
	const relativo = new Map<FilaAst, { pases?: number; goles: number }>();
	for (const [s, fs] of porTemporada) {
		const real = s <= ULTIMO_REAL;
		const media = (xs: FilaAst[], k: "pases" | "goles") => xs.reduce((a, f) => a + (f[k] ?? 0), 0) / Math.max(1, xs.reduce((a, f) => a + f.pj, 0));
		const mPases = media(fs, "pases");
		const mGoles = media(fs, "goles");
		const grupos = new Map<string, FilaAst[]>();
		for (const f of fs) {
			grupos.set(f.pos, [...(grupos.get(f.pos) ?? []), f]);
		}
		for (const f of fs) {
			let grupo = grupos.get(f.pos)!;
			if (grupo.length < 10) {
				grupo = fs.filter((g) => LINEA[g.pos] === LINEA[f.pos]);
			}
			const gp = media(grupo, "goles");
			const goles = (f.goles + k(f.pj) * gp) / (f.pj + k(f.pj)) / (mGoles || 1);
			if (real) {
				const pp = media(grupo, "pases");
				relativo.set(f, { pases: ((f.pases ?? 0) + k(f.pj) * pp) / (f.pj + k(f.pj)) / (mPases || 1), goles });
			} else {
				relativo.set(f, { goles });
			}
		}
	}

	// Ajuste por puesto con 1932-1966 (los de 10 partidos o más); el puesto con
	// menos de 50 filas, con los de su línea
	const ajustar = (xs: FilaAst[], de: string): Ajuste => {
		const ps = xs.map((f) => relativo.get(f)!);
		const n = ps.length;
		const mx = ps.reduce((a, p) => a + p.goles, 0) / n;
		const my = ps.reduce((a, p) => a + p.pases!, 0) / n;
		let sxy = 0;
		let sxx = 0;
		for (const p of ps) {
			sxy += (p.goles - mx) * (p.pases! - my);
			sxx += (p.goles - mx) ** 2;
		}
		const b = sxx > 0 ? sxy / sxx : 0;
		const a = my - b * mx;
		const sd = Math.sqrt(ps.reduce((s, p) => s + (p.pases! - a - b * p.goles) ** 2, 0) / Math.max(1, n - 2));
		return { a, b, sd, n, de };
	};
	const base = campo.filter((f) => f.temporada <= ULTIMO_REAL && f.pj >= 10);
	const ajustes = new Map<string, Ajuste>();
	for (const pos of Object.keys(LINEA)) {
		const xs = base.filter((f) => f.pos === pos);
		const ys = base.filter((f) => LINEA[f.pos] === LINEA[pos]);
		ajustes.set(pos, xs.length >= 50 ? ajustar(xs, pos) : ajustar(ys.length >= 50 ? ys : base, ys.length >= 50 ? `línea ${LINEA[pos]}` : "todos"));
	}

	// 1967-1989: estimadas, con el desvío más chico para los de pocos partidos
	// (como los reales, acercados al promedio)
	const puntaje = new Map<FilaAst, number>();
	for (const f of campo) {
		const r = relativo.get(f)!;
		if (r.pases !== undefined) {
			puntaje.set(f, r.pases);
		} else {
			const aj = ajustes.get(f.pos)!;
			const peso = f.pj / (f.pj + k(f.pj));
			puntaje.set(f, Math.max(0, aj.a + aj.b * r.goles + aj.sd * peso * normal(f.semilla)));
		}
	}

	// Escala del motor: el promedio de los de campo del motor, con el freno
	// arriba del 75 % del récord; desde el 08/12/2026, un 15 % más (el
	// usuario: "Creo que hay que inflarlas mínimamente"; en un equipo de once,
	// los históricos daban un 27 % menos que el motor)
	const { record } = motorCampo;
	const media = motorCampo.media * SUBA_ASISTENCIAS;
	const desde = 0.75 * record;
	const frenar = (x: number) => (x <= desde ? x : desde + (record - desde) * (1 - Math.exp(-(x - desde) / (record - desde))));
	const apg = new Map<unknown, { apg: number; relativo: number; real: boolean }>();
	for (const [s, fs] of porTemporada) {
		for (const f of fs) {
			const v = puntaje.get(f)!;
			const x = frenar(v * media);
			apg.set(f.clave, {
				apg: DEFENSIVOS.has(f.pos) ? Math.max(x * SUBA_ASISTENCIAS_DEFENSIVOS, PISO_MOTOR[f.pos]!) : x,
				relativo: v,
				real: s <= ULTIMO_REAL,
			});
		}
	}
	return { apg, ajustes, media, record };
};
