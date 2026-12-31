// Ganadores de los premios de 1931-1989 según las fórmulas de la gala, con los
// partidos de cada año (17/12/2026; el usuario: "Las temporadas viejas deberían
// tener las fórmulas correspondientes a la cantidad de partidos que se
// disputaron en cada año... recalcular los ganadores de todos los premios
// 1931-1989" y "Mostrame los cambios sugeridos año por año con este nuevo
// esquema"). No toca el archivo: compara los ganadores guardados (las listas
// del usuario con las revisiones que aceptó) con los que daría la cuenta del
// juego y escribe el informe.
//
// La cuenta copia la del juego (src/worker/core/awards/processAwards.ts y
// getPlayers.ts) para las temporadas que juega:
// - fórmula del puesto del jugador ese año (formulaByPos; si no, formula), con
//   los umbrales de minutos y partidos de los partidos del año
//   (premiosConPartidos en premios.ts: los del club que más jugó);
// - estadísticas de la temporada regular por partido (gp y gs, totales); con
//   dos clubes, sumadas (PER, BPM y % de asistencias, por minutos) y el club, el
//   último; winp = el del club ((G + E/2) / PJ); seasonFraction = 1;
// - ROY y All-Rookie: primera temporada con partidos; SUB: titular en menos de
//   la mitad de sus partidos (antes de 1967, sin cambios, todos los que jugaban
//   eran titulares: el que no fue titular habitual, entre un sexto y el 60 % de
//   los partidos de su club, sin arqueros; el usuario, 17/12: "Antes de 1967,
//   el SUB lo debe ganar un jugador que no sea titular habitual, no
//   necesariamente un suplente de 'entrar y salir'"); MIP: 2 × hoy − el año anterior − su mejor año,
//   con los filtros de minutos del juego (20' por partido × 1,37 de largo);
//   desde el 26/12/2026, los candidatos del ROY, el SUB y el MIP son los de
//   premios/elegibles-1931-1998.json (premios-elegibles.py, las reglas del
//   usuario; ELEGIBLES=ARCHIVO para otro), lo de arriba queda sin usar;
// - premios individuales: el primero; equipos ideales: los cinco primeros.
// Sin FMVP (el juego lo da con los partidos de la final, que el archivo no
// guarda por separado: queda el mejor del campeón) ni el de cada zona (el
// ZPOY sale del orden de cada temporada, premios-lugares.ts, desde el
// 30/12/2026). El LMVP no existe desde el 30/12/2026.
//
// El informe va por premio y, dentro de cada uno, por año (el usuario, 17/12:
// "yo lo ordenaría por premio más que por año"). SALIDA.json lleva, además,
// el puntaje de la fórmula de cada candidato (para premios-combinada.py).
//
// Uso: node tools/argentina/premios-formula.ts ARCHIVO.json INFORME.md [SALIDA.json]
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { premiosConPartidos } from "./premios.ts";
import { cortoInterno } from "./premios-cortos.ts";
import { ULTIMA_HISTORICA } from "./ultima-temporada.ts";

const [archivo, informe, salidaJson] = process.argv.slice(2);
if (!archivo || !informe) {
	throw new Error("Uso: node premios-formula.ts ARCHIVO.json INFORME.md [SALIDA.json]");
}
const L = JSON.parse(readFileSync(archivo, "utf8"));
const DESDE = 1931;
// (25/12/2026: hasta 1998; HASTA=1989 en el entorno, como el 17/12)
const HASTA = Number(process.env.HASTA ?? ULTIMA_HISTORICA);
const SIN_CUENTA = new Set(["ZPOY", "LMVP", "FMVP"]);
const LARGO = Math.sqrt(90 / 48); // quarterLengthFactor: 2 tiempos de 45'
const MPG_MIP = 20;
const ARCHIVO_ELEGIBLES = process.env.ELEGIBLES ?? new URL("../../data/argentina/premios/elegibles-1931-1998.json", import.meta.url).pathname;
const ELEGIBLES: Record<string, Record<string, Set<number>>> | undefined = existsSync(ARCHIVO_ELEGIBLES)
	? Object.fromEntries(
			Object.entries(JSON.parse(readFileSync(ARCHIVO_ELEGIBLES, "utf8")).temporadas as Record<string, Record<string, number[]>>).map(([t, v]) => [
				t,
				Object.fromEntries(Object.entries(v).map(([k, xs]) => [k, new Set(xs)])),
			]),
		)
	: undefined;

const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const abbrev = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
const temporadaClub = new Map<string, any>();
const partidosDelAnio = new Map<number, number>();
for (const t of L.teams) {
	for (const r of t.seasons ?? []) {
		temporadaClub.set(`${t.tid}|${r.season}`, r);
		if ((r.gp ?? 0) > (partidosDelAnio.get(r.season) ?? 0)) {
			partidosDelAnio.set(r.season, r.gp);
		}
	}
}
const winpDe = (r: any) => {
	const tot = (r?.won ?? 0) + (r?.lost ?? 0) + (r?.otl ?? 0) + (r?.tied ?? 0);
	return tot > 0 ? ((r.won ?? 0) + 0.5 * (r.tied ?? 0)) / tot : 0;
};

// Fila de la temporada regular de un jugador, como la arma el juego para los
// premios (por partido; con dos clubes, sumada)
const SUMAS = ["gp", "gs", "min", "pts", "ast", "tov", "blk", "drb", "orb", "stl", "fg", "fga", "ft", "fta", "tp", "tpa"];
// (desde el 30/12/2026 (4), también pm100: la diferencia de gol con él en cancha cada 100
// posesiones, que usan las fórmulas nuevas; con dos clubes, por minutos, como el juego)
const POR_MINUTO = ["per", "obpm", "dbpm", "astp", "pm100"];
const fila = (rs: any[]) => {
	const t: Record<string, number> = {};
	for (const k of SUMAS) {
		t[k] = rs.reduce((a, r) => a + (r[k] ?? 0), 0);
	}
	const min = t.min!;
	for (const k of POR_MINUTO) {
		t[k] = min > 0 ? rs.reduce((a, r) => a + (r[k] ?? 0) * (r.min ?? 0), 0) / min : (rs.at(-1)[k] ?? 0);
	}
	const gp = t.gp!;
	const v: Record<string, number> = {
		gp,
		gs: t.gs!,
		per: t.per!,
		obpm: t.obpm!,
		dbpm: t.dbpm!,
		astp: t.astp!,
		pm100: t.pm100!,
		tsp: t.fga! + 0.44 * t.fta! > 0 ? (100 * t.pts!) / (2 * (t.fga! + 0.44 * t.fta!)) : 0,
	};
	for (const k of ["min", "pts", "ast", "tov", "blk", "drb", "orb", "stl"]) {
		v[k] = gp > 0 ? t[k]! / gp : 0;
	}
	const tid = rs.at(-1).tid as number;
	const club = temporadaClub.get(`${tid}|${rs[0].season}`);
	v.winp = winpDe(club);
	v.teamGp = club?.gp ?? 0;
	v.seasonFraction = 1;
	return { v, tid };
};

type Jug = { p: any; pos: string; v: Record<string, number>; tid: number; filas: Map<number, Record<string, number>>; primera: number; clubPj: number };
const porAnio = new Map<number, Jug[]>();
const CLUB_PJ = new Map<string, number>();
for (const p of L.players) {
	const porTemp = new Map<number, any[]>();
	for (const r of p.stats ?? []) {
		if (!r.playoffs && r.gp > 0) {
			porTemp.set(r.season, [...(porTemp.get(r.season) ?? []), r]);
		}
	}
	if (porTemp.size === 0) {
		continue;
	}
	const filas = new Map<number, Record<string, number>>();
	for (const [s, rs] of porTemp) {
		filas.set(s, fila(rs).v);
	}
	const primera = Math.min(...(p.stats ?? []).filter((r: any) => r.gp > 0).map((r: any) => r.season));
	for (const [s, rs] of porTemp) {
		CLUB_PJ.set(`${p.pid}|${s}`, Math.max(1, ...rs.map((r: any) => temporadaClub.get(`${r.tid}|${s}`)?.gp ?? 0)));
	}
	for (const [s, rs] of porTemp) {
		if (s < DESDE || s > HASTA) {
			continue;
		}
		const pos = (p.ratings ?? []).findLast((r: any) => r.season === s)?.pos ?? p.ratings?.at(-1)?.pos;
		const { v, tid } = fila(rs);
		// Partidos del club (con dos clubes, el que más jugó), como la revisión de los partidos
		const clubPj = Math.max(1, ...rs.map((r: any) => temporadaClub.get(`${r.tid}|${s}`)?.gp ?? 0));
		porAnio.set(s, [...(porAnio.get(s) ?? []), { p, pos, v, tid, filas, primera, clubPj }]);
	}
}

// Fórmulas del juego → funciones (^ es potencia; min y max, también funciones)
const VARS = ["gp", "gs", "min", "pts", "ast", "tov", "blk", "drb", "orb", "stl", "per", "obpm", "dbpm", "astp", "pm100", "tsp", "winp", "teamGp", "seasonFraction"];
const compiladas = new Map<string, (v: Record<string, number>) => number>();
const evaluar = (formula: string, v: Record<string, number>) => {
	let f = compiladas.get(formula);
	if (!f) {
		const js = formula.replace(/\bmin\(/g, "__MIN(").replace(/\bmax\(/g, "__MAX(").replace(/\^/g, "**");
		const g = new Function("__MIN", "__MAX", ...VARS, `return (${js});`);
		f = (x) => g(Math.min, Math.max, ...VARS.map((k) => x[k] ?? 0));
		compiladas.set(formula, f);
	}
	const r = f(v);
	return Number.isNaN(r) ? -Infinity : r;
};

// Ganadores guardados: la página de cada temporada
const guardados = new Map<string, any>();
for (const e of L.awards ?? []) {
	for (const a of e.awards ?? []) {
		guardados.set(`${e.season}|${cortoInterno(a.shortName)}`, a);
	}
}
const porPid = new Map<number, any>(L.players.map((p: any) => [p.pid, p]));
const quien = (pid: number, tid?: number) => {
	const p = porPid.get(pid);
	return p ? `${nombreDe(p)} (${tid !== undefined ? abbrev.get(tid) : "?"})` : `pid ${pid}`;
};

type Fila = {
	anio: number;
	premio: string;
	equipo: boolean;
	actual: { pid: number; tid: number }[];
	formula: { pid: number; tid: number; score: number }[];
	lugarActual: (number | null)[];
	puntos: [number, number][];
};
const resultados: Fila[] = [];
const anios = [...porAnio.keys()].sort((a, b) => a - b);
for (const s of anios) {
	const n = partidosDelAnio.get(s)!;
	const gala = premiosConPartidos(n);
	const jugadores = porAnio.get(s)!;
	for (const premio of gala as any[]) {
		const corto = premio.shortName as string;
		if (SIN_CUENTA.has(corto)) {
			continue;
		}
		const guardado = guardados.get(`${s}|${corto}`);
		if (!guardado) {
			continue;
		}
		let elegibles = jugadores;
		// (titularidades reales: 1970-1989 (formaciones de los anuarios; en 1967-1969 casi no registran entradas desde el banco: 0, 1 y 0 suplentes por la regla del juego), 1992 (las fichas de El Gráfico de cada fecha) y 1998 (las hojas "Sem."); en 1990-1991 y 1993-1997 son estimadas por los partidos del año (anuario_eg.py) y no distinguen al suplente: ahí, como antes de 1967, por partidos)
		// (26/12/2026: ROY, SUB y MIP con los candidatos de
		// premios/elegibles-1931-1998.json, de premios-elegibles.py: las reglas
		// del usuario, iguales en las cuatro herramientas; SUB, titular en menos
		// de 2/5 de los partidos de su club durante su estadía o la mitad o más
		// desde el banco; MIP, un jugador en ascenso, no un regreso; los
		// debutantes de 1931 que dio el usuario)
		const eleg = ELEGIBLES?.[String(s)];
		if (premio.bench) {
			elegibles = eleg ? elegibles.filter((j) => eleg.SUB.has(j.p.pid)) : elegibles.filter((j) => j.v.gs === 0 || j.v.gp / j.v.gs > 2);
		}
		if (premio.rookie) {
			elegibles = elegibles.filter((j) => j.primera === s && (!eleg || eleg.ROY.has(j.p.pid)));
		}
		if (premio.mip && eleg) {
			elegibles = elegibles.filter((j) => eleg.MIP.has(j.p.pid));
		}
		const formulaDe = (j: Jug) => premio.formulaByPos?.[j.pos] ?? premio.formula;
		let puntos: { j: Jug; score: number }[];
		if (premio.mip) {
			const corte = MPG_MIP * n * LARGO;
			puntos = elegibles
				.filter((j) => !(j.p.draft?.round === 1 && j.p.draft.year + 2 >= s))
				.filter((j) => {
					const antes = j.filas.get(s - 1);
					if (!antes) {
						return false;
					}
					return !(j.v.min * j.v.gp < MPG_MIP * j.v.teamGp * LARGO || antes.min * antes.gp < 0.5 * corte);
				})
				.map((j) => {
					const f = formulaDe(j);
					const hoy = evaluar(f, j.v);
					const viejas = [...j.filas]
						.filter(([t, x]) => t < s && x.min * x.gp >= corte / 2)
						.sort((a, b) => a[0] - b[0])
						.map(([, x]) => evaluar(f, { ...j.v, ...x, winp: j.v.winp, teamGp: j.v.teamGp, seasonFraction: 1 }));
					// Como el juego: el año anterior y el mejor, entre los que pasan el corte
					if (viejas.length === 0) {
						return { j, score: -Infinity };
					}
					return { j, score: 2 * hoy - viejas.at(-1)! - Math.max(...viejas) };
				});
		} else {
			puntos = elegibles.map((j) => ({ j, score: evaluar(formulaDe(j), j.v) }));
		}
		puntos = puntos.filter((x) => x.score > -Infinity).sort((a, b) => b.score - a.score || a.j.p.pid - b.j.p.pid);
		const equipo = premio.numTeams !== undefined;
		const cuantos = equipo ? 5 * premio.numTeams : 1;
		const formula = puntos.slice(0, cuantos).map((x) => ({ pid: x.j.p.pid, tid: x.j.tid, score: x.score }));
		const actual: { pid: number; tid: number }[] = equipo
			? (guardado.winner?.[0] ?? []).filter((w: any) => w.pid !== undefined)
			: (guardado.winner ?? []).slice(0, 1).filter((w: any) => w.pid !== undefined);
		const lugar = new Map(puntos.map((x, i) => [x.j.p.pid, i + 1]));
		resultados.push({
			anio: s,
			premio: corto,
			equipo,
			actual,
			formula,
			lugarActual: actual.map((w) => lugar.get(w.pid) ?? null),
			puntos: puntos.map((x) => [x.j.p.pid, Math.round(x.score * 1e4) / 1e4]),
		});
	}
}

// Informe
const NOMBRE: Record<string, string> = { BDO: "MVP" };
const ORDEN = ["BDO", "DPOY", "Golden Glove", "Golden Boot", "Playmaker Award", "ROY", "SUB", "MIP", "STR", "WNG", "N10", "MID", "FB", "CB", "TOTS-A", "TOTS-M", "TOTS-D", "All-Rookie"];
const lineas: string[] = [];
const resumen = new Map<string, { iguales: number; cambian: number }>();
let individualesCambian = 0;
let individuales = 0;
let lugaresEquipo = 0;
let lugaresEquipoCambian = 0;
for (const r of resultados) {
	const x = resumen.get(r.premio) ?? { iguales: 0, cambian: 0 };
	if (r.equipo) {
		const a = new Set(r.actual.map((w) => w.pid));
		const nuevos = r.formula.filter((w) => !a.has(w.pid)).length;
		lugaresEquipo += r.formula.length;
		lugaresEquipoCambian += nuevos;
		x.iguales += r.formula.length - nuevos;
		x.cambian += nuevos;
	} else {
		individuales += 1;
		if (r.actual[0]?.pid !== r.formula[0]?.pid) {
			individualesCambian += 1;
			x.cambian += 1;
		} else {
			x.iguales += 1;
		}
	}
	resumen.set(r.premio, x);
}
lineas.push(`# Premios 1931-1989 con las fórmulas del juego y los partidos de cada año (17/12/2026)`, "");
lineas.push(
	`Propuesta, sin aplicar: el ganador de cada premio según la cuenta del juego (\`tools/argentina/premios-formula.ts\`, sobre \`${archivo.split("/").pop()}\`), contra el guardado (tus listas con las revisiones que aceptaste). Fórmulas con los umbrales de los partidos del año (los del club que más jugó). Sin el FMVP: el juego lo da con los partidos de la final, que el archivo no guarda aparte.`,
	"",
);
lineas.push(`**Resumen:** de ${individuales} premios individuales, cambiaría el ganador en ${individualesCambian}; en los equipos ideales, ${lugaresEquipoCambian} de ${lugaresEquipo} lugares.`, "");
lineas.push("| Premio | Igual | Cambia |", "|---|---|---|");
for (const k of ORDEN) {
	const x = resumen.get(k);
	if (x) {
		lineas.push(`| ${NOMBRE[k] ?? k}${["TOTS-A", "TOTS-M", "TOTS-D", "All-Rookie"].includes(k) ? " (lugares)" : ""} | ${x.iguales} | ${x.cambian} |`);
	}
}
lineas.push("", "Por premio y, dentro de cada uno, por año. Entre paréntesis después de tu ganador: en qué lugar lo deja la fórmula (— = no entra: por ejemplo, no es suplente, debutante o no tiene temporada anterior). Partidos del año: los del club que más jugó.", "");
for (const k of ORDEN) {
	const dePremio = resultados.filter((r) => r.premio === k).sort((a, b) => a.anio - b.anio);
	if (dePremio.length === 0) {
		continue;
	}
	const nombre = NOMBRE[k] ?? k;
	const cambios: string[] = [];
	const iguales: number[] = [];
	for (const r of dePremio) {
		const pj = `${r.anio} (${partidosDelAnio.get(r.anio)} PJ)`;
		if (r.equipo) {
			const a = new Set(r.actual.map((w) => w.pid));
			const f = new Set(r.formula.map((w) => w.pid));
			const entran = r.formula.filter((w) => !a.has(w.pid));
			const salen = r.actual.filter((w) => !f.has(w.pid));
			if (entran.length > 0) {
				cambios.push(`- ${pj}: entran ${entran.map((w) => quien(w.pid, w.tid)).join(", ")}; salen ${salen.map((w) => quien(w.pid, w.tid)).join(", ")}`);
			} else {
				iguales.push(r.anio);
			}
		} else if (r.actual[0]?.pid !== r.formula[0]?.pid) {
			const lugar = r.lugarActual[0];
			const actual = r.actual[0] ? `${quien(r.actual[0].pid, r.actual[0].tid)} (${lugar ? `${lugar}.º` : "—"})` : "nadie";
			const nuevo = r.formula[0] ? quien(r.formula[0].pid, r.formula[0].tid) : "nadie";
			cambios.push(`- ${pj}: ${actual} → ${nuevo}`);
		} else {
			iguales.push(r.anio);
		}
	}
	lineas.push(`## ${nombre}`, "");
	lineas.push(cambios.length > 0 ? cambios.join("\n") : "- Sin cambios.");
	lineas.push("", `Iguales (${iguales.length}): ${iguales.length > 0 ? iguales.join(", ") : "ninguno"}.`, "");
}
writeFileSync(informe, `${lineas.join("\n")}\n`);
if (salidaJson) {
	// La parte de los partidos de su club que jugó cada uno, por año (para ver
	// quién era titular habitual)
	const cuotas: Record<number, Record<number, number>> = {};
	for (const [s, js] of porAnio) {
		cuotas[s] = Object.fromEntries(js.map((j) => [j.p.pid, Math.round((j.v.gp / j.clubPj) * 1000) / 1000]));
	}
	writeFileSync(salidaJson, `${JSON.stringify({ partidosDelAnio: Object.fromEntries([...partidosDelAnio].filter(([s]) => s >= DESDE && s <= HASTA)), cuotas, resultados })}\n`);
}
console.log(
	`Premios con la fórmula, ${anios[0]}-${anios.at(-1)}: ${individuales} individuales, ${individualesCambian} cambiarían; equipos ideales, ${lugaresEquipoCambian} de ${lugaresEquipo} lugares`,
);
for (const k of ORDEN) {
	const x = resumen.get(k);
	if (x) {
		console.log(`  ${NOMBRE[k] ?? k}: ${x.iguales} iguales, ${x.cambian} cambian`);
	}
}
