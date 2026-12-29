// Uso: RESUMEN=resumen.json REALES=premios-reales.json node tools/argentina/premios-calibracion/sim-gala.ts [PER_DIVISOR]
// (29/12/2026, con la liga simulada 2027 → 2068 del usuario; solo se lee.)
// Recalcula la gala del juego en cada temporada simulada con las fórmulas de
// premios.ts (las del archivo) y con el PER dividido por PER_DIVISOR en lugar
// de 15 (el juego oficial ahora da el PER medio en 15 con los 11 en cancha; las
// fórmulas se calibraron cuando daba 6,8: 15 × 2,2 = 33). Muestra:
// - cuántos ganadores coinciden con los que dio el juego (control de la cuenta);
// - los puestos de los ganadores con cada fórmula.
// RESUMEN sale de extraer.mjs; REALES, de sim-premios-reales.py.
import { readFileSync } from "node:fs";
import { filas, evaluar } from "./calc.ts";
import { PREMIOS } from "../premios.ts";
import { CORTO_JUEGO } from "../premios-cortos.ts";
const reales: Record<string, Record<string, number[]>> = JSON.parse(readFileSync(process.env.REALES!, "utf8"));
const divisor = Number(process.argv[2] ?? 33);
const variante = (a: any) => {
	const c = (f: string) => f.replaceAll("per/15", `per/${divisor}`);
	return { ...a, formula: a.formula ? c(a.formula) : a.formula, formulaByPos: a.formulaByPos ? Object.fromEntries(Object.entries(a.formulaByPos).map(([k, v]) => [k, c(v as string)])) : undefined };
};
const temporadas = Object.keys(reales).map(Number).sort((a, b) => a - b);
const cuenta = (lista: any[]) => {
	const pos: Record<string, Record<string, number>> = {};
	let iguales = 0, total = 0;
	for (const season of temporadas) {
		const fs = filas(season).map((f) => ({ ...f, seasonFraction: 1 }));
		for (const a of lista) {
			if (a.statRange !== undefined || a.mip || a.group === "conf") continue;
			const corto = CORTO_JUEGO[a.shortName] ?? a.shortName;
			const r = fs.filter((f) => (!a.bench || f.bench) && (!a.rookie || f.rookie)).map((f) => ({ f, s: evaluar(a, f as any) })).filter((x) => x.s > -500).sort((x, y) => y.s - x.s);
			const n = a.numTeams ? 5 : 1;
			const g = r.slice(0, n).map((x) => x.f);
			const real = reales[season]?.[corto] ?? [];
			for (const f of g) {
				(pos[corto] ??= {})[f.pos] = ((pos[corto] ??= {})[f.pos] ?? 0) + 1;
			}
			total += 1;
			if (g.length && g.every((f) => real.includes(f.pid))) iguales += 1;
		}
	}
	return { pos, iguales, total };
};
const hoy = cuenta(PREMIOS);
const nueva = cuenta(PREMIOS.map(variante));
console.log(`Temporadas ${temporadas[0]}-${temporadas.at(-1)}. Con las fórmulas del archivo, ganadores iguales a los del juego: ${hoy.iguales} de ${hoy.total} premios-año.`);
console.log(`Puestos de los ganadores: fórmula del archivo (per/15) → con per/${divisor}`);
const orden = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"];
for (const k of Object.keys(hoy.pos)) {
	const fmt = (d: Record<string, number> | undefined) => orden.filter((p) => d?.[p]).map((p) => `${p} ${d![p]}`).join(", ");
	console.log(`  ${k}: ${fmt(hoy.pos[k])}  →  ${fmt(nueva.pos[k])}`);
}
