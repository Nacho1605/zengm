// Libres con números de 2026 (desde la v2.32.6, pedido del usuario del
// 30/11/2026). Uso (lo corre armar-v2.sh después de cargar-plantel.ts):
//
//   node tools/argentina/libres.ts ENTRADA.json SALIDA.json
//
// Lee data/argentina/libres-2026.json: para cada libre (buscado por nombre y
// año de nacimiento entre los libres del archivo), el OVR y el puesto que
// aceptó el usuario. Le rehace los ratings con la forma vigente, como a los
// jugadores de los planteles (ratings-futbol.ts: norma del puesto, altura con
// la regla de tres, su experiencia de 2026 con los números de salidas-2026.json),
// y el OVR da exacto. Los marcados "fuera" (los que se fueron a una de las
// cinco grandes ligas) salen del archivo.
//
// Desde la v2.32.9, también los de la planilla de libres del usuario:
// - "planilla": su club y sus números de 2026 (los que se usan para la forma,
//   en lugar de salidas-2026.json);
// - "altura": la de la planilla, en cm (el rating sale de los cm exactos; la
//   altura en pantalla, en pulgadas enteras);
// - "draft" ({club, anio}) y "college", si el usuario los corrigió;
// - "retirado": el año del retiro. Pasa a retirado, con una fila por
//   temporada y club del archivo de su carrera (data/argentina/carreras/,
//   "carrera"): partidos y titularidades tal cual; minutos y puntos quedan
//   vacíos hasta la escala de la fase 3 (fase3-historia-2026-11-30.md). Los
//   años en clubes que no están en el archivo no se cargan (hiato). "nota" va
//   a la nota de su página. Una fila de la carrera con "sinTitularidades" (no
//   se sabe cuántas veces entró desde el banco) deja la columna de titular en
//   blanco en esa temporada;
// - "lesion" ({tipo, partidos}): la lesión de un libre, en partidos desde la
//   fecha actual (1 partido ≈ 1 semana; desde la v2.32.10).
// - College: si la entrada no lo trae y el jugador no tiene, el del club de su
//   draft, con el nombre oficial (desde la v2.33.0);
// - "foto": la que el usuario le puso en el juego (desde la v2.32.11; las de
//   los planteles las trae desde-juego.ts a los planteles). "fotosAntes": las
//   que tenía antes (no se usan; para no perderlas).
// - "pais": el país (la bandera) que le puso el usuario en el juego (desde la
//   v3.3.4).
// - "nombreArchivo" (desde la v2.34.9) y "apellidoArchivo" (desde la v3.3.4):
//   el nombre o el apellido que tiene en el archivo, si el usuario lo corrigió
//   (Javier Báez, antes Cristian; Kaku, antes "Kaku Romero Gamarra", con el
//   apellido vacío como Rick). Con ese se lo busca y es la semilla de su forma.
// - Desde la v2.34.1: "secundarias" (con "pie"), "capitan" (arquetipo y rasgo
//   W, como en los planteles) y "draft" con club null (sin draft: debutó en
//   un club que no está en el archivo).
// - Desde la v2.34.2: "rasgos" (arquetipos y defectos, como en los planteles).
// - Desde la v2.34.6: la progresión de OVR de los retirados
//   (progresion-retirados.json): una fila de ratings por temporada.
// - Desde la v3.0: la carrera completa de los retirados
//   (conversion/carrera.ts): todas las columnas del juego, menos los récords
//   de un partido, coherentes con su puesto y sus ratings de cada temporada.

import { readFileSync, writeFileSync } from "node:fs";
import { FORMA_VIGENTE, generarRatings, hgtRating, KEYS, ovrOficial } from "./ratings-futbol.ts";
import { nombresCompletos } from "./equipos-csv.ts";
import { golesPorDivision, techoPPG, temporadaEnMotor } from "./conversion/escala.ts";
import { asistenciasEnMotor, completarTemporada } from "./conversion/carrera.ts";
import { golesEfectivos, previasDeTandas } from "./conversion/goles-efectivos.ts";
import { puntosBase } from "./conversion/puntos-base.ts";
import { EN_INGLES } from "./lesiones.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node libres.ts ENTRADA.json SALIDA.json");
}

const dir = new URL("../../data/argentina/", import.meta.url);
const league = JSON.parse(readFileSync(entrada, "utf8"));
const { jugadores } = JSON.parse(readFileSync(new URL("libres-2026.json", dir), "utf8"));
const salidas = JSON.parse(readFileSync(new URL("salidas-2026.json", dir), "utf8")).jugadores;

const ga = league.gameAttributes;
const season = (Array.isArray(ga) ? ga.find((x: any) => x.key === "season").value : ga.season) as number;
const norm = (s: string) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
const PICKS_POR_RONDA = 30;
const tidDe = (abbrev: string) => {
	const t = league.teams.find((x: any) => x.abbrev === abbrev);
	if (!t) {
		throw new Error(`No existe el club ${abbrev}`);
	}
	return t.tid as number;
};
// Temporadas partidas ("09/10"): el año en que terminan (decisión del usuario, 30/11)
// "09/10", "2009/10" o "2009-10" → 2010 (desde la v2.34.5 también con guion)
const anioTemporada = (t: string) => {
	const m = t.match(/^(\d{2}|\d{4})[/-](\d{2})$/);
	if (!m) {
		return Number(t);
	}
	const inicio = m[1]!.length === 4 ? Number(m[1]) : 2000 + Number(m[1]);
	const fin = Math.floor(inicio / 100) * 100 + Number(m[2]);
	return fin < inicio ? fin + 100 : fin;
};

// Partidos de segunda división o menos (desde el 10/12/2026; el usuario:
// "Quisiera que eliminaras todos los partidos de los jugadores retirados
// modernos que fueron disputados en segunda división o menores (p. ej.,
// Guillermo Brown para Lema, o el último año de Colón...)"): no se cargan,
// como los de un club que no está en el archivo (las filas quedan en
// carreras/*.json). La división, por la columna "division" (2.ª, 3.ª...) o,
// si no la hay, por la competición (Lema en Guillermo Brown, Torneo Argentino
// A; Andujar en Huracán 2004/05, Promoción con Huracán en el Nacional B)
const esAscenso = (f: any) =>
	(typeof f.division === "string" && f.division !== "1.ª") ||
	/tercera división|torneo argentino|federal a|prim\. (b )?nacional|transición primera nacional|promoción primera división/i.test(f.competicion ?? "");

// Carrera de un retirado: una fila por temporada y club del archivo
const carrera = (archivo: string) => {
	const { filas, titularidadesTotal } = JSON.parse(readFileSync(new URL(`carreras/${archivo}.json`, dir), "utf8"));
	const abbrevs = new Set(league.teams.map((t: any) => t.abbrev));
	// Desde la v3.3.2: si las filas no traen las titularidades pero se sabe el
	// total de la carrera ("titularidadesTotal": {valor, partidos}; el Pulga,
	// 510 de 542), se reparten en la misma proporción en cada fila, con los
	// restos al mayor resto para que la suma dé exacto el total.
	const gsRepartido = new Map<any, number>();
	if (titularidadesTotal) {
		const sin = filas.filter((f: any) => f.pj && f.sinTitularidades);
		const conGs = filas.filter((f: any) => f.pj && !f.sinTitularidades).reduce((a: number, f: any) => a + f.pj - (f.entro ?? 0), 0);
		const pjSin = sin.reduce((a: number, f: any) => a + f.pj, 0);
		const objetivo = titularidadesTotal.valor - conGs;
		const partes = sin.map((f: any) => ({ f, x: (f.pj * objetivo) / pjSin }));
		for (const p of partes) gsRepartido.set(p.f, Math.floor(p.x));
		let resto = objetivo - partes.reduce((a: number, p: any) => a + Math.floor(p.x), 0);
		for (const p of [...partes].sort((a: any, b: any) => (b.x - Math.floor(b.x)) - (a.x - Math.floor(a.x)))) {
			if (resto-- <= 0) break;
			gsRepartido.set(p.f, gsRepartido.get(p.f)! + 1);
		}
		const pjTotal = filas.reduce((a: number, f: any) => a + (f.pj ?? 0), 0);
		if (pjTotal !== titularidadesTotal.partidos) {
			throw new Error(`${archivo}: los partidos de las filas (${pjTotal}) no dan ${titularidadesTotal.partidos}`);
		}
	}
	const porClave = new Map<
		string,
		{ season: number; club: string; gp: number; gs: number; min: number; sinGs: boolean; sinMin: boolean; goles: number; asist: number | null }
	>();
	const conAsist = filas.some((f: any) => "asistencias" in f);
	const ascenso: string[] = [];
	let ultimoMin = 0;
	let ultimaTemporada = -Infinity;
	for (const f of filas) {
		if (!f.pj) {
			continue;
		}
		const s = anioTemporada(f.temporada);
		if (s > ultimaTemporada) {
			ultimaTemporada = s;
			ultimoMin = 0;
		}
		if (s === ultimaTemporada) {
			ultimoMin += f.minutos ?? 0;
		}
		if (!abbrevs.has(f.club)) {
			continue; // hiato: club que no está en el archivo
		}
		if (esAscenso(f)) {
			ascenso.push(`${s} ${f.club} ${f.pj}`);
			continue;
		}
		const k = `${s}|${f.club}`;
		const fila = porClave.get(k) ?? {
			season: s, club: f.club, gp: 0, gs: 0, min: 0, sinGs: false, sinMin: false, goles: 0, asist: conAsist ? 0 : null,
		};
		fila.gp += f.pj;
		fila.gs += gsRepartido.get(f) ?? f.pj - (f.entro ?? 0);
		fila.sinGs ||= !!f.sinTitularidades && !gsRepartido.has(f);
		fila.min += f.minutos ?? 0;
		// Desde la v2.35: goles, asistencias y si se saben los minutos, para la
		// conversión a la escala del motor (conversion/escala.ts)
		fila.sinMin ||= typeof f.minutos !== "number";
		// Los goles del ascenso valen menos (escala.json, golesPorDivision)
		fila.goles += (f.goles ?? 0) * golesPorDivision(f.division);
		if (fila.asist !== null) {
			fila.asist += f.asistencias ?? 0;
		}
		porClave.set(k, fila);
	}
	const filasJuego = [...porClave.values()].sort((a, b) => a.season - b.season);
	if (ascenso.length) {
		console.log(`  ${archivo}: sin los partidos de segunda división o menos (${ascenso.join(", ")})`);
	}
	return { filas: filasJuego, ultimoMin };
};

const NOMBRE_COMPLETO: Record<string, string> = nombresCompletos();
// Progresión de OVR de los retirados (desde la v2.34.6)
const PROGRESION: Record<string, any> = JSON.parse(readFileSync(new URL("progresion-retirados.json", dir), "utf8")).jugadores;
let collegeDraft = 0;
let cambiados = 0;
let retirados = 0;
let previas: ReturnType<typeof previasDeTandas> | undefined;
const fuera = new Set<number>();
const tocados = new Set<any>();
for (const e of jugadores) {
	const nombre = `${e.nombre} ${e.apellido}`;
	// "nombreArchivo" (desde la v2.34.9): el nombre de pila que tiene en el
	// archivo, si el usuario lo corrigió (Javier Báez, antes Cristian). Con ese
	// se lo busca y es la semilla de su forma; en el juego queda "nombre".
	// "apellidoArchivo" (desde la v3.3.4): lo mismo con el apellido (Kaku,
	// "Kaku Romero Gamarra" en el archivo: un solo nombre, como Rick)
	const nombreArchivo = `${e.nombreArchivo ?? e.nombre} ${e.apellidoArchivo ?? e.apellido}`;
	// "firmo" (desde el 24/12/2026): ya está en un plantel (Corvalán,
	// Servetto y Oviedo, en MAD y GOD), que lo crea de nuevo ("reemplaza")
	if (e.firmo) {
		console.log(`En un plantel: ${nombre} (${e.firmo.equipo})`);
		continue;
	}
	const ps = league.players.filter(
		(p: any) => p.tid === -1 && norm(`${p.firstName} ${p.lastName}`) === norm(nombreArchivo) && p.born.year === e.nacimiento,
	);
	if (ps.length !== 1) {
		throw new Error(`${nombre} (${e.nacimiento}): ${ps.length} libres con ese nombre y año`);
	}
	const p = ps[0];
	tocados.add(p);
	if (e.fuera) {
		fuera.add(p.pid);
		console.log(`Sale del archivo: ${nombre} (${e.fuera})`);
		continue;
	}
	if (e.nuevoNacimiento) {
		p.born.year = e.nuevoNacimiento;
	}
	// País (bandera) que le puso el usuario en el juego (desde la v3.3.4)
	if (e.pais) {
		p.born.loc = e.pais;
	}
	if (e.nombreArchivo || e.apellidoArchivo != null) {
		p.firstName = e.nombre;
		p.lastName = e.apellido;
		console.log(`Nombre: ${nombreArchivo} → ${nombre.trim()}`);
	}
	// Número de camiseta (desde la v2.34.10, columna "Número" de la planilla):
	// el juego se lo deja al firmar con un club si ahí está libre
	if (e.numero != null) {
		p.jerseyNumber = String(e.numero);
	}
	// Foto que el usuario puso en el juego (desde la v2.32.11)
	if (e.foto) {
		p.imgURL = e.foto;
	}
	// Peso en kg (desde el 24/12/2026: la ficha de la escalera lo deja anotar)
	if (e.peso) {
		p.weight = Math.round(e.peso * 2.2046);
	}

	// Números para la forma: los de la planilla, los de su carrera (retirados) o
	// los de salidas-2026.json
	let numeros: { min: number; goles: number };
	let hist: ReturnType<typeof carrera> | undefined;
	if (e.retirado) {
		hist = carrera(e.carrera);
		numeros = { min: hist.ultimoMin, goles: 0 };
	} else if (e.planilla) {
		numeros = { min: e.planilla.min, goles: e.planilla.goles };
	} else {
		const s = salidas.find((x: any) => x.club === e.salida && norm(`${x.nombre} ${x.apellido}`) === norm(nombre));
		if (!s) {
			throw new Error(`${nombre}: no está en salidas-2026.json con ${e.salida}`);
		}
		numeros = { min: s.min ?? 0, goles: s.goles ?? 0 };
	}

	// Altura en cm enteros, como la de los planteles: la de la planilla o la del
	// archivo (que la guarda en pulgadas)
	const cm = e.altura ?? Math.round(p.hgt * 2.54);
	if (e.altura) {
		p.hgt = Math.round(cm / 2.54);
	}
	const edad = (e.retirado ?? season) - p.born.year;
	// Datos para la forma: semilla propia (nombre y año), su altura y sus números
	// Desde la v2.34.1: "secundarias" (puestos de Transfermarkt, con "pie") y
	// "capitan" (arquetipo de capitán según el puesto), como en los planteles
	const j = {
		nombre: e.nombreArchivo ?? e.nombre,
		apellido: e.apellidoArchivo ?? e.apellido,
		nac: `libre ${e.nacimiento}`,
		altura: cm / 100,
		min: numeros.min,
		goles: numeros.goles,
		...(e.secundarias ? { secundarias: e.secundarias, pie: e.pie ?? null } : {}),
		...(e.capitan ? { capitan: true } : {}),
		// Desde la v2.34.2: rasgos y defectos (los que el usuario anota en la
		// escalera, donde los libres valorados van como el equipo LIB)
		...(e.rasgos?.length ? { rasgos: e.rasgos } : {}),
	};
	const g = generarRatings(j, e.pos, edad, e.ovr, FORMA_VIGENTE);
	const r = p.ratings.at(-1);
	for (const k of KEYS) {
		r[k] = g[k];
	}
	if (r.hgt !== hgtRating(cm)) {
		throw new Error(`${nombre}: altura fuera de la regla de tres`);
	}
	if (ovrOficial(r) !== e.ovr) {
		throw new Error(`${nombre}: sus ratings dan OVR ${ovrOficial(r)}, no ${e.ovr}`);
	}
	r.ovr = e.ovr;
	r.pos = e.pos;
	p.pos = e.pos;
	delete r.pot;
	delete r.skills;

	if (e.draft && e.draft.club === null) {
		// Sin draft (debutó en un club que no está en el archivo): undrafted, con
		// el año de su debut
		Object.assign(p.draft, { round: 0, pick: 0, tid: -2, originalTid: -2, year: e.draft.anio });
	} else if (e.draft) {
		const tid = tidDe(e.draft.club);
		const usados = league.players
			.filter((x: any) => x.draft.year === e.draft.anio && x.draft.round > 0)
			.map((x: any) => (x.draft.round - 1) * PICKS_POR_RONDA + x.draft.pick);
		const n = Math.max(0, ...usados) + 1;
		Object.assign(p.draft, {
			round: Math.ceil(n / PICKS_POR_RONDA),
			pick: ((n - 1) % PICKS_POR_RONDA) + 1,
			tid,
			originalTid: tid,
			year: e.draft.anio,
		});
	}
	if (e.college !== undefined) {
		p.college = e.college;
	} else if (!p.college && p.draft.tid >= 0) {
		// Sin College: el club de su draft, con el nombre oficial (regla del
		// archivo; desde la v2.33.0, pedido del usuario)
		const abbrev = league.teams.find((t: any) => t.tid === p.draft.tid)?.abbrev;
		const club = abbrev ? NOMBRE_COMPLETO[abbrev] : undefined;
		if (!club) {
			throw new Error(`${nombre}: falta el nombre completo del club de su draft (${abbrev})`);
		}
		p.college = club;
		collegeDraft += 1;
	}
	// Capitanes: rasgo W (ganador), como en los planteles; si ya tenía dos
	// rasgos, W reemplaza al que no es L (desde la v2.34.1)
	if (e.capitan) {
		const rasgos: string[] = [...(p.moodTraits ?? [])];
		if (!rasgos.includes("W")) {
			if (rasgos.length >= 2) {
				rasgos.splice(rasgos.findIndex((x) => x !== "L"), 1);
			}
			rasgos.push("W");
		}
		p.moodTraits = rasgos.sort();
	}
	if (e.lesion) {
		// En inglés, como las demás lesiones del archivo (desde el 28/12/2026)
		const tipo = EN_INGLES[e.lesion.tipo] ?? e.lesion.tipo;
		if (!Object.values(EN_INGLES).includes(tipo) && /[áéíóúñ]|\b(de|del|en|la|el)\b/i.test(tipo)) {
			throw new Error(`${nombre}: lesión sin traducir en lesiones.ts (${e.lesion.tipo})`);
		}
		p.injury = { type: tipo, gamesRemaining: e.lesion.partidos };
		console.log(`Lesionado: ${nombre} (${e.lesion.tipo}, ${e.lesion.partidos} partidos)`);
	}

	if (e.retirado) {
		p.tid = -3;
		p.retiredYear = e.retirado;
		r.season = e.retirado;
		p.injury = { type: "Healthy", gamesRemaining: 0 };
		if (e.nota) {
			p.note = e.nota;
			p.noteBool = 1;
		}
		retirados += 1;
		const resumen = hist!.filas.map((f) => `${f.season} ${f.club} ${f.gp}`).join(", ");
		console.log(`Retirado (${e.retirado}): ${nombre}; carrera: ${resumen}`);

		// Progresión de OVR (desde la v2.34.6, pedido del usuario): una fila de
		// ratings por temporada con el OVR de progresion-retirados.json (la
		// calcula tools/argentina/progresion-retirados.py); la última, la del
		// retiro, con el OVR de su última temporada
		const prog = PROGRESION[e.carrera];
		if (prog) {
			if (prog.ovrFinal !== e.ovr) {
				throw new Error(`${nombre}: el OVR final de la progresión (${prog.ovrFinal}) no es el de la entrada (${e.ovr})`);
			}
			const filas: { s: number; ovr: number; min: number; goles: number }[] = prog.filas.map((f: any) => ({
				s: f.temporada,
				ovr: f.propuesta,
				min: f.min,
				goles: f.goles,
			}));
			const ultima = filas.at(-1)!;
			if (ultima.s < e.retirado) {
				filas.push({ s: e.retirado, ovr: ultima.ovr, min: 0, goles: 0 });
			} else if (ultima.s > e.retirado) {
				throw new Error(`${nombre}: la progresión termina en ${ultima.s}, después del retiro (${e.retirado})`);
			}
			const plantilla = { ...r };
			p.ratings = filas.map((f) => {
				const gs = generarRatings({ ...j, min: f.min, goles: f.goles }, e.pos, f.s - p.born.year, f.ovr, FORMA_VIGENTE);
				const fila: any = { ...plantilla, season: f.s, pos: e.pos };
				for (const k of KEYS) {
					fila[k] = gs[k];
				}
				if (ovrOficial(fila) !== f.ovr || fila.hgt !== hgtRating(cm)) {
					throw new Error(`${nombre} ${f.s}: los ratings no dan OVR ${f.ovr}`);
				}
				fila.ovr = f.ovr;
				return fila;
			});
			console.log(`  progresión: ${p.ratings.map((x: any) => `${x.season} ${x.ovr}`).join(", ")}`);
		}

		// Su carrera, sin la fila vacía de 2026 que traía de los datos de 2023.
		// Desde la v2.35, en la escala del motor (conversion/escala.ts):
		// partidos y titularidades ×43/34, minutos y puntos. Desde la v3.0, las
		// asistencias por ranking y todas las demás columnas del juego (menos
		// los récords de un partido) con conversion/carrera.ts, con los ratings
		// de esa temporada (los de la progresión: su forma y sus rasgos)
		const ratingsDe = (s: number) =>
			p.ratings.reduce((a: any, x: any) => (Math.abs(x.season - s) < Math.abs(a.season - s) ? x : a), p.ratings[0]);
		// Desde la v3.5.14: goles efectivos (en pocos partidos, acercados a lo
		// normal; conversion/goles-efectivos.ts) y puntos de base con el OVR, la
		// titularidad y azar (conversion/puntos-base.ts)
		previas ??= previasDeTandas();
		const efectivos = golesEfectivos(
			hist!.filas.map((f) => ({ pos: e.pos, temporada: f.season, pj: f.gp, ...(f.sinGs ? {} : { titular: f.gs }), goles: f.goles })),
			previas,
		);
		p.stats = hist!.filas.map((f, i) => {
			const deGoles = temporadaEnMotor(e.pos, {
				pj: f.gp,
				...(f.sinGs ? {} : { gs: f.gs }),
				...(f.sinMin ? {} : { min: f.min }),
				goles: efectivos[i]!,
				base: 0,
			});
			// (TECHO_PPG, a prueba desde el 13/12/2026; conversion/escala.ts)
			const base = {
				...deGoles,
				pts: techoPPG(
					deGoles.pts +
						puntosBase(
							e.pos,
							{ gp: deGoles.gp, titularidad: f.sinGs || !(f.gp > 0) ? 1 : f.gs / f.gp, ovr: ratingsDe(f.season).ovr },
							`${e.nombre} ${e.apellido}`,
							`${e.nombre} ${e.apellido}|${f.season}|${f.club}`,
						),
					deGoles.gp,
				),
			};
			const ast = f.asist === null ? undefined : Math.round(asistenciasEnMotor(e.pos, f.asist / f.gp) * base.gp);
			return {
				playoffs: false,
				season: f.season,
				tid: tidDe(f.club),
				...completarTemporada(
					e.pos,
					{ gp: base.gp, pts: base.pts, ...(f.sinMin ? {} : { min: base.min }), ...(base.gs === undefined ? {} : { gs: base.gs }), ...(ast === undefined ? {} : { ast }) },
					ratingsDe(f.season),
					`${e.nombre} ${e.apellido}|${f.season}|${f.club}`,
				),
			};
		});
		p.statsTids = [...new Set(p.stats.map((f: any) => f.tid))];
		const tot = p.stats.reduce((a: any, x: any) => ({ gp: a.gp + x.gp, pts: a.pts + x.pts, ast: a.ast + x.ast, min: a.min + x.min }), { gp: 0, pts: 0, ast: 0, min: 0 });
		console.log(
			`  en el motor: ${tot.gp} PJ, ${tot.pts} puntos (${(tot.pts / tot.gp).toFixed(1)} por partido), ${tot.ast} asistencias (${(tot.ast / tot.gp).toFixed(1)}), ${(tot.min / tot.gp).toFixed(1)} minutos por partido`,
		);
	}
	cambiados += 1;
}

if (fuera.size > 0) {
	league.players = league.players.filter((p: any) => !fuera.has(p.pid));
	for (const p of league.players) {
		if (p.relatives?.some((r: any) => fuera.has(r.pid))) {
			p.relatives = p.relatives.filter((r: any) => !fuera.has(r.pid));
		}
	}
}

// Libres de la base de 2023 que no están en libres-2026.json (desde el
// 28/12/2026, revisión general): seguían con la forma de la base, con la altura
// de otra cuenta (Ciro Rius, 170 cm: 45 en lugar de 32) y arqueros con tiro.
// Pasan a la forma vigente, como los planteles y los demás libres: norma del
// puesto, altura con la regla de tres de sus cm (los del juego: solo hay
// pulgadas), sin números de 2026 (no jugaron); el OVR y el puesto no cambian
{
	const GENERICOS = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"];
	let n = 0;
	let sinForma = 0;
	for (const p of league.players) {
		if (p.tid !== -1 || tocados.has(p)) {
			continue;
		}
		const r = p.ratings.at(-1);
		const cm = p.hgt * 2.54;
		const pos = r.pos ?? p.pos;
		const conTiro = pos === "C" && ["ins", "dnk", "fg", "tp"].some((k) => r[k] > 0);
		if (Math.abs(r.hgt - hgtRating(cm)) <= 3 && !conTiro) {
			continue; // ya tiene la forma (los de los planteles que quedaron libres)
		}
		if (!GENERICOS.includes(pos)) {
			throw new Error(`${p.firstName} ${p.lastName}: puesto ${pos}`);
		}
		const edad = r.season - p.born.year;
		const j = { nombre: p.firstName, apellido: p.lastName, nac: `base ${p.born.year}`, altura: cm / 100, min: 0, goles: 0 };
		let g: any;
		try {
			g = generarRatings(j, pos, edad, r.ovr, FORMA_VIGENTE);
		} catch {
			sinForma += 1;
			continue;
		}
		if (ovrOficial(g) !== r.ovr) {
			throw new Error(`${p.firstName} ${p.lastName}: la forma da OVR ${ovrOficial(g)}, no ${r.ovr}`);
		}
		for (const k of KEYS) {
			r[k] = g[k];
		}
		delete r.pot;
		delete r.skills;
		n += 1;
	}
	console.log(`Libres de la base con la forma vigente: ${n} (OVR y puesto iguales)${sinForma ? `; ${sinForma} sin forma, por OVR muy bajo` : ""}`);
}

console.log(
	`Libres con números de 2026: ${cambiados - retirados} con OVR, puesto y forma nuevos; ${retirados} retirados con su carrera; ${fuera.size} fuera del archivo; ${collegeDraft} con el College de su club de draft`,
);
writeFileSync(salida, JSON.stringify(league));
