// Títulos de líder de 1931 a 1989: rebotes, quites y tapones (desde el
// 12/12/2026; el usuario aceptó la propuesta #2 a medias: "para 'Assists
// title' y 'Scoring title' ya tenemos Playmaker Award y Golden Boot. No
// tenemos nada para el Rebounding title, Steals title y Blocks title.
// Personalmente, también me aseguraría, en el caso de estos últimos tres, de
// que no queden siempre para el mismo arquero por temporada. Busco
// variedad"; y: "en BBGM, el líder de cada stat por temporada... se marca con
// negrita").
//
// La regla es la del juego (awardsByPlayer.ts, getLeagueLeaderAwards): el que
// más promedia por partido en la temporada regular, con al menos 58/82 de los
// partidos de su club (con dos clubes en el año, de los partidos de la
// temporada del juego), sin contar los ceros. Así el título coincide con el
// que el juego pone en negrita.
//
// Variedad: un jugador no se lleva los tres títulos el mismo año (desde el
// 12/12/2026, segunda revisión; el usuario: "dos títulos en un año no hay
// problema; el problema es que sean tres". En la primera, nadie podía tener
// dos: en 13 años el mismo arquero ganaba los rebotes y los tapones, y se le
// bajaba uno). Con tres, se queda con los dos que gana con más ventaja; en el
// otro baja lo justo para quedar debajo
// del segundo (como mucho medio rebote o tapón por partido de diferencia,
// con un piso de 0,05: así tampoco empata al redondear). Sus estadísticas
// avanzadas se calculan después (avanzadas.ts). Si dos empatan en el primer
// lugar (el juego les daría el título a los dos), se queda el de más minutos
// y los otros pierden uno (un quite, casi siempre).
//
// Uso: node tools/argentina/lideres.ts ENTRADA.json SALIDA.json

import { readFileSync, writeFileSync } from "node:fs";
import { ULTIMA_HISTORICA } from "./ultima-temporada.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: lideres.ts ENTRADA.json SALIDA.json");
}
const league = JSON.parse(readFileSync(entrada, "utf8"));
const GA = Array.isArray(league.gameAttributes)
	? Object.fromEntries(league.gameAttributes.map((x: any) => [x.key, x.value]))
	: league.gameAttributes;
// Un ajuste con historia ([{start, value}]) o un valor solo
const valorEn = (v: any, s: number) => {
	if (!Array.isArray(v) || !v.length || typeof v[0] !== "object" || !("start" in v[0])) {
		return v;
	}
	let r = v[0].value;
	for (const x of v) {
		if (x.start === null || x.start <= s) {
			r = x.value;
		}
	}
	return r;
};

const DESDE = 1931;
// (desde la v3.8.0, hasta 1997, con los anuarios de El Gráfico; 1991-92 desde
// el 19/12/2026, de las fichas de partido de la revista: hasta entonces, sin 1992)
const HASTA = ULTIMA_HISTORICA;
const SIN = new Set<number>();
const MINIMO = 58 / 82;
const TITULOS = [
	{ stat: "trb", nombre: "League Rebounding Leader", texto: "rebotes" },
	{ stat: "stl", nombre: "League Steals Leader", texto: "quites" },
	{ stat: "blk", nombre: "League Blocks Leader", texto: "tapones" },
] as const;
type Stat = (typeof TITULOS)[number]["stat"];
const NOMBRES = new Set<string>(TITULOS.map((t) => t.nombre));
// Diferencia con el segundo, por partido, del que baja
const DEBAJO = 0.05;
// Títulos de un mismo jugador en un año, como mucho
const MAXIMO = 2;

// Partidos de cada club en cada temporada (seasonAttrs.gp, como el juego)
const gpClub = new Map<string, number>();
for (const t of league.teams) {
	for (const r of t.seasons ?? []) {
		gpClub.set(`${t.tid}|${r.season}`, r.gp ?? 0);
	}
}

const valor = (rs: any[], stat: Stat) => rs.reduce((a, r) => a + (stat === "trb" ? (r.orb ?? 0) + (r.drb ?? 0) : (r[stat] ?? 0)), 0);
const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const puestoDe = (p: any, s: number) => (p.ratings ?? []).find((r: any) => r.season === s)?.pos ?? p.ratings?.at(-1)?.pos ?? p.pos;

// Las filas de temporada regular de cada jugador en cada año
const filas = new Map<number, Map<any, any[]>>();
for (const p of league.players) {
	for (const r of p.stats ?? []) {
		if (r.playoffs || r.season < DESDE || r.season > HASTA || SIN.has(r.season) || !(r.gp > 0)) {
			continue;
		}
		const deAnio = filas.get(r.season) ?? new Map<any, any[]>();
		deAnio.set(p, [...(deAnio.get(p) ?? []), r]);
		filas.set(r.season, deAnio);
	}
}

// Baja el total de una estadística de un jugador en el año (de la fila que
// más tiene; los rebotes, primero los defensivos)
const bajar = (rs: any[], stat: Stat, cuanto: number) => {
	const claves = stat === "trb" ? ["drb", "orb"] : [stat];
	for (const k of claves) {
		while (cuanto > 0) {
			const r = rs.reduce((a, x) => ((x[k] ?? 0) > (a[k] ?? 0) ? x : a), rs[0]);
			if (!((r[k] ?? 0) > 0)) {
				break;
			}
			const menos = Math.min(cuanto, r[k]);
			r[k] -= menos;
			cuanto -= menos;
		}
	}
	for (const r of rs) {
		if (r.trb !== undefined) {
			r.trb = (r.orb ?? 0) + (r.drb ?? 0);
		}
	}
	if (cuanto > 0) {
		throw new Error(`No se pudo bajar ${stat}`);
	}
};

const bajadas: string[] = [];
const porPuesto: Record<string, Record<string, number>> = {};
const titulosDe = new Map<any, number>();
const titulosPorAnio = new Map<string, number>();
let empates = 0;
let entregados = 0;
// Sin títulos de líder viejos en esos años (así se puede volver a correr)
for (const p of league.players) {
	if (p.awards) {
		p.awards = p.awards.filter((a: any) => !(NOMBRES.has(a.type) && a.season >= DESDE && a.season <= HASTA));
	}
}
for (let s = DESDE; s <= HASTA; s++) {
	const deAnio = filas.get(s);
	if (!deAnio) {
		continue;
	}
	const numGames = valorEn(GA.numGames, s);
	const habilitados = [...deAnio].filter(([, rs]) => {
		const gp = rs.reduce((a, r) => a + r.gp, 0);
		const gpEquipo = rs.length > 1 ? numGames : (gpClub.get(`${rs[0].tid}|${s}`) ?? numGames);
		return gp / gpEquipo >= MINIMO;
	});
	const pg = (rs: any[], stat: Stat) => valor(rs, stat) / rs.reduce((a, r) => a + r.gp, 0);
	const lideres = (stat: Stat) => {
		let max = -Infinity;
		let ps: any[] = [];
		for (const [p, rs] of habilitados) {
			const v = pg(rs, stat);
			if (!(v > 0)) {
				continue;
			}
			if (v > max) {
				max = v;
				ps = [p];
			} else if (v === max) {
				ps.push(p);
			}
		}
		return { max, ps };
	};
	// El mejor de los demás (sin ese jugador)
	const segundo = (stat: Stat, p: any) => Math.max(...habilitados.filter(([q]) => q !== p).map(([, rs]) => pg(rs, stat)).filter((v) => v > 0));
	for (let vuelta = 0; ; vuelta++) {
		if (vuelta > 20) {
			throw new Error(`${s}: los títulos no se reparten`);
		}
		const L = Object.fromEntries(TITULOS.map((t) => [t.stat, lideres(t.stat)])) as Record<Stat, { max: number; ps: any[] }>;
		const cuenta = new Map<any, Stat[]>();
		for (const t of TITULOS) {
			for (const p of L[t.stat].ps) {
				cuenta.set(p, [...(cuenta.get(p) ?? []), t.stat]);
			}
		}
		const doble = [...cuenta].find(([, ks]) => ks.length > MAXIMO);
		// Empate en el primer lugar (el juego se lo daría a todos): se queda el
		// de más minutos; los demás, uno menos
		const empate = TITULOS.find((t) => L[t.stat].ps.length > 1);
		if (!doble && empate) {
			const min = (p: any) => deAnio.get(p)!.reduce((a, r) => a + (r.min ?? 0), 0);
			const [queda, ...otros] = [...L[empate.stat].ps].sort((a, b) => min(b) - min(a));
			for (const p of otros) {
				const rs = deAnio.get(p)!;
				const gp = rs.reduce((a, r) => a + r.gp, 0);
				const antes = valor(rs, empate.stat);
				bajar(rs, empate.stat, 1);
				bajadas.push(`${s} ${nombreDe(p)} (${puestoDe(p, s)}): empataba en ${empate.texto} con ${nombreDe(queda)}, que jugó más minutos; ${(antes / gp).toFixed(2)} → ${((antes - 1) / gp).toFixed(2)} por partido (${antes} → ${antes - 1})`);
			}
			empates += 1;
			continue;
		}
		if (!doble) {
			for (const t of TITULOS) {
				for (const p of L[t.stat].ps) {
					p.awards ??= [];
					p.awards.push({ season: s, type: t.nombre });
					entregados += 1;
					titulosDe.set(p, (titulosDe.get(p) ?? 0) + 1);
					titulosPorAnio.set(`${s}|${p.pid}`, (titulosPorAnio.get(`${s}|${p.pid}`) ?? 0) + 1);
					const pos = puestoDe(p, s);
					porPuesto[t.texto] ??= {};
					porPuesto[t.texto]![pos] = (porPuesto[t.texto]![pos] ?? 0) + 1;
				}
			}
			break;
		}
		const [p, ks] = doble;
		const rs = deAnio.get(p)!;
		// Se queda con los que gana con más ventaja
		const ventaja = (k: Stat) => (pg(rs, k) - segundo(k, p)) / segundo(k, p);
		const quedan = [...ks].sort((a, b) => ventaja(b) - ventaja(a)).slice(0, MAXIMO);
		for (const k of ks.filter((x) => !quedan.includes(x))) {
			const gp = rs.reduce((a, r) => a + r.gp, 0);
			const antes = valor(rs, k);
			const otro = segundo(k, p);
			const total = Math.max(0, Math.floor((otro - DEBAJO) * gp));
			bajar(rs, k, antes - total);
			const t = TITULOS.find((x) => x.stat === k)!;
			bajadas.push(`${s} ${nombreDe(p)} (${puestoDe(p, s)}): se queda con ${quedan.map((q) => TITULOS.find((x) => x.stat === q)!.texto).join(" y ")}; ${t.texto} ${(antes / gp).toFixed(2)} → ${(total / gp).toFixed(2)} por partido (${antes} → ${total}; el segundo, ${otro.toFixed(2)})`);
		}
	}
}
for (const p of league.players) {
	if (p.awards?.some((a: any) => NOMBRES.has(a.type))) {
		p.awards.sort((a: any, b: any) => a.season - b.season);
	}
}

writeFileSync(salida, JSON.stringify(league));
console.log(`Títulos de líder ${DESDE}-${HASTA} (rebotes, quites y tapones, con la regla del juego): ${entregados} títulos a ${titulosDe.size} jugadores; ${empates} empates en el primer lugar deshechos`);
for (const t of TITULOS) {
	console.log(`  ${t.texto}, por puesto: ${Object.entries(porPuesto[t.texto] ?? {}).sort((a, b) => b[1] - a[1]).map(([k, v]) => `${k} ${v}`).join(", ")}`);
}
const mas = [...titulosDe].sort((a, b) => b[1] - a[1]).slice(0, 5);
console.log(`  más títulos: ${mas.map(([p, n]) => `${nombreDe(p)} ${n}`).join(", ")}`);
const dobles = [...titulosPorAnio.values()].filter((n) => n === 2).length;
console.log(`  ${dobles} veces un jugador con dos títulos el mismo año (como mucho ${MAXIMO})`);
console.log(`  ${bajadas.length} bajadas para que nadie se lleve los tres títulos el mismo año ni haya dos con el mismo título:`);
for (const b of bajadas) {
	console.log(`    ${b}`);
}
