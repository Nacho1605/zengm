// Premios de los jugadores, a mano (desde la v3.5.2; pedido del usuario del
// 04/12/2026: "borra todos los Awards de los jugadores. Es momento de
// ponerlos a mano"). Uso (lo corre armar-v2.sh al final, después de
// camadas-futuras.ts pid, desde la v3.5.4):
//
//   node tools/argentina/premios-a-mano.ts ENTRADA.json SALIDA.json
//
// 1. Borra los premios que traía la base v2.0 (All-Star, MVP, All-League,
//    goleadores...; la copia está en data/argentina/premios/borrados-v3.5.1.json).
//    Quedan los anillos ("Won Championship", de titulos.ts e historicos.ts) y
//    el Salón de la Fama ("Inducted into the Hall of Fame", va con hof).
// 2. Carga los de data/argentina/premios/a-mano.json, temporada por temporada:
//    - los de la gala (premios.ts: Ballon d'Or, Golden Boot, All-Attack...),
//      con su nombre corto o el largo: en la ficha del jugador quedan como los
//      que da el juego desde 2026 (se suman: "3x Ballon d'Or") y, si la
//      temporada tiene página (titulos.ts), también en ella;
//    - cualquier otro nombre ("Goleador Metropolitano"): premio libre, solo en
//      la ficha del jugador.
//    Cada ganador: {"nombre", "club"} y, si hay dos con el mismo nombre,
//    "nac" (año de nacimiento). El club es la abreviatura del archivo; si el
//    jugador tiene carrera cargada esa temporada, se toma de ahí y tiene que
//    coincidir.
// Va al final del armado (desde la v3.5.4): la página de la temporada guarda
// el pid de cada ganador, y los históricos (historicos.ts) y las camadas
// futuras reciben el suyo recién en camadas-futuras.ts pid. Antes de eso
// todos tenían el pid vacío (con la primera lista, del 06/12, el armado frenó
// con "un jugador repetido" en cada equipo ideal).
import { readFileSync, writeFileSync } from "node:fs";
import { cortoInterno, cortoJuego } from "./premios-cortos.ts";
import { premiosConPartidos } from "./premios.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node premios-a-mano.ts ENTRADA.json SALIDA.json");
}
const L = JSON.parse(readFileSync(entrada, "utf8"));
// PREMIOS_A_MANO=OTRO.json: con otro archivo de premios (para probar)
const datos = JSON.parse(
	readFileSync(process.env.PREMIOS_A_MANO ?? new URL("../../data/argentina/premios/a-mano.json", import.meta.url), "utf8"),
);
const ga = Array.isArray(L.gameAttributes)
	? Object.fromEntries(L.gameAttributes.map((x: any) => [x.key, x.value]))
	: L.gameAttributes;
// Primera temporada sin premios a mano: 2027. Hasta el 29/12/2026 salía del
// año de inicio de la liga (ga.startingSeason), que desde entonces es 1931
// (cierre.ts); ese día, 2026 (la temporada ya está en la historia: el juego
// arranca en 2027 y no da los premios de 2026; el usuario mandó el MVP, el
// FMVP y los equipos ideales del Apertura y el Clausura: premios/fuente/
// olimpia-fmvp-reconocimientos-1999-2026-2026-12-29.txt). Las Estrellas a
// mano siguen hasta 2025 (estrellas.ts)
const TEMPORADA: number = 2027;
const QUEDAN = new Set(["Won Championship", "Inducted into the Hall of Fame"]);
const sinPid = L.players.filter((p: any) => typeof p.pid !== "number" || Number.isNaN(p.pid));
if (sinPid.length > 0) {
	throw new Error(
		`${sinPid.length} jugadores sin pid (${nombreSinPid(sinPid[0])}...): premios-a-mano.ts va después de camadas-futuras.ts pid`,
	);
}
function nombreSinPid(p: any) {
	return [p.firstName, p.lastName].filter(Boolean).join(" ");
}

// 1. Borrar
let borrados = 0;
for (const p of L.players) {
	const antes = (p.awards ?? []).length;
	p.awards = (p.awards ?? []).filter((a: any) => QUEDAN.has(a.type));
	borrados += antes - p.awards.length;
}
for (const e of L.awards ?? []) {
	if (e.season < TEMPORADA) {
		e.awards = [];
	}
}

// 2. Cargar
const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();
const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const porNombre = new Map<string, any[]>();
for (const p of L.players) {
	const k = norm(nombreDe(p));
	porNombre.set(k, [...(porNombre.get(k) ?? []), p]);
}
const tidDe = new Map<string, number>(L.teams.map((t: any) => [t.abbrev, t.tid]));
const abbrevDe = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
const GALA: any[] = ga.awards;
// Partidos de cada temporada vieja: los del club que más jugó (temporada
// regular), para las fórmulas que se guardan en la página de la temporada
const partidosDelAnio = new Map<number, number>();
for (const t of L.teams) {
	for (const r of t.seasons ?? []) {
		if ((r.gp ?? 0) > (partidosDelAnio.get(r.season) ?? 0)) {
			partidosDelAnio.set(r.season, r.gp);
		}
	}
}
const galasPorAnio = new Map<number, any[]>();
const galaDelAnio = (s: number) => {
	const n = partidosDelAnio.get(s);
	if (!n) {
		throw new Error(`${s}: sin partidos en las tablas para las fórmulas de los premios`);
	}
	if (!galasPorAnio.has(s)) {
		galasPorAnio.set(s, premiosConPartidos(n));
	}
	return galasPorAnio.get(s)!;
};
const galaDe = (premio: string) =>
	GALA.find((a) => norm(cortoInterno(a.shortName)) === norm(cortoInterno(premio)) || norm(a.name) === norm(premio));
const clubesEn = (p: any, s: number) =>
	[...new Set((p.stats ?? []).filter((r: any) => r.season === s && !r.playoffs && r.gp > 0).map((r: any) => r.tid))] as number[];

const errores: string[] = [];
const quien = (g: any, s: number) => {
	const texto = `${g.nombre}${g.nac ? ` (${g.nac})` : ""}${g.club ? ` (${g.club})` : ""}`;
	let ps = porNombre.get(norm(g.nombre)) ?? [];
	if (g.nac) {
		ps = ps.filter((p) => p.born.year === g.nac);
	}
	// Con varios del mismo nombre: el que jugó esa temporada en ese club
	if (ps.length > 1 && g.club) {
		const t = tidDe.get(g.club);
		const ahi = ps.filter((p) => clubesEn(p, s).includes(t!));
		if (ahi.length > 0) {
			ps = ahi;
		}
	}
	if (ps.length > 1) {
		const jugaron = ps.filter((p) => clubesEn(p, s).length > 0);
		if (jugaron.length > 0) {
			ps = jugaron;
		}
	}
	if (ps.length === 0) {
		// Sugerencias: los del mismo apellido que jugaron esa temporada
		const ultima = norm(g.nombre).split(" ").at(-1)!;
		// (sin los prospectos del draft)
		const parecidos = L.players
			.filter((p: any) => p.tid !== -2 && norm(nombreDe(p)).split(" ").includes(ultima))
			.sort((a: any, b: any) => clubesEn(b, s).length - clubesEn(a, s).length)
			.slice(0, 4)
			.map((p: any) => `${nombreDe(p)} (${p.born.year}${clubesEn(p, s).length > 0 ? `, ${clubesEn(p, s).map((t) => abbrevDe.get(t)).join(" y ")}` : ""})`);
		errores.push(`${s}: ${texto}: no está en el archivo${parecidos.length > 0 ? `; parecidos: ${parecidos.join(", ")}` : ""}`);
		return null;
	}
	if (ps.length !== 1) {
		errores.push(
			`${s}: ${texto}: ${ps.length === 0 ? "no está en el archivo" : `hay ${ps.length} (nacidos en ${ps.map((p) => p.born.year).join(", ")}): agregar "nac"`}`,
		);
		return null;
	}
	const p = ps[0];
	const clubes = clubesEn(p, s);
	let tid: number | undefined;
	if (g.club) {
		tid = tidDe.get(g.club);
		if (tid === undefined) {
			errores.push(`${s}: ${texto}: el club ${g.club} no está en el archivo`);
			return null;
		}
		if (clubes.length > 0 && !clubes.includes(tid)) {
			errores.push(`${s}: ${texto}: esa temporada jugó en ${clubes.map((t) => abbrevDe.get(t)).join(" y ")}`);
			return null;
		}
	} else if (clubes.length === 1) {
		tid = clubes[0];
	}
	return { p, tid, texto };
};

let cargados = 0;
let libres = 0;
// Ganadores de cada premio de la gala, por temporada (para los controles de abajo)
const resueltos = new Map<string, any[]>();
const temporadas = Object.keys(datos.temporadas ?? {}).map(Number).sort((a, b) => a - b);
for (const s of temporadas) {
	if (!(s < TEMPORADA)) {
		errores.push(`${s}: los premios de ${TEMPORADA} en adelante los da el juego`);
		continue;
	}
	const entradaLiga = (L.awards ?? []).find((e: any) => e.season === s);
	const vistos = new Set<string>();
	for (const { premio, ganadores } of datos.temporadas[s]) {
		if (vistos.has(norm(premio))) {
			errores.push(`${s}: ${premio} dos veces`);
			continue;
		}
		vistos.add(norm(premio));
		const gala = galaDe(premio);
		if (gala?.group) {
			// (el de cada zona existe desde 2026: antes había una sola; el de
			// 2026 no se carga a mano)
			errores.push(`${s}: ${premio} es por zona: no se carga a mano (hasta 2025 había una sola zona)`);
			continue;
		}
		const equipo = gala?.numTeams !== undefined;
		if (gala && !equipo && ganadores.length !== 1) {
			errores.push(`${s}: ${premio} es individual: un ganador (hay ${ganadores.length})`);
			continue;
		}
		const gs = ganadores.map((g: any) => quien(g, s));
		if (gs.some((g: any) => g === null)) {
			continue;
		}
		if (new Set(gs.map((g: any) => g.p)).size !== gs.length) {
			errores.push(`${s}: ${premio}: un jugador repetido`);
			continue;
		}
		// Los equipos ideales (TOTS-D, TOTS-M, TOTS-A) no tienen arquero: el
		// arquero del año es el Golden Glove (el usuario, 06/12, después de la
		// v3.5.14: "recuerda que los arqueros no forman parte del TOTS-D"; en
		// la v3.5.12 habían entrado los 6 arqueros DPOY)
		if (gala && /^TOTS/i.test(cortoInterno(gala.shortName))) {
			const arqueros = gs.filter(
				({ p }: any) => ((p.ratings ?? []).find((r: any) => r.season === s)?.pos ?? p.pos) === "C",
			);
			if (arqueros.length > 0) {
				errores.push(`${s}: ${premio}: los equipos ideales no tienen arquero (${arqueros.map((g: any) => g.texto).join(", ")})`);
				continue;
			}
		}
		if (!gala) {
			for (const { p } of gs) {
				p.awards.push({ season: s, type: premio });
				libres += 1;
			}
			continue;
		}
		if (gs.some((g: any) => g.tid === undefined)) {
			errores.push(`${s}: ${premio}: falta el club de ${gs.filter((g: any) => g.tid === undefined).map((g: any) => g.texto).join(", ")}`);
			continue;
		}
		resueltos.set(`${s}|${cortoInterno(gala.shortName)}`, gs);
		const index = GALA.indexOf(gala);
		for (const { p } of gs) {
			p.awards.push({
				season: s,
				name: gala.name,
				shortName: gala.shortName,
				index,
				rank: 1,
				...(gala.actAs ? { actAs: gala.actAs } : {}),
				...(equipo ? { numTeams: gala.numTeams } : {}),
			});
			cargados += 1;
		}
		// En la página de la temporada, si la tiene (titulos.ts)
		if (entradaLiga) {
			// Fórmulas con los umbrales de los partidos de ese año (desde el
			// 17/12/2026, el usuario: "Si en la temporada hubo 30 partidos, se
			// hará la fórmula para 30"): los del club que más jugó ese año (la
			// temporada regular entera; en los años con Metropolitano y Nacional
			// los del interior jugaron menos). En la v3.7.4, los de 43
			// (PREMIOS_HISTORIA); desde la v3.7.4 la gala del juego es para 32
			const historia = galaDelAnio(s)[GALA.indexOf(gala)];
			if (!historia || historia.name !== gala.name) {
				throw new Error(`${gala.name}: no está en el mismo lugar de la gala de ${s}`);
			}
			const { group, winner, ...ajustes } = {
				...gala,
				...("formula" in historia ? { formula: historia.formula } : {}),
				...("formulaByPos" in historia ? { formulaByPos: historia.formulaByPos } : {}),
			};
			const lista = gs.map(({ p, tid }: any) => ({ pid: p.pid, tid }));
			entradaLiga.awards.push({ ...ajustes, winner: equipo ? [lista] : lista });
		}
	}
	if (entradaLiga) {
		entradaLiga.awards.sort(
			(a: any, b: any) =>
				GALA.findIndex((x) => x.shortName === a.shortName) - GALA.findIndex((x) => x.shortName === b.shortName),
		);
	}
}
// El DPOY mediocampista va al TOTS-M, no al TOTS-D (desde la v3.5.17; el
// usuario, 07/12/2026: "Si el DPOY es mediocampista, va a TOTS-M, no a TOTS-D:
// eso ya lo habíamos establecido con Antonio Rattín"). Mediocampista: pivote o
// volante (G, SG) y, hasta 1961, también el medio de la 2-3-5 (GF).
for (const s of temporadas) {
	const dpoy = resueltos.get(`${s}|DPOY`)?.[0];
	if (!dpoy) {
		continue;
	}
	const pos = (dpoy.p.ratings ?? []).find((r: any) => r.season === s)?.pos;
	const medio = s < 1962 ? ["G", "SG", "GF"] : ["G", "SG"];
	if (medio.includes(pos) && (resueltos.get(`${s}|TOTS-D`) ?? []).some((g: any) => g.p === dpoy.p)) {
		errores.push(`${s}: DPOY ${dpoy.texto} es mediocampista (${pos}): va al TOTS-M, no al TOTS-D`);
	}
}
if (errores.length > 0) {
	throw new Error(`Premios a mano, ${errores.length} problemas:\n${errores.join("\n")}`);
}
for (const p of L.players) {
	p.awards.sort((a: any, b: any) => a.season - b.season);
}
// Nombres cortos sin espacios ni guiones (desde la v3.5.14, premios-cortos.ts):
// en la gala, en los premios de cada jugador y en las páginas de las
// temporadas. Va al final: todo lo de antes usa los de siempre
let renombrados = 0;
const renombrar = (a: any) => {
	if (a && typeof a.shortName === "string" && cortoJuego(a.shortName) !== a.shortName) {
		a.shortName = cortoJuego(a.shortName);
		renombrados += 1;
	}
};
GALA.forEach(renombrar);
for (const p of L.players) {
	(p.awards ?? []).forEach(renombrar);
}
for (const e of L.awards ?? []) {
	(e.awards ?? []).forEach(renombrar);
}
console.log(`Premios: ${renombrados} nombres cortos cambiados a los del juego, sin espacios ni guiones (GoldenGlove, TOTSD...)`);
writeFileSync(salida, JSON.stringify(L));
console.log(
	`Premios: ${borrados} borrados (quedan los anillos y el Salón de la Fama); a mano, ${temporadas.length} temporadas: ${cargados} de la gala y ${libres} libres`,
);
