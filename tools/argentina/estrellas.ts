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
//   2 × allStarNum (36). Desde el 11/12/2026 (revisión que pidió el usuario),
//   por el OVR de la temporada, como dos planteles de 18: 4 arqueros, y
//   defensores, medios y atacantes en la proporción en que jugaron de
//   titulares ese año (los 11 con más titularidades de cada club: con la
//   2-3-5, más atacantes; con la 4-3-3, más defensores); los de los premios
//   ocupan el lugar de su línea y los 12 de más OVR del año entran siempre;
//   con un tercio de los partidos del año como mínimo; desempate por
//   titularidades. Hasta el 11/12/2026 (ESTRELLAS=cuenta
//   arma así), con la cuenta del juego (src/worker/core/allStar/create.ts):
//   2,5 × EWA + WS de la temporada, con todos sus clubes, y desempate por OVR.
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

// Desde el 11/12/2026 (el usuario: "Ahora es momento de que revises la
// asignación de All-Stars"): la cuenta del juego (2,5 × EWA + WS) no sirve
// para el fútbol: en la v3.6.9, de los 1.137 que entraban por la cuenta, 445
// estaban fuera de los 100 mejores OVR de su año (delanteros de OVR 50 por sus
// goles) y quedaban afuera figuras como Sastre 1931 o Moreno 1935; 2 de cada 3
// Estrellas eran atacantes. Ahora el resto entra por el OVR de esa temporada
// (el del análisis del 11/12), por línea. ESTRELLAS=cuenta arma con la cuenta
// del juego (como hasta la v3.6.9).
const CUENTA_DEL_JUEGO = process.env.ESTRELLAS === "cuenta";
const LINEA: Record<string, string> = { C: "ARQ", FC: "DEF", PF: "DEF", GF: "DEF", G: "MED", SG: "MED", PG: "ATA", SF: "ATA", F: "ATA" };
const LINEAS = ["ARQ", "DEF", "MED", "ATA"];
const ARQUEROS = 4; // dos por plantel de 18
const FIGURAS = 12; // los de más OVR del año, siempre
let porFigura = 0;
type Fila = { p: any; gp: number; gs: number; ovr: number; linea: string; porClub: Map<number, number> };
const deTemporada = new Map<number, Fila[]>();
for (const p of L.players) {
	const porTemporada = new Map<number, Fila>();
	for (const r of p.stats ?? []) {
		if (r.playoffs || !(r.gp > 0) || r.season >= TEMPORADA) {
			continue;
		}
		let x = porTemporada.get(r.season);
		if (!x) {
			const rt = (p.ratings ?? []).find((q: any) => q.season === r.season);
			x = { p, gp: 0, gs: 0, ovr: rt?.ovr ?? 0, linea: LINEA[rt?.pos] ?? "ATA", porClub: new Map() };
			porTemporada.set(r.season, x);
		}
		x.gp += r.gp;
		x.gs += r.gs ?? 0;
		x.porClub.set(r.tid, (x.porClub.get(r.tid) ?? 0) + (r.gs ?? 0));
	}
	for (const [s, x] of porTemporada) {
		deTemporada.set(s, [...(deTemporada.get(s) ?? []), x]);
	}
}
// Reparte un total entero en proporción (los restos más grandes primero)
const repartir = (cuota: Map<string, number>, total: number) => {
	const r = new Map<string, number>([...cuota].map(([l, v]) => [l, Math.floor(v)]));
	const resto = total - [...r.values()].reduce((a, b) => a + b, 0);
	for (const [l] of [...cuota].sort((a, b) => b[1] - Math.floor(b[1]) - (a[1] - Math.floor(a[1])) || LINEAS.indexOf(a[0]) - LINEAS.indexOf(b[0])).slice(0, resto)) {
		r.set(l, r.get(l)! + 1);
	}
	return r;
};
// Cupos de una temporada: 4 arqueros y el resto como los titulares de ese
// año (los 11 con más titularidades de cada club)
const cuposDe = (filas: Fila[]) => {
	const porClub = new Map<number, { gs: number; linea: string }[]>();
	for (const x of filas) {
		for (const [tid, gs] of x.porClub) {
			porClub.set(tid, [...(porClub.get(tid) ?? []), { gs, linea: x.linea }]);
		}
	}
	const cuenta = new Map<string, number>(LINEAS.map((l) => [l, 0]));
	for (const xs of porClub.values()) {
		for (const x of xs.sort((a, b) => b.gs - a.gs).slice(0, 11)) {
			cuenta.set(x.linea, cuenta.get(x.linea)! + 1);
		}
	}
	const campo = LINEAS.filter((l) => l !== "ARQ");
	const totalCampo = campo.reduce((a, l) => a + cuenta.get(l)!, 0);
	const r = repartir(new Map(campo.map((l) => [l, ((LIMITE - ARQUEROS) * cuenta.get(l)!) / totalCampo])), LIMITE - ARQUEROS);
	r.set("ARQ", ARQUEROS);
	return r;
};
const porLinea = new Map<string, number>();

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

	// El resto, hasta el límite
	if (CUENTA_DEL_JUEGO) {
		// Hasta el 11/12/2026: la cuenta del juego, 2,5 × EWA + WS de la temporada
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
	} else {
		// Desde el 11/12/2026: por el OVR de la temporada, como dos planteles de
		// 18 (4 arqueros; defensores, medios y atacantes en la proporción en que
		// jugaron de titulares ese año), con un tercio de los partidos del año
		const filas = deTemporada.get(s) ?? [];
		const maxPj = Math.max(...filas.map((x) => x.gp));
		const minPj = Math.ceil(maxPj / 3);
		const cupo = cuposDe(filas);
		// Las figuras del año entran siempre: los 12 de más OVR (con los
		// partidos mínimos), aunque su línea ya esté llena (Sastre 1932 y 1933,
		// el segundo de la liga, quedaba afuera porque los medios de la 2-3-5
		// tienen 3 lugares y los ocupaban los premiados)
		for (const x of filas
			.filter((x) => x.gp >= minPj && !fuera.has(x.p))
			.sort((a, b) => b.ovr - a.ovr || b.gs - a.gs || b.gp - a.gp || a.p.pid - b.p.pid)
			.slice(0, FIGURAS)) {
			if (!elegidos.has(x.p) && elegidos.size < LIMITE) {
				elegidos.add(x.p);
				porFigura += 1;
			}
		}
		const yaHay = new Map<string, number>(LINEAS.map((l) => [l, 0]));
		for (const p of elegidos) {
			const x = filas.find((f) => f.p === p);
			const l = x ? x.linea : LINEA[(p.ratings ?? []).find((r: any) => r.season === s)?.pos] ?? "ATA";
			yaHay.set(l, yaHay.get(l)! + 1);
		}
		// Lo que falta en cada línea; si los premios pasan el cupo de una, las
		// demás ceden en proporción (el total es siempre el límite)
		let faltan = new Map<string, number>(LINEAS.map((l) => [l, Math.max(0, cupo.get(l)! - yaHay.get(l)!)]));
		const lugares = LIMITE - elegidos.size;
		const suma = [...faltan.values()].reduce((a, b) => a + b, 0);
		if (suma > lugares) {
			faltan = repartir(new Map([...faltan].map(([l, v]) => [l, (v * lugares) / suma])), lugares);
		}
		const libres = filas
			.filter((x) => !elegidos.has(x.p) && !fuera.has(x.p) && x.gp >= minPj)
			.sort((a, b) => b.ovr - a.ovr || b.gs - a.gs || b.gp - a.gp || a.p.pid - b.p.pid);
		for (const l of LINEAS) {
			for (const x of libres.filter((x) => x.linea === l).slice(0, faltan.get(l)!)) {
				elegidos.add(x.p);
				porLinea.set(l, (porLinea.get(l) ?? 0) + 1);
			}
		}
		// Si una línea no tenía a quién (no pasó nunca), el mejor OVR de las otras
		for (const x of libres) {
			if (elegidos.size >= LIMITE) {
				break;
			}
			if (!elegidos.has(x.p)) {
				elegidos.add(x.p);
				avisos.push(`${s}: ${nombreDe(x.p)} entra fuera del cupo de su línea (faltaban candidatos)`);
			}
		}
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
	`Estrellas: ${temporadas.length} temporadas (${temporadas[0]}-${temporadas.at(-1)}), ${LIMITE} por temporada: ${porPremio} por los premios (${PREMIOS.join(", ")}) y ${porCuenta} ${CUENTA_DEL_JUEGO ? "por la cuenta del juego (2,5 × EWA + WS; ESTRELLAS=cuenta)" : `por el OVR del año (${porFigura} entre los ${FIGURAS} mejores; por línea, ${LINEAS.map((l) => `${l} ${porLinea.get(l) ?? 0}`).join(", ")})`}`,
);
for (const a of avisos) {
	console.log(`  ${a}`);
}
