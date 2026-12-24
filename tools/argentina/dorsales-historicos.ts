// Dorsal de cada temporada de los retirados históricos (21/12/2026; el
// usuario: "Quisiera usar el lado para las numeraciones de los jugadores"...
// "Antes de 1949, las temporadas también irán con dorsal del estilo 1949-1959
// (solo del 1 al 11)"... "Hacé un override en Larrosa (y los demás +12), los
// números deben calcularse desde cero"). Lo usa historicos.ts.
//
// Desde el 21/12/2026 (2) (el usuario: "Los dorsales NO se deben repetir en
// ningún jugador de ningún equipo"), cada número es de un solo jugador en
// cada club y temporada (los playoffs, el de su temporada):
// - del 1 al 11 (1931-1997), "únicamente para los once jugadores con más
//   partidos en cada posición (Es decir, los titulares)": el reparto que más
//   partidos de titular junta en los once lugares (algoritmo húngaro). Los
//   partidos de cada lugar salen de las formaciones de los anuarios
//   (historicos/lugares-por-temporada.json, de dorsales-lugares.py, con la
//   numeración del usuario); los que las formaciones no cubren (todos los de
//   1990-1997: El Gráfico no trae el lugar) van al número de su puesto de esa
//   temporada y, con menos peso, a los otros números que ese puesto puede
//   usar (un delantero centro al 9 y, si el 9 es de otro, al 7 o al 11: así
//   no quedan todos los delanteros con el 9 ni todos los volantes con el 5 o
//   el 8). Un premio de puesto manda sobre el lugar de la formación ese año
//   (Rojas, N10 de 1965, el 10 y no el 5);
// - el 12 (1959-1997), "únicamente para el segundo arquero con más partidos
//   (si lo hay)" (de 1968 en adelante, también: Claude);
// - del 13 al 16 (1968-1997), "únicamente para los jugadores con más partidos
//   fuera del once inicial" (de campo): los cuatro de más partidos, numerados
//   de la defensa al ataque (13 el más defensivo; Claude);
// - los demás, sin dorsal.
// El de la ficha (p.jerseyNumber) es el que el juego muestra en la página de
// un retirado: el que más temporadas usó (helpers.getJerseyNumber,
// "mostCommon", con el mismo desempate); sin ninguno, sin dorsal.
import { createHash } from "node:crypto";

type Lado = "D" | "I";
type Lados = { ancho: Lado; punta: Lado; inside: Lado };

const epoca = (t: number) => (t <= 1961 ? 1 : t <= 1966 ? 2 : 3);

// Números que puede usar cada puesto, con su peso (1 el suyo; los demás, para
// cuando el suyo es de otro). Época 1, 2-3-5; época 2, 4-2-4 (5 y 8 los dos
// volantes); época 3, 4-3-3 y lo que vino después. Al final, cualquier número
// de su línea (0,35) y cualquiera de campo (0,1), para que los once queden
// completos aunque El Gráfico ponga a todos los defensores de centrales (Rosario
// 1995 se quedaba sin el 3)
const LINEA_NUMERO: Record<number, Record<number, string>> = {
	1: { 2: "D", 3: "D", 4: "M", 5: "M", 6: "M", 7: "A", 8: "A", 9: "A", 10: "A", 11: "A" },
	2: { 2: "D", 3: "D", 4: "D", 6: "D", 5: "M", 8: "M", 7: "A", 9: "A", 10: "A", 11: "A" },
	3: { 2: "D", 3: "D", 4: "D", 6: "D", 5: "M", 8: "M", 10: "M", 7: "A", 9: "A", 11: "A" },
};
const LINEA_PUESTO: Record<number, Record<string, string>> = {
	1: { FC: "D", PF: "D", GF: "M", G: "M", SG: "A", PG: "A", SF: "A", F: "A" },
	2: { FC: "D", PF: "D", GF: "D", G: "M", SG: "M", PG: "A", SF: "A", F: "A" },
	3: { FC: "D", PF: "D", GF: "D", G: "M", SG: "M", PG: "M", SF: "A", F: "A" },
};
export const afinidad = (pos: string, t: number, lado: Lados): [number, number][] => {
	const base = afinidadPropia(pos, t, lado);
	if (pos === "C") {
		return base;
	}
	const e = epoca(t);
	const tiene = new Set(base.map(([n]) => n));
	const resto: [number, number][] = [];
	for (let n = 2; n <= 11; n++) {
		if (!tiene.has(n)) {
			resto.push([n, LINEA_NUMERO[e]![n] === LINEA_PUESTO[e]![pos] ? 0.35 : 0.1]);
		}
	}
	return [...base, ...resto];
};
const afinidadPropia = (pos: string, t: number, lado: Lados): [number, number][] => {
	const e = epoca(t);
	const [p1, p2] = lado.punta === "D" ? [7, 11] : [11, 7];
	const [i1, i2] = lado.inside === "D" ? [8, 10] : [10, 8];
	const [a1, a2] = e === 1 ? (lado.ancho === "D" ? [4, 6] : [6, 4]) : lado.ancho === "D" ? [4, 3] : [3, 4];
	switch (pos) {
		case "C":
			return [[1, 1]];
		case "FC":
			return e === 1 ? [[2, 1], [3, 0.6]] : [[2, 1], [6, 0.7]];
		case "PF":
			return e === 1 ? [[3, 1], [2, 0.6]] : [[6, 1], [2, 0.7]];
		case "GF":
			return e === 1 ? [[a1, 1], [a2, 0.7], [5, 0.4]] : [[a1, 1], [a2, 0.7]];
		case "G":
			return e === 1 ? [[5, 1], [4, 0.5], [6, 0.5]] : e === 2 ? [[5, 1], [8, 0.7]] : [[5, 1], [8, 0.6]];
		case "SG":
			return e === 1 ? [[i1, 1], [i2, 0.7], [9, 0.3]] : e === 2 ? [[8, 1], [5, 0.7], [10, 0.4]] : [[8, 1], [5, 0.6], [10, 0.5], [p1, 0.4], [p2, 0.4]];
		case "PG":
			return e === 1 ? [[i1, 1], [i2, 0.7], [9, 0.3]] : e === 2 ? [[10, 1], [8, 0.5], [9, 0.3]] : [[10, 1], [8, 0.5], [p1, 0.3], [p2, 0.3]];
		case "SF":
			return e === 1 ? [[p1, 1], [p2, 0.7]] : e === 2 ? [[p1, 1], [p2, 0.7], [10, 0.3]] : [[p1, 1], [p2, 0.7], [9, 0.3]];
		case "F":
			return e === 1
				? [[9, 1], [8, 0.5], [10, 0.5], [p1, 0.3], [p2, 0.3]]
				: e === 2
					? [[9, 1], [10, 0.6], [p1, 0.4], [p2, 0.4]]
					: [[9, 1], [p1, 0.6], [p2, 0.5], [10, 0.3]];
	}
	throw new Error(`Dorsales: puesto desconocido ${pos}`);
};

// Orden de la defensa al ataque (13 al 16)
const ORDEN: Record<string, number> = { C: 0, FC: 1, PF: 2, GF: 3, G: 4, SG: 5, PG: 6, SF: 7, F: 8 };

// El que más temporadas usó, como el juego (las claves numéricas en orden y
// el desempate para el número más alto)
export const masUsado = (stats: any[]): string | undefined => {
	const cuenta: Record<string, number> = {};
	let max = 0;
	for (const { jerseyNumber } of stats) {
		if (jerseyNumber === undefined) {
			continue;
		}
		cuenta[jerseyNumber] = (cuenta[jerseyNumber] ?? 0) + 1;
		max = Math.max(max, cuenta[jerseyNumber]);
	}
	return Object.entries(cuenta)
		.reverse()
		.find((x) => x[1] === max)?.[0];
};

// Algoritmo húngaro (costo mínimo): filas ≤ columnas; devuelve la columna de
// cada fila
const hungaro = (a: number[][]): number[] => {
	const n = a.length;
	const m = a[0]!.length;
	const INF = Number.POSITIVE_INFINITY;
	const u = new Array(n + 1).fill(0);
	const v = new Array(m + 1).fill(0);
	const p = new Array(m + 1).fill(0);
	const way = new Array(m + 1).fill(0);
	for (let i = 1; i <= n; i++) {
		p[0] = i;
		let j0 = 0;
		const minv = new Array(m + 1).fill(INF);
		const used = new Array(m + 1).fill(false);
		do {
			used[j0] = true;
			const i0 = p[j0];
			let delta = INF;
			let j1 = 0;
			for (let j = 1; j <= m; j++) {
				if (!used[j]) {
					const cur = a[i0 - 1]![j - 1]! - u[i0] - v[j];
					if (cur < minv[j]) {
						minv[j] = cur;
						way[j] = j0;
					}
					if (minv[j] < delta) {
						delta = minv[j];
						j1 = j;
					}
				}
			}
			for (let j = 0; j <= m; j++) {
				if (used[j]) {
					u[p[j]] += delta;
					v[j] -= delta;
				} else {
					minv[j] -= delta;
				}
			}
			j0 = j1;
		} while (p[j0] !== 0);
		do {
			const j1 = way[j0];
			p[j0] = p[j1];
			j0 = j1;
		} while (j0);
	}
	const res = new Array(n).fill(-1);
	for (let j = 1; j <= m; j++) {
		if (p[j]) {
			res[p[j] - 1] = j - 1;
		}
	}
	return res;
};

type Fila = {
	t: number;
	tid: number;
	pos: string;
	peso: Map<number, number>;
	af: Map<number, number>;
	titular: number;
	pj: number;
	formacion: Map<number, number>;
	numero?: number;
};

export const dorsalesHistoricos = (
	jugadores: { e: any; p: any; posEn: (s: number) => string; semilla: string }[],
	lugares: Record<string, Record<string, number>>,
	tidDe: (abbrev: string) => number,
) => {
	// Lados que da el usuario (24/12/2026: "Hernán Díaz era el lateral derecho
	// (4) y Juan Pablo Sorín el lateral izquierdo (3)"); mandan sobre los de la
	// carrera y el azar
	const LADOS: Record<string, Partial<Lados>> = { "Hernán Díaz": { ancho: "D" }, "Juan Pablo Sorín": { ancho: "I" } };
	const origen = { formacion: 0, puesto: 0, doce: 0, banco: 0, sinNumero: 0, premio: 0, intercambios: 0 };
	const sinFila: string[] = [];
	const usadas = new Set<string>();
	const filasDe = new Map<any, Map<string, Fila>>();
	const porEquipo = new Map<string, { j: number; f: Fila }[]>();
	jugadores.forEach(({ e, posEn, semilla }, j) => {
		const clave = (f: any) => `${e.anuario}|${f.temporada}|${f.clubAnuario}`;
		// Lado de la carrera: laterales y medios de los costados (4 contra 3 y
		// 6), extremos (7 contra 11) e insiders de 1931-1961 (8 contra 10); sin
		// datos, al azar de semilla fija
		const lados = { ancho: [0, 0], punta: [0, 0], inside: [0, 0] };
		for (const f of e.carrera) {
			for (const [n, c] of Object.entries(lugares[clave(f)] ?? {})) {
				const num = Number(n);
				const ep = epoca(f.temporada);
				if (num === 4) lados.ancho[0] += c;
				if ((num === 6 && ep === 1) || (num === 3 && ep > 1)) lados.ancho[1] += c;
				if (num === 7) lados.punta[0] += c;
				if (num === 11) lados.punta[1] += c;
				if (num === 8 && ep === 1) lados.inside[0] += c;
				if (num === 10 && ep === 1) lados.inside[1] += c;
			}
		}
		const azar = createHash("md5").update(`dorsal ${semilla}`).digest();
		const elegir = (x: number[], b: number): Lado => (x[0] !== x[1] ? (x[0]! > x[1]! ? "D" : "I") : b % 2 ? "D" : "I");
		const lado: Lados = { ancho: elegir(lados.ancho, azar[0]!), punta: elegir(lados.punta, azar[1]!), inside: elegir(lados.inside, azar[2]!), ...LADOS[`${jugadores[j]!.p.firstName} ${jugadores[j]!.p.lastName}`.trim()] };
		// Partidos de cada temporada y club, y los de titular en cada lugar
		const filas = new Map<string, Fila>();
		filasDe.set(e, filas);
		for (const f of e.carrera) {
			const tid = tidDe(f.club);
			const k = `${f.temporada}|${tid}`;
			let x = filas.get(k);
			if (!x) {
				x = { t: f.temporada, tid, pos: posEn(f.temporada), peso: new Map(), af: new Map(), titular: 0, pj: 0, formacion: new Map() };
				filas.set(k, x);
				const lista = porEquipo.get(k) ?? [];
				lista.push({ j, f: x });
				porEquipo.set(k, lista);
			}
			const a = f.anuarioTotal ?? f;
			const pj = a.pj ?? 0;
			x.pj += pj;
			x.titular += a.titular ?? pj;
			const lu = lugares[clave(f)];
			if (lu) {
				usadas.add(clave(f));
				for (const [n, c] of Object.entries(lu)) {
					x.formacion.set(Number(n), (x.formacion.get(Number(n)) ?? 0) + c);
				}
			}
		}
		// Peso de cada número: los partidos en ese lugar de la formación y lo
		// que las formaciones no cubren, con la afinidad de su puesto. Con un
		// premio de puesto, los lugares que no son de ese puesto pasan a él
		for (const x of filas.values()) {
			let af = afinidad(x.pos, x.t, lado);
			// (el lado que da el usuario pesa el doble que el de la carrera o el
			// azar de los otros: Hernán Díaz, el 4 de River también en 1996)
			const ancho = LADOS[`${jugadores[j]!.p.firstName} ${jugadores[j]!.p.lastName}`.trim()]?.ancho;
			if (ancho) {
				const n = epoca(x.t) === 1 ? (ancho === "D" ? 4 : 6) : ancho === "D" ? 4 : 3;
				af = af.map(([m, w]) => [m, m === n ? w * 2 : w]);
			}
			x.af = new Map(af);
			const premio = e.posPorPremio?.[x.t] !== undefined;
			const delPuesto = new Set(af.filter(([, w]) => w >= 0.7).map(([n]) => n));
			let resto = Math.max(x.titular - [...x.formacion.values()].reduce((s, c) => s + c, 0), 0);
			for (const [n, c] of x.formacion) {
				if (premio && !delPuesto.has(n)) {
					resto += c;
				} else {
					x.peso.set(n, (x.peso.get(n) ?? 0) + c);
				}
			}
			for (const [n, w] of af) {
				x.peso.set(n, (x.peso.get(n) ?? 0) + resto * w);
			}
		}
	});
	// Cada club y temporada: los once, el 12 y del 13 al 16
	for (const lista of porEquipo.values()) {
		const t = lista[0]!.f.t;
		// Con formaciones (casi todo 1931-1989), cada número al que más
		// partidos jugó en ese lugar. Sin formaciones (1990-1997: El Gráfico da
		// la línea, no el lugar, y casi todos los defensores son centrales, los
		// volantes 5 u 8 y los delanteros 9), los once son los de más partidos
		// de titular: el arquero, los cuatro defensores y los seis volantes y
		// delanteros (desde el 21/12/2026 (2); así Palma, 26 de titular en
		// Rosario 1993, no queda afuera por un delantero de 8), y los números se
		// reparten entre ellos por el puesto
		const titulares = lista.reduce((s, { f }) => s + f.titular, 0);
		const conFormacion = lista.reduce((s, { f }) => s + [...f.formacion.values()].reduce((a, c) => a + c, 0), 0);
		let elegidos = lista;
		let pesoDe = (x: Fila, n: number) => x.peso.get(n) ?? 0;
		if (conFormacion < titulares / 2) {
			const orden = [...lista].filter(({ f }) => f.titular > 0).sort((a, b) => b.f.titular - a.f.titular || b.f.pj - a.f.pj || a.j - b.j);
			const arq = orden.filter(({ f }) => f.pos === "C").slice(0, 1);
			const def = orden.filter(({ f }) => LINEA_PUESTO[3]![f.pos] === "D");
			const resto = orden.filter(({ f }) => f.pos !== "C" && LINEA_PUESTO[3]![f.pos] !== "D");
			const nDef = Math.min(def.length, Math.max(4, 10 - resto.length));
			elegidos = [...arq, ...def.slice(0, nDef), ...resto.slice(0, 10 - nDef)];
			pesoDe = (x: Fila, n: number) => (x.af.get(n) ?? 0) * x.titular;
		}
		const m = Math.max(elegidos.length, 11);
		// (desempate: más partidos de titular, después más partidos)
		const costo = Array.from({ length: 11 }, (_, i) =>
			Array.from({ length: m }, (_, j) => {
				const x = elegidos[j]?.f;
				const w = x ? pesoDe(x, i + 1) : 0;
				return w > 0 ? -(w + 1e-4 * x!.titular + 1e-7 * x!.pj) : 0;
			}),
		);
		const asignado = hungaro(costo);
		asignado.forEach((j, i) => {
			const x = elegidos[j]?.f;
			if (x && pesoDe(x, i + 1) > 0) {
				x.numero = i + 1;
			}
		});
		const libres = lista.filter(({ f }) => f.numero === undefined && f.pj > 0).sort((a, b) => b.f.pj - a.f.pj || b.f.titular - a.f.titular || a.j - b.j);
		if (t >= 1959) {
			const arquero = libres.find(({ f }) => f.pos === "C");
			if (arquero) {
				arquero.f.numero = 12;
			}
		}
		if (t >= 1968) {
			const banco = libres
				.filter(({ f }) => f.numero === undefined && f.pos !== "C")
				.slice(0, 4)
				.sort((a, b) => ORDEN[a.f.pos]! - ORDEN[b.f.pos]! || b.f.pj - a.f.pj || a.j - b.j);
			banco.forEach(({ f }, i) => {
				f.numero = 13 + i;
			});
		}
	}
	// Cambios del usuario (21/12/2026 (6): "Flores y Bassedas intercambian
	// dorsal en los años en que utilizan el #7 y el #11. Bassedas es #7 y
	// Flores #11")
	const INTERCAMBIOS: [string, string, number, number][] = [["Christian Bassedas", "Turu Flores", 7, 11]];
	const nombreDe = (j: number) => `${jugadores[j]!.p.firstName} ${jugadores[j]!.p.lastName}`.trim();
	for (const lista of porEquipo.values()) {
		for (const [a, b, na, nb] of INTERCAMBIOS) {
			const xa = lista.find(({ j }) => nombreDe(j) === a)?.f;
			const xb = lista.find(({ j }) => nombreDe(j) === b)?.f;
			if (xa && xb && xa.numero === nb && xb.numero === na) {
				xa.numero = na;
				xb.numero = nb;
				origen.intercambios += 1;
			}
		}
	}
	// Las filas de estadísticas de cada uno (temporada regular y playoffs)
	jugadores.forEach(({ e, p }) => {
		const filas = filasDe.get(e)!;
		for (const x of filas.values()) {
			if (x.numero === undefined) {
				origen.sinNumero += 1;
			} else if (x.numero === 12) {
				origen.doce += 1;
			} else if (x.numero > 12) {
				origen.banco += 1;
			} else if ((x.formacion.get(x.numero) ?? 0) > 0) {
				origen.formacion += 1;
			} else {
				origen.puesto += 1;
			}
			if (x.numero !== undefined && x.numero <= 11 && e.posPorPremio?.[x.t] !== undefined) {
				origen.premio += 1;
			}
		}
		for (const r of p.stats ?? []) {
			const x = filas.get(`${r.season}|${r.tid}`);
			if (!x) {
				sinFila.push(`${p.firstName} ${p.lastName} ${r.season} tid ${r.tid}${r.playoffs ? " (playoffs)" : ""}`);
				continue;
			}
			if (x.numero === undefined) {
				delete r.jerseyNumber;
			} else {
				r.jerseyNumber = String(x.numero);
			}
		}
		const ficha = masUsado(p.stats ?? []);
		if (ficha === undefined) {
			delete p.jerseyNumber;
		} else {
			p.jerseyNumber = ficha;
		}
	});
	if (sinFila.length) {
		throw new Error(`Dorsales: filas sin temporada en la carrera: ${sinFila.slice(0, 10).join("; ")}`);
	}
	// Control: ningún número repetido en un club y temporada
	for (const [k, lista] of porEquipo) {
		const vistos = new Set<number>();
		for (const { f } of lista) {
			if (f.numero !== undefined) {
				if (vistos.has(f.numero)) {
					throw new Error(`Dorsales: el ${f.numero} repetido en ${k}`);
				}
				vistos.add(f.numero);
			}
		}
	}
	return { origen, equipos: porEquipo.size, sinUsar: Object.keys(lugares).filter((k) => !usadas.has(k)) };
};
