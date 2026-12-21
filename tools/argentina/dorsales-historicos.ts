// Dorsal de cada temporada de los retirados históricos (21/12/2026; el
// usuario: "Quisiera usar el lado para las numeraciones de los jugadores"...
// "Antes de 1949, las temporadas también irán con dorsal del estilo 1949-1959
// (solo del 1 al 11)"... "Hacé un override en Larrosa (y los demás +12), los
// números deben calcularse desde cero"). Lo usa historicos.ts.
//
// Cada fila de temporada (temporada y club; los playoffs, el de su temporada)
// lleva el número que más veces usó ese año:
// - de titular, el de su lugar en las formaciones de los anuarios
//   (historicos/lugares-por-temporada.json, de dorsales-lugares.py, que tiene
//   la numeración del usuario); las titularidades que las formaciones no
//   cubren (y todas las de 1990-1997, que El Gráfico no trae), el número de su
//   puesto de esa temporada, con el lado de su carrera;
// - desde el banco: hasta 1958 no hay (cuentan como su puesto: no suman); de
//   1959 a 1967, solo el 12 para el arquero suplente; desde 1968, del 12 al
//   16 (el usuario: "del 12 al 16 desde 1968"): 12 arquero, 13 defensor, 14
//   volante de marca o mediocentro, 15 mediapunta, 16 extremo o delantero (el
//   reparto, de Claude).
// El de la ficha (p.jerseyNumber) es el que el juego muestra en la página de
// un retirado: el que más temporadas usó (helpers.getJerseyNumber,
// "mostCommon", con el mismo desempate).
import { createHash } from "node:crypto";

type Lado = "D" | "I";

const epoca = (t: number) => (t <= 1961 ? 1 : t <= 1966 ? 2 : 3);

const numeroDePuesto = (pos: string, t: number, lado: { ancho: Lado; punta: Lado; inside: Lado }): number => {
	const e = epoca(t);
	switch (pos) {
		case "C":
			return 1;
		case "FC":
			return 2;
		case "PF":
			return e === 1 ? 3 : 6;
		case "GF":
			return lado.ancho === "D" ? 4 : e === 1 ? 6 : 3;
		case "G":
			return 5;
		case "SG":
			return e === 1 ? (lado.inside === "D" ? 8 : 10) : 8;
		case "PG":
			return e === 1 ? (lado.inside === "D" ? 8 : 10) : 10;
		case "SF":
			return lado.punta === "D" ? 7 : 11;
		case "F":
			return 9;
	}
	throw new Error(`Dorsales: puesto desconocido ${pos}`);
};

const BANCO: Record<string, number> = { C: 12, FC: 13, PF: 13, GF: 13, G: 14, SG: 14, PG: 15, SF: 16, F: 16 };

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

export const dorsalesHistoricos = (
	jugadores: { e: any; p: any; posEn: (s: number) => string; semilla: string }[],
	lugares: Record<string, Record<string, number>>,
	tidDe: (abbrev: string) => number,
) => {
	const origen = { formacion: 0, puesto: 0, banco: 0 };
	const sinFila: string[] = [];
	const usadas = new Set<string>();
	for (const { e, p, posEn, semilla } of jugadores) {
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
		const lado = {
			ancho: (lados.ancho[0] !== lados.ancho[1] ? (lados.ancho[0] > lados.ancho[1] ? "D" : "I") : azar[0]! % 2 ? "D" : "I") as Lado,
			punta: (lados.punta[0] !== lados.punta[1] ? (lados.punta[0] > lados.punta[1] ? "D" : "I") : azar[1]! % 2 ? "D" : "I") as Lado,
			inside: (lados.inside[0] !== lados.inside[1] ? (lados.inside[0] > lados.inside[1] ? "D" : "I") : azar[2]! % 2 ? "D" : "I") as Lado,
		};
		// Número de cada temporada y club
		const porFila = new Map<string, { t: number; pos: string; cuenta: Map<number, number>; titular: number; entro: number }>();
		for (const f of e.carrera) {
			const tid = tidDe(f.club);
			const k = `${f.temporada}|${tid}`;
			const x = porFila.get(k) ?? { t: f.temporada, pos: posEn(f.temporada), cuenta: new Map(), titular: 0, entro: 0 };
			porFila.set(k, x);
			const a = f.anuarioTotal ?? f;
			const pj = a.pj ?? 0;
			const titular = a.titular ?? pj;
			x.titular += titular;
			x.entro += a.entro ?? Math.max(pj - titular, 0);
			const lu = lugares[clave(f)];
			if (lu) {
				usadas.add(clave(f));
				for (const [n, c] of Object.entries(lu)) {
					x.cuenta.set(Number(n), (x.cuenta.get(Number(n)) ?? 0) + c);
				}
			}
		}
		const numero = new Map<string, string>();
		for (const [k, x] of porFila) {
			const delPuesto = numeroDePuesto(x.pos, x.t, lado);
			const conocidas = [...x.cuenta.values()].reduce((s, c) => s + c, 0);
			const cuenta = new Map(x.cuenta);
			if (x.titular > conocidas) {
				cuenta.set(delPuesto, (cuenta.get(delPuesto) ?? 0) + x.titular - conocidas);
			}
			let banco: number | undefined;
			if (x.t >= 1968) {
				banco = BANCO[x.pos];
			} else if (x.t >= 1959 && x.pos === "C") {
				banco = 12;
			}
			if (banco !== undefined && x.entro > 0) {
				cuenta.set(banco, (cuenta.get(banco) ?? 0) + x.entro);
			}
			const orden = [...cuenta].filter(([, c]) => c > 0).sort((a, b) => b[1] - a[1] || (a[0] === delPuesto ? -1 : b[0] === delPuesto ? 1 : 0) || a[0] - b[0]);
			const n = orden[0]?.[0] ?? delPuesto;
			numero.set(k, String(n));
			if (n === banco) {
				origen.banco += 1;
			} else if ((x.cuenta.get(n) ?? 0) > 0) {
				origen.formacion += 1;
			} else {
				origen.puesto += 1;
			}
		}
		for (const r of p.stats ?? []) {
			const n = numero.get(`${r.season}|${r.tid}`);
			if (n === undefined) {
				sinFila.push(`${p.firstName} ${p.lastName} ${r.season} tid ${r.tid}${r.playoffs ? " (playoffs)" : ""}`);
				continue;
			}
			r.jerseyNumber = n;
		}
		const ficha = masUsado(p.stats ?? []);
		if (ficha === undefined) {
			delete p.jerseyNumber;
		} else {
			p.jerseyNumber = ficha;
		}
	}
	if (sinFila.length) {
		throw new Error(`Dorsales: filas sin temporada en la carrera: ${sinFila.slice(0, 10).join("; ")}`);
	}
	return { origen, sinUsar: Object.keys(lugares).filter((k) => !usadas.has(k)) };
};
