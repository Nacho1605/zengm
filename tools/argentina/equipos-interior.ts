// Agrega como inactivos a los clubes ya clasificados al Torneo Argentino del
// Interior 2027 (la futura tercera división del interior, como la llama el
// usuario; 16 de 64 confirmados al 30/11/2026: los 10 primeros y, desde la
// v2.30.5, GPJ, VCU, ESC, ALI, PAR y AJM).
// Uso:
//
//   node tools/argentina/equipos-interior.ts ENTRADA.json SALIDA.json
//
// Cada club va a la división regional de su provincia. Los datos de cada club
// (apodo, logo, colores, estadio, población) los completa el usuario en el
// juego y se guardan en data/argentina/equipos.csv.
//
// También: Colón vuelve a ser "Santa Fe Fishermen", porque Huracán de Goya usa
// "Shads".

import { CAMPOS, leerEquipos, valorJuego } from "./equipos-csv.ts";
import { readFileSync, writeFileSync } from "node:fs";

const [input, output] = process.argv.slice(2);
if (!input || !output) {
	throw new Error("Uso: node equipos-interior.ts ENTRADA.json SALIDA.json");
}

const league = JSON.parse(readFileSync(input, "utf8"));

// [abreviatura, ciudad, apodo provisorio, club, club de referencia para la
// división]
const EQUIPOS: [string, string, string, string, string][] = [
	[
		"AHZ",
		"Palpalá",
		"Steelers",
		"Asociación Cultural y Deportiva Altos Hornos Zapla",
		"GJU",
	],
	["DES", "San Juan", "Vipers", "Club Sportivo Desamparados", "SMJ"],
	[
		"JUG",
		"Gualeguaychú",
		"Elders",
		"Club Deportivo Juventud Unida (Gualeguaychú)",
		"PAT",
	],
	["CON", "Concepción", "Cobras", "Concepción Fútbol Club", "ATU"],
	["PAC", "General Alvear", "Mariners", "Sport Club Pacífico", "GEM"],
	["CSJ", "San Justo", "Reds", "Club Colón (San Justo)", "UNI"],
	["HGO", "Goya", "Shads", "Huracán Football Club (Goya)", "BUC"],
	["RAO", "Olavarría", "Chargers", "Racing Atletic Club (Olavarría)", "OLI"],
	[
		"HIW",
		"Ingeniero White",
		"Harbormen",
		"Club Atlético Huracán (Ingeniero White)",
		"OLI",
	],
	[
		"MSF",
		"San Francisco de Laishí",
		"Municipals",
		"Club Municipal de San Francisco de Laishí",
		"SMF",
	],
	// Confirmados el 30/11/2026 (dato del usuario); apodos provisorios
	["GPJ", "Córdoba", "Juniors", "Club Atlético General Paz Juniors", "CAR"],
	["VCU", "Catamarca", "Cubs", "Club Sportivo Villa Cubas", "ATU"],
	["ESC", "Río Gallegos", "Scorpions", "Escorpión Fútbol Club", "MAD"],
	[
		"ALI",
		"Cutral Có",
		"Allies",
		"Club Social y Deportivo Alianza (Cutral Có)",
		"CIP",
	],
	["PAR", "San Nicolás", "Rafters", "Club Atlético Paraná (San Nicolás)", "OLI"],
	["AJM", "Lincoln", "Bosses", "Academia Javier Mascherano", "LIN"],
];

const plantilla = league.teams.find((t: any) => t.abbrev === "GCU");
let tid = Math.max(...league.teams.map((t: any) => t.tid)) + 1;
for (const [abbrev, region, name, club, ref] of EQUIPOS) {
	if (league.teams.some((t: any) => t.abbrev === abbrev)) {
		console.log(`${abbrev} ya existe`);
		continue;
	}
	const referencia = league.teams.find((t: any) => t.abbrev === ref);
	league.teams.push({
		...structuredClone(plantilla),
		tid,
		cid: referencia.cid,
		did: referencia.did,
		region,
		name,
		abbrev,
		imgURL: "",
		imgURLSmall: "",
		colors: ["#808080", "#ffffff", "#000000"],
		pop: 0.1,
		stadiumCapacity: 5000,
		retiredJerseyNumbers: [],
		disabled: true,
		seasons: [],
		stats: [],
	});
	console.log(`Agregado: ${abbrev} (tid ${tid}) ${region} ${name} — ${club}`);
	tid += 1;
}

// Clubes históricos de 1967-1989 que no estaban en el archivo (desde la
// v3.2): los 29 del interior que jugaron los Nacionales, creados por el
// usuario en el juego el 02/12/2026 (fase3/clubes-para-crear-1967-1989.md).
// Mismo orden y tid que en su liga (169 a 197); zona "Federal" y la división
// que les dio; el resto de sus datos (apodo, colores, escudo, estadio,
// población) está en equipos.csv. Inactivos, sin temporadas: las de
// 1967-1989 las agrega titulos.ts con las tablas de los anuarios
const HISTORICOS: [string, number, string][] = [
	["SLM", 2, "Club Atlético San Lorenzo (Mar del Plata)"],
	["LED", 5, "Club Atlético Ledesma (Libertador General San Martín, Jujuy)"],
	["GAF", 6, "Club Guaraní Antonio Franco (Posadas)"],
	["ACO", 5, "Club Atlético Concepción (Banda del Río Salí, Tucumán)"],
	["MAN", 6, "Club Deportivo Mandiyú (Corrientes)"],
	["HCR", 9, "Club Atlético Huracán (Comodoro Rivadavia)"],
	["AJA", 8, "Club Atlético de la Juventud Alianza (Santa Lucía, San Juan)"],
	["USV", 3, "Club Unión San Vicente (Córdoba)"],
	["DGR", 9, "Club Social y Deportivo Roca (General Roca, Río Negro)"],
	["HSR", 8, "Club Huracán (San Rafael, Mendoza)"],
	["JNJ", 2, "Club Jorge Newbery (Junín)"],
	["LOM", 2, "Club Social y Deportivo Loma Negra (Olavarría)"],
	["RCE", 4, "Club Renato Cesarini (Rosario)"],
	["ASC", 5, "Andino Sport Club (La Rioja)"],
	["ARF", 4, "Club Atlético Argentino (Firmat, Santa Fe)"],
	["REG", 9, "Club Atlético Regina (Villa Regina, Río Negro)"],
	["ASR", 9, "Club Atlético Santa Rosa (Santa Rosa, La Pampa)"],
	["DOR", 7, "Don Orione Athletic Club (Barranqueras, Chaco)"],
	["CAE", 7, "Club Atlético Estudiantes (Santiago del Estero)"],
	["FGP", 9, "Club Atlético Ferro Carril Oeste (General Pico, La Pampa)"],
	["HCO", 6, "Club Atlético Huracán (Corrientes)"],
	["INT", 9, "Asociación Civil Club Atlético Independiente (Trelew)"],
	["LOA", 8, "Club Atlético Los Andes (San Juan)"],
	["MMO", 2, "Club Atlético Mariano Moreno (Junín)"],
	["PCO", 2, "Club Atlético Puerto Comercial (Ingeniero White)"],
	["GUZ", 5, "Asociación Cultural Sportivo Alfredo Guzmán (Tucumán)"],
	["CSP", 7, "Club Sportivo Patria (Formosa)"],
	["UGP", 7, "Club Atlético Unión (General Pinedo, Chaco)"],
	["URU", 6, "Club Atlético Uruguay (Concepción del Uruguay)"],
];
if (tid !== 169) {
	throw new Error(`Clubes históricos: el primero tendría tid ${tid}, no 169 (el de la liga del usuario)`);
}
for (const [abbrev, did] of HISTORICOS) {
	if (league.teams.some((t: any) => t.abbrev === abbrev)) {
		throw new Error(`${abbrev} ya existe`);
	}
	league.teams.push({
		...structuredClone(plantilla),
		tid,
		cid: 1,
		did,
		abbrev,
		imgURL: "",
		imgURLSmall: "",
		pop: 0.1,
		stadiumCapacity: 5000,
		retiredJerseyNumbers: [],
		disabled: true,
		seasons: [],
		stats: [],
	});
	tid += 1;
}
console.log(`Clubes históricos 1967-1989: ${HISTORICOS.length} (tid 169 a ${tid - 1})`);

// Clubes de 1990-2025 que no estaban en el archivo (desde la v3.7.1): los
// tres de las tablas de RSSSF (Huracán de Tres Arroyos, 2004/05; Tiro
// Federal, 2005/06; Crucero del Norte, 2015), creados por el usuario en el
// juego sobre la v3.7.0 (11/12/2026). Mismo tid que en su liga (198 a 200),
// la división que les dio y el resto de sus datos en equipos.csv. Inactivos,
// sin temporadas: las agrega titulos.ts con las tablas de 1990-2025
const HISTORICOS_1990: [string, number][] = [
	["HTA", 2],
	["TIR", 4],
	["CDN", 6],
];
if (tid !== 198) {
	throw new Error(`Clubes de 1990-2025: el primero tendría tid ${tid}, no 198 (el de la liga del usuario)`);
}
for (const [abbrev, did] of HISTORICOS_1990) {
	if (league.teams.some((t: any) => t.abbrev === abbrev)) {
		throw new Error(`${abbrev} ya existe`);
	}
	league.teams.push({
		...structuredClone(plantilla),
		tid,
		cid: 1,
		did,
		abbrev,
		imgURL: "",
		imgURLSmall: "",
		pop: 0.1,
		stadiumCapacity: 5000,
		retiredJerseyNumbers: [],
		disabled: true,
		seasons: [],
		stats: [],
	});
	tid += 1;
}
console.log(`Clubes de 1990-2025: ${HISTORICOS_1990.length} (tid 198 a ${tid - 1})`);

// Datos de los equipos (data/argentina/equipos.csv, por tid): abreviatura,
// ciudad, apodo, logos, colores, camiseta, población y estadio. Es la fuente
// única desde la v2.23.3 (antes, equipos-usuario.json con solo lo que el
// usuario había editado en el juego). Se aplica solo lo que difiere del
// archivo, también en las temporadas guardadas de cada equipo
{
	const EN_TEMPORADAS = ["region", "name", "abbrev", "imgURL", "imgURLSmall", "colors", "jersey"];
	for (const f of leerEquipos()) {
		const t = league.teams.find((t2: any) => t2.tid === Number(f.tid));
		if (!t) {
			throw new Error(`equipos.csv: no existe el tid ${f.tid}`);
		}
		for (const [campo, col, tipo] of CAMPOS) {
			const v = valorJuego(f, col, tipo);
			if (v === undefined || JSON.stringify(v) === JSON.stringify(t[campo])) {
				continue;
			}
			t[campo] = v;
			if (EN_TEMPORADAS.includes(campo)) {
				for (const s of t.seasons ?? []) {
					s[campo] = v;
				}
			}
		}
	}
}

// Jugadores sin pid (prospectos generados): el juego los descarta al importar,
// así que cada uno recibe uno
{
	let pid =
		Math.max(
			...league.players
				.map((p: any) => p.pid)
				.filter((x: unknown) => typeof x === "number"),
		) + 1;
	let n = 0;
	for (const p of league.players) {
		if (typeof p.pid !== "number") {
			p.pid = pid;
			pid += 1;
			n += 1;
		}
	}
	console.log(`pid asignado a ${n} jugadores que no tenían`);
}

// Logos sin parámetros de rastreo (utm_...): no cambian la imagen
{
	const limpiar = (u: string) =>
		u.replaceAll(/[&?]utm_[^&]*/g, "").replace(/^([^?]*)&/, "$1?");
	for (const t of league.teams) {
		for (const obj of [t, ...(t.seasons ?? [])]) {
			for (const k of ["imgURL", "imgURLSmall"]) {
				if (typeof obj[k] === "string") {
					obj[k] = limpiar(obj[k]);
				}
			}
		}
	}
}

const colon = league.teams.find((t: any) => t.abbrev === "COL");
colon.name = "Fishermen";
for (const s of colon.seasons ?? []) {
	s.name = "Fishermen";
}

writeFileSync(output, JSON.stringify(league));
