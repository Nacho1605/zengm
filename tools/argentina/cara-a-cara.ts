// Cara a cara histórico (head to head) desde los partidos de los anuarios
// (desde la v2.34.12). Uso:
//
//   node tools/argentina/cara-a-cara.ts ENTRADA.json SALIDA.json
//
// Lo corre armar-v2.sh después de titulos.ts. Escribe "headToHeads" en el
// archivo de liga, con el formato que usa el juego (una entrada por
// temporada; por cada par de clubes, la fila del de tid más bajo):
// - "regularSeason": los partidos de liga de data/argentina/partidos-historicos/
//   (los genera partidos-desde-xlsx.py), contados como la tabla del anuario:
//   el resultado oficial si lo hay (partidos dados por ganados), sin los
//   anulados; desde la v2.35, los goles pasan a puntos del motor
//   (conversion/escala.ts);
// - "playoffs": la final de cada temporada histórica, la de la llave de
//   playoffs que arma titulos.ts (finales-historicas.json: reales o
//   inventadas).
// Control: en cada temporada con partidos, los ganados, empatados y perdidos
// de cada club en el cara a cara tienen que dar los de su fila de la
// temporada (la tabla del anuario).
// Los desempates que no definieron al campeón (segundo puesto, descenso,
// primera rueda) no entran: quedan en los partidos, fuera de la tabla.
// Desde la v3.1 (1967-1989): los torneos que no son campeonatos
// ("campeonato": false) no entran; los partidos contra clubes que no están en
// el archivo (local o visitante null) y el que el tribunal dio por perdido a
// los dos (1988/89) cuentan en la fila de temporada pero no en el cara a cara
// (el control los suma aparte); "playoffs": todas las rondas de la llave
// (desde la v3.7.3.5, cada serie al mejor de 3 con sus partidos).
// Desde la v3.7.2, 1990-2025 de la planilla de RSSSF del usuario
// (rsssf-planilla.py): igual que 1967-1989.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { partidoEnPuntos } from "./conversion/escala.ts";
import { juegosEnPuntos, llavesHistoricas } from "./conversion/series.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node cara-a-cara.ts ENTRADA.json SALIDA.json");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const league = JSON.parse(readFileSync(entrada, "utf8"));
const season: number = league.gameAttributes.season;
const tidDe = new Map<string, number>(league.teams.map((t: any) => [t.abbrev, t.tid]));
const tid = (abbrev: string) => {
	const x = tidDe.get(abbrev);
	if (x === undefined) {
		throw new Error(`No existe el club ${abbrev}`);
	}
	return x;
};

type Fila = { won: number; lost: number; tied: number; otl: number; otw: number; pts: number; oppPts: number };
const porTemporada = new Map<number, { season: number; regularSeason: Record<number, Record<number, Fila>>; playoffs: Record<number, Record<number, any>> }>();
const entradaDe = (s: number) => {
	let h = porTemporada.get(s);
	if (!h) {
		h = { season: s, regularSeason: {}, playoffs: {} };
		porTemporada.set(s, h);
	}
	return h;
};

// 1. Partidos de liga
const dirPartidos = new URL("partidos-historicos/", dir);
let partidos = 0;
// Partidos fuera del cara a cara, por temporada y club: [ganados, empatados, perdidos]
const fuera = new Map<string, number[]>();
let fueraN = 0;
const temporadasConPartidos: number[] = [];
for (const f of readdirSync(dirPartidos).filter((f) => f.endsWith(".json")).sort()) {
	const { temporada: s, partidos: ps } = JSON.parse(readFileSync(new URL(f, dirPartidos), "utf8"));
	if (s >= season) {
		throw new Error(`${f}: solo temporadas anteriores a ${season}`);
	}
	temporadasConPartidos.push(s);
	const h = entradaDe(s);
	for (const [i, p] of ps.entries()) {
		// (desde el 13/12/2026, también la ronda de perdedores del Nacional 1985,
		// "temporadaRegular": está en la tabla de 1985; anuarios-cargar.py)
		if ((p.tipo !== "Liga" && !p.temporadaRegular) || p.estado === "Anulado" || p.campeonato === false) {
			continue;
		}
		// Fuera del cara a cara, pero en la fila de temporada
		// Desde la v3.7.2 (planilla de RSSSF), también el partido con un
		// resultado distinto para cada club ("resultadoPorClub": Colón-Unión
		// 1999, a Colón perdido 0-1 y a Unión empatado 0-0)
		if (p.estado === "Perdido por ambos" || p.estado === "Resultado distinto para cada club" || p.local === null || p.visitante === null) {
			const [gl, gv] = p.goles;
			for (const [club, yo] of [
				[p.local, "L"],
				[p.visitante, "V"],
			] as const) {
				if (club === null) {
					continue;
				}
				let r: number;
				if (p.estado === "Perdido por ambos") {
					r = 2;
				} else if (p.estado === "Resultado distinto para cada club") {
					const [gf, gc] = p.resultadoPorClub[club];
					r = gf > gc ? 0 : gf === gc ? 1 : 2;
				} else if (p.ganador) {
					r = p.ganador === club ? 0 : 2;
				} else {
					r = gl === gv ? 1 : (gl > gv) === (yo === "L") ? 0 : 2;
				}
				const k = `${s}|${tid(club)}`;
				const x = fuera.get(k) ?? [0, 0, 0];
				x[r] += 1;
				fuera.set(k, x);
			}
			fueraN += 1;
			continue;
		}
		const [gl, gv] = p.goles;
		let gana: "L" | "V" | "E";
		if (p.ganador) {
			gana = p.ganador === p.local ? "L" : "V";
		} else if (gl === null || gv === null) {
			throw new Error(`${s} ${p.local}-${p.visitante}: sin goles ni resultado oficial`);
		} else {
			gana = gl > gv ? "L" : gv > gl ? "V" : "E";
		}
		const tl = tid(p.local);
		const tv = tid(p.visitante);
		const [t0, t1] = tl < tv ? [tl, tv] : [tv, tl];
		const soyLocal = t0 === tl;
		h.regularSeason[t0] ??= {};
		const x = (h.regularSeason[t0][t1] ??= { won: 0, lost: 0, tied: 0, otl: 0, otw: 0, pts: 0, oppPts: 0 });
		if (gana === "E") {
			x.tied += 1;
		} else if ((gana === "L") === soyLocal) {
			x.won += 1;
		} else {
			x.lost += 1;
		}
		// Desde la v2.35, en puntos del motor (conversion/escala.ts); los no
		// jugados (puntos asignados) no suman puntos
		if (gl !== null && gv !== null) {
			const [pl, pv] = partidoEnPuntos(gl, gv, `${s}|${p.torneo}|${p.fecha}|${p.local}|${p.visitante}|${i}`, gana === "E" ? undefined : gana);
			x.pts += soyLocal ? pl : pv;
			x.oppPts += soyLocal ? pv : pl;
		}
		partidos += 1;
	}
}

// Control contra las filas de temporada (la tabla del anuario)
for (const s of temporadasConPartidos) {
	const h = porTemporada.get(s)!;
	const suma = new Map<number, [number, number, number]>();
	for (const [a, filas] of Object.entries(h.regularSeason)) {
		for (const [b, x] of Object.entries(filas)) {
			const sa = suma.get(Number(a)) ?? [0, 0, 0];
			const sb = suma.get(Number(b)) ?? [0, 0, 0];
			suma.set(Number(a), [sa[0] + x.won, sa[1] + x.tied, sa[2] + x.lost]);
			suma.set(Number(b), [sb[0] + x.lost, sb[1] + x.tied, sb[2] + x.won]);
		}
	}
	for (const t of league.teams) {
		const r = (t.seasons ?? []).find((x: any) => x.season === s);
		const f = fuera.get(`${s}|${t.tid}`);
		const c0 = suma.get(t.tid) ?? (f ? [0, 0, 0] : undefined);
		const c = c0 && f ? [c0[0] + f[0], c0[1] + f[1], c0[2] + f[2]] : c0;
		if (!r && !c) {
			continue;
		}
		if (!r || !c || r.won !== c[0] || r.tied !== c[1] || r.lost !== c[2]) {
			throw new Error(`${s} ${t.abbrev}: el cara a cara (${c}) no da su temporada (${r ? [r.won, r.tied, r.lost] : "sin fila"})`);
		}
	}
}

// 2. La llave de cada temporada histórica: desde la v3.1, todas sus rondas
// (1967-1985 tienen tres); desde la v3.7.3.5 (14/12/2026), las llaves de 8 de
// 1931 a 2025 al mejor de 3 (llaves-de-8-historicas.json): por cada serie,
// los partidos ganados y perdidos y los puntos de todos sus partidos (los
// mismos que usa playoffs.ts, conversion/series.ts)
let finales = 0;
let cruces = 0;
const conSerie = new Set<number>();
for (const ll of llavesHistoricas()) {
	const s: number = ll.temporada;
	if (s >= season) {
		continue;
	}
	ll.rondas.forEach((ronda: any[], r: number) =>
		ronda.forEach((c: any, i: number) => {
			const juegos = juegosEnPuntos(s, r, i, c);
			const [x, y] = [c.local, c.visitante].sort((p: string, q: string) => tidDe.get(p)! - tidDe.get(q)!);
			const h = entradaDe(s);
			const tx = tidDe.get(x)!;
			const ty = tidDe.get(y)!;
			h.playoffs[tx] ??= {};
			if (h.playoffs[tx][ty]) {
				throw new Error(`${s}: dos cruces entre los mismos clubes`);
			}
			const ptsDe = (a: string) => juegos.reduce((t, j) => t + (j.local === a ? j.pts[0] : j.pts[1]), 0);
			const won = juegos.filter((j) => j.ganador === x).length;
			h.playoffs[tx][ty] = {
				round: r,
				result: c.ganador === x ? "won" : "lost",
				won,
				lost: juegos.length - won,
				pts: ptsDe(x),
				oppPts: ptsDe(y),
			};
			cruces += 1;
		}),
	);
	conSerie.add(s);
	finales += 1;
}
// Cada llave del archivo tiene su serie (y al revés)
for (const ps of league.playoffSeries ?? []) {
	if (ps.season < season && !conSerie.has(ps.season)) {
		throw new Error(`${ps.season}: llave sin series en llaves-de-8-historicas.json`);
	}
}

if (league.headToHeads?.length) {
	throw new Error("El archivo ya trae cara a cara: no previsto");
}
league.headToHeads = [...porTemporada.values()].sort((a, b) => a.season - b.season);
console.log(
	`Cara a cara: ${partidos} partidos de liga en ${temporadasConPartidos.length} temporadas (${temporadasConPartidos[0]}-${temporadasConPartidos.at(-1)}), controlados contra cada temporada (${fueraN} partidos solo en la fila de temporada: contra clubes que no están en el archivo o perdidos por ambos); ${finales} llaves con ${cruces} cruces; ${league.headToHeads.length} temporadas en total`,
);
writeFileSync(salida, JSON.stringify(league));
