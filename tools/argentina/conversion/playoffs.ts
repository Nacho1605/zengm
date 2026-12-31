// Estadísticas de playoffs de 1931 a 1989 (desde el 10/12/2026; el usuario:
// "¿Podrías agregarles estadísticas a todos los jugadores que participaron de
// los Playoffs entre 1931 y 1989? Ya todos tienen estadísticas armadas, pero
// son solo de temporada regular. (Las estadísticas no pueden ser idénticas a
// las de la temporada regular – en playoffs los números siempre cambian)").
// La usa historicos.ts, después de armar las carreras.
//
// Partidos: desde la v3.7.3.5 (14/12/2026), cada partido de cada serie al
// mejor de 3 de las llaves de 8 de 1931-1989 (llaves-de-8-historicas.json,
// reales o inventados, con sus goles; series.ts les da los puntos). Hasta la
// v3.7.3.4: la final (finales-historicas.json), las llaves de 8 a un partido
// de 1931-1966 y 1986-1989 y las de 1967-1985 (playoffs-historicos.json), un
// partido por cruce (o sus vueltas reales). Tope de 61 puntos de un jugador en
// un partido (desde la v3.7.3.5, el usuario). En cada partido, para cada club:
// - los once: un arquero y diez de campo, sorteados según sus titularidades
//   del año en ese club (al cuadrado: los titulares fijos casi siempre juegan);
// - los cambios: en promedio, los suplentes que entraban por partido ese año en
//   ese club (antes de 1967, casi ninguno), sorteados según las veces que
//   entraron; el que entra le saca minutos a uno de campo;
// - minutos: los de un titular o un suplente del motor de su puesto
//   (carrera.ts), con algo de azar;
// - goles: los del partido, repartidos entre los que jugaron según sus goles
//   del año (más lo normal de su puesto, así un defensor puede hacer uno);
// - puntos: lo que hacía por minuto en la temporada regular, ±15 % por
//   partido, más los goles que hizo de más o de menos, achicados como en los
//   goles efectivos (con un partido, el 20 %: un gol en una final no son 54
//   puntos más por partido);
// - asistencias: las suyas por minuto, con azar (como mucho, una vez y media
//   las suyas más 1,5 por partido);
// - todo lo demás, con completarTemporada (como la temporada regular, con otra
//   semilla); el más/menos, con el resultado de cada partido en puntos.
// Todo el azar es con semilla fija: armar dos veces da lo mismo.
//
// El FMVP de cada año (desde el 12/12/2026; el usuario aceptó la propuesta
// "que el FMVP juegue siempre las finales y quede entre los mejores de su club
// en ellas"; Boyé 1951 y Sívori 1956 no tenían ningún partido) es la figura de
// los playoffs de su club:
// - juega todos los partidos de titular y no sale (si el sorteo de los once
//   no lo elige, entra en lugar del de menos titularidades de su puesto: los
//   demás sorteos no cambian);
// - sus goles pesan el triple en el sorteo de los goles del partido, y sus
//   puntos y asistencias por minuto, un 20 % más;
// - si así y todo no queda entre los 3 de más puntos por partido de su club
//   (los defensores y volantes de marca: el primero de los de su línea), sube
//   lo justo para quedar ahí. El arquero juega todos los partidos.

import { readFileSync } from "node:fs";
// (desde el 12/12/2026, los minutos de un titular de los históricos: los
// defensores y volantes de marca, un 5 % más; carrera.ts)
import { completarTemporada, MIN_TITULAR as MIN_TITULAR_MOTOR, MIN_TITULAR_HISTORICO, SUPLENTE } from "./carrera.ts";
// (PUNTOS_POR_GOL y techoPPG: gol ×0,85 y techo desde 45 desde el 13/12/2026; GOL y TECHO_PPG)
import { PUNTOS_POR_GOL, techoPPG } from "./escala.ts";
import { juegosEnPuntos, llavesHistoricas } from "./series.ts";
import { ULTIMA_HISTORICA } from "../ultima-temporada.ts";

const dir = new URL("../../../data/argentina/", import.meta.url);
const leer = (archivo: string) => JSON.parse(readFileSync(new URL(archivo, dir), "utf8"));
// Achique de los goles de más o de menos (partidos de titular / (partidos + K))
const K = 4;
// Por partido que entró desde el banco, la proporción de un titular
// (goles-efectivos.ts)
const PARTE_SUPLENTE = 0.12;
// Minutos de un partido en el motor (2 × 45)
const MINUTOS_PARTIDO = 90;
// La figura (el FMVP): peso de sus goles en el sorteo, y sus puntos y
// asistencias por minuto
const FIGURA_GOLES = 3;
const FIGURA_RITMO = 1.2;
// Los defensores y volantes de marca: la figura, el primero de ellos
const DEFENSA = new Set(["FC", "PF", "GF", "G"]);
// Tope de puntos de un jugador en un partido de playoffs (desde la v3.7.3.5)
export const TOPE_PARTIDO = 61;
// (desde la v3.8.0, hasta 1997, con los anuarios de El Gráfico; 1991-92 desde
// el 19/12/2026, de las fichas de partido de la revista: hasta entonces,
// SIN_JUGADORES = 1992)
export const ULTIMA_TEMPORADA = ULTIMA_HISTORICA;
export const SIN_JUGADORES = new Set<number>();
export const conJugadores = (s: number) => s <= ULTIMA_TEMPORADA && !SIN_JUGADORES.has(s);

// Azar con semilla: FNV-1a del texto y mulberry32 (como carrera.ts)
const azar = (texto: string) => {
	let h = 0x811c9dc5;
	for (let i = 0; i < texto.length; i++) {
		h ^= texto.charCodeAt(i);
		h = Math.imul(h, 0x01000193) >>> 0;
	}
	let a = h || 1;
	return () => {
		a = (a + 0x6d2b79f5) >>> 0;
		let x = a;
		x = Math.imul(x ^ (x >>> 15), x | 1);
		x ^= x + Math.imul(x ^ (x >>> 7), x | 61);
		return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
	};
};
const normal = (r: () => number) => Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r());
const poisson = (r: () => number, media: number) => {
	if (media <= 0) {
		return 0;
	}
	const l = Math.exp(-media);
	let k = 0;
	let p = 1;
	do {
		k += 1;
		p *= r();
	} while (p > l);
	return k - 1;
};
// Uno al azar según el peso
const sortear = <T>(r: () => number, xs: T[], peso: (x: T) => number): T => {
	const total = xs.reduce((a, x) => a + peso(x), 0);
	let u = r() * total;
	for (const x of xs) {
		u -= peso(x);
		if (u <= 0) {
			return x;
		}
	}
	return xs[xs.length - 1]!;
};
const sortearVarios = <T>(r: () => number, xs: T[], n: number, peso: (x: T) => number): T[] => {
	const quedan = [...xs];
	const elegidos: T[] = [];
	while (elegidos.length < n && quedan.length) {
		const x = sortear(r, quedan, peso);
		elegidos.push(x);
		quedan.splice(quedan.indexOf(x), 1);
	}
	return elegidos;
};

// Partidos de playoffs de cada temporada y club, con los goles y el margen en
// puntos del motor (las mismas semillas que titulos.ts)
export type Partido = { gf: number; gc: number; margen: number };
export const partidosDePlayoffs = () => {
	const partidos = new Map<string, Partido[]>(); // "TEMPORADA|CLUB"
	const sumar = (s: number, club: string, x: Partido) => {
		const k = `${s}|${club}`;
		partidos.set(k, [...(partidos.get(k) ?? []), x]);
	};
	// Desde la v3.7.3.5 (14/12/2026), las llaves de 8 de 1931 a 2025 al mejor
	// de 3 (llaves-de-8-historicas.json): cada partido de cada serie, con los
	// puntos de series.ts (los mismos del cara a cara)
	for (const ll of llavesHistoricas()) {
		const s: number = ll.temporada;
		if (!conJugadores(s)) {
			continue;
		}
		ll.rondas.forEach((ronda: any[], r: number) =>
			ronda.forEach((c: any, i: number) => {
				for (const j of juegosEnPuntos(s, r, i, c)) {
					sumar(s, j.local, { gf: j.goles[0], gc: j.goles[1], margen: j.pts[0] - j.pts[1] });
					sumar(s, j.visitante, { gf: j.goles[1], gc: j.goles[0], margen: j.pts[1] - j.pts[0] });
				}
			}),
		);
	}
	return partidos;
};

// Un jugador del club esa temporada: lo real del anuario en ese club y su fila
// de temporada regular
export type Jugador = {
	semilla: string;
	pos: string;
	ratings: Record<string, number>;
	aereo: number;
	// (desde el 29/12/2026: rebotes, tapones y robos por sus rasgos, carrera.ts)
	rasgos?: string[];
	pj: number;
	titular: number;
	entro: number;
	goles: number;
	fila: any;
	// El FMVP de ese año (la figura de los playoffs de su club)
	figura?: boolean;
};
const participacion = (j: Jugador) => j.titular + PARTE_SUPLENTE * j.entro;

// Goles por partido de titular de cada puesto (lo normal, para que el que no
// hizo goles en el año pueda hacer uno)
export const golesNormales = (js: Jugador[]) => {
	const g = new Map<string, number>();
	const n = new Map<string, number>();
	for (const j of js) {
		g.set(j.pos, (g.get(j.pos) ?? 0) + j.goles);
		n.set(j.pos, (n.get(j.pos) ?? 0) + participacion(j));
	}
	return new Map([...g].map(([pos, v]) => [pos, v / Math.max(n.get(pos)!, 1)]));
};

// (desde la v3.10.2, 24/12/2026: con "moderno", los jugadores de hoy en la
// llave de 2026, actuales-2026.ts: minutos de titular del motor y sin los
// retoques de los históricos, como su temporada regular; sin "moderno", igual
// que antes)
export const playoffsDeClub = (temporada: number, club: string, partidos: Partido[], jugadores: Jugador[], normales: Map<string, number>, moderno = false) => {
	const MIN_TITULAR = moderno ? MIN_TITULAR_MOTOR : MIN_TITULAR_HISTORICO;
	const r = azar(`playoffs|${temporada}|${club}`);
	// (desde el 29/12/2026, las asistencias de cada partido con su propio azar:
	// el sorteo de Poisson usa más o menos números según la media, y con el
	// mismo azar que el resto, cambiar las asistencias de la temporada cambiaba
	// quién jugaba los partidos siguientes)
	const rAst = azar(`playoffs|${temporada}|${club}|asistencias`);
	const js = jugadores.filter((j) => j.pj > 0 && j.fila.gp > 0 && j.fila.min > 0);
	const pjEquipo = Math.max(js.reduce((a, j) => a + j.titular, 0) / 11, 1);
	const cambios = js.reduce((a, j) => a + j.entro, 0) / pjEquipo;
	const tasa = (j: Jugador) => (j.goles + 2 * (normales.get(j.pos) ?? 0)) / (participacion(j) + 2);
	type Suma = { gp: number; gs: number; min: number; pts: number; ast: number; goles: number; esperados: number; partes: number; pm: number; juegos: { base: number; goles: number; esperados: number }[] };
	const suma = new Map<Jugador, Suma>();
	for (const partido of partidos) {
		// Los once
		const arqueros = js.filter((j) => j.pos === "C");
		const deCampo = js.filter((j) => j.pos !== "C");
		const arquero = arqueros.length ? [sortear(r, arqueros, (j) => j.titular ** 2 + 0.01)] : [];
		const campo = sortearVarios(r, deCampo, 11 - arquero.length, (j) => j.titular ** 2 + 0.01);
		// La figura, siempre: si no salió en el sorteo, entra en lugar del de
		// menos titularidades de su puesto (o, si no hay, de los de campo). Así
		// los demás sorteos no cambian
		const figura = js.find((j) => j.figura);
		if (figura?.pos === "C" && arquero[0] !== figura) {
			arquero[0] = figura;
		} else if (figura && figura.pos !== "C" && !campo.includes(figura)) {
			const mismo = campo.filter((j) => j.pos === figura.pos);
			const deja = (mismo.length ? mismo : campo).reduce((a, j) => (j.titular < a.titular ? j : a));
			campo[campo.indexOf(deja)] = figura;
		}
		const once = [...arquero, ...campo];
		const minutos = new Map<Jugador, number>(once.map((j) => [j, MIN_TITULAR[j.pos]! * (0.965 + 0.07 * r())]));
		// Los cambios
		const banco = js.filter((j) => !minutos.has(j));
		const n = Math.min(Math.floor(cambios) + (r() < cambios - Math.floor(cambios) ? 1 : 0), 3, banco.length);
		for (const j of sortearVarios(r, banco, n, (j) => j.entro + 0.1 * j.pj + 0.01)) {
			const m = SUPLENTE[j.pos]! * (0.75 + 0.5 * r());
			const sale = sortear(r, campo.filter((x) => !x.figura), (x) => 1 / (x.titular + 1));
			minutos.set(sale, Math.max(minutos.get(sale)! - m, MIN_TITULAR[sale.pos]! * 0.4));
			minutos.set(j, m);
		}
		// Los goles del partido
		const goles = new Map<Jugador, number>();
		const enCancha = [...minutos.keys()];
		for (let g = 0; g < partido.gf; g++) {
			const autor = sortear(r, enCancha, (j) => tasa(j) * (minutos.get(j)! / MIN_TITULAR[j.pos]!) * (j.figura ? FIGURA_GOLES : 1));
			goles.set(autor, (goles.get(autor) ?? 0) + 1);
		}
		for (const [j, m] of minutos) {
			const s = suma.get(j) ?? { gp: 0, gs: 0, min: 0, pts: 0, ast: 0, goles: 0, esperados: 0, partes: 0, pm: 0, juegos: [] };
			const parte = m / MIN_TITULAR[j.pos]!;
			s.gp += 1;
			s.gs += once.includes(j) ? 1 : 0;
			s.min += m;
			const ritmo = j.figura ? FIGURA_RITMO : 1;
			const base = (j.fila.pts / j.fila.min) * m * Math.exp(0.15 * normal(r)) * ritmo;
			s.pts += base;
			// (con un techo por partido: con más azar salían 19 en un partido, más
			// del doble de lo suyo)
			const media = (j.fila.ast / j.fila.min) * m * ritmo;
			s.ast += Math.min(poisson(rAst, media * Math.exp(0.15 * normal(r))), Math.floor(1.5 * media + 1.5));
			s.goles += goles.get(j) ?? 0;
			const esperados = (participacion(j) > 0 ? j.goles / participacion(j) : 0) * parte;
			s.esperados += esperados;
			s.juegos.push({ base, goles: goles.get(j) ?? 0, esperados });
			s.partes += parte;
			s.pm += (partido.margen * m) / MINUTOS_PARTIDO;
			suma.set(j, s);
		}
	}
	// Puntos de cada partido (desde la v3.7.3.5, 14/12/2026; el usuario:
	// "asegurarse que ningún jugador pase los 61 puntos en un solo partido de
	// play-offs"): lo de cada partido más sus goles de más o de menos (achicados
	// como siempre), llevado al total de antes (techo suave desde 45 por
	// partido, techoPPG) y con un tope de 61 en cada partido; el total es la
	// suma de sus partidos
	const porPartido = new Map<Jugador, number[]>();
	for (const [j, s] of suma) {
		const lambda = s.partes / (s.partes + K);
		const crudo = s.juegos.map((g) => Math.max(0, g.base + PUNTOS_POR_GOL * lambda * (g.goles - g.esperados)));
		const suma0 = crudo.reduce((a, x) => a + x, 0);
		const total = techoPPG(Math.max(0, Math.round(s.pts + PUNTOS_POR_GOL * lambda * (s.goles - s.esperados))), s.gp);
		const f = suma0 > 0 ? total / suma0 : 0;
		porPartido.set(
			j,
			crudo.map((x) => Math.min(TOPE_PARTIDO, x * f)),
		);
	}
	const totalDe = (j: Jugador) => Math.round(porPartido.get(j)!.reduce((a, x) => a + x, 0));
	// La figura, entre los 3 de más puntos por partido del club (los de la
	// defensa: el primero de su línea); si no llega, sube lo justo, repartido
	// entre sus partidos y sin pasar el tope de ninguno
	let subeFigura = 0;
	const figura = [...suma.keys()].find((j) => j.figura);
	if (figura && figura.pos !== "C") {
		const ppg = (j: Jugador) => totalDe(j) / suma.get(j)!.gp;
		const otros = [...suma.keys()].filter((j) => j !== figura && (!DEFENSA.has(figura.pos) || DEFENSA.has(j.pos))).map(ppg).sort((a, b) => b - a);
		const lugar = DEFENSA.has(figura.pos) ? 1 : 3;
		const tope = otros[lugar - 1];
		const gp = suma.get(figura)!.gp;
		if (tope !== undefined && ppg(figura) <= tope) {
			const antes = totalDe(figura);
			const pp = porPartido.get(figura)!;
			let resto = Math.floor(tope * gp) + 1 - antes;
			while (resto > 1e-9) {
				const libres = pp.map((_, i) => i).filter((i) => pp[i]! < TOPE_PARTIDO - 1e-9);
				if (!libres.length) {
					break;
				}
				const parte = resto / libres.length;
				for (const i of libres) {
					const mas = Math.min(parte, TOPE_PARTIDO - pp[i]!);
					pp[i]! += mas;
					resto -= mas;
				}
			}
			subeFigura = totalDe(figura) - antes;
		}
	}
	const puntos = new Map<Jugador, number>([...suma.keys()].map((j) => [j, totalDe(j)]));
	const maxPartido = new Map<Jugador, number>([...suma.keys()].map((j) => [j, Math.max(...porPartido.get(j)!)]));
	const filas = new Map<Jugador, any>();
	for (const [j, s] of suma) {
		const pts = puntos.get(j)!;
		const min = Math.max(1, Math.round(s.min));
		const fila: any = {
			playoffs: true,
			season: temporada,
			tid: j.fila.tid,
			...completarTemporada(j.pos, { gp: s.gp, gs: s.gs, min, pts, ast: s.ast }, j.ratings, `${j.semilla}|${temporada}|${club}|playoffs`, moderno ? {} : { historico: { aereo: j.aereo, rasgos: j.rasgos ?? [] } }),
		};
		fila.pm = Math.round(s.pm);
		if (j.fila.jerseyNumber !== undefined) {
			fila.jerseyNumber = j.fila.jerseyNumber;
		}
		filas.set(j, { fila, goles: s.goles, subeFigura: j.figura ? subeFigura : 0, maxPartido: maxPartido.get(j)! });
	}
	return filas;
};
