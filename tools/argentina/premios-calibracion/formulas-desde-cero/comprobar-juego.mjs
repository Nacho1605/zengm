// Comprueba con el lector de fórmulas del juego (copia de src/worker/util/FormulaEvaluator)
// y la lista de variables del juego (src/common/constants: las tablas de estadísticas)
// que cada fórmula de la gala se puede leer.
globalThis.__SPORT = "basketball"; globalThis.__NODE_ENV = "production";
const { PLAYER_STATS_TABLES, getPlayerStatsTableStats } = await import(new URL("../../../../src/common/constants.ts", import.meta.url).href);
const { FormulaEvaluator } = await import(new URL("../FormulaEvaluator.ts", import.meta.url).href);
const { PREMIOS, PREMIOS_HISTORIA } = await import(new URL("../../premios.ts", import.meta.url).href);
const normales = [...new Set([...Object.values(PLAYER_STATS_TABLES).flatMap((x) => getPlayerStatsTableStats(x.stats)), "seasonFraction", "teamGp", "winp", "numWon", "numWonConsecutive", "teamWs"])];
// la serie de la final: estadísticas crudas y derivadas (sin ws, ws48, bpm) y "won"
const serie = ["gp", "gs", "min", "fg", "fga", "tp", "tpa", "ft", "fta", "orb", "drb", "trb", "ast", "tov", "stl", "blk", "ba", "pf", "pts", "pm", "gmsc", "tsp", "fgp", "efg", "won"];
let n = 0, errores = 0;
for (const lista of [PREMIOS, PREMIOS_HISTORIA]) {
	for (const a of lista) {
		const vars = a.statRange === -1 ? serie : normales;
		for (const f of [a.formula, ...Object.values(a.formulaByPos ?? {})]) {
			n++;
			try {
				const e = new FormulaEvaluator(f, vars, ["numWon", "numWonConsecutive"]);
				const fila = Object.fromEntries(vars.map((k) => [k, 1]));
				const r = e.evaluate(fila);
				if (!Number.isFinite(r)) throw new Error("no da un número: " + r);
			} catch (err) {
				errores++;
				console.log(a.shortName, f.slice(0, 80), err.message);
			}
		}
	}
}
console.log(`${n} fórmulas, ${errores} con error; pm100 en las variables: ${normales.includes("pm100")}, pm en la serie: ${serie.includes("pm")}`);
