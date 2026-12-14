// Puntos de cada partido de las series de las llaves históricas (desde el
// 14/12/2026, v3.7.3.5: series al mejor de 3 de 1931 a 2025,
// llaves-de-8-historicas.json, que arma llaves-de-8.py). Cada partido pasa
// por la escala de un partido (escala.ts) con semilla fija; el ganador del
// partido (en un empate, el de los penales) gana en puntos. Lo usan
// cara-a-cara.ts (el cara a cara de playoffs) y playoffs.ts (las
// estadísticas de los jugadores): así los dos ven los mismos puntos.
import { readFileSync } from "node:fs";
import { partidoEnPuntos } from "./escala.ts";

export type Juego = { local: string; visitante: string; goles: [number, number]; ganador: string; pts: [number, number] };

export const juegosEnPuntos = (s: number, r: number, i: number, c: any): Juego[] =>
	c.juegos.map((j: any, k: number) => {
		const [pl, pv] = partidoEnPuntos(j.goles[0], j.goles[1], `serie|${s}|${r}|${i}|${k}`, j.ganador === j.local ? "L" : "V");
		if ((pl > pv) !== (j.ganador === j.local)) {
			throw new Error(`Serie de ${s} (${c.local}-${c.visitante}), partido ${k + 1}: en puntos no gana ${j.ganador}`);
		}
		return { local: j.local, visitante: j.visitante, goles: j.goles, ganador: j.ganador, pts: [pl, pv] };
	});

export const llavesHistoricas = (): any[] =>
	JSON.parse(readFileSync(new URL("../../../data/argentina/llaves-de-8-historicas.json", import.meta.url), "utf8")).llaves;
