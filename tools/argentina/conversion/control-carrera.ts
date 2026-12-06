// Control de la carrera completa de los retirados (conversion/carrera.ts,
// desde la v3.0). Uso:
//
//   node tools/argentina/conversion/control-carrera.ts ARCHIVO.json [ANTERIOR.json]
//
// Para cada temporada de cada retirado con carrera cargada:
// - están todas las columnas que guarda el juego (menos los récords de un
//   partido);
// - cuadran: 2 × FG + 3P + FT = PTS; FG ≤ FGA, 3P ≤ 3PA, FT ≤ FTA; las zonas
//   suman los tiros de 2 (intentados y convertidos); nada negativo; DD, TD y
//   QD en orden y no más que los partidos; titularidades no más que los
//   partidos;
// - por partido, contra las 37.007 temporadas del motor de su puesto (el de
//   esa temporada, desde la v3.5.8)
//   (motor-temporadas.json.gz): cuántas quedan por encima del récord del
//   motor (los puntos, a propósito con la opción C, aparte).
// Con ANTERIOR: asistencias y minutos por partido de antes y de ahora.
import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";

const [archivo, anterior] = process.argv.slice(2);
if (!archivo) {
	throw new Error("Uso: node control-carrera.ts ARCHIVO.json [ANTERIOR.json]");
}
const leer = (r: string) => JSON.parse(readFileSync(r, "utf8"));
const L = leer(archivo);
const A = anterior ? leer(anterior) : null;
const pool = JSON.parse(gunzipSync(readFileSync(new URL("../../../data/argentina/conversion/motor-temporadas.json.gz", import.meta.url))).toString());
const C: string[] = pool.columnas;
const col = (k: string) => C.indexOf(k);

const COLUMNAS = [
	"gp", "gs", "min", "fg", "fga", "fgAtRim", "fgaAtRim", "fgLowPost", "fgaLowPost", "fgMidRange", "fgaMidRange", "tp", "tpa",
	"ft", "fta", "pm", "orb", "drb", "ast", "tov", "stl", "blk", "ba", "pf", "pts", "dd", "td", "qd", "fxf", "per", "ewa", "astp",
	"blkp", "drbp", "orbp", "stlp", "trbp", "usgp", "drtg", "ortg", "pm100", "onOff100", "dws", "ows", "obpm", "dbpm", "vorp",
];
// Por partido, contra el récord del motor del puesto
const POR_PARTIDO: Record<string, (s: any) => number> = {
	puntos: (s) => s.pts / s.gp,
	asistencias: (s) => s.ast / s.gp,
	minutos: (s) => s.min / s.gp,
	rebotes: (s) => (s.orb + s.drb) / s.gp,
	robos: (s) => s.stl / s.gp,
	tapas: (s) => s.blk / s.gp,
	"tiros de campo": (s) => s.fga / s.gp,
	triples: (s) => s.tpa / s.gp,
	pérdidas: (s) => s.tov / s.gp,
};
const recordMotor = new Map<string, number>();
for (const x of pool.filas) {
	const s = Object.fromEntries(C.map((c, i) => [c, x[i]]));
	for (const [k, f] of Object.entries(POR_PARTIDO)) {
		const clave = `${s.pos}|${k}`;
		recordMotor.set(clave, Math.max(recordMotor.get(clave) ?? -Infinity, f(s)));
	}
}

const errores: string[] = [];
const arriba = new Map<string, string[]>();
let temporadas = 0;
const retirados = L.players.filter((p: any) => p.tid === -3 && p.stats?.length);
const anteriores = new Map<number, any>((A?.players ?? []).map((p: any) => [p.pid, p]));
const abbrev = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
const lineas: string[] = [];
for (const p of retirados) {
	const nombre = `${p.firstName} ${p.lastName}`;
	const pos = p.ratings.at(-1).pos;
	// El puesto de cada temporada (desde la v3.5.8 los históricos tienen uno
	// por temporada): el de su fila de ratings
	const posEn = new Map<number, string>(p.ratings.map((r: any) => [r.season, r.pos]));
	for (const s of p.stats) {
		temporadas += 1;
		const t = `${nombre} ${s.season} ${abbrev.get(s.tid)}`;
		const falta = COLUMNAS.filter((k) => typeof s[k] !== "number" || Number.isNaN(s[k]));
		if (falta.length) {
			errores.push(`${t}: faltan ${falta.join(", ")}`);
			continue;
		}
		const mal = (cond: boolean, que: string) => {
			if (!cond) {
				errores.push(`${t}: ${que}`);
			}
		};
		mal(2 * s.fg + s.tp + s.ft === s.pts, `2×FG + 3P + FT = ${2 * s.fg + s.tp + s.ft}, PTS = ${s.pts}`);
		mal(s.fg <= s.fga && s.tp <= s.tpa && s.ft <= s.fta, "convertidos > intentados");
		mal(s.fgaAtRim + s.fgaLowPost + s.fgaMidRange === s.fga - s.tpa, "las zonas no suman los tiros de 2 intentados");
		mal(s.fgAtRim + s.fgLowPost + s.fgMidRange === s.fg - s.tp, "las zonas no suman los tiros de 2 convertidos");
		mal(s.fgAtRim <= s.fgaAtRim && s.fgLowPost <= s.fgaLowPost && s.fgMidRange <= s.fgaMidRange, "zona con más convertidos que intentados");
		mal(
			["gs", "min", "fg", "fga", "tp", "tpa", "ft", "fta", "orb", "drb", "ast", "tov", "stl", "blk", "ba", "pf", "pts", "dd", "td", "qd", "fxf", "fgAtRim", "fgaAtRim", "fgLowPost", "fgaLowPost", "fgMidRange", "fgaMidRange"].every((k) => s[k] >= 0),
			"algo negativo",
		);
		mal(s.gs <= s.gp && s.dd <= s.gp && s.td <= s.dd && s.qd <= s.td && s.fxf <= s.gp, "titularidades o hazañas de más");
		mal(s.ba <= s.fga - s.tpa, "más tapas recibidas que tiros de 2");
		mal(!Object.keys(s).some((k) => k.endsWith("Max")), "tiene récords de un partido");
		for (const [k, f] of Object.entries(POR_PARTIDO)) {
			const ps = posEn.get(s.season) ?? pos;
			if (s.gp >= 10 && f(s) > recordMotor.get(`${ps}|${k}`)!) {
				arriba.set(k, [...(arriba.get(k) ?? []), `${t}${ps === pos ? "" : ` [${ps}]`} (${f(s).toFixed(1)}; récord ${recordMotor.get(`${ps}|${k}`)!.toFixed(1)})`]);
			}
		}
	}
	// Resumen del jugador, y contra la versión anterior
	const tot = (ss: any[], k: string) => ss.reduce((a, s) => a + (s[k] ?? 0), 0);
	const gp = tot(p.stats, "gp");
	const pd = (ss: any[], k: string) => (tot(ss, k) / tot(ss, "gp")).toFixed(1);
	let antes = "";
	const q = anteriores.get(p.pid);
	if (q?.stats?.length) {
		const maxAst = (ss: any[]) => Math.max(...ss.filter((s) => s.gp >= 10).map((s) => (s.ast ?? 0) / s.gp)).toFixed(1);
		antes = `; antes: ${pd(q.stats, "ast")} asistencias (máx. ${maxAst(q.stats)}), ${pd(q.stats, "min")} minutos`;
		antes += `; ahora: máx. de asistencias ${maxAst(p.stats)}`;
	}
	lineas.push(
		`${nombre} (${pos}): ${gp} PJ; por partido ${pd(p.stats, "pts")} puntos, ${pd(p.stats, "ast")} asistencias, ${(
			(tot(p.stats, "orb") + tot(p.stats, "drb")) / gp
		).toFixed(1)} rebotes, ${pd(p.stats, "stl")} robos, ${pd(p.stats, "blk")} tapas, ${pd(p.stats, "min")} minutos; PER medio ${(
			p.stats.reduce((a: number, s: any) => a + s.per * s.min, 0) / tot(p.stats, "min")
		).toFixed(1)}; WS ${(tot(p.stats, "ows") + tot(p.stats, "dws")).toFixed(1)}${antes}`,
	);
}
console.log(`${retirados.length} retirados con carrera, ${temporadas} temporadas\n`);
console.log(lineas.join("\n"));
console.log(`\nTemporadas que no cuadran o con columnas de menos: ${errores.length}`);
for (const e of errores.slice(0, 30)) {
	console.log(`  ${e}`);
}
console.log("\nTemporadas de 10 partidos o más por encima del récord del motor de su puesto:");
for (const k of Object.keys(POR_PARTIDO)) {
	const xs = arriba.get(k) ?? [];
	console.log(`  ${k}: ${xs.length}${k === "puntos" ? " (a propósito: opción C, Labruna arriba del techo)" : ""}${xs.length ? ": " + xs.join("; ") : ""}`);
}
if (errores.length) {
	process.exitCode = 1;
}
