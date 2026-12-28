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

import { readFileSync, writeFileSync } from "node:fs";
import { nacidosHasta, sortearMuerte } from "./muertes.ts";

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

if (informe) {
	writeFileSync(informe, `# Cierre del armado\n\n${lineas.join("\n")}\n`);
}
writeFileSync(salida, JSON.stringify(league));
