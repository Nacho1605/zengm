// Goles "efectivos" para pasar a puntos del motor (desde la v3.5.14).
//
// El usuario, 06/12: "hay jugadores que ante la rigidez de la norma '1 gol =
// ~50 puntos' quedan con estadísticas por partido totalmente irrisorias a lo
// largo de su carrera" (de 1 partido con 110 puntos, de 3 con 72). En un
// partido, hacer 0, 1 o 2 goles dice poco de lo que era un jugador; en 30, dice
// mucho. Por eso, antes de pasar los goles a puntos, se los acerca a lo
// normal, más cuanto menos partidos haya (promedio "bayesiano"):
//
// 1. Lo normal de su puesto en su época: goles por partido de todos los de ese
//    puesto en esa década, por partido de titular (los que entraban desde el
//    banco hacían, en promedio, la décima parte: se cuentan así), y según el
//    largo de su carrera (los que jugaron poco hacían menos goles que los de
//    siempre: factorLargo).
// 2. La carrera: su promedio de goles y lo normal, mezclados; con 1 partido,
//    casi todo lo normal; con Kc partidos, 3/4 lo suyo; con 300, todo lo suyo
//    (credibilidad, abajo). Kc sale de los mismos datos (cuánto se
//    separan de verdad los jugadores de un puesto, descontado el azar de los
//    pocos partidos): de 15 a 32 partidos según el puesto.
// 3. Cada temporada: igual, entre lo del año y lo suyo (la tasa de su
//    carrera, con la época y la titularidad del año), con K_TEMPORADA
//    partidos. En una carrera larga, la suma queda en sus goles.
//
// Todo es cuenta, sin azar. Las asistencias y los partidos no cambian.

import { readFileSync } from "node:fs";

// Cada temporada, entre lo del año y lo suyo: con 1 partido, 1/10 lo del año;
// con 10, 3/4; con 34, todo (credibilidad). Probados 2, 4, 6, 8 y 10: con 10,
// las temporadas de 1 a 3 partidos quedan como mucho en 43 puntos por partido
// (las de un goleador de época, cerca de lo suyo) y las de 25 o más no cambian
export const K_TEMPORADA = Number(process.env.K_TEMPORADA ?? 10);
// Por partido que entró desde el banco, la proporción de los goles de un
// titular de su puesto (anuarios: entre 0,05 y 0,4 según el puesto; 0,12 en
// los de ataque, que son los que importan)
export const SUPLENTE = 0.12;

export type TemporadaGoles = { pos: string; temporada: number; pj: number; titular?: number; goles: number };

const decada = (s: number) => Math.min(Math.floor(s / 10) * 10, 1980);
const participacion = (t: TemporadaGoles) => {
	if (t.pj <= 0) {
		return 0;
	}
	const tit = Math.min(t.titular ?? t.pj, t.pj);
	return tit + SUPLENTE * (t.pj - tit);
};

export type Previas = {
	mu: Map<string, number>; // "PUESTO|DÉCADA" → goles por partido de titular
	muPuesto: Map<string, number>; // "PUESTO" → lo mismo, todas las épocas
	Kc: Map<string, number>; // "PUESTO" → partidos de lo normal en la carrera
	largo: Map<string, [number, number]>; // "PUESTO" → a, b: lo normal × (a + b × log10(partidos de su carrera))
};

// Lo normal según el largo de la carrera: los que jugaron poco hacían menos
// goles que los de siempre de su puesto (anuarios 1932-1989, delanteros: los
// de 1 a 3 partidos, el 43 % de lo normal; de 4 a 10, el 62 %; de 11 a 30,
// el 75 %; de 31 a 100, el 91 %; de más de 100, el 110 %). Se ajusta por
// puesto una recta en el logaritmo de los partidos, con esos cinco grupos
const GRUPOS: [number, number][] = [
	[1, 3],
	[4, 10],
	[11, 30],
	[31, 100],
	[101, Infinity],
];
const factorLargo = (largo: Map<string, [number, number]>, pos: string, partidos: number) => {
	const [a, b] = largo.get(pos) ?? [1, 0];
	return Math.min(Math.max(a + b * Math.log10(Math.max(partidos, 1)), 0.05), 1.5);
};

// Lo normal de cada puesto y época, y Kc, con todos los jugadores juntos
export const calcularPrevias = (jugadores: TemporadaGoles[][]): Previas => {
	const g = new Map<string, number>();
	const n = new Map<string, number>();
	const suma = (m: Map<string, number>, k: string, v: number) => m.set(k, (m.get(k) ?? 0) + v);
	for (const ts of jugadores) {
		for (const t of ts) {
			const w = participacion(t);
			for (const k of [`${t.pos}|${decada(t.temporada)}`, t.pos]) {
				suma(g, k, t.goles);
				suma(n, k, w);
			}
		}
	}
	const mu = new Map<string, number>();
	const muPuesto = new Map<string, number>();
	for (const [k, v] of n) {
		(k.includes("|") ? mu : muPuesto).set(k, v > 0 ? g.get(k)! / v : 0);
	}
	// Largo de la carrera: por puesto (el que más jugó), goles sobre lo normal
	// en cada grupo de partidos, y una recta en log10 del punto medio del grupo
	// (pesada por los partidos de cada grupo)
	const porGrupo = new Map<string, { obs: number; esp: number; w: number }[]>();
	for (const ts of jugadores) {
		const pj = ts.reduce((s, t) => s + t.pj, 0);
		if (pj <= 0) {
			continue;
		}
		const pos = principal(ts);
		const gs = porGrupo.get(pos) ?? GRUPOS.map(() => ({ obs: 0, esp: 0, w: 0 }));
		const x = gs[GRUPOS.findIndex(([lo, hi]) => pj >= lo && pj <= hi)]!;
		for (const t of ts) {
			x.obs += t.goles;
			x.esp += participacion(t) * normal(mu, muPuesto, t);
		}
		x.w += pj;
		porGrupo.set(pos, gs);
	}
	const largo = new Map<string, [number, number]>();
	for (const [pos, gs] of porGrupo) {
		// Arqueros: no hacen goles (lo normal es 0; se los deja como están)
		if ((muPuesto.get(pos) ?? 0) < 0.01) {
			largo.set(pos, [1, 0]);
			continue;
		}
		const pts = gs
			.map((x, i) => ({ x: Math.log10(Math.sqrt(GRUPOS[i]![0] * Math.min(GRUPOS[i]![1], 300))), y: x.esp > 0 ? x.obs / x.esp : NaN, w: x.w }))
			.filter((p) => Number.isFinite(p.y) && p.w > 0);
		const W = pts.reduce((s, p) => s + p.w, 0);
		const mx = pts.reduce((s, p) => s + p.w * p.x, 0) / W;
		const my = pts.reduce((s, p) => s + p.w * p.y, 0) / W;
		const sxx = pts.reduce((s, p) => s + p.w * (p.x - mx) ** 2, 0);
		const b = sxx > 0 ? pts.reduce((s, p) => s + p.w * (p.x - mx) * (p.y - my), 0) / sxx : 0;
		largo.set(pos, [my - b * mx, b]);
	}
	// Kc por puesto (el que más jugó): varianza entre carreras de 40 partidos o
	// más, menos la del azar (Poisson), con lo normal de cada uno (y su largo)
	const acum = new Map<string, { v: number; azar: number; w: number; m: number }>();
	for (const ts of jugadores) {
		const N = ts.reduce((s, t) => s + participacion(t), 0);
		if (N < 40) {
			continue;
		}
		const G = ts.reduce((s, t) => s + t.goles, 0);
		const pos = principal(ts);
		const m =
			(ts.reduce((s, t) => s + participacion(t) * normal(mu, muPuesto, t), 0) / N) *
			factorLargo(largo, pos, ts.reduce((s, t) => s + t.pj, 0));
		const a = acum.get(pos) ?? { v: 0, azar: 0, w: 0, m: 0 };
		a.v += N * (G / N - m) ** 2;
		a.azar += m; // N × (m / N)
		a.w += N;
		a.m += N * m;
		acum.set(pos, a);
	}
	const Kc = new Map<string, number>();
	for (const [pos, a] of acum) {
		const tau2 = Math.max((a.v - a.azar) / a.w, 1e-4);
		Kc.set(pos, Math.min(Math.max(a.m / a.w / tau2, 5), 60));
	}
	return { mu, muPuesto, Kc, largo };
};

// Cuánto pesa lo propio con n partidos: n / (n + K × e^(−n/K)). Es el
// promedio bayesiano común (n / (n + K)) con un K que se va apagando a medida
// que suma partidos: con pocos, igual que ese promedio; con K partidos, 3/4
// lo suyo; con muchos, todo lo suyo (con el común, una carrera de 300
// partidos todavía perdía un 3 %: Erico, Bernabé Ferreyra). Se corrigen los
// pocos partidos y las carreras largas quedan con sus goles
const credibilidad = (n: number, K: number) => n / (n + K * Math.exp(-n / K));

const normal = (mu: Map<string, number>, muPuesto: Map<string, number>, t: TemporadaGoles) =>
	mu.get(`${t.pos}|${decada(t.temporada)}`) ?? muPuesto.get(t.pos) ?? 0;
const principal = (ts: TemporadaGoles[]) => {
	const c = new Map<string, number>();
	for (const t of ts) {
		c.set(t.pos, (c.get(t.pos) ?? 0) + t.pj);
	}
	return [...c].sort((a, b) => b[1] - a[1])[0]![0];
};

// Los goles efectivos de cada temporada de una carrera (mismo orden)
export const golesEfectivos = (ts: TemporadaGoles[], previas: Previas, kTemporada = K_TEMPORADA): number[] => {
	const w = ts.map(participacion);
	const N = w.reduce((s, x) => s + x, 0);
	if (N <= 0) {
		return ts.map((t) => t.goles);
	}
	const G = ts.reduce((s, t) => s + t.goles, 0);
	// Lo normal, nunca menos de un gol cada 100 partidos (los arqueros con
	// goles en las planillas, casi siempre de otro puesto ese año)
	const mus = ts.map((t) => Math.max(normal(previas.mu, previas.muPuesto, t), 0.01));
	const pos = principal(ts);
	const largo = factorLargo(previas.largo, pos, ts.reduce((s, t) => s + t.pj, 0));
	const m = (mus.reduce((s, x, i) => s + x * w[i]!, 0) / N) * largo;
	const Kc = previas.Kc.get(pos) ?? 20;
	// Carrera: goles por partido de titular, acercados a lo normal
	const Zc = credibilidad(N, Kc);
	const R = Zc * (G / N) + (1 - Zc) * m;
	const total = R * N;
	// Temporadas: acercadas a lo suyo (su tasa, con la época y la titularidad
	// de cada año)
	const r = ts.map((t, i) => {
		const suyo = R * ((mus[i]! * largo) / m);
		if (w[i]! <= 0) {
			return suyo;
		}
		const z = credibilidad(w[i]!, kTemporada);
		return z * (t.goles / w[i]!) + (1 - z) * suyo;
	});
	void total;
	return r.map((x, i) => x * w[i]!);
};

// Lo normal de cada puesto y época con los históricos de las tandas, con el
// puesto de su carrera (para libres.ts, que corre antes que historicos.ts: ahí
// se calcula con el puesto de cada temporada)
export const previasDeTandas = (): Previas => {
	const dir = new URL("../../../data/argentina/historicos/", import.meta.url);
	const jugadores: TemporadaGoles[][] = [];
	for (const k of [1, 2, 3]) {
		const t = JSON.parse(readFileSync(new URL(`tanda-${k}.json`, dir), "utf8"));
		for (const e of t.jugadores) {
			jugadores.push(e.carrera.map((f: any) => ({ pos: e.pos, temporada: f.temporada, pj: f.pj, titular: f.titular, goles: f.goles })));
		}
	}
	return calcularPrevias(jugadores);
};
