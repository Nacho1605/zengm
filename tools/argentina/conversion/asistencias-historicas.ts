// Asistencias de los históricos de los anuarios (desde la v3.5.6). Pedido del
// usuario (06/12/2026), con la planilla de pases de gol 1932-1966: "1. Armalas
// con los pases de gol reales ... 3. Para el período 1967-1989 se hará un
// análisis de asistencias por posición en conjunto con el ya realizado
// análisis de goles por partido y se adjuntarán para esos jugadores
// estadísticas inventadas estimadas".
//
// - 1931-1966: los pases de gol reales (historicos/pases-de-gol-1932-1966.json).
//   Por partido, con los de menos de 15 partidos acercados al promedio de su
//   puesto ese año (como si sumaran hasta 5 partidos promedio: 5 con ninguno,
//   nada desde 15; así el orden de los titulares es el de sus pases). La cobertura del anuario
//   cambia de un año a otro (43 a 65 % de los goles), así que cada año se
//   mide contra su propio promedio: las asistencias por partido en el motor son
//   los pases por partido del jugador, divididos por el promedio de los de
//   campo de ese año y multiplicados por el promedio de los de campo del motor
//   (motorCampo). Así se respeta la proporción entre jugadores (el que más
//   pases dio queda arriba también en el total) y no pesa el puesto: en esos
//   años los pases de gol los daban sobre todo los punteros y los insiders.
//   Arriba del 75 % del récord del motor (13,3 por partido) se frena de a
//   poco, sin pasarlo (el orden no cambia).
// - 1967-1998 (sin pases en los anuarios): estimadas. Con 1931-1966 se ajusta,
//   por puesto, cuánto asiste un jugador según cuántos goles hace (los dos
//   relativos al promedio de su temporada): asistencias = a + b × goles, más un
//   desvío al azar (semilla fija) del tamaño del que tienen los datos reales,
//   y la misma escala.
// - Los arqueros no pasan por acá (quedan con las de carrera.ts).
//
// Desde el 29/12/2026 (el usuario: "Las asistencias de 1931-1966 tienen que
// valer un poquito más, la mayoría de los jugadores quedan con promedios de
// asistencia muy bajos. Además, no se evalúa la evolución del fútbol: antes,
// las asistencias estaban concentradas en los extremos; hacia finales de los
// años 90, el noventa por ciento de los equipos jugaban sin extremos en sus
// formaciones"; y para 2026: "Pasalas a la cuenta de los históricos"):
// - una fila es "real" si trae sus pases (no por el año): así sirve también
//   para la Liga 2026 de los jugadores de hoy (actuales-2026.ts), con sus
//   asistencias de Liga;
// - los pases que el anuario no anotó: en 2026, el 70 % de los goles de los
//   de campo tiene asistencia (COBERTURA_MODERNA, de los planteles); el
//   anuario anota entre el 43 y el 65 %. Lo que falta para llegar se reparte
//   un 30 % como lo anotado de cada uno y un 70 % con el reparto de 2026 por
//   puesto y goles (donde se cuentan todas: las que no se anotaban eran las
//   menos vistosas, más repartidas), sin azar. Los que no tenían ningún pase
//   anotado dejan de quedar en cero y el que más dio sigue arriba;
// - la época: con más goles hay más asistencias. Cada temporada de hasta 1998
//   vale (goles por partido de cada club / los de 1967-1998)^0,3, nunca menos
//   de 1 (tablas-historicas: 1,94 en los 30, 1,30 en 1967-1998; los 30 y los
//   40, un 13 % más; los 50, un 7 %; los 60 casi nada);
// - la evolución del juego en los años estimados: el reparto por puesto pasa
//   de a poco del de 1931-1966 (los punteros y los insiders) al de 2026 (el
//   enganche, los laterales que pasan al ataque, los delanteros), al ritmo al
//   que desaparecen los punteros de las formaciones: el peso del reparto de
//   2026 es 1 − (parte de los partidos jugados por punteros ese año / la de
//   1931-1966);
// - cada temporada suma lo mismo que antes en relación a su promedio, por la
//   época.
//
// Desde el 31/12/2026 (el usuario: "Revisar el hecho de que hay una temporada
// de Riquelme que no tiene asistencias – estamos hablando de un top 15 máximo
// asistente en la historia del fútbol mundial"): en los años estimados el azar
// podía dejar en cero a cualquiera (150 temporadas de 15 partidos o más de
// enganches y punteros, y 161 de delanteros). Ahora, solo en las estimadas:
// - enganches y extremos: nunca menos de la mitad de lo esperado para su
//   puesto y sus goles (PISO_CREADORES);
// - los que se distinguen por el pase ("pasador": rasgos de pase, visión o
//   centro, y los años de su Playmaker o de su N10): nunca menos de lo
//   esperado, en cualquier puesto;
// - nadie de campo abajo de lo que da el 10 % de abajo de su puesto en el motor
//   (lo que ya tenían los defensores y los volantes de marca).
// Los que ya estaban arriba quedan igual.
import { readdirSync, readFileSync } from "node:fs";
import { motorCampo } from "./carrera.ts";
import { DEFENSIVOS } from "./puntos-base.ts";
import { posicion } from "../ratings-futbol.ts";
import { ULTIMA_HISTORICA } from "../ultima-temporada.ts";
// Defensores y volantes de marca (desde el 12/12/2026, después de la
// v3.7.3.1; el usuario: "aumentá levemente los minutos, goles y
// asistencias"): un 20 % más y, como mínimo, lo que da el 10 % de abajo de su
// puesto en el motor (escala.json, pisoPorPartido: de 0,14 a 0,19 por
// partido): en los anuarios casi ningún defensor tiene pases de gol, y en el
// motor casi todos dan alguna asistencia
export const SUBA_ASISTENCIAS_DEFENSIVOS = 1.2;
const PISO_MOTOR: Record<string, number> = Object.fromEntries(
	Object.entries(JSON.parse(readFileSync(new URL("../../../data/argentina/conversion/escala.json", import.meta.url), "utf8")).jugadores.asistencias).map(
		([pos, a]: [string, any]) => [pos, a.pisoPorPartido],
	),
);

export const K_PARTIDOS = 5;
export const SIN_ACERCAR = 15;
const k = (pj: number) => K_PARTIDOS * Math.max(0, 1 - pj / SIN_ACERCAR);
export const ULTIMO_REAL = 1966;
export const SUBA_ASISTENCIAS = 1.15;
// La época (29/12/2026): exponente de los goles por partido y años de
// referencia; desde 1999, sin ajuste (los de hoy)
export const EXPONENTE_EPOCA = 0.3;
// De lo que el anuario no anotó, la parte que va como lo anotado del jugador
// (el resto, con el reparto de 2026)
export const PROPIO_SIN_ANOTAR = 0.3;
// Pisos de las estimadas (31/12/2026)
export const PISO_CREADORES = 0.5;
const CREADORES = new Set(["PG", "SF"]);
const REFERENCIA_EPOCA = [1967, 1998] as const;
const ULTIMO_HISTORICO = ULTIMA_HISTORICA; // (la referencia de la época queda en 1967-1998)
const LINEA: Record<string, string> = { FC: "CEN", PF: "CEN", GF: "LAT", G: "MED", SG: "MED", PG: "OFE", SF: "OFE", F: "DEL" };

export type FilaAst = { clave: unknown; temporada: number; pos: string; pj: number; goles: number; pases?: number; pasador?: boolean; semilla: string };
type Ajuste = { a: number; b: number; sd: number; n: number; de: string };

// Azar con semilla: FNV-1a y mulberry32 (como carrera.ts); casi normal con la
// suma de 4 uniformes
const normal = (texto: string) => {
	let h = 0x811c9dc5;
	for (let i = 0; i < texto.length; i++) {
		h ^= texto.charCodeAt(i);
		h = Math.imul(h, 0x01000193) >>> 0;
	}
	let a = h || 1;
	let suma = 0;
	for (let k = 0; k < 4; k++) {
		a = (a + 0x6d2b79f5) >>> 0;
		let t = a;
		t = Math.imul(t ^ (t >>> 15), t | 1);
		t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
		suma += ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	}
	return (suma - 2) / Math.sqrt(4 / 12);
};

// Ajuste por puesto: asistencias = a + b × goles (los dos relativos al
// promedio de su temporada); el puesto con menos de "minimo" filas, con los de
// su línea, o con todos
type Punto = { pos: string; goles: number; pases: number };
const ajustar = (ps: Punto[], de: string): Ajuste => {
	const n = ps.length;
	const mx = ps.reduce((a, p) => a + p.goles, 0) / n;
	const my = ps.reduce((a, p) => a + p.pases, 0) / n;
	let sxy = 0;
	let sxx = 0;
	for (const p of ps) {
		sxy += (p.goles - mx) * (p.pases - my);
		sxx += (p.goles - mx) ** 2;
	}
	const b = sxx > 0 ? sxy / sxx : 0;
	const a = my - b * mx;
	const sd = Math.sqrt(ps.reduce((s, p) => s + (p.pases - a - b * p.goles) ** 2, 0) / Math.max(1, n - 2));
	return { a, b, sd, n, de };
};
const ajustesPorPuesto = (ps: Punto[], minimo: number) => {
	const ajustes = new Map<string, Ajuste>();
	if (ps.length === 0) {
		return ajustes;
	}
	for (const pos of Object.keys(LINEA)) {
		const xs = ps.filter((p) => p.pos === pos);
		const ys = ps.filter((p) => LINEA[p.pos] === LINEA[pos]);
		ajustes.set(pos, xs.length >= minimo ? ajustar(xs, pos) : ajustar(ys.length >= minimo ? ys : ps, ys.length >= minimo ? `línea ${LINEA[pos]}` : "todos"));
	}
	return ajustes;
};

// 2026 (29/12/2026): los planteles de hoy, con sus números de Transfermarkt
// (todas las competencias: para el reparto por puesto alcanza), los de campo
// de 10 partidos o más; asistencias y goles relativos al promedio de 2026
const dirDatos = new URL("../../../data/argentina/", import.meta.url);
export const MODERNO = (() => {
	const filas: { pos: string; pj: number; goles: number; asist: number }[] = [];
	for (const archivo of readdirSync(new URL("planteles/", dirDatos)).filter((x) => x.endsWith(".json")).sort()) {
		const pl = JSON.parse(readFileSync(new URL(`planteles/${archivo}`, dirDatos), "utf8"));
		for (const j of pl.jugadores ?? []) {
			if (j.prospecto || !j.pos || !((j.pj ?? 0) >= 10)) {
				continue;
			}
			const pos = posicion(j.pos, j.pie ?? null);
			if (pos !== "C") {
				filas.push({ pos, pj: j.pj, goles: j.goles ?? 0, asist: j.asist ?? 0 });
			}
		}
	}
	const pj = filas.reduce((a, f) => a + f.pj, 0);
	const mA = filas.reduce((a, f) => a + f.asist, 0) / pj;
	const mG = filas.reduce((a, f) => a + f.goles, 0) / pj;
	const puntos = filas.map((f) => ({ pos: f.pos, goles: f.goles / f.pj / mG, pases: f.asist / f.pj / mA }));
	return { cobertura: mA / mG, ajustes: ajustesPorPuesto(puntos, 20), n: filas.length };
})();
export const COBERTURA_MODERNA = MODERNO.cobertura;

// Goles por partido de cada club en cada temporada (tablas-historicas)
export const GOLES_POR_PARTIDO: Map<number, number> = (() => {
	const m = new Map<number, number>();
	const dir = new URL("tablas-historicas/", dirDatos);
	for (const archivo of readdirSync(dir).filter((x) => /^\d{4}\.json$/.test(x))) {
		const t = JSON.parse(readFileSync(new URL(archivo, dir), "utf8"));
		const filas = [...(t.filas ?? []), ...(t.torneos ?? []).flatMap((x: any) => x.filas ?? [])];
		const gf = filas.reduce((a: number, f: any) => a + (f.general?.gf ?? 0), 0);
		const pj = filas.reduce((a: number, f: any) => a + (f.general?.pj ?? 0), 0);
		if (pj > 0) {
			m.set(Number(archivo.slice(0, 4)), gf / pj);
		}
	}
	return m;
})();
const REFERENCIA_GOLES = (() => {
	const xs = [...GOLES_POR_PARTIDO].filter(([s]) => s >= REFERENCIA_EPOCA[0] && s <= REFERENCIA_EPOCA[1]).map(([, v]) => v);
	return xs.reduce((a, b) => a + b, 0) / xs.length;
})();
export const factorEpoca = (s: number) => {
	const g = GOLES_POR_PARTIDO.get(s);
	return s > ULTIMO_HISTORICO || g === undefined ? 1 : Math.max(1, (g / REFERENCIA_GOLES) ** EXPONENTE_EPOCA);
};

export const asistenciasHistoricas = (filas: FilaAst[]) => {
	const campo = filas.filter((f) => f.pos !== "C" && f.pj > 0);
	const porTemporada = new Map<number, FilaAst[]>();
	for (const f of campo) {
		porTemporada.set(f.temporada, [...(porTemporada.get(f.temporada) ?? []), f]);
	}
	// Por partido, acercado al promedio de su puesto ese año (de su línea, si
	// el puesto tiene menos de 10 jugadores esa temporada), y relativo al
	// promedio de la temporada
	const relativo = new Map<FilaAst, { pases?: number; goles: number }>();
	const cobertura = new Map<number, number>();
	for (const [s, fs] of porTemporada) {
		const media = (xs: FilaAst[], k: "pases" | "goles") => xs.reduce((a, f) => a + (f[k] ?? 0), 0) / Math.max(1, xs.reduce((a, f) => a + f.pj, 0));
		const conPases = fs.filter((f) => f.pases !== undefined);
		const mPases = media(conPases, "pases");
		const mGoles = media(fs, "goles");
		if (conPases.length) {
			cobertura.set(s, conPases.reduce((a, f) => a + f.pases!, 0) / Math.max(1, conPases.reduce((a, f) => a + f.goles, 0)));
		}
		const grupos = new Map<string, FilaAst[]>();
		for (const f of fs) {
			grupos.set(f.pos, [...(grupos.get(f.pos) ?? []), f]);
		}
		for (const f of fs) {
			let grupo = grupos.get(f.pos)!;
			if (grupo.length < 10) {
				grupo = fs.filter((g) => LINEA[g.pos] === LINEA[f.pos]);
			}
			const gp = media(grupo, "goles");
			const goles = (f.goles + k(f.pj) * gp) / (f.pj + k(f.pj)) / (mGoles || 1);
			if (f.pases !== undefined) {
				const pp = media(grupo.filter((g) => g.pases !== undefined), "pases");
				relativo.set(f, { pases: (f.pases + k(f.pj) * pp) / (f.pj + k(f.pj)) / (mPases || 1), goles });
			} else {
				relativo.set(f, { goles });
			}
		}
	}

	// Ajuste por puesto con 1931-1966 (los de 10 partidos o más)
	const base = campo.filter((f) => f.temporada <= ULTIMO_REAL && f.pj >= 10 && f.pases !== undefined);
	const ajustes = ajustesPorPuesto(
		base.map((f) => ({ pos: f.pos, goles: relativo.get(f)!.goles, pases: relativo.get(f)!.pases! })),
		50,
	);

	// Peso del reparto de 2026 en cada temporada: lo que desaparecieron los
	// punteros (SF) de las formaciones, contra 1931-1966
	const partePunteros = new Map<number, number>();
	for (const [s, fs] of porTemporada) {
		const pj = fs.reduce((a, f) => a + f.pj, 0);
		partePunteros.set(s, fs.filter((f) => f.pos === "SF").reduce((a, f) => a + f.pj, 0) / Math.max(1, pj));
	}
	const viejas = [...partePunteros].filter(([s]) => s <= ULTIMO_REAL);
	const punterosAntes = viejas.reduce((a, [, v]) => a + v, 0) / Math.max(1, viejas.length);
	const pesoModerno = new Map<number, number>();
	for (const [s, v] of partePunteros) {
		pesoModerno.set(s, s > ULTIMO_HISTORICO ? 1 : punterosAntes > 0 ? Math.min(1, Math.max(0, 1 - v / punterosAntes)) : 0);
	}
	const modelo = (pos: string, s: number) => {
		const viejo = ajustes.get(pos);
		const nuevo = MODERNO.ajustes.get(pos)!;
		if (!viejo) {
			return nuevo;
		}
		const w = pesoModerno.get(s) ?? 0;
		return { a: (1 - w) * viejo.a + w * nuevo.a, b: (1 - w) * viejo.b + w * nuevo.b, sd: (1 - w) * viejo.sd + w * nuevo.sd };
	};

	// Puntaje de cada fila (relativo al promedio de su temporada): las reales,
	// lo anotado más su parte de lo que no se anotó (solo hasta 1998); las
	// estimadas, con el desvío más chico para los de pocos partidos (como los
	// reales, acercados al promedio). Las temporadas con pases quedan con
	// promedio 1
	const puntaje = new Map<FilaAst, number>();
	const anotado = new Map<number, number>();
	for (const [s, fs] of porTemporada) {
		const parte = s > ULTIMO_HISTORICO || !cobertura.has(s) ? 1 : Math.min(1, cobertura.get(s)! / COBERTURA_MODERNA);
		anotado.set(s, parte);
		for (const f of fs) {
			const r = relativo.get(f)!;
			const m = modelo(f.pos, s);
			if (r.pases !== undefined) {
				// lo que no se anotó: un 30 % como lo anotado del jugador y un
				// 70 % como en 2026, donde se cuentan todas (las que no se anotaban
				// eran las menos vistosas, más repartidas: volantes, laterales)
				const mod = MODERNO.ajustes.get(f.pos)!;
				const sinAnotar = PROPIO_SIN_ANOTAR * r.pases + (1 - PROPIO_SIN_ANOTAR) * Math.max(0, mod.a + mod.b * r.goles);
				puntaje.set(f, parte * r.pases + (1 - parte) * sinAnotar);
			} else {
				const peso = f.pj / (f.pj + k(f.pj));
				const esperado = Math.max(0, m.a + m.b * r.goles);
				const piso = f.pasador ? esperado : CREADORES.has(f.pos) ? PISO_CREADORES * esperado : 0;
				puntaje.set(f, Math.max(piso, m.a + m.b * r.goles + m.sd * peso * normal(f.semilla)));
			}
		}
		// (las temporadas con pases, con promedio 1; las estimadas, como antes,
		// sin tocar: el cero de abajo les sube un poco el promedio)
		const total = fs.reduce((a, f) => a + puntaje.get(f)! * f.pj, 0);
		const pj = fs.reduce((a, f) => a + f.pj, 0);
		if (total > 0 && fs.some((f) => f.pases !== undefined)) {
			for (const f of fs) {
				puntaje.set(f, (puntaje.get(f)! * pj) / total);
			}
		}
	}

	// Escala del motor: el promedio de los de campo del motor, con el freno
	// arriba del 75 % del récord; desde el 08/12/2026, un 15 % más (el
	// usuario: "Creo que hay que inflarlas mínimamente"; en un equipo de once,
	// los históricos daban un 27 % menos que el motor); desde el 29/12/2026,
	// por la época
	const { record } = motorCampo;
	const media = motorCampo.media * SUBA_ASISTENCIAS;
	const desde = 0.75 * record;
	const frenar = (x: number) => (x <= desde ? x : desde + (record - desde) * (1 - Math.exp(-(x - desde) / (record - desde))));
	const apg = new Map<unknown, { apg: number; relativo: number; real: boolean }>();
	for (const fs of porTemporada.values()) {
		for (const f of fs) {
			const v = puntaje.get(f)!;
			const x = frenar(v * media * factorEpoca(f.temporada));
			apg.set(f.clave, {
				// (el 20 % de los defensores, solo hasta 1998: compensa los pases
				// que los anuarios no les anotaban; en 2026 están todos contados)
				apg: DEFENSIVOS.has(f.pos) ? Math.max(f.temporada <= ULTIMO_HISTORICO ? x * SUBA_ASISTENCIAS_DEFENSIVOS : x, PISO_MOTOR[f.pos]!) : f.pases === undefined ? Math.max(x, PISO_MOTOR[f.pos] ?? 0) : x,
				relativo: v,
				real: f.pases !== undefined,
			});
		}
	}
	return { apg, ajustes, moderno: MODERNO, media, record, anotado, pesoModerno };
};
