// Jugadores históricos de los anuarios del usuario (fase 3, desde la v3.3).
// Uso (lo corre armar-v2.sh después de libres.ts):
//
//   node tools/argentina/historicos.ts ENTRADA.json SALIDA.json
//
// Lee las tandas de data/argentina/historicos/tanda-*.json (las arma
// tools/argentina/historicos-tanda.py con las planillas de los anuarios) y
// carga a cada jugador como retirado, con su carrera completa:
// - una fila de ratings por temporada, con el OVR de la tanda (su temporada
//   contra los de su línea ese año, a la escala de hoy, más su jerarquía) y la
//   forma vigente (ratings-futbol.ts), con su altura y sus números de ese año;
// - una fila de estadísticas por temporada y club, en la escala del motor
//   (conversion/escala.ts y conversion/carrera.ts, como los retirados de la
//   planilla de libres): partidos, titularidades, minutos, puntos, asistencias
//   y las demás columnas, menos los récords de un partido;
// - el anillo ("Won Championship") de las temporadas en que jugó el torneo de
//   liga con el campeón (campeones.json);
// - el draft: el club y el año de su debut (los extranjeros, sin draft); el
//   College, el nombre oficial de ese club.
// Los que ya están en el archivo (las leyendas de la base, con "pid") conservan
// su nombre, nacimiento, altura, foto, premios y Salón de la Fama: se les
// cargan los ratings por temporada, la carrera y los anillos. Los demás se
// crean, sin foto (el juego les dibuja una cara).

import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { FORMA_VIGENTE, generarRatings, hgtRating, KEYS, ovrOficial } from "./ratings-futbol.ts";
import { nombresCompletos } from "./equipos-csv.ts";
import { CONFIG_PARTIDOS, repartoTopeAnual, techoPPG, temporadaEnMotor } from "./conversion/escala.ts";
// Tope de 43 partidos para el año entero (desde el 10/12/2026): el tope de cada
// fila de carrera si el jugador jugó en dos o más clubes ese año
// (conversion/escala.ts, repartoTopeAnual); se calcula una vez por jugador, con
// la carrera ya completa
const TOPES = new WeakMap<any, Map<any, number | undefined>>();
let filasConTope = 0;
const topeDe = (e: any, f: any): number | undefined => {
	let m = TOPES.get(e);
	if (!m) {
		m = new Map();
		const porAnio = new Map<number, any[]>();
		for (const x of e.carrera) {
			porAnio.set(x.temporada, [...(porAnio.get(x.temporada) ?? []), x]);
		}
		for (const filas of porAnio.values()) {
			const topes = repartoTopeAnual(filas.map((x) => x.pj));
			filas.forEach((x, i) => m!.set(x, topes[i]));
			filasConTope += topes.filter((x) => x !== undefined).length;
		}
		TOPES.set(e, m);
	}
	return m.get(f);
};
import { completarTemporada } from "./conversion/carrera.ts";
import { conJugadores, golesNormales, partidosDePlayoffs, playoffsDeClub, ULTIMA_TEMPORADA as ULTIMA_PLAYOFFS, type Jugador as JugadorPlayoff } from "./conversion/playoffs.ts";
import { calcularPrevias, golesEfectivos, K_TEMPORADA } from "./conversion/goles-efectivos.ts";
import { puntosBase } from "./conversion/puntos-base.ts";
import { ajustarPorPremios, ganadoresDelPremio, puestosPorPremios, type Historico } from "./premios-valores.ts";
import { cambiosDeDireccion, MAX_CAMBIOS, sinMontanaRusa } from "./montana-rusa.ts";
import { asistenciasHistoricas, COBERTURA_MODERNA, factorEpoca, ULTIMO_REAL } from "./conversion/asistencias-historicas.ts";
import { claveHistorico, claveUsuario, filasUsuario, USUARIO, usuarioDe } from "./historicos-usuario.ts";
import { dorsalesHistoricos } from "./dorsales-historicos.ts";
import { ULTIMA_HISTORICA } from "./ultima-temporada.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node historicos.ts ENTRADA.json SALIDA.json");
}

const dir = new URL("../../data/argentina/", import.meta.url);
const league = JSON.parse(readFileSync(entrada, "utf8"));
const NOMBRE_COMPLETO: Record<string, string> = nombresCompletos();
const campeonDe = new Map<number, string>(
	JSON.parse(readFileSync(new URL("campeones.json", dir), "utf8")).temporadas.map((x: any) => [x.temporada, x.campeon]),
);
// Rasgos (arquetipos y defectos) que anota el usuario en la escalera (equipo
// RET): los de los nuevos en historicos/rasgos.json, los de las leyendas en
// leyendas.json
const RASGOS: Record<string, string[]> = JSON.parse(readFileSync(new URL("historicos/rasgos.json", dir), "utf8")).jugadores;
const LEYENDAS: any[] = JSON.parse(readFileSync(new URL("leyendas.json", dir), "utf8")).jugadores;
// Lo que el usuario les cambió en el juego (desde la v3.3.4,
// historicos/desde-juego.json, por nombre): nacimiento, país, año de muerte,
// College, año del draft, foto y personalidad. Manda sobre la tanda y sobre la
// base (leyendas). El azar de los ratings sigue con el año de la tanda.
// Desde la v3.5.18 (la lista de la página de retirados, retirados-lista.ts):
// también altura (cm; el rating de altura sale de los centímetros exactos y la
// del juego, en pulgadas enteras), peso (kg; el juego lo guarda en libras),
// club del draft ("draftClub", null = sin draft; el de los históricos nuevos
// se resuelve al crearlos) y "parientes" (al final, cuando todos tienen pid).
// Desde la v3.5.19 (pedido del usuario del 07/12): "numero" (el dorsal; null =
// sin número) y "parientesQuitar" (parientes de la base que el usuario saca).
const DESDE_JUEGO: Record<string, any> = JSON.parse(readFileSync(new URL("historicos/desde-juego.json", dir), "utf8")).jugadores;
// Cada jugador por su clave de desde-juego.json, y los dorsales, que van al
// final (cuando ya tiene sus temporadas)
const pDeClave = new Map<string, any>();
const dorsales: [any, string | null][] = [];
// Dorsal de algunas temporadas (10/12/2026; el usuario: "Omar Larrosa usa la
// 12 en todas sus temporadas. Quiero que entre 1972 y 1979 le des la #7"):
// "numeroTemporadas": [{"desde": 1972, "hasta": 1979, "numero": "7"}] manda
// sobre "numero" en esos años (temporada regular y playoffs)
const dorsalesTemporadas: [any, { desde: number; hasta: number; numero: string }[]][] = [];
const aplicarDesdeJuego = (p: any, o: any, clave: string) => {
	pDeClave.set(clave, p);
	if (o.numero !== undefined) {
		dorsales.push([p, o.numero]);
	}
	if (o.numeroTemporadas !== undefined) {
		dorsalesTemporadas.push([p, o.numeroTemporadas]);
	}
	if (o.nacimiento !== undefined) {
		p.born.year = o.nacimiento;
	}
	if (o.pais !== undefined) {
		// (con el nombre del juego: desde el 19/12/2026, "Türkiye" → "Turkey")
		p.born.loc = PAIS_JUEGO[o.pais] ?? o.pais;
	}
	if (o.muerte === null) {
		delete p.diedYear;
	} else if (o.muerte !== undefined) {
		p.diedYear = o.muerte;
	}
	if (o.altura !== undefined) {
		p.hgt = Math.round(o.altura / 2.54);
	}
	if (o.peso !== undefined) {
		p.weight = Math.round(o.peso * 2.20462);
	}
	if (o.college !== undefined) {
		p.college = o.college;
	}
	if (o.draftAnio !== undefined) {
		p.draft.year = o.draftAnio;
	}
	if (o.foto !== undefined) {
		p.imgURL = o.foto;
	}
	if (o.personalidad !== undefined) {
		p.moodTraits = [...o.personalidad];
	}
};
const PICKS_POR_RONDA = 30;
const tidDe = (abbrev: string) => {
	const t = league.teams.find((x: any) => x.abbrev === abbrev);
	if (!t) {
		throw new Error(`No existe el club ${abbrev}`);
	}
	return t.tid as number;
};

const tandas = readdirSync(new URL("historicos/", dir))
	.filter((f) => /^tanda-\d+\.json$/.test(f))
	.sort((a, b) => Number(a.match(/\d+/)![0]) - Number(b.match(/\d+/)![0]));
let pid = league.players.reduce((a: number, p: any) => Math.max(a, p.pid), 0);
// Los que ya estaban (nombre y año de nacimiento): un histórico nuevo no puede
// repetir a uno de ellos. Entre los históricos sí puede haber nombres
// repetidos (homónimos de las planillas, desde la tanda 3)
const yaEstaban = new Set(league.players.map((x: any) => `${x.firstName}|${x.lastName}|${x.born.year}`));
// Último pick usado en cada draft (desde la tanda 3, con 9.600 jugadores:
// contarlo cada vez era lento)
const ultimoPick = new Map<number, number>();
for (const x of league.players) {
	if (x.draft.round > 0) {
		const n = (x.draft.round - 1) * PICKS_POR_RONDA + x.draft.pick;
		ultimoPick.set(x.draft.year, Math.max(ultimoPick.get(x.draft.year) ?? 0, n));
	}
}
// Las tandas, todas antes de empezar: los premios a mano acomodan el OVR de
// cada temporada mirando a todos los de ese año (desde la v3.5.5,
// premios-valores.ts)
const cargadas = tandas.map((archivo) => ({
	archivo,
	jugadores: JSON.parse(readFileSync(new URL(`historicos/${archivo}`, dir), "utf8")).jugadores as any[],
}));
// Leyendas (desde la v3.5.7; el usuario, 06/12: "Sin frenos para las
// leyendas"): las de las tandas 1 y 2, las de la base (con "pid"; desde la
// v3.5.16, también las de la tanda 4) y las que tienen jerarquía en
// historicos/jerarquia.json. Los premios les dan empujones, nunca frenos.
// (desde el 07/12/2026, con la jerarquía de referencia: ver más abajo)
const JER_ACTUAL = JSON.parse(readFileSync(new URL("historicos/jerarquia.json", dir), "utf8")).jugadores as Record<string, { jerarquia: number }>;
const JER_REFERENCIA = JSON.parse(readFileSync(new URL("historicos/jerarquia-referencia.json", dir), "utf8")).jugadores as Record<string, number>;
// Desde el 11/12/2026 (sin jerarquías): los de la lista mundial del análisis
// (historicos/analisis-ovr.json, "sinFreno")
const ANALISIS = JSON.parse(readFileSync(new URL("historicos/analisis-ovr.json", dir), "utf8")).jugadores as Record<string, { sinFreno?: boolean }>;
const CON_JERARQUIA = new Set([
	...Object.entries(JER_REFERENCIA)
		.filter(([, v]) => v > 0)
		.map(([k]) => k),
	...Object.entries(ANALISIS)
		.filter(([, v]) => v.sinFreno)
		.map(([k]) => k),
]);
// Jerarquía exacta (desde el 07/12/2026; el usuario: "bajo o subo la jerarquía
// y no me devuelve el OVR esperado... No podemos estar subiendo o bajando la
// jerarquía de los jugadores ad infinitum para modificarle tan solo uno o dos
// puntos de OVR"). Los premios a mano (premios-valores.ts) acomodan el OVR
// mirando a los demás: con la jerarquía adentro, el empujón de un premiado
// devolvía la mitad de lo que se le bajaba, y cambiar a uno movía a otros
// (Colman). Ahora los premios miran la jerarquía de referencia
// (historicos/jerarquia-referencia.json, la de los OVR que vio el usuario) y
// lo que jerarquia.json se aparta de ella se suma al final, igual en todas las
// temporadas: un punto de jerarquía = un punto de OVR, sin mover a nadie más
// (la tanda ya es lineal en la jerarquía). Mismo criterio de clave que
// historicos-tanda.py: el homónimo que no es el primero, "ANUARIO#N".
const claveJer = (e: any) => ((e.homonimo ?? 1) > 1 ? `${e.anuario}#${e.homonimo}` : e.anuario);
const deltaJer = (e: any) => (JER_ACTUAL[claveJer(e)]?.jerarquia ?? 0) - (JER_REFERENCIA[claveJer(e)] ?? 0);
const historicos: Historico[] = cargadas.flatMap(({ archivo, jugadores }) =>
	jugadores.map((e) => {
		const nombreTanda = [e.nombre, e.apellido].filter(Boolean).join(" ");
		const o = DESDE_JUEGO[claveHistorico(e)] ?? {};
		// (el homónimo que no es el primero no lleva la jerarquía del nombre del
		// anuario, como en historicos-tanda.py; desde la v3.5.18)
		const leyenda = /^tanda-[12]\.json$/.test(archivo) || e.pid !== undefined || (CON_JERARQUIA.has(e.anuario) && (e.homonimo ?? 1) === 1) || CON_JERARQUIA.has(`${e.anuario}#${e.homonimo}`);
		if (e.pid !== undefined) {
			const p = league.players.find((x: any) => x.pid === e.pid);
			return { e, nombre: [p?.firstName, p?.lastName].filter(Boolean).join(" "), nac: o.nacimiento ?? p?.born.year, leyenda };
		}
		return { e, nombre: nombreTanda, nac: o.nacimiento ?? e.nacimiento, leyenda };
	}),
);
// Respaldo (desde el 02/01/2027): los de la lista de Glavisted, los de 10
// partidos o más en la Selección y los que tuvieron jerarquía positiva hasta el
// 11/12/2026 (historicos/jerarquia-hasta-2026-12-11.json; Evaristo Barrera). El empujón de un premio no tiene tope
// para ellos ni para las leyendas (premios-valores.ts, EMPUJON_TOPE)
const GLAVISTED = new Set<string>(JSON.parse(readFileSync(new URL("historicos/glavisted.json", dir), "utf8")).jugadores.filter((x: any) => x.clave).map((x: any) => x.clave));
const CON_JERARQUIA_ANTES = new Set<string>(
	Object.entries(JSON.parse(readFileSync(new URL("historicos/jerarquia-hasta-2026-12-11.json", dir), "utf8")).jugadores as Record<string, { jerarquia: number }>)
		.filter(([, x]) => x.jerarquia > 0)
		.map(([k]) => k),
);
const DE_SELECCION = new Set<string>(
	JSON.parse(readFileSync(new URL("seleccion/lista.json", dir), "utf8"))
		.jugadores.filter((x: any) => x.archivo && x.partidos >= 10)
		.map((x: any) => x.archivo.join("|")),
);
for (const h of historicos) {
	h.respaldo = GLAVISTED.has(claveJer(h.e)) || CON_JERARQUIA_ANTES.has(claveJer(h.e)) || DE_SELECCION.has(`${h.nombre}|${h.nac}`);
}
{
	const claves = new Set(historicos.map((h) => claveJer(h.e)));
	const perdidos = [...GLAVISTED].filter((k) => !claves.has(k));
	if (perdidos.length > 0) {
		throw new Error(`historicos/glavisted.json: no están en las tandas ${perdidos.join("; ")}`);
	}
}
// La tanda a la jerarquía de referencia, para los premios (la diferencia vuelve
// al final, en todas las temporadas, también las puestas a mano)
const conDeltaJer = historicos.filter((h) => deltaJer(h.e) !== 0);
for (const h of conDeltaJer) {
	for (const t of h.e.temporadas) {
		t.ovr -= deltaJer(h.e);
	}
}
// OVR de una temporada puesto a mano (desde la v3.5.18,
// historicos/temporadas-usuario.json, "ovr": Perfumo 1966 y 1967, Burruchaga
// 1985): manda sobre la tanda, antes de los premios
{
	const usados = new Set<string>();
	for (const h of historicos) {
		const u = usuarioDe(h.e);
		if (!u) {
			continue;
		}
		usados.add(claveUsuario(h.e));
		for (const [s, x] of Object.entries(u.ovr ?? {})) {
			const t = h.e.temporadas.find((t: any) => t.temporada === Number(s));
			if (!t) {
				throw new Error(`historicos/temporadas-usuario.json: ${u.nombre} no tiene ${s} en la tanda`);
			}
			// "suma" (desde la v3.5.19; Da Guia 1936 y 1937, +3): lo que se suma a
			// la tanda; "ovr", el valor
			const nuevo = x.suma !== undefined ? t.ovr + x.suma : x.ovr;
			console.log(`OVR del usuario: ${u.nombre} ${s} ${t.ovr} → ${nuevo}`);
			t.ovrTanda = t.ovr;
			t.ovr = nuevo;
			if (x.ovr !== undefined) {
				t.ovrDelUsuario = true; // la montaña rusa no lo mueve
			}
		}
	}
	for (const k of Object.keys(USUARIO)) {
		if (!usados.has(k)) {
			throw new Error(`historicos/temporadas-usuario.json: "${k}" no está en las tandas`);
		}
	}
}
// País con el nombre del juego (en inglés: con el de la tanda, en castellano,
// el juego no muestra la bandera; el usuario, 06/12: "Los jugadores
// brasileños salen sin bandera... Debe leerse 'Brazil'"; desde la v3.5.9)
const PAIS_JUEGO: Record<string, string> = {
	Brasil: "Brazil",
	Perú: "Peru",
	España: "Spain",
	Italia: "Italy",
	México: "Mexico",
	Francia: "France",
	// (desde la v3.8.0, los nacidos afuera de El Gráfico 1989-1997)
	Camerún: "Cameroon",
	Sudáfrica: "South Africa",
	Malaui: "Malawi",
	// (19/12/2026; el usuario anotó "Türkiye" para Jacobo Danón: el juego la
	// llama "Turkey" y, con el otro nombre, no muestra la bandera)
	Türkiye: "Turkey",
	Turquía: "Turkey",
	Hungría: "Hungary",
};
// Nombre de Transfermarkt de cada puesto, para pasar el segundo puesto de una
// temporada como posición secundaria (ratings-futbol.ts: "posicion")
const NOMBRE_TM: Record<string, string> = {
	FC: "Defensa central",
	PF: "Defensa central",
	GF: "Lateral derecho",
	G: "Pivote",
	SG: "Mediocentro",
	PG: "Mediapunta",
	SF: "Extremo derecho",
	F: "Delantero centro",
};
// Puesto de cada temporada (desde la v3.5.8; historicos/puestos-por-temporada.json,
// del archivo de puestos del proyecto "Anuarios" del usuario, con
// puestos-temporada.py): "posTemp" (temporada -> puesto) y "posOtro" (el
// segundo, si alternó; va como posición secundaria). El puesto de la carrera
// (e.pos: el que se ve en las páginas y en la fila del retiro) es el que más
// jugó; las leyendas de la base conservan el suyo
const PPT: Record<string, { carrera: string; temporadas: Record<string, { pos: string; otro?: string }> }> = JSON.parse(
	readFileSync(new URL("historicos/puestos-por-temporada.json", dir), "utf8"),
).jugadores;
// Desde la v3.8.0, las temporadas de El Gráfico (1990-1997): el puesto de la
// tanda ("posEG"); los de la tanda 6 ("soloElGrafico") no están en el archivo
// de puestos. El de la carrera: el del archivo de puestos, con los partidos de
// 1931-1989, contra los de El Gráfico de cada puesto; los arqueros que El
// Gráfico confirma ("arqueroElGrafico": un partido de suplente de campo en 1988
// o 1989), arqueros en todas
for (const h of historicos) {
	const pt = h.e.soloElGrafico ? undefined : PPT[`${h.e.anuario}|${h.e.nacimiento}`];
	if (!pt && !h.e.soloElGrafico) {
		throw new Error(`${h.nombre}: falta en historicos/puestos-por-temporada.json`);
	}
	h.e.posTemp = {};
	h.e.posOtro = {};
	const cuenta = new Map<string, number>();
	const sumar = (pos: string, pj: number) => cuenta.set(pos, (cuenta.get(pos) ?? 0) + pj);
	for (const t of h.e.temporadas) {
		if (t.posEG) {
			h.e.posTemp[t.temporada] = h.e.arqueroElGrafico ? "C" : t.posEG;
			sumar(h.e.posTemp[t.temporada], t.pj);
			continue;
		}
		const x = pt?.temporadas[t.temporada];
		if (!x) {
			throw new Error(`${h.nombre} ${t.temporada}: falta en historicos/puestos-por-temporada.json`);
		}
		h.e.posTemp[t.temporada] = h.e.arqueroElGrafico ? "C" : x.pos;
		if (x.otro && !h.e.arqueroElGrafico) {
			h.e.posOtro[t.temporada] = x.otro;
		}
		sumar(h.e.arqueroElGrafico ? "C" : pt!.carrera, t.pj);
	}
	const carrera = h.e.temporadas.some((t: any) => t.posEG) ? [...cuenta].sort((a, b) => b[1] - a[1])[0]![0] : pt!.carrera;
	if (h.e.pid === undefined && carrera !== h.e.pos) {
		h.e.posAnuarios ??= h.e.pos;
		h.e.pos = carrera;
	}
}
// Puestos que corrigió el usuario (desde la v3.5.6, historicos/puestos.json,
// por nombre y año de nacimiento): mandan sobre el de la tanda y, desde la
// v3.5.8, sobre el archivo de puestos en todas sus temporadas, salvo las que
// él mismo describió ("temporadas": Pedernera de falso nueve, Di Stéfano de 9
// en River y Huracán)
const PUESTOS_JSON = JSON.parse(readFileSync(new URL("historicos/puestos.json", dir), "utf8"));
const PUESTOS_USUARIO: Record<string, string> = PUESTOS_JSON.jugadores;
const PUESTOS_TEMPORADAS: Record<string, Record<string, string>> = Object.fromEntries(
	Object.entries(PUESTOS_JSON.temporadas ?? {}).filter(([k]) => !k.startsWith("_")),
) as any;
{
	const usados = new Set<string>();
	for (const h of historicos) {
		// por nombre y nacimiento de hoy; si dos quedan iguales (Jorge Alberto
		// Comas, 24/12/2026: el de 1958 nació en 1960, como el otro), con la
		// clave de la tanda
		const kt = claveHistorico(h.e);
		const k = kt.endsWith(")") && PUESTOS_USUARIO[kt] !== undefined ? kt : `${h.nombre} (${h.nac})`;
		const pos = PUESTOS_USUARIO[k];
		if (pos) {
			if (usados.has(k)) {
				throw new Error(`historicos/puestos.json: "${k}" es más de un jugador`);
			}
			usados.add(k);
			h.e.posAnuarios ??= h.e.pos;
			console.log(`Puesto del usuario: ${k} ${h.e.pos} → ${pos} (y en todas sus temporadas: ${Object.values(h.e.posTemp).join(" ")})`);
			h.e.pos = pos;
			for (const s of Object.keys(h.e.posTemp)) {
				h.e.posTemp[s] = pos;
				delete h.e.posOtro[s];
			}
		}
		const porTemp = PUESTOS_TEMPORADAS[k];
		if (porTemp) {
			usados.add(k);
			// "F/PG": puesto y segundo puesto
			for (const [rango, valor] of Object.entries(porTemp)) {
				if (rango === "carrera") {
					continue;
				}
				const [a, b] = rango.split("-").map(Number);
				const [pos, otro] = valor.split("/");
				for (let s = a!; s <= (b ?? a)!; s++) {
					if (h.e.posTemp[s] !== undefined) {
						console.log(`Puesto del usuario: ${k} ${s} ${h.e.posTemp[s]}${h.e.posOtro[s] ? `/${h.e.posOtro[s]}` : ""} → ${valor}`);
						h.e.posTemp[s] = pos;
						if (otro) {
							h.e.posOtro[s] = otro;
						} else {
							delete h.e.posOtro[s];
						}
					}
				}
			}
			// El de su carrera: el que dio el usuario ("carrera") o, si no dio
			// ninguno, el de más partidos, de nuevo
			if (porTemp.carrera && !PUESTOS_USUARIO[k]) {
				if (porTemp.carrera !== h.e.pos) {
					console.log(`Puesto del usuario: ${k} carrera ${h.e.pos} → ${porTemp.carrera}`);
					h.e.posAnuarios ??= h.e.pos;
					h.e.pos = porTemp.carrera;
				}
			} else if (!PUESTOS_USUARIO[k] && h.e.pid === undefined) {
				const pj = new Map<string, number>();
				for (const c of h.e.carrera) {
					const p = h.e.posTemp[c.temporada];
					pj.set(p, (pj.get(p) ?? 0) + c.pj);
				}
				const pos = [...pj].sort((x, y) => y[1] - x[1])[0]![0];
				if (pos !== h.e.pos) {
					console.log(`Puesto del usuario: ${k} carrera ${h.e.pos} → ${pos}`);
					h.e.posAnuarios ??= h.e.pos;
					h.e.pos = pos;
				}
			}
		}
	}
	for (const k of [...Object.keys(PUESTOS_USUARIO), ...Object.keys(PUESTOS_TEMPORADAS)]) {
		if (!usados.has(k)) {
			throw new Error(`historicos/puestos.json: "${k}" no está en las tandas`);
		}
	}
}
{
	const cambian = historicos.filter((h) => h.e.posAnuarios !== undefined && h.e.posAnuarios !== h.e.pos).length;
	const temporadasDistintas = historicos.reduce((a, h) => a + Object.values(h.e.posTemp).filter((p) => p !== h.e.pos).length, 0);
	console.log(
		`Puestos por temporada: ${historicos.length} históricos; ${cambian} cambian el puesto de su carrera; ${temporadasDistintas} temporadas en otro puesto que el de su carrera; ${historicos.reduce((a, h) => a + Object.keys(h.e.posOtro).length, 0)} con un segundo puesto`,
	);
}
// Un premio de un puesto dice dónde jugó ese año (desde la v3.5.8): si el
// archivo de puestos lo pone en otro, manda el premio
// (PREMIOS_A_MANO=OTRO.json, como en premios-a-mano.ts: el armado sin ROY, SUB ni
// MIP de premios-elegibles.py)
const A_MANO_URL = process.env.PREMIOS_A_MANO ?? new URL("premios/a-mano.json", dir);
for (const c of puestosPorPremios(historicos, JSON.parse(readFileSync(A_MANO_URL, "utf8")), (Array.isArray(league.gameAttributes) ? Object.fromEntries(league.gameAttributes.map((x: any) => [x.key, x.value])) : league.gameAttributes).awards)) {
	console.log(`Puesto por premio: ${c}`);
}
const GA = Array.isArray(league.gameAttributes)
	? Object.fromEntries(league.gameAttributes.map((x: any) => [x.key, x.value]))
	: league.gameAttributes;
const porPremios = ajustarPorPremios(historicos, JSON.parse(readFileSync(A_MANO_URL, "utf8")), GA.awards);
console.log(
	`Premios → OVR: ${porPremios.cambios.length} temporadas movidas por los premios a mano: ${porPremios.subidas} suben por sus premios, ${porPremios.bajadas} bajan (titulares sin premio por encima de los premiados) y ${porPremios.alLado} de al lado; ${porPremios.conTope} empujones con el tope de 4 (sin otro respaldo)`,
);
for (const c of porPremios.cambios) {
	console.log(`Premios → OVR: ${c}`);
}
for (const a of porPremios.avisos) {
	console.log(`Premios → OVR (aviso): ${a}`);
}
for (const h of conDeltaJer) {
	const d = deltaJer(h.e);
	for (const t of h.e.temporadas) {
		t.ovr += d;
	}
	console.log(`Jerarquía exacta: ${h.nombre} (${h.nac}) ${d > 0 ? "+" : ""}${d} en todas sus temporadas (jerarquía ${JER_REFERENCIA[claveJer(h.e)] ?? 0} → ${JER_ACTUAL[claveJer(h.e)]?.jerarquia ?? 0})`);
}
// Tope del usuario (desde el 10/12/2026, historicos/temporadas-usuario.json,
// "tope"): el OVR más alto de cualquier temporada, después de los premios y
// la jerarquía (Vidallé 71: el Guante 1985 lo empujaba a 74)
for (const h of historicos) {
	const tope = usuarioDe(h.e)?.tope;
	if (!tope) {
		continue;
	}
	for (const t of h.e.temporadas) {
		if (t.ovr > tope.ovr) {
			console.log(`Tope del usuario: ${h.nombre} (${h.nac}) ${t.temporada} ${t.ovr} → ${tope.ovr}`);
			t.ovr = tope.ovr;
		}
	}
}

// Partidos de la tabla (13/12/2026, con los partidos reales, que son los de
// siempre desde ese día; PARTIDOS=43 no lo hace; el usuario: "en 648
// temporadas un jugador figura con más partidos que la tabla de su club: eso
// sí es un error"). La temporada regular de cada jugador, con los partidos que
// cuenta la tabla de su club:
// - 1967-1989: se restan las eliminatorias, finales y desempates de los
//   campeonatos, con quién los jugó y quién hizo los goles
//   (historicos/fuera-de-tabla.json, de tools/argentina/fuera-de-tabla.py con
//   las formaciones de la parte 3);
// - todos los años: si todavía pasa los partidos de la tabla de su club (los
//   desempates de 1931-1966, de los que no hay formaciones), los de la tabla;
//   los goles, los mismos.
// Después de los premios y del OVR (que no cambian) y antes de las
// asistencias y los goles efectivos.
if (CONFIG_PARTIDOS.reales) {
	const FUERA: Record<string, { pj: number; titular: number; entro: number; goles: number }> = JSON.parse(
		readFileSync(new URL("historicos/fuera-de-tabla.json", dir), "utf8"),
	).filas;
	const gpTabla = new Map<string, number>();
	for (const archivo of readdirSync(new URL("tablas-historicas/", dir)).filter((x) => /^\d{4}\.json$/.test(x))) {
		const t = JSON.parse(readFileSync(new URL(`tablas-historicas/${archivo}`, dir), "utf8"));
		// (desde la v3.8.0, también los anuarios de El Gráfico, hasta 1997)
		if (t.temporada > ULTIMA_HISTORICA) {
			continue;
		}
		for (const torneo of t.torneos ?? [{ filas: t.filas }]) {
			for (const fila of torneo.filas) {
				const k = `${fila.abbrev}|${t.temporada}`;
				gpTabla.set(k, (gpTabla.get(k) ?? 0) + fila.general.pj);
			}
		}
	}
	const usadas = new Set<string>();
	let restadas = 0;
	let partidosRestados = 0;
	let golesRestados = 0;
	let negativas = 0;
	let aCero = 0;
	const topadas: string[] = [];
	for (const h of historicos) {
		for (const f of h.e.carrera) {
			// Lo del anuario, con esos partidos: lo usan los playoffs (abajo)
			f.anuarioTotal = { pj: f.pj, titular: f.titular, entro: f.entro, goles: f.goles };
			const k = `${h.e.anuario}|${f.temporada}|${f.clubAnuario}`;
			const x = FUERA[k];
			if (x) {
				usadas.add(k);
				restadas += 1;
				const pj = f.pj - x.pj;
				if (pj < 0 || f.titular - x.titular < 0) {
					negativas += 1;
				}
				partidosRestados += Math.min(x.pj, f.pj);
				golesRestados += Math.min(x.goles, f.goles);
				if (f.pj > 0 && pj <= 0) {
					aCero += 1;
				}
				f.pj = Math.max(pj, 0);
				f.titular = Math.min(Math.max(f.titular - x.titular, 0), f.pj);
				f.entro = f.pj - f.titular;
				f.goles = Math.max(f.goles - x.goles, 0);
			}
			const tabla = gpTabla.get(`${f.club}|${f.temporada}`);
			if (tabla !== undefined && f.pj > tabla) {
				topadas.push(`${h.nombre} ${f.temporada} ${f.club} ${f.pj} → ${tabla}`);
				f.pj = tabla;
				f.titular = Math.min(f.titular, tabla);
				f.entro = f.pj - f.titular;
			}
		}
	}
	const sinUsar = Object.keys(FUERA).filter((k) => !usadas.has(k));
	const todoCero = historicos.filter((h) => h.e.carrera.length > 0 && h.e.carrera.every((f: any) => f.pj === 0)).map((h) => `${h.nombre} (${h.nac})`);
	console.log(
		`Partidos de la tabla: ${restadas} temporadas con eliminatorias, finales o desempates de 1967-1989 restados (${partidosRestados} partidos y ${golesRestados} goles; ${negativas} con menos partidos en el anuario que en las formaciones, en 0; ${aCero} temporadas que quedan en 0 partidos, de ${todoCero.length} jugadores que solo jugaron esos partidos: ${todoCero.slice(0, 12).join(", ")}${todoCero.length > 12 ? "..." : ""}); ${sinUsar.length} filas de fuera-de-tabla.json sin jugador en las tandas (${sinUsar.slice(0, 8).join("; ")}${sinUsar.length > 8 ? "..." : ""}); ${topadas.length} con más partidos que la tabla de su club, llevadas a los de la tabla: ${topadas.join("; ")}`,
	);
}

// Asistencias (desde la v3.5.6, conversion/asistencias-historicas.ts): los
// pases de gol reales en 1932-1966, estimadas por puesto y goles en 1967-1989
const PASES: Record<string, number> = JSON.parse(readFileSync(new URL("historicos/pases-de-gol-1932-1966.json", dir), "utf8")).pases;
// (31/12/2026) los que se distinguen por el pase: rasgos de pase, visión o
// centro, y los años de su Playmaker o de su N10 (premios/a-mano.json); en los
// años estimados, nunca menos de lo que se espera de su puesto y sus goles
const RASGOS_PASE = new Set(["pase", "cerebro", "centrador"]);
const rasgosDe = (e: any): string[] => (e.pid !== undefined ? LEYENDAS.find((x) => x.pid === e.pid)?.rasgos : RASGOS[claveHistorico(e)]) ?? [];
const CREADOR_DEL_ANIO = new Set<string>(
	Object.entries(JSON.parse(readFileSync(A_MANO_URL, "utf8")).temporadas as Record<string, any[]>).flatMap(([s, xs]) =>
		xs.filter((x) => x.premio === "Playmaker Award" || x.premio === "N10").flatMap((x) => x.ganadores.map((g: any) => `${s}|${g.club}|${g.nombre}`)),
	),
);
const esPasador = (h: Historico, f: any) =>
	rasgosDe(h.e).some((r) => RASGOS_PASE.has(r.replace(/\+$/, ""))) || CREADOR_DEL_ANIO.has(`${f.temporada}|${f.club}|${h.nombre}`);
const asistencias = asistenciasHistoricas(
	historicos.flatMap((h) =>
		h.e.carrera.map((f: any) => ({
			clave: f,
			temporada: f.temporada,
			pos: h.e.posTemp[f.temporada] ?? h.e.pos,
			pj: f.pj,
			goles: f.goles,
			...(f.temporada <= ULTIMO_REAL ? { pases: PASES[`${h.e.anuario}|${f.temporada}|${f.clubAnuario}`] ?? 0 } : esPasador(h, f) ? { pasador: true } : {}),
			semilla: `${h.e.semilla ?? h.nombre}|${f.temporada}|${f.club}|asistencias`,
		})),
	),
);
{
	const usados = new Set(historicos.flatMap((h) => h.e.carrera.map((f: any) => `${h.e.anuario}|${f.temporada}|${f.clubAnuario}`)));
	const sinJugador = Object.entries(PASES).filter(([k]) => Number(k.split("|")[1]) <= ULTIMO_REAL && !usados.has(k));
	console.log(
		`Asistencias: ${[...asistencias.apg.values()].filter((x) => x.real).length} temporadas de campo con los pases de gol reales (1931-${ULTIMO_REAL}) y ${[...asistencias.apg.values()].filter((x) => !x.real).length} estimadas; pases sin jugador en las tandas: ${sinJugador.length} (${sinJugador.reduce((a, [, v]) => a + v, 0)} pases); escala: ${asistencias.media.toFixed(2)} por partido (el promedio de campo del motor, +15 %), récord ${asistencias.record.toFixed(1)}`,
	);
	for (const [pos, aj] of asistencias.ajustes) {
		const m = asistencias.moderno.ajustes.get(pos)!;
		console.log(
			`Asistencias, ajuste 1931-${ULTIMO_REAL} ${pos} (${aj.de}, ${aj.n} temporadas): ${aj.a.toFixed(2)} + ${aj.b.toFixed(2)} × goles, desvío ${aj.sd.toFixed(2)}; 2026 (${m.de}, ${m.n}): ${m.a.toFixed(2)} + ${m.b.toFixed(2)} × goles`,
		);
	}
	// (29/12/2026) lo anotado del anuario y el peso del reparto de 2026, por década
	const decadas = new Map<number, { anotado: number[]; peso: number[]; epoca: number[] }>();
	for (const [s, w] of asistencias.pesoModerno) {
		const d = Math.floor(s / 10) * 10;
		const x = decadas.get(d) ?? { anotado: [], peso: [], epoca: [] };
		x.peso.push(w);
		x.epoca.push(factorEpoca(s));
		if (s <= ULTIMO_REAL) {
			x.anotado.push(asistencias.anotado.get(s)!);
		}
		decadas.set(d, x);
	}
	const prom = (xs: number[]) => xs.reduce((a, b) => a + b, 0) / xs.length;
	console.log(
		`Asistencias por década (29/12/2026; en 2026, ${(COBERTURA_MODERNA * 100).toFixed(0)} % de los goles con asistencia): ${[...decadas]
			.sort((a, b) => a[0] - b[0])
			.map(([d, x]) => `${d}: ${x.anotado.length ? `anotado ${(prom(x.anotado) * 100).toFixed(0)} %, ` : ""}reparto de 2026 ${(prom(x.peso) * 100).toFixed(0)} %, época ×${prom(x.epoca).toFixed(2)}`)
			.join("; ")}`,
	);
}

// Goles efectivos (desde la v3.5.14, conversion/goles-efectivos.ts; el
// usuario: "ante la rigidez de la norma '1 gol = ~50 puntos' quedan con
// estadísticas por partido totalmente irrisorias"): en pocos partidos, los
// goles se acercan a lo normal del jugador o de su puesto en su época
const temporadasGoles = (h: Historico) =>
	h.e.carrera.map((f: any) => ({ pos: h.e.posTemp[f.temporada] ?? h.e.pos, temporada: f.temporada, pj: f.pj, titular: f.titular, goles: f.goles }));
// (desde la v3.8.0, lo normal de cada puesto y época, solo con 1931-1989, como
// antes de El Gráfico: así no cambian los goles efectivos de los que no siguen
// después de 1989; 1990-1997 toma lo normal de la década de 1980)
const previasGoles = calcularPrevias(historicos.map((h) => temporadasGoles(h).filter((t: any) => t.temporada <= 1989)));
const golesEf = new Map<any, number>();
{
	let antes = 0;
	let despues = 0;
	for (const h of historicos) {
		const ef = golesEfectivos(temporadasGoles(h), previasGoles);
		h.e.carrera.forEach((f: any, i: number) => {
			golesEf.set(f, ef[i]!);
			antes += f.goles;
			despues += ef[i]!;
		});
	}
	console.log(
		`Goles efectivos (k = ${K_TEMPORADA} partidos por temporada): ${antes} goles reales, ${despues.toFixed(0)} efectivos; partidos de lo normal en la carrera (Kc): ${[...previasGoles.Kc].map(([p, k]) => `${p} ${k.toFixed(1)}`).join(", ")}`,
	);
}

// Temporadas que agregó el usuario (desde la v3.5.18,
// historicos/temporadas-usuario.json): las que no están en los anuarios
// (después de 1989, o de 0 partidos para que no quede un hueco). Van después
// de los premios, las asistencias y lo normal de cada puesto y época, así no
// mueven a nadie más: sus goles efectivos salen de su propia carrera y sus
// asistencias por partido son las de sus temporadas de los anuarios
for (const h of historicos) {
	const u = usuarioDe(h.e);
	if (!u) {
		continue;
	}
	if (u.retiro !== undefined && u.retiro !== h.e.retiro) {
		console.log(`Retiro del usuario: ${u.nombre} ${h.e.retiro} → ${u.retiro}`);
		h.e.retiro = u.retiro;
	}
	if (!u.temporadas?.length) {
		continue;
	}
	// Asistencias por partido de su carrera en los anuarios
	let ast = 0;
	let pjAst = 0;
	for (const f of h.e.carrera) {
		const a = asistencias.apg.get(f);
		if (a !== undefined && f.pj > 0) {
			ast += a.apg * f.pj;
			pjAst += f.pj;
		}
	}
	const filas = filasUsuario(h.e);
	u.temporadas.forEach((t, i) => {
		if (h.e.carrera.some((f: any) => f.temporada === t.temporada)) {
			throw new Error(`${u.nombre} ${t.temporada}: ya está en los anuarios`);
		}
		const antes = h.e.temporadas.filter((x: any) => x.temporada < t.temporada).at(-1);
		const despues = h.e.temporadas.find((x: any) => x.temporada > t.temporada);
		// (la puesta a mano, con la jerarquía exacta como las demás: desde el 07/12)
		const ovr = t.ovr !== undefined ? t.ovr + deltaJer(h.e) : Math.round(((antes ?? despues).ovr + (despues ?? antes).ovr) / 2);
		const t34 = Math.min(t.titular, 34);
		const e34 = Math.min(t.pj - t.titular, Math.max(34 - t34, 0));
		h.e.temporadas.push({ temporada: t.temporada, pj: t.pj, ovr, min: t34 * 90 + e34 * 25, golesForma: t.pj > 0 ? Math.round((t.goles * (t34 + e34)) / t.pj) : 0, usuario: true, ...(t.ovr !== undefined ? { ovrDelUsuario: true } : {}) });
		h.e.carrera.push(filas[i]);
		h.e.posTemp[t.temporada] = t.pos ?? h.e.pos;
		if (pjAst > 0 && t.pj > 0) {
			asistencias.apg.set(filas[i], { apg: ast / pjAst, relativo: Number.NaN, real: false });
		}
		console.log(`Temporada del usuario: ${u.nombre} ${t.temporada} ${t.club}, ${t.pj} PJ (${t.titular} de titular), ${t.goles} goles, OVR ${ovr}${t.ovr === undefined ? " (el promedio de las de al lado)" : ""}`);
	});
	h.e.temporadas.sort((a: any, b: any) => a.temporada - b.temporada);
	h.e.carrera.sort((a: any, b: any) => a.temporada - b.temporada);
	const ef = golesEfectivos(temporadasGoles(h), previasGoles);
	h.e.carrera.forEach((f: any, i: number) => golesEf.set(f, ef[i]!));
}
// Sin montaña rusa con la regla del visualizador del usuario (desde el
// 14/12/2026; montana-rusa.ts): con todo el OVR ya puesto (premios, jerarquía,
// topes y temporadas del usuario), ningún retirado con 4 cambios de dirección
// de 3 puntos o más. Lo puesto a mano no se mueve; las temporadas con premio,
// la mejor de la carrera y las de muchos partidos, lo menos posible
{
	let corregidos = 0;
	let movidas = 0;
	for (const h of historicos) {
		const ts = h.e.temporadas;
		if (cambiosDeDireccion(ts.map((t: any) => t.ovr)) <= MAX_CAMBIOS) {
			continue;
		}
		const tope = usuarioDe(h.e)?.tope?.ovr;
		const pico = Math.max(...ts.map((t: any) => t.ovr));
		const serie = ts.map((t: any) => ({
			ovr: t.ovr,
			peso: (1 + Math.min(t.pj ?? 0, 30) / 30) * (porPremios.premiadosDe.get(t.temporada)?.has(h) ? 3 : 1) * (t.ovr === pico ? 2 : 1),
			...(t.ovrDelUsuario ? { fija: true } : {}),
			...(tope !== undefined ? { tope } : {}),
		}));
		const nuevos = sinMontanaRusa(serie);
		const antes = ts.map((t: any) => t.ovr);
		ts.forEach((t: any, i: number) => {
			if (nuevos[i] !== t.ovr) {
				t.ovrConMontanaRusa = t.ovr;
				t.ovr = nuevos[i];
				movidas++;
			}
		});
		corregidos++;
		console.log(
			`Montaña rusa: ${h.nombre} (${h.nac}) ${cambiosDeDireccion(antes)} → ${cambiosDeDireccion(nuevos)} cambios de dirección; ${antes.join(" ")} → ${nuevos.join(" ")}`,
		);
	}
	const quedan = historicos.filter((h) => cambiosDeDireccion(h.e.temporadas.map((t: any) => t.ovr)) > MAX_CAMBIOS);
	if (quedan.length) {
		throw new Error(`Montaña rusa: quedan ${quedan.length} (${quedan.map((h) => h.nombre).join(", ")})`);
	}
	console.log(`Montaña rusa (regla del visualizador: 4 cambios de dirección de 3 o más): ${corregidos} retirados corregidos, ${movidas} temporadas movidas; quedan 0`);
}
// Piso de asistencias (desde la v3.5.18, "asistencias" en
// historicos/temporadas-usuario.json; Palma): en cada temporada estimada, al
// menos las de su temporada de referencia por partido, en proporción a su OVR
for (const h of historicos) {
	const ref = usuarioDe(h.e)?.asistencias?.referencia;
	if (ref === undefined) {
		continue;
	}
	const filaRef = h.e.carrera.filter((f: any) => f.temporada === ref);
	const ovrDe = (s: number) => h.e.temporadas.find((t: any) => t.temporada === s).ovr;
	const apgRef = filaRef.reduce((a: number, f: any) => a + asistencias.apg.get(f)!.apg * f.pj, 0) / filaRef.reduce((a: number, f: any) => a + f.pj, 0);
	for (const f of h.e.carrera) {
		const a = asistencias.apg.get(f);
		if (f.temporada === ref || a === undefined || a.real || f.pj === 0) {
			continue;
		}
		const piso = (apgRef * ovrDe(f.temporada)) / ovrDe(ref);
		if (piso > a.apg) {
			console.log(`Asistencias del usuario: ${h.nombre} ${f.temporada} ${f.club} ${a.apg.toFixed(2)} → ${piso.toFixed(2)} por partido (piso: las de ${ref}, ${apgRef.toFixed(2)}, por su OVR ${ovrDe(f.temporada)} de ${ovrDe(ref)})`);
			asistencias.apg.set(f, { ...a, apg: piso });
		}
	}
}
// Grandes pasadores (desde la v3.5.19, "asistencias": {"lider": true} en
// historicos/temporadas-usuario.json; el usuario, 07/12/2026, de Bochini y
// Maradona: "se deberán aumentar sus estadísticas de asistencias a lo largo de
// toda su carrera"): en cada temporada estimada, al menos las por partido del
// que más dio ese año (de los demás, con 10 partidos o más), en proporción a su
// OVR de ese año contra el mejor de su carrera; el año de su Playmaker Award,
// un 5 % arriba del primero (por partido y en el total del año)
for (const h of historicos) {
	if (!usuarioDe(h.e)?.asistencias?.lider) {
		continue;
	}
	const ovrDe = (s: number) => h.e.temporadas.find((t: any) => t.temporada === s).ovr;
	const ovrMax = Math.max(...h.e.carrera.map((f: any) => ovrDe(f.temporada)));
	for (const f of h.e.carrera) {
		const a = asistencias.apg.get(f);
		if (a === undefined || a.real || f.pj === 0) {
			continue;
		}
		let apgMax = 0;
		let quien = "";
		const totales = new Map<Historico, number>();
		for (const o of historicos) {
			if (o === h) {
				continue;
			}
			for (const g of o.e.carrera) {
				const b = g.temporada === f.temporada ? asistencias.apg.get(g) : undefined;
				if (b === undefined) {
					continue;
				}
				if (g.pj >= 10 && b.apg > apgMax) {
					apgMax = b.apg;
					quien = o.nombre;
				}
				totales.set(o, (totales.get(o) ?? 0) + b.apg * g.pj);
			}
		}
		const playmaker = porPremios.playmaker.some((x: any) => x.h === h && x.temporada === f.temporada);
		const piso = playmaker ? 1.05 * Math.max(apgMax, Math.max(0, ...totales.values()) / f.pj) : (apgMax * ovrDe(f.temporada)) / ovrMax;
		if (piso > a.apg) {
			console.log(
				`Asistencias del usuario: ${h.nombre} ${f.temporada} ${f.club} ${a.apg.toFixed(2)} → ${piso.toFixed(2)} por partido (${playmaker ? "Playmaker: 5 % arriba del primero" : `el primero, ${apgMax.toFixed(2)} (${quien}), por su OVR ${ovrDe(f.temporada)} de ${ovrMax}`})`,
			);
			asistencias.apg.set(f, { ...a, apg: piso });
		}
	}
}
// Posibles Playmakers de 1967-1989 (desde el 09/12/2026; el usuario: "revisa
// en el archivo ... propuesta-1967-1989-2026-12-07.md los posibles
// 'playmakers' y menciones honoríficas de cada año y dale asistencias acordes
// salvo en los casos en los que difiera con el Playmaker Award asignado a mano,
// cuyo año tendrá que ser, efectivamente, el del jugador con más asistencias del
// año"; premios/playmaker-candidatos-1967-1989.json, de
// playmaker-candidatos.py). En esos años no hay pases de gol: se estimaron con
// azar. Ahora, en cada año, el ganador del Playmaker Award y después los
// candidatos y las menciones de la propuesta, en su orden, se quedan con los
// totales más altos del año. No se inventan asistencias: se reparten las mismas
// (los que tenían esos totales pasan a tener los que dejan los de la lista).
// Cuentan los de 10 partidos o más; los de asistencias pedidas por el usuario
// (Bochini, Maradona, Alonso, Palma) no se tocan. Si alguien queda arriba del
// ganador, el ganador, 5 % arriba del primero (como los grandes pasadores)
{
	const CANDIDATOS: Record<string, { nombre: string; club: string; anuario: string; tipo: string }[]> = JSON.parse(
		readFileSync(new URL("premios/playmaker-candidatos-1967-1989.json", dir), "utf8"),
	).temporadas;
	const gpDe = (h: Historico, f: any) => temporadaEnMotor(h.e.posTemp[f.temporada] ?? h.e.pos, { pj: f.pj, tope: topeDe(h.e, f) }).gp;
	type Unidad = { h: Historico; filas: any[]; pj: number; total: number };
	const totalDe = (u: Unidad) => u.filas.reduce((s, f) => s + Math.round(asistencias.apg.get(f)!.apg * gpDe(u.h, f)), 0);
	// (con dos clubes en el año, el total se reparte parejo por partido)
	const ponerTotal = (u: Unidad, total: number) => {
		const gp = u.filas.reduce((s, f) => s + gpDe(u.h, f), 0);
		for (const f of u.filas) {
			asistencias.apg.set(f, { ...asistencias.apg.get(f)!, apg: total / gp });
		}
	};
	let movidos = 0;
	for (const [anioTxt, lista] of Object.entries(CANDIDATOS)) {
		const anio = Number(anioTxt);
		const unidades: Unidad[] = [];
		for (const h of historicos) {
			const filas = h.e.carrera.filter((f: any) => f.temporada === anio && f.pj > 0 && asistencias.apg.get(f) !== undefined);
			if (filas.length) {
				const u: Unidad = { h, filas, pj: filas.reduce((s: number, f: any) => s + f.pj, 0), total: 0 };
				u.total = totalDe(u);
				unidades.push(u);
			}
		}
		const protegido = (u: Unidad) => usuarioDe(u.h.e)?.asistencias !== undefined;
		const ganadores = porPremios.playmaker.filter((x: any) => x.temporada === anio).map((x: any) => x.h);
		if (ganadores.length !== 1) {
			throw new Error(`Posibles Playmakers ${anio}: ${ganadores.length} ganadores del Playmaker Award`);
		}
		const W = unidades.find((u) => u.h === ganadores[0]);
		if (!W) {
			throw new Error(`Posibles Playmakers ${anio}: el ganador no tiene asistencias ese año`);
		}
		const orden: Unidad[] = [W];
		const saltados: string[] = [];
		for (const c of lista) {
			const u = unidades.find((x) => x.h.e.anuario === c.anuario && x.filas.some((f: any) => f.club === c.club));
			if (!u) {
				throw new Error(`Posibles Playmakers ${anio}: ${c.nombre} (${c.club}) no está en las tandas`);
			}
			if (!orden.includes(u)) {
				orden.push(u);
			}
		}
		const lista10 = orden.filter((u) => {
			const ok = !protegido(u) && u.pj >= 10;
			if (!ok) {
				saltados.push(`${u.h.nombre}${protegido(u) ? " (pedido del usuario)" : ` (${u.pj} PJ)`}`);
			}
			return ok;
		});
		const pozo = unidades.filter((u) => !protegido(u) && u.pj >= 10).sort((a, b) => b.total - a.total);
		const arriba = pozo.slice(0, lista10.length);
		const valores = arriba.map((u) => u.total);
		const desplazados = arriba.filter((u) => !lista10.includes(u));
		const liberados = lista10
			.filter((u) => !arriba.includes(u))
			.map((u) => u.total)
			.sort((a, b) => b - a);
		const antesDe = new Map(lista10.map((u) => [u, u.total]));
		lista10.forEach((u, i) => ponerTotal(u, valores[i]!));
		desplazados.forEach((u, i) => ponerTotal(u, liberados[i]!));
		movidos += lista10.length + desplazados.length;
		// El ganador, primero (con los pedidos del usuario y los de menos de 10 PJ)
		const maxOtros = Math.max(0, ...unidades.filter((u) => u !== W).map(totalDe));
		if (totalDe(W) <= maxOtros) {
			ponerTotal(W, 1.05 * maxOtros);
		}
		console.log(
			`Posibles Playmakers ${anio}: ${lista10.map((u) => `${u.h.nombre} ${antesDe.get(u)} → ${totalDe(u)}`).join("; ")}${desplazados.length ? `; bajan a los totales que quedaron libres: ${desplazados.map((u) => u.h.nombre).join(", ")}` : ""}${saltados.length ? `; sin tocar: ${saltados.join(", ")}` : ""}`,
		);
	}
	console.log(`Posibles Playmakers 1967-1989: ${movidos} temporadas con las asistencias reordenadas`);

	// Años en los que el usuario fijó los cinco del Playmaker
	// (premios/lugares-usuario.json, "Playmaker Award"; desde el 31/12/2026, 2000):
	// los cinco totales más altos del año, en su orden (también los grandes
	// pasadores). No se inventan asistencias: los que tenían esos totales pasan a
	// los que dejan los de la lista
	const LUGARES_USUARIO: Record<string, Record<string, { nombre: string; club: string }[]>> = JSON.parse(readFileSync(new URL("premios/lugares-usuario.json", dir), "utf8")).temporadas;
	for (const [anioTxt, votos] of Object.entries(LUGARES_USUARIO)) {
		const lista = votos["Playmaker Award"];
		const anio = Number(anioTxt);
		if (!lista || anio > ULTIMA_HISTORICA) {
			continue;
		}
		const unidades: Unidad[] = [];
		for (const h of historicos) {
			const filas = h.e.carrera.filter((f: any) => f.temporada === anio && f.pj > 0 && asistencias.apg.get(f) !== undefined);
			if (filas.length) {
				const u: Unidad = { h, filas, pj: filas.reduce((s: number, f: any) => s + f.pj, 0), total: 0 };
				u.total = totalDe(u);
				unidades.push(u);
			}
		}
		const orden = lista.map((g) => {
			const xs = unidades.filter((u) => u.h.nombre === g.nombre && u.filas.some((f: any) => f.club === g.club));
			if (xs.length !== 1) {
				throw new Error(`premios/lugares-usuario.json, Playmaker ${anio}: ${xs.length} jugadores para ${g.nombre} (${g.club})`);
			}
			return xs[0]!;
		});
		const porTotal = [...unidades].sort((a, b) => b.total - a.total);
		const arriba = porTotal.slice(0, orden.length);
		const desplazados = arriba.filter((u) => !orden.includes(u));
		const liberados = orden.filter((u) => !arriba.includes(u)).map((u) => u.total).sort((a, b) => b - a);
		const antesDe = new Map(orden.map((u) => [u, u.total]));
		desplazados.forEach((u, i) => ponerTotal(u, liberados[i]!));
		// (de abajo hacia arriba, cada uno por encima de todos los que siguen)
		for (let i = orden.length - 1; i >= 0; i--) {
			const u = orden[i]!;
			const maxAbajo = Math.max(0, ...unidades.filter((x) => !orden.slice(0, i + 1).includes(x)).map(totalDe));
			let objetivo = Math.max(arriba[i]!.total, maxAbajo + 1);
			ponerTotal(u, objetivo);
			while (totalDe(u) <= maxAbajo) {
				ponerTotal(u, ++objetivo);
			}
		}
		console.log(
			`Playmaker ${anio} (orden del usuario): ${orden.map((u) => `${u.h.nombre} ${antesDe.get(u)} → ${totalDe(u)}`).join("; ")}${desplazados.length ? `; bajan a los totales que quedaron libres: ${desplazados.map((u) => `${u.h.nombre} ${u.total} → ${totalDe(u)}`).join(", ")}` : ""}`,
		);
	}

	// Playmakers de 1931-1966 (desde el 10/12/2026; el usuario: "En 1931-1966
	// los pases son reales y definimos el Playmaker por la cantidad de partidos
	// en caso de empate. Podrías, si querés, aumentar sus pases de forma mínima
	// para que queden primeros en ese sentido"): con los pases llevados a la
	// escala del motor, seis quedaban segundos o terceros. El ganador pasa a
	// tener una asistencia más que el primero de los demás; nadie más cambia
	// (desde el 29/12/2026, también desde 1990: los años sin la lista de
	// posibles Playmakers; con las asistencias nuevas, el ganador tiene que
	// seguir primero)
	for (const { h, temporada } of porPremios.playmaker) {
		if (CANDIDATOS[String(temporada)] || temporada > ULTIMA_HISTORICA) {
			continue;
		}
		const unidades: Unidad[] = [];
		for (const x of historicos) {
			const filas = x.e.carrera.filter((f: any) => f.temporada === temporada && f.pj > 0 && asistencias.apg.get(f) !== undefined);
			if (filas.length) {
				unidades.push({ h: x, filas, pj: filas.reduce((s: number, f: any) => s + f.pj, 0), total: 0 });
			}
		}
		const W = unidades.find((u) => u.h === h);
		if (!W) {
			throw new Error(`Playmaker ${temporada}: ${h.nombre} no tiene asistencias ese año`);
		}
		const otros = unidades.filter((u) => u !== W);
		const maxOtros = Math.max(0, ...otros.map(totalDe));
		const antes = totalDe(W);
		if (antes > maxOtros) {
			continue;
		}
		const primero = otros.find((u) => totalDe(u) === maxOtros)!;
		if (temporada > ULTIMO_REAL) {
			// (1990-1998, estimadas: como con los posibles Playmakers, no se
			// inventan asistencias: el ganador y el primero cambian sus totales)
			ponerTotal(W, maxOtros);
			ponerTotal(primero, antes);
			let objetivo = maxOtros;
			while (totalDe(W) <= Math.max(0, ...otros.map(totalDe))) {
				ponerTotal(W, ++objetivo);
			}
			console.log(`Playmaker ${temporada}: ${h.nombre} ${antes} → ${totalDe(W)} asistencias (cambia su total con el primero de los demás: ${primero.h.nombre}, ${maxOtros} → ${totalDe(primero)})`);
			continue;
		}
		let objetivo = maxOtros + 1;
		ponerTotal(W, objetivo);
		// (con el redondeo por fila, si hiciera falta, una más)
		while (totalDe(W) <= maxOtros) {
			ponerTotal(W, ++objetivo);
		}
		console.log(`Playmaker ${temporada}: ${h.nombre} ${antes} → ${totalDe(W)} asistencias (el primero de los demás: ${primero.h.nombre}, ${maxOtros})`);
	}
}

// Variación de los ratings de una temporada a otra (desde la v3.5.5; el
// usuario, 06/12: "muchos números quedan estáticos a lo largo de todas sus
// carreras"): a cada rating (menos la altura) se le suma un desvío que va
// cambiando de a poco (cada año conserva el 70 % del anterior, más uno nuevo;
// unos ±2 puntos en promedio), con azar de semilla fija por jugador. El OVR de
// cada temporada no cambia
const azarDe = (texto: string) => {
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
const VARIACION = { conserva: 0.7, nuevo: 1.6 };
const variacionPorTemporada = (semilla: string, n: number) => {
	const r = azarDe(semilla);
	// Casi normal (media 0, desvío 1): suma de cuatro uniformes
	const z = () => (r() + r() + r() + r() - 2) * Math.sqrt(3);
	const estable = VARIACION.nuevo / Math.sqrt(1 - VARIACION.conserva ** 2);
	const filas: Record<string, number>[] = [];
	let actual: Record<string, number> = {};
	for (let i = 0; i < n; i++) {
		const nueva: Record<string, number> = {};
		for (const k of KEYS) {
			if (k !== "hgt") {
				nueva[k] = i === 0 ? estable * z() : VARIACION.conserva * actual[k]! + VARIACION.nuevo * z();
			}
		}
		actual = nueva;
		filas.push(nueva);
	}
	return filas;
};

let repetidos = 0;
const jugadorDe = new Map<any, any>();
// Lo que necesitan los playoffs de 1931-1989 (abajo): puesto, ratings, rasgo
// aéreo y semilla de cada jugador
// La fila de carrera de cada fila de temporada regular (13/12/2026)
const carreraDeFila = new WeakMap<any, any>();
const paraPlayoffs = new Map<any, { posEn: (s: number) => string; ratingsDe: (s: number) => any; aereo: number; rasgos: string[]; semilla: string }>();
const creadosPids = new Set<number>();
let creados = 0;
let leyendas = 0;
let anillos = 0;
// Los que se separaron después de la tanda 5 ("alFinal" en la tanda; desde la
// lista del usuario del 08/12/2026: Comas y José Luis Rodríguez), después de
// todas las tandas: así no cambia el pid ni el pick de los de la tanda 5
// (y los nuevos de El Gráfico, la tanda 6, después de esos: desde la v3.8.0)
const numeroTanda = (archivo: string) => Number(archivo.match(/\d+/)![0]);
const enOrden = [
	...cargadas.filter(({ archivo }) => numeroTanda(archivo) <= 5).map(({ jugadores }) => ({ jugadores: jugadores.filter((e) => !e.alFinal) })),
	{ jugadores: cargadas.flatMap(({ jugadores }) => jugadores.filter((e) => e.alFinal && !e.alFinalTotal)) },
	...cargadas.filter(({ archivo }) => numeroTanda(archivo) > 5).map(({ jugadores }) => ({ jugadores: jugadores.filter((e) => !e.alFinalTotal) })),
	// (los que se separaron después de la tanda 6, "alFinalTotal": desde el
	// 24/12/2026, Luis Villa, al final de todo)
	{ jugadores: cargadas.flatMap(({ jugadores }) => jugadores.filter((e) => e.alFinalTotal)) },
];
// Los nuevos de El Gráfico que se sumaron a la tanda 6 desde el 25/12/2026
// (1998, de las hojas "Sem."; y los que vengan, que eg-enlaces.json agrega al
// final): pid después de todos, también de los planteles con "pidAlFinal" (GOD
// y MAD), así no se corre el pid de nadie (camadas-futuras.ts pid, segunda
// vuelta, en el orden del archivo). Los 1288 de antes conservan el suyo
// (desde el 26/12/2026, menos los de antes de ese lugar que se juntaron con
// otro: historicos/unir.json, "tanda" 6 y "lugar")
const NUEVOS_TANDA_6_ANTES =
	1288 - (JSON.parse(readFileSync(new URL("historicos/unir.json", dir), "utf8")).huecos ?? []).filter((h: any) => h.tanda === 6 && h.lugar < 1288).length;
const pidAlFinalHistorico = new Set(
	cargadas
		.filter(({ archivo }) => numeroTanda(archivo) === 6)
		.flatMap(({ jugadores }) => jugadores.slice(NUEVOS_TANDA_6_ANTES).filter((e) => e.pid === undefined && !e.alFinalTotal)),
);
// Los que se juntan (historicos/unir.json, desde el 10/12/2026: los 11
// brasileños): la forma que se va deja un hueco en su lugar de la tanda 3 (su
// pid y su pick del draft), y la que queda, si su draft cambió, el pick que
// tenía. Así no cambia el pid ni el pick de nadie más (la página de retirados
// sigue a cada jugador por su pid de una versión a otra). El pid lo pone
// camadas-futuras.ts pid al final, en orden: el siguiente creado lleva
// "_saltarPid" (cuántos pid saltea; ese paso lo borra)
const HUECOS = new Map<string, { anuario: string; pid: boolean; draft: { club: string | null; anio: number }; sinPick?: string }[]>();
for (const h of JSON.parse(readFileSync(new URL("historicos/unir.json", dir), "utf8")).huecos ?? []) {
	const k = `${h.antesDe}#${h.homonimo ?? ""}`;
	HUECOS.set(k, [...(HUECOS.get(k) ?? []), h]);
}
let huecosUsados = 0;
let saltarPid = 0;
for (const { jugadores } of enOrden) {
	// Con muchos jugadores (tanda 3), un resumen en lugar de una línea por jugador
	const detallar = jugadores.length <= 100;
	for (const e of jugadores) {
		for (const h of e.alFinal ? [] : (HUECOS.get(`${e.anuario}#${e.homonimo ?? ""}`) ?? [])) {
			if (h.pid) {
				saltarPid += 1;
			}
			if (h.draft.club !== null && !h.sinPick) {
				ultimoPick.set(h.draft.anio, (ultimoPick.get(h.draft.anio) ?? 0) + 1);
			}
			huecosUsados += 1;
		}
		// Un solo nombre (apodos de brasileños, como Rick): sin apellido
		const nombre = [e.nombre, e.apellido].filter(Boolean).join(" ");
		const o = DESDE_JUEGO[claveHistorico(e)] ?? {};
		let p: any;
		if (e.pid !== undefined) {
			p = league.players.find((x: any) => x.pid === e.pid);
			if (!p || p.tid !== -3 || p.lastName !== e.apellido) {
				throw new Error(`${nombre}: la leyenda (pid ${e.pid}) no coincide con el archivo`);
			}
			// El retiro de la tanda (desde la v3.4: si jugó en las planillas después
			// del año de retiro de la base, el de su última temporada; Gatti, 1988/89
			// → 1989)
			if (p.retiredYear !== e.retiro) {
				console.log(`${nombre}: retiro ${p.retiredYear} → ${e.retiro} (su última temporada en las planillas)`);
				p.retiredYear = e.retiro;
			}
			aplicarDesdeJuego(p, o, claveHistorico(e));
			if (o.draftClub !== undefined) {
				const tid = o.draftClub === null ? -2 : tidDe(o.draftClub);
				Object.assign(p.draft, { tid, originalTid: tid, ...(tid === -2 ? { round: 0, pick: 0 } : {}) });
			}
			leyendas += 1;
		} else {
			const nacimiento = o.nacimiento ?? e.nacimiento;
			if (yaEstaban.has(`${e.nombre}|${e.apellido}|${nacimiento}`)) {
				throw new Error(`${nombre} (${nacimiento}): ya hay un jugador con ese nombre y año`);
			}
			const anioDraft = o.draftAnio ?? e.draft.anio;
			const clubDraft: string | null = o.draftClub !== undefined ? o.draftClub : e.draft.club;
			const cm = e.altura as number;
			pid += 1;
			p = {
				pid,
				tid: -3,
				firstName: e.nombre,
				lastName: e.apellido,
				born: { year: e.nacimiento, loc: PAIS_JUEGO[e.pais] ?? e.pais },
				college: "",
				draft: { round: 0, pick: 0, tid: -2, originalTid: -2, year: anioDraft, pot: 0, ovr: 0, skills: [] },
				hgt: Math.round(cm / 2.54),
				// Peso estimado: índice de masa corporal de 23 (en libras)
				// (el de la guía del Clausura 1999, si está; si no, el típico de su altura)
				weight: Math.round((e.peso ?? 23 * (cm / 100) ** 2) * 2.20462),
				imgURL: "",
				injury: { type: "Healthy", gamesRemaining: 0 },
				injuries: [],
				moodTraits: [],
				numDaysFreeAgent: 0,
				ptModifier: 1,
				relatives: [],
				ratings: [],
				retiredYear: e.retiro,
				rosterOrder: 0,
				stats: [],
				statsTids: [],
				transactions: [],
				yearsFreeAgent: 0,
				gamesUntilTradable: 0,
				awards: [],
				contracts: [],
				pos: e.pos,
				...(saltarPid ? { _saltarPid: saltarPid } : {}),
				...(pidAlFinalHistorico.has(e) ? { _pidAlFinal: true } : {}),
			};
			saltarPid = 0;
			if (clubDraft !== null) {
				const tid = tidDe(clubDraft);
				const n = (ultimoPick.get(anioDraft) ?? 0) + 1;
				ultimoPick.set(anioDraft, n);
				Object.assign(p.draft, { round: Math.ceil(n / PICKS_POR_RONDA), pick: ((n - 1) % PICKS_POR_RONDA) + 1, tid, originalTid: tid });
				const club = NOMBRE_COMPLETO[clubDraft];
				if (!club) {
					throw new Error(`${nombre}: falta el nombre completo del club de su draft (${clubDraft})`);
				}
				p.college = club;
			}
			// College de la tanda 3: el club de donde llegó a su primer club de
			// Primera ("Procedencia" de la planilla): uno del archivo, con su
			// nombre oficial, o el texto de la planilla
			if (e.collegeClub !== undefined) {
				const club = NOMBRE_COMPLETO[e.collegeClub];
				if (!club) {
					throw new Error(`${nombre}: falta el nombre completo del club de su College (${e.collegeClub})`);
				}
				p.college = club;
			} else if (e.college !== undefined) {
				p.college = e.college;
			}
			aplicarDesdeJuego(p, o, claveHistorico(e));
			league.players.push(p);
			creadosPids.add(p.pid);
			creados += 1;
			if (e.homonimo) {
				repetidos += 1;
			}
		}

		// Ratings por temporada (la del retiro, con el OVR de su última temporada)
		const cm = o.altura ?? e.altura ?? Math.round(p.hgt * 2.54);
		const rasgos: string[] = (e.pid !== undefined ? LEYENDAS.find((x) => x.pid === e.pid)?.rasgos : RASGOS[claveHistorico(e)]) ?? [];
		// "semilla" (desde la v3.5.16): el nombre de antes, si se corrigió (Pedro
		// Alexis González): el azar de sus ratings y sus números no cambia
		const semillaNombre: string = e.semilla ?? nombre;
		const j = {
			nombre: e.nombre,
			apellido: e.apellido,
			...(e.semilla ? { semilla: e.semilla } : {}),
			nac: `historico ${e.nacimiento}`,
			altura: cm / 100,
			...(rasgos.length ? { rasgos } : {}),
		};
		// Puesto de cada temporada (desde la v3.5.8; la fila del retiro, el de su
		// carrera) y el segundo, como posición secundaria
		const posEn = (s: number): string => e.posTemp?.[s] ?? e.pos;
		const secundariaEn = (s: number) => {
			const otro = e.posOtro?.[s];
			return otro && otro !== "C" && posEn(s) !== "C" ? { secundarias: [NOMBRE_TM[otro]], ...(otro === "FC" ? { pie: "Derecho" } : {}) } : {};
		};
		const filas: { s: number; ovr: number; min: number; goles: number; usuario?: boolean }[] = e.temporadas.map((t: any) => ({
			s: t.temporada,
			ovr: t.ovr,
			min: t.min,
			goles: t.golesForma,
			...(t.usuario ? { usuario: true } : {}),
		}));
		const ultima = filas.at(-1)!;
		if (ultima.s < e.retiro) {
			filas.push({ s: e.retiro, ovr: ultima.ovr, min: 0, goles: 0 });
		} else if (ultima.s > e.retiro) {
			throw new Error(`${nombre}: juega en ${ultima.s}, después de su retiro (${e.retiro})`);
		}
		// Las temporadas que agregó el usuario (temporadas-usuario.json) llevan su
		// propio azar, así las de los anuarios conservan el suyo (desde la v3.5.18:
		// la 1947 de Carrizo corría un lugar la variación de todas las siguientes)
		const propias = filas.filter((f) => !f.usuario);
		const variacionPropias = variacionPorTemporada(`${semillaNombre} ${e.nacimiento} variación`, propias.length);
		const variacion = filas.map((f) =>
			f.usuario ? variacionPorTemporada(`${semillaNombre} ${e.nacimiento} variación ${f.s}`, 1)[0]! : variacionPropias[propias.indexOf(f)]!,
		);
		p.ratings = filas.map((f, i) => {
			const gs = generarRatings({ ...j, ...secundariaEn(f.s), min: f.min, goles: f.goles, ajusteTemporada: variacion[i] }, posEn(f.s), f.s - p.born.year, f.ovr, FORMA_VIGENTE);
			const fila: any = { season: f.s, pos: posEn(f.s), fuzz: 0 };
			for (const k of KEYS) {
				fila[k] = gs[k];
			}
			if (ovrOficial(fila) !== f.ovr || fila.hgt !== hgtRating(cm)) {
				throw new Error(`${nombre} ${f.s}: los ratings no dan OVR ${f.ovr}`);
			}
			fila.ovr = f.ovr;
			return fila;
		});
		p.pos = e.pos;
		const mejor = Math.max(...p.ratings.map((r: any) => r.ovr));
		if (e.pid === undefined) {
			Object.assign(p, { value: mejor, valueNoPot: mejor, valueFuzz: mejor, valueNoPotFuzz: mejor });
		}

		// Carrera en la escala del motor, con los ratings de cada temporada
		const ratingsDe = (s: number) => p.ratings.reduce((a: any, x: any) => (Math.abs(x.season - s) < Math.abs(a.season - s) ? x : a), p.ratings[0]);
		jugadorDe.set(e, p);
		paraPlayoffs.set(e, { posEn, ratingsDe, aereo: rasgos.includes("aereo+") ? 1.3 : rasgos.includes("aereo") ? 1.2 : 1, rasgos, semilla: `${semillaNombre} ${e.nacimiento}` });
		p.stats = e.carrera.map((f: any) => {
			if (f.pj === 0) {
				return null; // se completa abajo, todo en cero
			}
			// Puntos: los de los goles efectivos más los de base (desde la
			// v3.5.14, conversion/puntos-base.ts: con el OVR, la titularidad y
			// azar de semilla fija)
			const deGoles = temporadaEnMotor(posEn(f.temporada), { pj: f.pj, gs: f.titular, goles: golesEf.get(f)!, base: 0, tope: topeDe(e, f) });
			const semilla = `${semillaNombre}|${f.temporada}|${f.club}`;
			// (TECHO_PPG, desde el 13/12/2026: techo suave de los puntos
			// por partido; conversion/escala.ts)
			const base = {
				...deGoles,
				pts: techoPPG(
					deGoles.pts +
						puntosBase(posEn(f.temporada), { gp: deGoles.gp, titularidad: f.pj > 0 ? f.titular / f.pj : 1, ovr: ratingsDe(f.temporada).ovr }, `${semillaNombre} ${e.nacimiento}`, semilla),
					deGoles.gp,
				),
			};
			const armado = { pos: posEn(f.temporada), gp: base.gp, pts: base.pts, ...(base.gs === undefined ? {} : { gs: base.gs }), ratings: ratingsDe(f.temporada), semilla };
			const a = asistencias.apg.get(f);
			const ast = a === undefined ? undefined : Math.round(a.apg * base.gp);
			const fila = {
				playoffs: false,
				season: f.temporada,
				tid: tidDe(f.club),
				...completarTemporada(
					posEn(f.temporada),
					{ gp: armado.gp, pts: armado.pts, ...(armado.gs === undefined ? {} : { gs: armado.gs }), ...(ast === undefined ? {} : { ast }) },
					armado.ratings,
					armado.semilla,
					// (desde el 08/12/2026: minutos, rebotes, tapones y robos de los
					// históricos, conversion/carrera.ts; el rasgo aéreo, ×1,2, y ×1,3
					// con "+")
					{ historico: { aereo: rasgos.includes("aereo+") ? 1.3 : rasgos.includes("aereo") ? 1.2 : 1, rasgos } },
				),
			};
			return fila;
		});
		// Temporadas de 0 partidos (desde la v3.5.18, las que pidió el usuario
		// para que no quede un hueco: Carrizo 1947, Méndez 1940): la fila del
		// club, con todo en cero (el juego no las muestra en las tablas de
		// estadísticas, pero sí el club en la de ratings)
		e.carrera.forEach((f: any, i: number) => {
			if (f.pj === 0) {
				// (13/12/2026, con PARTIDOS=reales: el que solo jugó eliminatorias,
				// finales o desempates queda con todas sus temporadas en 0; la
				// forma de la fila, de una temporada armada con un partido)
				const otra =
					p.stats.find((x: any) => x !== null) ??
					completarTemporada(posEn(f.temporada), { gp: 1, pts: 0 }, ratingsDe(f.temporada), `${semillaNombre}|${f.temporada}|${f.club}`, {
						historico: { aereo: 1 },
					});
				const cero: any = {};
				for (const k of Object.keys(otra)) {
					cero[k] = typeof otra[k] === "number" ? 0 : otra[k];
				}
				Object.assign(cero, { playoffs: false, season: f.temporada, tid: tidDe(f.club) });
				p.stats[i] = cero;
				carreraDeFila.set(cero, f);
			}
		});
		p.statsTids = [...new Set(p.stats.map((f: any) => f.tid))];

		// Anillos: las temporadas en que jugó el torneo de liga con el campeón
		p.awards ??= [];
		for (const f of e.carrera) {
			if (campeonDe.get(f.temporada) === f.club && !p.awards.some((a: any) => a.season === f.temporada && a.type === "Won Championship")) {
				p.awards.push({ season: f.temporada, type: "Won Championship" });
				anillos += 1;
			}
		}
		const tot = p.stats.reduce((a: any, x: any) => ({ gp: a.gp + x.gp, pts: a.pts + x.pts }), { gp: 0, pts: 0 });
		if (!detallar) {
			continue;
		}
		console.log(
			`${nombre} (${e.pos}, ${p.born.year}, ${cm} cm): mejor OVR ${mejor}; ${e.carrera.length} filas de carrera, ${tot.gp} PJ y ${tot.pts} puntos en el motor; anillos: ${p.awards.filter((a: any) => a.type === "Won Championship").map((a: any) => a.season).join(", ") || "ninguno"}`,
		);
	}
}
{
	const total = [...HUECOS.values()].reduce((s, xs) => s + xs.length, 0);
	if (huecosUsados !== total) {
		throw new Error(`Huecos de los que se juntan (unir.json): ${huecosUsados} usados de ${total} (¿cambió el jugador de "antesDe"?)`);
	}
}
console.log(
	`Históricos: ${creados} creados (${repetidos} con el nombre de otro de las planillas, separados por un hueco de 10 años) y ${leyendas} leyendas con su carrera (${tandas.join(", ")}); ${anillos} anillos; ${huecosUsados} huecos de los que se juntaron (unir.json: el pid y el pick de los demás no cambian); ${filasConTope} filas con el tope de 43 del año repartido entre sus clubes`,
);
{
	console.log(
		`Partidos y puntos (conversion/escala.ts): ${CONFIG_PARTIDOS.reales ? "partidos reales de los anuarios, sin tope" : "partidos ×43/34, tope de 43"}; gol ×${CONFIG_PARTIDOS.gol}; ${CONFIG_PARTIDOS.techo === undefined ? "sin techo" : `techo suave desde ${CONFIG_PARTIDOS.techo} puntos por partido`}`,
	);
}

// Orden de los clubes dentro de un mismo año (10/12/2026; el usuario, con
// Omar Larrosa "como paciente cero": "por qué aparece dos veces el #12 en IND
// 1980"): las filas de un año con dos clubes venían en orden alfabético del
// club (las tandas las ordenan así), y el juego arma la lista de camisetas
// (club y años) siguiendo las filas: "RIV 1977-1982, ARG 1983, RIV 1983". Sin
// fechas por jugador, el orden sale de la continuidad: primero el club del año
// anterior, al final el del año siguiente; si no alcanza, al final el que tuvo
// playoffs ese año (así no los pierde); los demás, como estaban
const conPlayoffs = new Set([...partidosDePlayoffs().keys()].map((k) => `${k.split("|")[0]}|${tidDe(k.split("|")[1]!)}`));
const ordenarClubesDelAnio = (p: any) => {
	const st: any[] = p.stats ?? [];
	const anios = [...new Set(st.map((r) => r.season))].sort((a, b) => a - b);
	const filasDe = new Map<number, any[]>();
	for (const r of st) {
		filasDe.set(r.season, [...(filasDe.get(r.season) ?? []), r]);
	}
	const salida: any[] = [];
	let previo: number | undefined;
	let cambio = false;
	for (const [i, s] of anios.entries()) {
		const filas = filasDe.get(s)!;
		let rs = filas.filter((r) => !r.playoffs);
		const po = filas.filter((r) => r.playoffs);
		if (rs.length > 1) {
			const sig = new Set(
				(filasDe.get(anios[i + 1]!) ?? []).filter((r) => !r.playoffs).map((r) => r.tid),
			);
			const rango = (r: any) =>
				r.tid === previo ? 0 : sig.has(r.tid) ? 2 : conPlayoffs.has(`${s}|${r.tid}`) ? 1.5 : 1;
			const orden = [...rs].sort((a, b) => rango(a) - rango(b));
			if (orden.some((r, j) => r !== rs[j])) {
				cambio = true;
			}
			rs = orden;
		}
		salida.push(...rs, ...po);
		const ultima = rs.filter((r) => r.gp > 0).at(-1) ?? rs.at(-1);
		if (ultima) {
			previo = ultima.tid;
		}
	}
	if (cambio || salida.some((r, j) => r !== st[j])) {
		st.splice(0, st.length, ...salida);
		return true;
	}
	return false;
};
{
	let n = 0;
	for (const p of league.players) {
		if (p.tid === -3 && ordenarClubesDelAnio(p)) {
			n += 1;
		}
	}
	console.log(`Orden de los clubes dentro del año (el del año anterior primero, el del siguiente al final): ${n} retirados`);
}

// Playoffs de 1931 a 1989 (desde el 10/12/2026; el usuario: "¿Podrías
// agregarles estadísticas a todos los jugadores que participaron de los
// Playoffs entre 1931 y 1989?... no pueden ser idénticas a las de la temporada
// regular"): cada final y cada cruce de las llaves, partido por partido, con
// los jugadores del club ese año (conversion/playoffs.ts). Una fila de
// playoffs por temporada y club, después de las de temporada regular de ese año
{
	const partidos = partidosDePlayoffs();
	const porClub = new Map<string, { p: any; j: JugadorPlayoff }[]>();
	let sinPlayoffsPorCambio = 0;
	const soloEliminacion: string[] = [];
	// El FMVP de cada año (desde el 12/12/2026, propuesta #3 aceptada por el
	// usuario: "que el FMVP juegue siempre las finales y quede entre los
	// mejores de su club en ellas"): la figura de los playoffs de su club
	const fmvp = ganadoresDelPremio(historicos, JSON.parse(readFileSync(A_MANO_URL, "utf8")), GA.awards, "FMVP");
	const figuras = new Set<string>();
	for (const [e, x] of paraPlayoffs) {
		const p = jugadorDe.get(e);
		for (const f of e.carrera) {
			const k = `${f.temporada}|${f.club}`;
			// (13/12/2026, con PARTIDOS=reales: los partidos del anuario, con las
			// eliminatorias, finales y desempates que salieron de la temporada
			// regular; así juegan los playoffs los mismos que antes)
			const a = f.anuarioTotal ?? f;
			if (!conJugadores(f.temporada) || !(a.pj > 0) || !partidos.has(k)) {
				continue;
			}
			const tid = tidDe(f.club);
			const regular = p.stats.find((r: any) => r.season === f.temporada && r.tid === tid && !r.playoffs);
			if (!regular) {
				throw new Error(`Playoffs: ${p.firstName} ${p.lastName} ${f.temporada} ${f.club}: sin fila de temporada regular`);
			}
			// El que ese año solo jugó esos partidos (fila regular en 0): lo que
			// hacía por minuto, de su temporada con partidos más cercana
			let fila = regular;
			if (!(regular.gp > 0)) {
				const cerca = p.stats
					.filter((r: any) => !r.playoffs && r.gp > 0 && r.min > 0)
					.sort((x: any, y: any) => Math.abs(x.season - f.temporada) - Math.abs(y.season - f.temporada) || x.season - y.season)[0];
				if (!cerca) {
					continue;
				}
				fila = { ...cerca, tid: regular.tid, season: regular.season, jerseyNumber: regular.jerseyNumber };
				soloEliminacion.push(`${p.firstName} ${p.lastName} ${f.temporada} ${f.club}`);
			}
			// Solo con el club en el que terminó el año (10/12/2026, Larrosa:
			// Independiente en el Metropolitano 1980 y Vélez en el Nacional; los
			// playoffs, a fin de año, no los jugó con Independiente)
			// (13/12/2026: también las filas en 0 de los que ese año solo jugaron
			// eliminatorias, finales o desempates, con PARTIDOS=reales)
			const delAnio = p.stats.filter(
				(r: any) => r.season === f.temporada && !r.playoffs && (r.gp > 0 || (carreraDeFila.get(r)?.anuarioTotal?.pj ?? 0) > 0),
			);
			if (delAnio.length > 1 && delAnio.at(-1).tid !== tid) {
				sinPlayoffsPorCambio += 1;
				continue;
			}
			const j: JugadorPlayoff = {
				semilla: x.semilla,
				pos: x.posEn(f.temporada),
				ratings: x.ratingsDe(f.temporada),
				aereo: x.aereo,
				rasgos: x.rasgos,
				pj: a.pj,
				titular: a.titular ?? a.pj,
				entro: a.entro ?? 0,
				goles: a.goles ?? 0,
				fila,
				figura: (fmvp.get(f.temporada) ?? []).some((h) => h.e === e),
			};
			if (j.figura) {
				figuras.add(`${f.temporada}|${p.pid}`);
			}
			porClub.set(k, [...(porClub.get(k) ?? []), { p, j }]);
		}
	}
	// (lo normal de cada puesto con los playoffs de 1931-1989, como antes de El
	// Gráfico: así no cambian los de esos años; desde la v3.8.0)
	const normales = golesNormales([...porClub].filter(([k]) => Number(k.split("|")[0]) <= 1989).flatMap(([, xs]) => xs.map((x) => x.j)));
	let filasPO = 0;
	const subidasFigura: string[] = [];
	const jugadoresPO = new Set<any>();
	let golesPO = 0;
	let golesPartidos = 0;
	// El que más puntos hizo en un partido de playoffs (desde la v3.7.3.5: tope
	// de 61, conversion/playoffs.ts)
	let maxPartidoPO = { pts: 0, quien: "" };
	for (const [k, ps] of [...porClub].sort((a, b) => (a[0] < b[0] ? -1 : 1))) {
		const [s, club] = k.split("|");
		const temporada = Number(s);
		const filas = playoffsDeClub(temporada, club!, partidos.get(k)!, ps.map((x) => x.j), normales);
		golesPartidos += partidos.get(k)!.reduce((a, x) => a + x.gf, 0);
		for (const { p, j } of ps) {
			const hecho = filas.get(j);
			if (!hecho) {
				continue;
			}
			// Después de la última fila de temporada regular de ese año
			let i = p.stats.length;
			while (i > 0 && p.stats[i - 1].season > temporada) {
				i -= 1;
			}
			p.stats.splice(i, 0, hecho.fila);
			if (hecho.subeFigura > 0) {
				subidasFigura.push(`${temporada} ${p.firstName} ${p.lastName} +${hecho.subeFigura}`);
			}
			filasPO += 1;
			jugadoresPO.add(p);
			golesPO += hecho.goles;
			if (hecho.maxPartido > maxPartidoPO.pts) {
				maxPartidoPO = { pts: hecho.maxPartido, quien: `${p.firstName} ${p.lastName} (${temporada})` };
			}
			if (hecho.fila.pts > 61 * hecho.fila.gp) {
				throw new Error(`Playoffs: ${p.firstName} ${p.lastName} (${temporada}) con más de 61 puntos por partido`);
			}
		}
	}
	if (golesPO !== golesPartidos) {
		throw new Error(`Playoffs: ${golesPO} goles repartidos de ${golesPartidos}`);
	}
	// Cada FMVP de 1931-1989, con su fila de playoffs en el club campeón
	for (const [s, hs] of fmvp) {
		for (const h of s <= ULTIMA_PLAYOFFS ? hs : []) {
			const p = jugadorDe.get(h.e);
			if (!p || !figuras.has(`${s}|${p.pid}`) || !p.stats.some((r: any) => r.season === s && r.playoffs)) {
				throw new Error(`Playoffs: el FMVP de ${s} (${h.nombre}) no jugó los playoffs`);
			}
		}
	}
	console.log(`Playoffs: ${figuras.size} FMVP como figura de los playoffs de su club (siempre titulares, sin cambio, con más goles y puntos); ${subidasFigura.length} subieron lo justo para quedar entre los mejores (puntos en sus playoffs): ${subidasFigura.join("; ")}`);
	console.log(`Playoffs: lo más alto en un partido, ${maxPartidoPO.pts.toFixed(1)} puntos (${maxPartidoPO.quien}; tope 61 por partido)`);
	console.log(`Playoffs: ${sinPlayoffsPorCambio} jugadores sin los playoffs del club que dejaron ese año (terminaron el año en otro)`);
	if (soloEliminacion.length) {
		console.log(`Playoffs: ${soloEliminacion.length} que ese año solo jugaron eliminatorias, finales o desempates (temporada regular en 0), con lo de su temporada más cercana: ${soloEliminacion.join("; ")}`);
	}
	console.log(
		`Playoffs 1931-${ULTIMA_PLAYOFFS}: ${filasPO} filas de ${jugadoresPO.size} jugadores, en ${porClub.size} clubes y temporadas (${[...partidos.keys()].filter((k) => Number(k.split("|")[0]) <= ULTIMA_PLAYOFFS).length} con partidos); ${golesPO} goles repartidos (los de los partidos)`,
	);
	for (const k of partidos.keys()) {
		if (!porClub.has(k)) {
			throw new Error(`Playoffs: ${k} sin jugadores`);
		}
	}
}

// Parientes (desde la v3.5.18, "parientes" en historicos/desde-juego.json; el
// usuario: Ermindo Onega, "Hermano de Daniel Onega"): el juego solo vincula
// padre, hijo y hermano; se pone de los dos lados
{
	const RECIPROCO: Record<string, string> = { brother: "brother", father: "son", son: "father" };
	const retirado = (nombre: string, nac?: number) => {
		const ps = league.players.filter((x: any) => x.tid === -3 && [x.firstName, x.lastName].filter(Boolean).join(" ") === nombre && (nac === undefined || x.born.year === nac));
		if (ps.length !== 1) {
			throw new Error(`Parientes: ${nombre}${nac ? ` (${nac})` : ""}: ${ps.length} retirados con ese nombre`);
		}
		return ps[0];
	};
	// Los históricos todavía no tienen pid (lo reciben al final del armado,
	// camadas-futuras.ts pid, que completa el del pariente por el nombre y
	// "_nac")
	let marcasPariente = 0;
	const vincular = (a: any, b: any, tipo: string) => {
		a.relatives ??= [];
		const name = [b.firstName, b.lastName].filter(Boolean).join(" ");
		if (!a.relatives.some((r: any) => r.name === name && (r._nac === undefined || r._nac === b.born.year))) {
			// (el pid de los históricos es NaN hasta entonces: va como null)
			// (con una marca en el pariente, "_idPariente", por si dos quedan con
			// el mismo nombre y nacimiento: Jorge Alberto Comas, 24/12/2026)
			if (!Number.isInteger(b.pid)) {
				b._idPariente ??= `h${++marcasPariente}`;
			}
			a.relatives.push(Number.isInteger(b.pid) ? { type: tipo, pid: b.pid, name } : { type: tipo, pid: null, name, _nac: b.born.year, _id: b._idPariente });
		}
	};
	// Sacar un pariente (desde la v3.5.19, "parientesQuitar"), de los dos lados
	const desvincular = (a: any, b: any) => {
		const name = [b.firstName, b.lastName].filter(Boolean).join(" ");
		a.relatives = (a.relatives ?? []).filter((r: any) => !(Number.isInteger(r.pid) && Number.isInteger(b.pid) ? r.pid === b.pid : r.name === name && (r._nac === undefined || r._nac === b.born.year)));
	};
	// Un pariente en actividad (desde el 19/12/2026, "equipo" con la
	// abreviatura de su club hoy; el usuario: Guillermo Barros Schelotto,
	// "Padre de Nicolás Barros Schelotto (GIM) en activo", y Miguel Ángel
	// Russo, "Padre de Ignacio Russo (TIG) en actividad")
	// "libre" (desde el 24/12/2026): un libre (Juan Bautista Cascini)
	const activo = (nombre: string, equipo: string) => {
		const tid = equipo === "libre" ? -1 : tidDe(equipo);
		const ps = league.players.filter((x: any) => x.tid === tid && [x.firstName, x.lastName].filter(Boolean).join(" ") === nombre);
		if (ps.length !== 1) {
			throw new Error(`Parientes: ${nombre} (${equipo}): ${ps.length} jugadores con ese nombre en el club`);
		}
		return ps[0];
	};
	for (const [clave, o] of Object.entries(DESDE_JUEGO)) {
		// La clave puede llevar el nacimiento de la tanda (homónimos)
		const nombre = clave.replace(/ \(\d{4}\)$/, "");
		for (const r of o.parientesQuitar ?? []) {
			const a = pDeClave.get(clave) ?? retirado(nombre, o.nacimiento);
			const b = retirado(r.nombre, r.nacimiento);
			desvincular(a, b);
			desvincular(b, a);
			console.log(`Parientes: ${nombre} y ${r.nombre} dejan de estar unidos`);
		}
		for (const r of o.parientes ?? []) {
			if (!RECIPROCO[r.tipo]) {
				throw new Error(`Parientes: ${nombre}: tipo "${r.tipo}" (el juego solo tiene brother, father y son)`);
			}
			const a = pDeClave.get(clave) ?? retirado(nombre, o.nacimiento);
			const b = r.equipo ? activo(r.nombre, r.equipo) : retirado(r.nombre, r.nacimiento);
			vincular(a, b, r.tipo);
			vincular(b, a, RECIPROCO[r.tipo]);
			console.log(`Parientes: ${nombre} y ${r.nombre} (${r.tipo})`);
		}
	}
}

// Dorsales por temporada de los históricos (21/12/2026; el usuario: "los
// números deben calcularse desde cero"): el lugar en las formaciones de los
// anuarios con la numeración clásica, el banco desde 1959 y, sin formación, el
// número de su puesto (dorsales-historicos.ts); desde el 21/12/2026 (2), cada
// número de un solo jugador por club y temporada (1-11 los titulares, 12 el
// segundo arquero, 13-16 los cuatro de más partidos fuera del once, los demás
// sin dorsal). Mandan sobre "numero" y
// "numeroTemporadas" de desde-juego.json, que quedan guardados sin usar
// (Larrosa #7 1972-1979 incluido: "Hacé un override en Larrosa")
const conDorsalCalculado = new Set<any>();
{
	const LUGARES = JSON.parse(readFileSync(new URL("historicos/lugares-por-temporada.json", dir), "utf8")).lugares;
	const lista = [...paraPlayoffs].map(([e, x]) => ({ e, p: jugadorDe.get(e), posEn: x.posEn, semilla: x.semilla }));
	const { origen, equipos, sinUsar } = dorsalesHistoricos(lista, LUGARES, tidDe);
	for (const { p } of lista) {
		conDorsalCalculado.add(p);
	}
	const sinUsarLugar = dorsales.filter(([p]) => conDorsalCalculado.has(p)).length;
	console.log(
		`Dorsales por temporada: ${lista.length} históricos en ${equipos} planteles (club y temporada), sin números repetidos; del 1 al 11 por la formación ${origen.formacion} y por el puesto ${origen.puesto} (${origen.premio} con el puesto de un premio), el 12 ${origen.doce}, del 13 al 16 ${origen.banco}, sin dorsal ${origen.sinNumero}, intercambios del usuario ${origen.intercambios}; ` +
			`filas de la planilla de lugares sin jugador: ${sinUsar.length}; dorsales anotados que no se usan: ${sinUsarLugar} (y ${dorsalesTemporadas.filter(([p]) => conDorsalCalculado.has(p)).length} por temporadas)`,
	);
}
// Dorsales (desde la v3.5.19; el usuario, 07/12: "asignar a cada jugador un
// número"): el del jugador (el que muestra el juego) y el de todas sus
// temporadas (el que el juego mira para retirar una camiseta)
for (const [p, n] of dorsales) {
	if (conDorsalCalculado.has(p)) {
		continue;
	}
	if (n === null) {
		delete p.jerseyNumber;
	} else {
		p.jerseyNumber = n;
	}
	for (const s of p.stats ?? []) {
		if (n === null) {
			delete s.jerseyNumber;
		} else {
			s.jerseyNumber = n;
		}
	}
}
if (dorsales.length) {
	console.log(`Dorsales: ${dorsales.length} (historicos/desde-juego.json)`);
}
// Dorsal de la ficha en las temporadas que no lo tienen (10/12/2026; el
// usuario: "Sigue habiendo jugadores sin dorsal en los premios... (Ej.
// Bochini, Alonso, Fillol, Gatti, etc.)"): las leyendas de la base y los
// retirados de la planilla tenían el dorsal solo en la ficha, y el juego, en
// la página del jugador y en la historia, lo toma de las temporadas
{
	let n = 0;
	for (const p of league.players) {
		if (p.tid !== -3 || p.jerseyNumber == null || p.jerseyNumber === "" || conDorsalCalculado.has(p)) {
			continue;
		}
		let puso = false;
		for (const s of p.stats ?? []) {
			if (s.jerseyNumber == null || s.jerseyNumber === "") {
				s.jerseyNumber = p.jerseyNumber;
				puso = true;
			}
		}
		if (puso) n += 1;
	}
	if (n) {
		console.log(`Dorsal de la ficha en sus temporadas: ${n} retirados`);
	}
}
for (const [p, tramos] of dorsalesTemporadas) {
	if (conDorsalCalculado.has(p)) {
		continue;
	}
	for (const { desde, hasta, numero } of tramos) {
		const filas = (p.stats ?? []).filter((s: any) => s.season >= desde && s.season <= hasta);
		if (!filas.length) {
			throw new Error(`Dorsal por temporadas: ${p.firstName} ${p.lastName} no jugó entre ${desde} y ${hasta}`);
		}
		for (const s of filas) {
			s.jerseyNumber = String(numero);
		}
		const ultima = p.stats.at(-1);
		if (ultima.season >= desde && ultima.season <= hasta) {
			p.jerseyNumber = String(numero);
		}
	}
	console.log(`Dorsal por temporadas: ${p.firstName} ${p.lastName} ${tramos.map((x) => `#${x.numero} ${x.desde}-${x.hasta}`).join(", ")}`);
}

// Playmaker Award: desde la v3.5.6 no se acomoda (las asistencias son los
// pases de gol reales); se controla que el ganador sea el que más asistencias
// tiene en su temporada (si no, aviso)
const asistenciasEn = (s: number) => {
	const total = new Map<any, number>();
	for (const x of league.players) {
		for (const r of x.stats ?? []) {
			if (r.season === s && !r.playoffs) {
				total.set(x, (total.get(x) ?? 0) + (r.ast ?? 0));
			}
		}
	}
	return total;
};
for (const { h, temporada } of porPremios.playmaker) {
	const p = jugadorDe.get(h.e);
	const total = asistenciasEn(temporada);
	const propias = total.get(p)!;
	const lugar = 1 + [...total.values()].filter((v) => v > propias).length;
	const mejor = [...total].filter(([x]) => x !== p).sort((a, b) => b[1] - a[1])[0]!;
	console.log(
		`Premios → asistencias${lugar === 1 ? "" : " (aviso)"}: Playmaker ${temporada} ${h.nombre}, ${propias} asistencias, ${lugar}.º del año (el mejor de los demás: ${mejor[0].firstName} ${mejor[0].lastName}, ${mejor[1]})`,
	);
}

// POT de los retirados (desde la v3.5.1; el usuario, 04/12/2026: "corregiremos
// POT que da cero en todos los jugadores"). El archivo no lo traía: el juego lo
// calcula al importar, pero quien lee el archivo tal cual (el analizador del
// usuario) veía 0. Va la misma estimación que usa el juego para las temporadas
// pasadas (potEstimatorBasketballWithoutNoise, sin su ±2 al azar): desde los 29
// años, el OVR; antes, 72,31 − 2,33 × edad + 0,83 × OVR, nunca menos que el OVR.
// Con el POT escrito (y no menor que el OVR), el juego no lo recalcula. A los
// activos no se les pone: el juego les calcula el suyo al importar, con sus
// carreras simuladas.
const potDe = (ovr: number, edad: number) =>
	edad >= 29 ? ovr : Math.min(100, Math.max(ovr, Math.round(72.31428908571982 - 2.33062761 * edad + 0.83308748 * ovr)));
let conPot = 0;
let draftConPot = 0;
for (const p of league.players) {
	if (p.tid !== -3) {
		continue;
	}
	for (const r of p.ratings) {
		if (r.pot === undefined) {
			r.pot = potDe(r.ovr, r.season - p.born.year);
			conPot += 1;
		}
	}
	// El draft de los históricos creados acá (ovr y pot en 0): los de su
	// primera temporada
	if (creadosPids.has(p.pid) && p.draft.pot === 0 && p.draft.ovr === 0) {
		const r = p.ratings[0];
		p.draft.ovr = r.ovr;
		p.draft.pot = r.pot;
		draftConPot += 1;
	}
}
console.log(`POT: ${conPot} temporadas de retirados que no lo tenían; draft de ${draftConPot} históricos con el OVR y el POT de su primera temporada`);
writeFileSync(salida, JSON.stringify(league));
