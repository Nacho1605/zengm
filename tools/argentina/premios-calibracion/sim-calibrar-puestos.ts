// Uso: RESUMENES=resumen1.json,resumen2.json node tools/argentina/premios-calibracion/sim-calibrar-puestos.ts VERSION.json [SALIDA.json]
// (FACTORES=archivo.json: sin búsqueda, mira esos factores; LISTA=premio: los ganadores de cada año, antes y después)
// (29/12/2026 (11); el usuario: "Libertad creativa para corregir cosas", con sus
// ligas simuladas 2027 → 2040 y 2027 → 2068: solo se leen.)
// Recalibra los factores por puesto de los premios de la gala que mezclan
// puestos (premios.ts, FACTORES) para que, en las temporadas simuladas, los
// ganadores se repartan por puesto como los premios que dio el usuario en
// 1967-2026 (los cuenta en VERSION.json: el ganador de cada premio y año, con
// el puesto de esa temporada; medio voto más a cada puesto que puede ganarlo,
// para no dejar a ninguno en cero por pocos casos). El TOTS-D, con la regla del
// usuario desde 1962: 3 centrales y 2 laterales (30 % FC, 30 % PF, 40 % GF).
// Cómo: cada fórmula es factor × parte + resto (el resto, lo que suma el
// equipo: 0,3 × % de victorias), así que se calcula una vez cada parte con la
// cuenta del juego (FormulaEvaluator) y se buscan los factores paso a paso
// (en cada vuelta, el cambio de un factor que más baja el error: la suma de
// las diferencias entre lo que sale y la meta).
// Los RESUMENES salen de extraer.mjs.
import { readFileSync, writeFileSync } from "node:fs";
import { FormulaEvaluator } from "./FormulaEvaluator.ts";
import { premiosConFactores, FACTORES_V3_11_7 } from "../premios.ts";

const [version, salida] = process.argv.slice(2);
if (!version) throw new Error("Uso: RESUMENES=a.json,b.json node sim-calibrar-puestos.ts VERSION.json [SALIDA.json]");
const POS = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"];
const VARS = ["gp", "gs", "min", "pts", "ast", "tov", "blk", "drb", "stl", "trb", "per", "obpm", "dbpm", "astp", "tsp", "winp", "seasonFraction"];

// Premios a calibrar: puestos que pueden ganarlo, cuántos ganan por año, los
// grupos de puestos con el mismo factor (los centrales, juntos) y cuántos de
// arriba se cuentan en cada año (en
// los premios de uno, los tres primeros: con uno solo, un jugador que gana
// muchos años decide el reparto de toda la liga).
const CENTRALES = [["C"], ["FC", "PF"], ["GF"], ["G"], ["SG"], ["PG"], ["SF"], ["F"]];
const PREMIOS: Record<string, { puestos: string[]; n: number; corto: string; grupos: string[][] }> = {
	BDO: { puestos: POS, n: 3, corto: "MVP", grupos: CENTRALES },
	ROY: { puestos: POS, n: 3, corto: "ROY", grupos: CENTRALES },
	"All-Rookie": { puestos: POS, n: 5, corto: "AllRookie", grupos: CENTRALES },
	// sin el arquero, como hasta ahora (tiene el Guante)
	DPOY: { puestos: ["FC", "PF", "GF", "G"], n: 3, corto: "DPOY", grupos: [["FC", "PF"], ["GF"], ["G"]] },
	SUB: { puestos: ["FC", "PF", "GF", "G", "SG", "PG", "SF", "F"], n: 3, corto: "SUB", grupos: CENTRALES.slice(1) },
	MID: { puestos: ["G", "SG"], n: 3, corto: "MID", grupos: [["G"], ["SG"]] },
	// los dos centrales (pie derecho y pie izquierdo) son el mismo puesto: con
	// factores distintos, el reparto entre ellos cambia de una época a la otra
	CB: { puestos: ["FC", "PF"], n: 3, corto: "CB", grupos: [["FC", "PF"]] },
	"TOTS-D": { puestos: ["FC", "PF", "GF"], n: 5, corto: "TOTSD", grupos: [["FC", "PF"], ["GF"]] },
	"TOTS-M": { puestos: ["G", "SG", "PG"], n: 5, corto: "TOTSM", grupos: [["G"], ["SG"], ["PG"]] },
	"TOTS-A": { puestos: ["SF", "F"], n: 5, corto: "TOTSA", grupos: [["SF"], ["F"]] },
};

// Metas: los premios del usuario de 1967-2026
const B = JSON.parse(readFileSync(version, "utf8"));
const cuentaHist: Record<string, Record<string, number>> = {};
for (const p of B.players) {
	const pos = new Map<number, string>();
	for (const r of p.ratings) pos.set(r.season, r.pos);
	for (const a of p.awards ?? []) {
		if (!a.shortName || (a.rank ?? 1) !== 1 || a.season < 1967 || a.season > 2026) continue;
		const ps = pos.get(a.season);
		if (!ps) continue;
		(cuentaHist[a.shortName] ??= {})[ps] = (cuentaHist[a.shortName]![ps] ?? 0) + 1;
	}
}
const META: Record<string, Record<string, number>> = {};
for (const [k, d] of Object.entries(PREMIOS)) {
	if (k === "TOTS-D") {
		META[k] = { FC: 0.3, PF: 0.3, GF: 0.4 };
		continue;
	}
	const c = cuentaHist[d.corto] ?? {};
	const tot = d.puestos.reduce((s, p) => s + (c[p] ?? 0) + 0.5, 0);
	META[k] = Object.fromEntries(d.puestos.map((p) => [p, ((c[p] ?? 0) + 0.5) / tot]));
}

// Filas de las temporadas simuladas (como calc.ts, con seasonFraction 1: así
// la ve el juego al dar los premios)
type Fila = Record<string, number> & { pos: string; bench: boolean; rookie: boolean; n: string };
const temporadas: Fila[][] = [];
const ligaDe: number[] = [];
const ligas: string[] = [];
for (const archivo of (process.env.RESUMENES ?? "").split(",").filter(Boolean)) {
	const R = JSON.parse(readFileSync(archivo, "utf8"));
	ligas.push(archivo);
	const winp = new Map<string, number>();
	for (const t of R.T) for (const s of t.seasons) { const gp = s.won + s.lost + (s.tied ?? 0); if (gp) winp.set(`${t.tid}|${s.season}`, (s.won + 0.5 * (s.tied ?? 0)) / gp); }
	const ult = Math.max(...R.T.flatMap((t: any) => t.seasons.filter((s: any) => s.won + s.lost + (s.tied ?? 0) > 0).map((s: any) => s.season)));
	for (let season = 2027; season <= ult; season++) {
		const out: Fila[] = [];
		for (const p of R.P) {
			const rows = p.stats.filter((s: any) => s.season === season && !s.playoffs && s.gp > 0);
			if (!rows.length) continue;
			const sum = (k: string) => rows.reduce((a: number, r: any) => a + (r[k] ?? 0), 0);
			const minT = sum("min");
			const pond = (k: string) => (minT > 0 ? rows.reduce((a: number, r: any) => a + (r[k] ?? 0) * r.min, 0) / minT : 0);
			const gp = sum("gp");
			const last = rows.at(-1);
			const tsa = sum("fga") + 0.44 * sum("fta");
			const gs = sum("gs");
			const f: any = {
				pos: p.pos[season] ?? Object.values(p.pos).at(-1), gp, gs, min: minT / gp, pts: sum("pts") / gp, ast: sum("ast") / gp, tov: sum("tov") / gp,
				blk: sum("blk") / gp, drb: sum("drb") / gp, stl: sum("stl") / gp, trb: (sum("drb") + sum("orb")) / gp,
				per: pond("per"), obpm: pond("obpm"), dbpm: pond("dbpm"), astp: pond("astp"), tsp: tsa > 0 ? (100 * sum("pts")) / (2 * tsa) : 0,
				winp: winp.get(`${last.tid}|${season}`) ?? 0.5, seasonFraction: 1,
				bench: gs === 0 || gp / gs > 2, rookie: p.draft?.year === season - 1, n: `${p.n} (${season})`,
			};
			out.push(f);
		}
		temporadas.push(out);
		ligaDe.push(season <= 2039 ? 0 : 1);
	}
}
console.log(`${temporadas.length} temporadas simuladas`);

// Parte (con factor 1) y resto (con factor 0) de cada fila en cada premio
const conFactor = (v: number) => Object.fromEntries(Object.entries(PREMIOS).map(([k, d]) => [k, Object.fromEntries(d.puestos.map((p) => [p, v]))]));
const uno = premiosConFactores(conFactor(1));
const cero = premiosConFactores(conFactor(0));
const resultado: Record<string, Record<string, number>> = {};
const dados: Record<string, Record<string, number>> | undefined = process.env.FACTORES ? JSON.parse(readFileSync(process.env.FACTORES, "utf8")) : undefined;
const informe: string[] = [];
const pct = (d: Record<string, number>, ps: string[]) => ps.map((p) => `${p} ${Math.round(100 * (d[p] ?? 0))}`).join(", ");
for (const [k, d] of Object.entries(PREMIOS)) {
	const a1 = uno.find((a: any) => a.shortName === k)!;
	const a0 = cero.find((a: any) => a.shortName === k)!;
	const ev1 = Object.fromEntries(d.puestos.map((p) => [p, new FormulaEvaluator(a1.formulaByPos?.[p] ?? a1.formula, VARS, [])]));
	const ev0 = Object.fromEntries(d.puestos.map((p) => [p, new FormulaEvaluator(a0.formulaByPos?.[p] ?? a0.formula, VARS, [])]));
	// por temporada, los candidatos: [puesto, parte, resto]
	const cands = temporadas.map((fs) =>
		fs
			.filter((f) => d.puestos.includes(f.pos) && (!a1.bench || f.bench) && (!a1.rookie || f.rookie))
			.map((f) => {
				const s1 = ev1[f.pos]!.evaluate(f as any) as number;
				const s0 = ev0[f.pos]!.evaluate(f as any) as number;
				return [f.pos, s1 - s0, s0, f.n] as [string, number, number, string];
			}),
	);
	// fac[p] null: puesto afuera (como FUERA en premios.ts: -1000)
	const reparto = (fac: Record<string, number | null>, liga?: number, cuantos = d.n, lista?: string[]) => {
		const c: Record<string, number> = {};
		let n = 0;
		for (const [i, cs] of cands.entries()) {
			if (liga !== undefined && ligaDe[i] !== liga) continue;
			const top = cs.map(([p, x, r, nom]) => [p, fac[p] === null ? -1000 : fac[p]! * x + r, nom] as [string, number, string]).sort((u, v) => v[1] - u[1]).slice(0, cuantos);
			if (lista) lista.push(top.map(([p, , nom]) => `${p} ${nom}`).join(", "));
			for (const [p] of top) { c[p] = (c[p] ?? 0) + 1; n += 1; }
		}
		return Object.fromEntries(d.puestos.map((p) => [p, (c[p] ?? 0) / (n || 1)]));
	};
	// error: la suma, por grupo, de la diferencia entre lo que sale y la meta
	const error = (r: Record<string, number>) =>
		d.grupos.reduce((s, g) => s + Math.abs(g.reduce((t, p) => t + (r[p] ?? 0) - META[k]![p]!, 0)), 0);
	const viejo = FACTORES_V3_11_7[k] ?? {};
	const r0 = reparto(Object.fromEntries(d.puestos.map((p) => [p, p in viejo ? viejo[p]! : null])));
	if (process.env.BARRIDO === k) {
		// el reparto según el factor de un puesto (BARRIDO=premio, PUESTO=puesto), con los demás como en la v3.11.7
		const pp = process.env.PUESTO!;
		for (const x of [0.4, 0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 1, 1.1, 1.2]) {
			const f = Object.fromEntries(d.puestos.map((p) => [p, p === pp ? x : p in viejo ? viejo[p]! : 0.9]));
			console.log(`  ${k} ${pp} ×${x}: ${pct(reparto(f), d.puestos)}`);
		}
	}
	// Búsqueda por grupo, con todos los valores de 0,30 a 1,80 (de a 0,01): la
	// respuesta de un puesto puede ser plana y después muy empinada (el arquero
	// en el Balón de Oro pasa de 0 % a 17 % entre 1 y 1,2). Entre dos valores con
	// casi el mismo error, el más cerca de la v3.11.7 (un 0,05 de error por cada
	// 100 % de cambio), y se repite hasta que ningún grupo cambia.
	const base = (g: string[]) => viejo[g[0]!] ?? 0.85;
	const castigo = (fac: Record<string, number>) => d.grupos.reduce((s, g) => s + 0.05 * Math.abs(Math.log(fac[g[0]!]! / base(g))), 0);
	let fac: Record<string, number> = Object.fromEntries(d.grupos.flatMap((g) => g.map((p) => [p, base(g)])));
	let actual = error(reparto(fac)) + castigo(fac);
	// FACTORES=archivo.json: sin búsqueda, esos factores (para mirarlos)
	if (dados) fac = { ...dados[k]! };
	for (let vuelta = 0; vuelta < (dados ? 0 : 20); vuelta++) {
		let cambio = false;
		for (const g of d.grupos) {
			for (let v = 0.3; v <= 1.8001; v += 0.01) {
				const prueba = { ...fac, ...Object.fromEntries(g.map((p) => [p, Math.round(v * 100) / 100])) };
				const e = error(reparto(prueba)) + castigo(prueba);
				if (e < actual - 1e-9) {
					fac = prueba;
					actual = e;
					cambio = true;
				}
			}
		}
		if (!cambio) break;
	}
	const mejor = { fac };
	resultado[k] = Object.fromEntries(d.puestos.map((p) => [p, Math.round(mejor.fac[p]! * 100) / 100]));
	const rFinal = reparto(resultado[k]!);
	const porLiga = ["2027-2039", "2040 en adelante"].map((l, i) => `    ${l}: v3.11.7 ${pct(reparto(Object.fromEntries(d.puestos.map((p) => [p, p in viejo ? viejo[p]! : null])), i), d.puestos)} → nuevos ${pct(reparto(resultado[k]!, i), d.puestos)}`).join("\n");
	const fac0 = Object.fromEntries(d.puestos.map((p) => [p, p in viejo ? viejo[p]! : null]));
	const ganadores = d.n === 3 ? "\n" + ["2027-2039", "2040 en adelante"].map((l, i) => `    ganadores ${l}: v3.11.7 ${pct(reparto(fac0, i, 1), d.puestos)} → nuevos ${pct(reparto(resultado[k]!, i, 1), d.puestos)}`).join("\n") : "";
	if (process.env.LISTA === k) {
		const antes: string[] = [];
		const ahora: string[] = [];
		reparto(fac0, undefined, 1, antes);
		reparto(resultado[k]!, undefined, 1, ahora);
		for (const [i, a] of antes.entries()) console.log(`  ${a === ahora[i] ? "  " : "≠ "}${a}  →  ${ahora[i]}`);
	}
	informe.push(`${k} (${d.n} de arriba por año)\n  meta (premios del usuario 1967-2026): ${pct(META[k]!, d.puestos)}\n  con los factores de la v3.11.7 ${JSON.stringify(viejo)}: ${pct(r0, d.puestos)} (error ${error(r0).toFixed(2)})\n  con los nuevos ${JSON.stringify(resultado[k])}: ${pct(rFinal, d.puestos)} (error ${error(rFinal).toFixed(2)})\n${porLiga}${ganadores}`);
}
console.log(informe.join("\n"));
if (salida) writeFileSync(salida, JSON.stringify(resultado, null, "\t") + "\n");
