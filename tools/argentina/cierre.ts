// Cierre del armado (desde el 28/12/2026, revisión general del archivo; el
// usuario: "revises en su totalidad el archivo y corrijas todos los errores
// que encuentres"). Último paso de armar-v2.sh:
//
//   node tools/argentina/cierre.ts ENTRADA.json SALIDA.json [INFORME.md]
//
// 1. Equipo del usuario. La base traía userTid = [{start: null, value: 23}]:
//    para el juego, el usuario dirigió a Rosario Central desde siempre. Al
//    importar, el juego conserva esa historia y solo cambia la temporada en
//    curso (createGameAttributes.ts), así que la página del GM y la historia
//    de Rosario mostraban temporadas dirigidas por el usuario que nunca
//    existieron. Queda "sin equipo" (-7, PLAYER.DOES_NOT_EXIST, como en las
//    ligas de jugadores reales del juego) hasta 2026 y Rosario desde 2027,
//    que el juego cambia por el equipo que se elija al crear la liga.
//
// 2. Muertes de los retirados de 100 años o más. Los nacidos hasta 1927 sin
//    año de muerte quedaban vivos con 100 a 117 años, y el juego, en la fase
//    del draft de 2027, los habría matado casi a todos juntos (su cuenta da
//    una probabilidad de morir de 0,24 a los 100 años y de más de 1 desde los
//    118: newPhaseDraft.ts). A cada uno se le sortea el año con la misma
//    cuenta del juego, como el "?" de la página de retirados
//    (retirados-lista.ts), entre el año después del retiro y 2026 y con la
//    condición de que muera en ese lapso; semilla fija por jugador (nombre y
//    nacimiento). Lo que anota el usuario manda: el año que puso, y "vacío =
//    vivo" (muerte null en historicos/desde-juego.json) también.
//
// 3. Filas vacías de 2026 de los libres. La base de 2023 traía a cada
//    jugador con una fila de 2026 de 0 partidos en su club de entonces; los
//    que no quedaron en ningún plantel pasaron a libres con esa fila, como si
//    hubieran estado en ese club en 2026 (Ciro Rius en Central Córdoba;
//    Martegani, dos veces en San Lorenzo y una en Racing). Salen; los de los
//    planteles que pasaron a la agencia libre (ALD y ERC) no tienen filas
//    vacías y, por las dudas, no se tocan.
//
// Desde el 29/12/2026 (el usuario: "bajá la proporción de 'F' (Fama) en los
// arquetipos y pasá el año de inicio de liga a 1931. (Recordá que tenemos que
// arrancar en 2027)"):
//
// 4. Menos Fama en los libres y los juveniles que no vienen de un plantel (los
//    de los planteles ya la tienen de cargar-plantel.ts, con su marca): la
//    mitad de los que tenían F la pierden, y los que no tenían ningún rasgo
//    reciben uno fijo (personalidad.ts). Los retirados no se tocan.
//
// 5. Año de inicio de la liga: 1931, la primera temporada de la historia (era
//    2026, el de la base). Para el juego, la liga existe desde ahí: los menús
//    de temporadas y los líderes de todas las temporadas, por año o
//    progresivos van de 1931 a hoy. La temporada sigue en 2027, en la
//    pretemporada (la toma de "season", no del año de inicio). Lo que cambia
//    además (revisión en el código del juego, fase3/revision-general-2026-12-29.md):
//    el Salón de la Fama del juego deja de sumarles a los jugadores de hoy los
//    años antes de 2021 (madeHof.basketball.ts: Math.min(primera temporada,
//    startingSeason) − año del draft − 5) y el visualizador del usuario toma
//    el archivo como otra liga la primera vez (versions.js compara el año de
//    inicio).
//
// Desde el 01/01/2027 (el usuario: "hay jugadores que tienen 0 OVR / 0 POT en
// el draft de sus respectivos años. ¿Por qué es eso? ¿Cómo se corrije?" y "Te
// doy total libertad creativa"):
//
// 6. OVR y POT del draft. Los de los planteles, 84 libres y las leyendas de la
//    base no los tenían (el juego, al importar, pone 0 si no hay ratings del
//    año del draft) y los retirados que llegaron a la liga años después del
//    draft tenían los de su primera temporada acá (Severino Varela, 78/78 en
//    1931). Una sola regla, el valor a la edad del draft:
//    - primera temporada conocida, la del draft o la siguiente: su OVR y su POT;
//    - si es posterior: el POT de esa temporada (el techo) y el OVR que da ese
//      POT a la edad del draft con la cuenta del juego (72,31 − 2,33 × edad +
//      0,83 × OVR), nunca más que el OVR conocido ni menos de 10 (el piso de
//      los históricos).
//    El POT de una temporada sin POT (los de hoy: el juego se los calcula al
//    importar) sale de la misma cuenta. Los libres que traen el valor de la
//    base lo conservan, y los prospectos no se tocan (se los pone el juego).
//    Solo se ve en las páginas del draft: el juego no usa estos números en nada.

import { readFileSync, writeFileSync } from "node:fs";
import { nacidosHasta, sortearMuerte } from "./muertes.ts";
import { MARCA, personalidadLibreOJuvenil } from "./personalidad.ts";

const [entrada, salida, informe] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node tools/argentina/cierre.ts ENTRADA.json SALIDA.json [INFORME.md]");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const league = JSON.parse(readFileSync(entrada, "utf8"));
const ga = league.gameAttributes;
const lineas: string[] = [];

// 1. Equipo del usuario
const TEMPORADA = ga.season as number;
const ULTIMO = Array.isArray(ga.userTid) ? ga.userTid.at(-1).value : ga.userTid;
const SIN_EQUIPO = -7; // PLAYER.DOES_NOT_EXIST
ga.userTid = [
	{ start: null, value: SIN_EQUIPO },
	{ start: TEMPORADA, value: ULTIMO },
];
if (!ga.userTids?.includes(ULTIMO)) {
	ga.userTids = [ULTIMO];
}
console.log(`Equipo del usuario: sin equipo hasta ${TEMPORADA - 1}, tid ${ULTIMO} desde ${TEMPORADA}`);

// 2. Muertes de los centenarios
const NACIDOS_HASTA = nacidosHasta(TEMPORADA);
const DJ = JSON.parse(readFileSync(new URL("historicos/desde-juego.json", dir), "utf8")).jugadores;
const vivosDelUsuario = new Set<string>();
for (const [clave, o] of Object.entries<any>(DJ)) {
	if ("muerte" in o && o.muerte === null) {
		vivosDelUsuario.add(clave.replace(/ \(\d{4}\)$/, ""));
	}
}
const porDecada = new Map<number, number>();
let sorteadas = 0;
let respetados = 0;
for (const p of league.players) {
	if (p.tid !== -3 || typeof p.diedYear === "number" || p.born.year > NACIDOS_HASTA) {
		continue;
	}
	const nombre = `${p.firstName} ${p.lastName}`.trim();
	if (vivosDelUsuario.has(nombre)) {
		respetados += 1;
		continue;
	}
	const anio = sortearMuerte(nombre, p.born.year, p.retiredYear, TEMPORADA - 1);
	if (anio === null) {
		throw new Error(`${nombre} (${p.born.year}): no se pudo sortear la muerte`);
	}
	p.diedYear = anio;
	sorteadas += 1;
	const dec = Math.floor((anio - p.born.year) / 10) * 10;
	porDecada.set(dec, (porDecada.get(dec) ?? 0) + 1);
}
const edades = [...porDecada].sort((a, b) => a[0] - b[0]).map(([d, n]) => `${d}-${d + 9}: ${n}`).join(", ");
console.log(`Muertes sorteadas (nacidos hasta ${NACIDOS_HASTA}, sin año): ${sorteadas}; edad al morir ${edades}${respetados ? `; ${respetados} vivos por el usuario` : ""}`);
lineas.push(`- Muertes sorteadas a los retirados nacidos hasta ${NACIDOS_HASTA} sin año de muerte: ${sorteadas} (edad al morir: ${edades}).`);

// 3. Filas vacías de 2026 de los libres
const plantelesLibres = new Set<number>();
for (const ab of ["ALD", "ERC"]) {
	const t = league.teams.find((t: any) => t.abbrev === ab);
	if (t) {
		plantelesLibres.add(t.tid);
	}
}
let filas = 0;
let jugadores = 0;
for (const p of league.players) {
	if (p.tid !== -1) {
		continue;
	}
	const antes = p.stats.length;
	p.stats = p.stats.filter((s: any) => !(s.season === TEMPORADA - 1 && !s.playoffs && s.gp === 0 && !plantelesLibres.has(s.tid)));
	if (p.stats.length !== antes) {
		filas += antes - p.stats.length;
		jugadores += 1;
		p.statsTids = [...new Set(p.stats.map((s: any) => s.tid))];
	}
}
console.log(`Filas vacías de ${TEMPORADA - 1} de los libres: ${filas} filas de ${jugadores} jugadores`);
lineas.push(`- Filas vacías de ${TEMPORADA - 1} de los libres (de la base de 2023): ${filas}, de ${jugadores} jugadores.`);

// 4. Menos Fama en los libres y los juveniles
const cuenta = (ps: any[]) => {
	const conF = ps.filter((p) => (p.moodTraits ?? []).includes("F")).length;
	return `${conF} de ${ps.length} (${Math.round((100 * conF) / Math.max(ps.length, 1))} %)`;
};
const grupos: [string, (p: any) => boolean][] = [
	["activos", (p) => p.tid >= 0],
	["libres", (p) => p.tid === -1],
	["juveniles", (p) => p.tid === -2],
];
const antesF = grupos.map(([n, f]) => `${n} ${cuenta(league.players.filter(f))}`).join(", ");
let perdieron = 0;
let nuevos = 0;
for (const p of league.players) {
	if (p[MARCA]) {
		delete p[MARCA];
		continue;
	}
	if (p.tid !== -1 && p.tid !== -2) {
		continue;
	}
	const { antes, despues } = personalidadLibreOJuvenil(p);
	if (antes.length === 0) {
		nuevos += 1;
	} else if (antes.includes("F") && !despues.includes("F")) {
		perdieron += 1;
	}
	p.moodTraits = despues;
}
if (league.players.some((p: any) => MARCA in p)) {
	throw new Error(`Quedó la marca ${MARCA} en algún jugador`);
}
const despuesF = grupos.map(([n, f]) => `${n} ${cuenta(league.players.filter(f))}`).join(", ");
console.log(`Menos Fama: ${perdieron} libres y juveniles perdieron la F; ${nuevos} sin rasgos recibieron uno fijo. Con F: ${despuesF}`);
lineas.push(`- Menos Fama (los activos, desde cargar-plantel.ts): ${perdieron} libres y juveniles perdieron la F y ${nuevos} sin rasgos recibieron uno fijo. Con F, antes de este paso: ${antesF}; después: ${despuesF}.`);

// 5. Año de inicio de la liga
const INICIO = 1931;
const anteriores = [
	...league.teams.flatMap((t: any) => (t.seasons ?? []).map((s: any) => s.season)),
	...(league.awards ?? []).map((a: any) => a.season),
	...(league.playoffSeries ?? []).map((s: any) => s.season),
].filter((s: number) => s < INICIO);
if (anteriores.length > 0) {
	throw new Error(`Hay temporadas antes de ${INICIO}: ${[...new Set(anteriores)].join(", ")}`);
}
if (typeof ga.season !== "number" || ga.season <= INICIO) {
	throw new Error(`Temporada ${ga.season}: tiene que ser posterior al año de inicio (${INICIO})`);
}
const antesInicio = ga.startingSeason;
ga.startingSeason = INICIO;
console.log(`Año de inicio de la liga: ${INICIO} (era ${antesInicio}); temporada ${ga.season}, pretemporada`);
lineas.push(`- Año de inicio de la liga: ${INICIO} (era ${antesInicio}); la temporada sigue en ${ga.season}, en la pretemporada.`);

// 6. OVR y POT del draft
const A = 72.31428908571982;
const B = 2.33062761;
const C = 0.83308748;
const PISO_DRAFT = 10;
const potDe = (ovr: number, edad: number) =>
	edad >= 29 ? ovr : Math.min(100, Math.max(ovr, Math.round(A - B * edad + C * ovr)));
const draftCompletados = new Map<string, number>();
let draftCorregidos = 0;
for (const p of league.players) {
	const sinValor = !p.draft.ovr && !p.draft.pot;
	if (p.tid === -2 || (p.tid === -1 && !sinValor)) {
		continue;
	}
	const r = p.ratings[0];
	const pot = Math.max(r.ovr, r.pot ?? potDe(r.ovr, r.season - p.born.year));
	let ovr = r.ovr;
	if (r.season > p.draft.year + 1) {
		const aEsaEdad = Math.round((pot - A + B * (p.draft.year - p.born.year)) / C);
		ovr = Math.min(r.ovr, Math.max(PISO_DRAFT, aEsaEdad));
	}
	if (sinValor) {
		const grupo = p.tid === -3 ? "leyendas" : p.tid === -1 ? "libres" : "planteles";
		draftCompletados.set(grupo, (draftCompletados.get(grupo) ?? 0) + 1);
	} else if (p.draft.ovr !== ovr || p.draft.pot !== pot) {
		draftCorregidos += 1;
	}
	p.draft.ovr = ovr;
	p.draft.pot = pot;
}
const enCero = league.players.filter((p: any) => p.tid !== -2 && !(p.draft.ovr > 0 && p.draft.pot >= p.draft.ovr));
if (enCero.length > 0) {
	throw new Error(`Draft sin OVR o con el POT más bajo que el OVR: ${enCero.slice(0, 5).map((p: any) => `${p.firstName} ${p.lastName} ${p.draft.ovr}/${p.draft.pot}`).join(", ")} (${enCero.length})`);
}
const completados = [...draftCompletados].map(([g, n]) => `${g} ${n}`).join(", ");
console.log(`OVR y POT del draft: completados ${completados}; ${draftCorregidos} retirados que llegaron años después, al valor de la edad del draft`);
lineas.push(`- OVR y POT del draft: completados ${completados}; ${draftCorregidos} retirados que llegaron a la liga años después del draft, al valor de esa edad.`);

if (informe) {
	writeFileSync(informe, `# Cierre del armado\n\n${lineas.join("\n")}\n`);
}
writeFileSync(salida, JSON.stringify(league));
