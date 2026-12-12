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
//   SUB: los de rotación (titulares en menos del 60 % de los partidos del año)
//   con un sexto de los partidos.
// - MIP: lo que subió el OVR contra su temporada anterior.
// - Golden Boot: los goles reales del año (los de las tandas, de los anuarios).
// - Playmaker: las asistencias del año (las de los pases de gol reales hasta
//   1966; después, las estimadas).
// - FMVP: los jugadores de los dos finalistas en esos playoffs, con la cuenta
//   del FMVP de la gala (game score, quites, tapones y asistencias, por el peso
//   de su puesto; el campeón, ×1,75).
//
// Cada lugar va como en el juego: en la página de la temporada, en "winner"
// (los cinco, en orden), y en la ficha del jugador, con "rank" (2 a 5). El juego
// (y el GOAT) cuenta como ganado solo el lugar 1; el visualizador los muestra
// como votos. Va después de las Estrellas, que cuentan los premios ganados.
//
// Uso (lo corre armar-v2.sh): node tools/argentina/premios-lugares.ts ENTRADA.json SALIDA.json

import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { cortoInterno } from "./premios-cortos.ts";
import { PUESTOS } from "./premios-valores.ts";
import { carreraConUsuario, claveHistorico } from "./historicos-usuario.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node premios-lugares.ts ENTRADA.json SALIDA.json");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const L = JSON.parse(readFileSync(entrada, "utf8"));
const ga = Array.isArray(L.gameAttributes) ? Object.fromEntries(L.gameAttributes.map((x: any) => [x.key, x.value])) : L.gameAttributes;
const GALA: any[] = ga.awards;
const HASTA = 1989;
const LUGARES = 5;

const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();
const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const tidDe = new Map<string, number>(L.teams.map((t: any) => [t.abbrev, t.tid]));

// Lo de cada jugador en cada temporada (temporada regular)
type Anio = { p: any; gp: number; gs: number; min: number; ast: number; ovr: number; pos: string; tid: number; tids: Set<number> };
const porTemporada = new Map<number, Map<any, Anio>>();
const primera = new Map<any, number>();
for (const p of L.players) {
	for (const r of p.stats ?? []) {
		if (r.playoffs || !(r.gp > 0)) {
			continue;
		}
		primera.set(p, Math.min(primera.get(p) ?? Infinity, r.season));
		if (r.season > HASTA) {
			continue;
		}
		const m = porTemporada.get(r.season) ?? new Map<any, Anio>();
		porTemporada.set(r.season, m);
		const rat = (p.ratings ?? []).find((x: any) => x.season === r.season);
		const a = m.get(p) ?? { p, gp: 0, gs: 0, min: 0, ast: 0, ovr: rat?.ovr ?? 0, pos: rat?.pos ?? p.pos, tid: r.tid, tids: new Set<number>() };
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
let agregados = 0;
let temporadasConLugares = 0;
const cortos: string[] = [];
const faltan: string[] = [];
for (const e of L.awards ?? []) {
	const s: number = e.season;
	if (s > HASTA) {
		continue;
	}
	const deAnio = porTemporada.get(s);
	if (!deAnio) {
		continue;
	}
	const todos = [...deAnio.values()];
	const maxGp = Math.max(...todos.map((a) => a.gp));
	const con = (fraccion: number) => (a: Anio) => a.gp >= Math.ceil(maxGp * fraccion);
	let alguno = false;
	for (const x of e.awards ?? []) {
		if (x.numTeams !== undefined || !Array.isArray(x.winner) || x.winner.length !== 1) {
			continue;
		}
		const sn = cortoInterno(x.shortName);
		const ganador = L.players.find((p: any) => p.pid === x.winner[0].pid);
		let orden: Anio[] = [];
		let candidatos: Anio[];
		const ordenar = (cs: Anio[], minimo: (a: Anio) => boolean, cmp = porOvr) => [...cs.filter(minimo).sort(cmp), ...cs.filter((a) => !minimo(a)).sort(cmp)];
		switch (sn) {
			case "BDO":
				orden = ordenar(todos, con(1 / 3));
				break;
			case "Golden Boot": {
				const gs = goles.get(s) ?? new Map();
				orden = todos.filter((a) => (gs.get(a.p) ?? 0) > 0).sort((a, b) => gs.get(b.p)! - gs.get(a.p)! || a.gp - b.gp || porOvr(a, b));
				break;
			}
			case "Playmaker Award":
				orden = todos.filter((a) => a.ast > 0).sort((a, b) => b.ast - a.ast || porOvr(a, b));
				break;
			case "ROY":
				candidatos = todos.filter((a) => primera.get(a.p) === s && (s > 1931 || a.p.born.year >= s - 21));
				orden = ordenar(candidatos, con(1 / 4));
				break;
			case "SUB":
				candidatos = todos.filter((a) => a.gs < 0.6 * maxGp);
				orden = ordenar(candidatos, con(1 / 6));
				break;
			case "MIP": {
				const antes = (a: Anio) => {
					const prev = (a.p.ratings ?? []).filter((r: any) => r.season < s && porTemporada.get(r.season)?.has(a.p)).at(-1);
					return prev ? a.ovr - prev.ovr : undefined;
				};
				candidatos = todos.filter((a) => con(1 / 3)(a) && (antes(a) ?? 0) > 0);
				orden = candidatos.sort((a, b) => antes(b)! - antes(a)! || porOvr(a, b));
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
				orden = filas.map((f: any) => ({ p: f.p, tid: f.r.tid }) as any);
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
					con(1 / 3),
				);
			}
		}
		const lugares = orden.filter((a) => a.p !== ganador).slice(0, LUGARES - 1);
		if (lugares.length < LUGARES - 1) {
			cortos.push(`${s} ${sn}: ${lugares.length + 1} lugares`);
		}
		const index = GALA.findIndex((a) => a.shortName === x.shortName);
		lugares.forEach((a, i) => {
			x.winner.push({ pid: a.p.pid, tid: a.tid });
			a.p.awards ??= [];
			a.p.awards.push({ season: s, name: x.name, shortName: x.shortName, index, rank: i + 2, ...(x.actAs ? { actAs: x.actAs } : {}) });
			agregados += 1;
		});
		alguno ||= lugares.length > 0;
	}
	temporadasConLugares += alguno ? 1 : 0;
}
for (const p of L.players) {
	// (por temporada, sin mover los de antes: los lugares quedan al final de su año)
	p.awards?.sort((a: any, b: any) => a.season - b.season);
}
if (faltan.length > 0) {
	throw new Error(`Lugares de los premios:\n${faltan.join("\n")}`);
}
writeFileSync(salida, JSON.stringify(L));
console.log(
	`Lugares 2 a ${LUGARES} de los premios individuales 1931-${HASTA}: ${agregados} en ${temporadasConLugares} temporadas${cortos.length ? `; con menos de ${LUGARES} candidatos: ${cortos.join(", ")}` : ""}; ${sinJugador} filas con goles de las tandas sin su jugador en el archivo (los en pausa y los homónimos sin forma de separarlos)`,
);
