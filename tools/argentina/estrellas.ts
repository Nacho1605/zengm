// Estrellas (All-Star) de las temporadas con premios a mano (1931-1989; desde
// el 08/12/2026). El usuario: "Vamos a darles All-Star a todos los BDO, FMVP,
// TOTS-A, TOTS-M, TOTS-D, Golden Boot, Golden Glove y Playmaker Award. (Salvo
// el 1948 FMVP que fue elegido por motivos especiales – ese no es All-Star)
// Luego, rellenaremos cada año con la fórmula tradicional hasta llegar al
// límite."
//
// - Cada temporada antes de la primera del juego (2026): los ganadores de esos
//   premios (los de premios-a-mano.ts, el paso anterior).
// - Hasta el límite del juego con una sola zona (antes de 2026 había una):
//   2 × allStarNum (36), con la cuenta del juego
//   (src/worker/core/allStar/create.ts): 2,5 × EWA + WS de la temporada, con
//   todos sus clubes, y desempate por OVR.
// - El EWA es el de la carrera, sin el retoque de puesto-oficial.ts (solo
//   sirve para el puesto que muestra la ficha): por eso este paso va antes.
// - Veiga 1948 (el FMVP de la huelga) no era Estrella: ni por el premio ni por
//   la cuenta. Desde el 10/12/2026 el FMVP de 1948 es Cerviño (el usuario:
//   "considero necesario realizar un cambio en el FMVP de 1948") y no hay
//   excepciones: SIN_ESTRELLA queda vacío, por si vuelve a hacer falta.
//
// El juego guarda la Estrella como premio del jugador ({season, type:
// "All-Star"}): sale en la ficha y cuenta en el GOAT (allStar).
//
// Uso (lo corre armar-v2.sh): node tools/argentina/estrellas.ts ENTRADA.json SALIDA.json
import { readFileSync, writeFileSync } from "node:fs";
import { cortoInterno } from "./premios-cortos.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node estrellas.ts ENTRADA.json SALIDA.json");
}
const L = JSON.parse(readFileSync(entrada, "utf8"));
const ga = Array.isArray(L.gameAttributes) ? Object.fromEntries(L.gameAttributes.map((x: any) => [x.key, x.value])) : L.gameAttributes;
const TEMPORADA: number = ga.startingSeason ?? ga.season;
const LIMITE = 2 * ga.allStarNum;
const PREMIOS = ["BDO", "FMVP", "TOTS-A", "TOTS-M", "TOTS-D", "Golden Boot", "Golden Glove", "Playmaker Award"];
// Premios que no dan la Estrella: temporada y premio
// Hasta el 10/12/2026: [{ temporada: 1948, premio: "FMVP", motivo: "la huelga de 1948: las últimas cinco fechas, con suplentes" }]
const SIN_ESTRELLA: { temporada: number; premio: string; motivo: string }[] = [];

const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const premioDe = (a: any) => (typeof a.shortName === "string" ? cortoInterno(a.shortName) : undefined);

if (L.players.some((p: any) => (p.awards ?? []).some((a: any) => a.type === "All-Star" && a.season < TEMPORADA))) {
	throw new Error("Ya hay Estrellas antes de la primera temporada del juego: este paso va después de premios-a-mano.ts, que las borra");
}

// Temporadas: las que tienen alguno de esos premios
const temporadas = [
	...new Set(
		L.players.flatMap((p: any) => (p.awards ?? []).filter((a: any) => a.season < TEMPORADA && PREMIOS.includes(premioDe(a)!)).map((a: any) => a.season as number)),
	),
].sort((a, b) => a - b);

const errores: string[] = [];
let porPremio = 0;
let porCuenta = 0;
const avisos: string[] = [];
for (const s of temporadas) {
	// Los excluidos: el jugador del premio sin Estrella, en esa temporada
	const fuera = new Set<any>();
	for (const x of SIN_ESTRELLA.filter((x) => x.temporada === s)) {
		const ps = L.players.filter((p: any) => (p.awards ?? []).some((a: any) => a.season === s && premioDe(a) === x.premio));
		if (ps.length !== 1) {
			errores.push(`${s}: ${x.premio}: ${ps.length} ganadores (se esperaba uno, sin Estrella)`);
			continue;
		}
		fuera.add(ps[0]);
		const otros = (ps[0].awards ?? []).filter((a: any) => a.season === s && PREMIOS.includes(premioDe(a)!) && premioDe(a) !== x.premio);
		if (otros.length > 0) {
			errores.push(`${s}: ${nombreDe(ps[0])} no es Estrella por el ${x.premio}, pero también ganó ${otros.map(premioDe).join(", ")}`);
		}
		avisos.push(`${s}: ${nombreDe(ps[0])} (${x.premio}) sin Estrella: ${x.motivo}`);
	}

	// Los de los premios
	const elegidos = new Set<any>();
	for (const p of L.players) {
		if (!fuera.has(p) && (p.awards ?? []).some((a: any) => a.season === s && PREMIOS.includes(premioDe(a)!))) {
			elegidos.add(p);
		}
	}
	const deP = elegidos.size;
	if (deP > LIMITE) {
		errores.push(`${s}: ${deP} Estrellas por los premios, más que el límite (${LIMITE})`);
		continue;
	}

	// El resto, con la cuenta del juego: 2,5 × EWA + WS de la temporada
	const candidatos: { p: any; puntaje: number; ovr: number }[] = [];
	for (const p of L.players) {
		if (elegidos.has(p) || fuera.has(p)) {
			continue;
		}
		const filas = (p.stats ?? []).filter((r: any) => r.season === s && !r.playoffs && r.gp > 0);
		if (filas.length === 0) {
			continue;
		}
		const ewa = filas.reduce((a: number, r: any) => a + (r.ewa ?? 0), 0);
		const ws = filas.reduce((a: number, r: any) => a + (r.ows ?? 0) + (r.dws ?? 0), 0);
		const ovr = (p.ratings ?? []).find((r: any) => r.season === s)?.ovr ?? 0;
		candidatos.push({ p, puntaje: 2.5 * ewa + ws, ovr });
	}
	candidatos.sort((a, b) => b.puntaje - a.puntaje || b.ovr - a.ovr);
	for (const c of candidatos.slice(0, LIMITE - deP)) {
		elegidos.add(c.p);
	}
	if (elegidos.size !== LIMITE) {
		errores.push(`${s}: ${elegidos.size} Estrellas (el límite es ${LIMITE})`);
	}
	for (const p of elegidos) {
		p.awards.push({ season: s, type: "All-Star" });
		p.awards.sort((a: any, b: any) => a.season - b.season);
	}
	porPremio += deP;
	porCuenta += elegidos.size - deP;
}
if (errores.length > 0) {
	throw new Error(`Estrellas, ${errores.length} problemas:\n${errores.join("\n")}`);
}
writeFileSync(salida, JSON.stringify(L));
console.log(
	`Estrellas: ${temporadas.length} temporadas (${temporadas[0]}-${temporadas.at(-1)}), ${LIMITE} por temporada: ${porPremio} por los premios (${PREMIOS.join(", ")}) y ${porCuenta} por la cuenta del juego (2,5 × EWA + WS)`,
);
for (const a of avisos) {
	console.log(`  ${a}`);
}
