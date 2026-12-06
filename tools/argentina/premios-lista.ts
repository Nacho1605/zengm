// Pasa una lista de premios del usuario (la que copia de la página de premios
// por temporada, o escrita a mano en el chat) a data/argentina/premios/a-mano.json.
// Desde la v3.5.2. Uso:
//
//   node tools/argentina/premios-lista.ts data/argentina/premios/listas/FECHA.txt
//
// Formato (una temporada por bloque):
//
//   PREMIOS 1975
//   BDO: Héctor Scotta (SLO)
//   TOTS-A: Héctor Scotta (SLO); Mario Alberto Kempes (ROS)
//   Otro · Goleador Metropolitano: Héctor Scotta (SLO)
//   Quitar · BDO
//
// - el premio, con el nombre corto o el largo de la gala; si no es de la gala,
//   es un premio libre ("Otro ·" adelante es opcional);
// - cada ganador: nombre, (año de nacimiento) si hay dos con el mismo nombre, y
//   (club) con la abreviatura del archivo; separados por ";";
// - "Quitar · PREMIO" borra ese premio de esa temporada.
// Una línea de un premio que ya estaba lo reemplaza. A quién corresponde cada
// nombre lo controla premios-a-mano.ts al armar (si algo no cuadra, frena).
import { readFileSync, writeFileSync } from "node:fs";
import { cortoInterno } from "./premios-cortos.ts";

const [lista] = process.argv.slice(2);
if (!lista) {
	throw new Error("Uso: node premios-lista.ts LISTA.txt");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const rutaAMano = new URL("premios/a-mano.json", dir);
const aMano = JSON.parse(readFileSync(rutaAMano, "utf8"));
const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();

// Los premios de la gala (premios.ts, en el archivo; acá, de la lista de la
// página para no depender de un archivo armado)
const GALA = JSON.parse(readFileSync(new URL("premios/premios.json", dir), "utf8")).premios as {
	k: string;
	n: string;
}[];
const CLUBES = new Set(
	readFileSync(new URL("equipos.csv", dir), "utf8")
		.split("\n")
		.slice(1)
		.map((l) => l.split(",")[1])
		.filter(Boolean),
);

const ganador = (t: string) => {
	let resto = t.trim();
	const g: { nombre: string; nac?: number; club?: string } = { nombre: "" };
	const club = resto.match(/\s*\(([^()]+)\)$/);
	if (club && CLUBES.has(club[1].trim())) {
		g.club = club[1].trim();
		resto = resto.slice(0, club.index).trim();
	}
	const nac = resto.match(/\s*\((\d{4})\)$/);
	if (nac) {
		g.nac = Number(nac[1]);
		resto = resto.slice(0, nac.index).trim();
	}
	if (!resto || /[()]/.test(resto)) {
		throw new Error(`No entiendo el ganador "${t.trim()}"`);
	}
	g.nombre = resto;
	return { nombre: g.nombre, ...(g.nac ? { nac: g.nac } : {}), ...(g.club ? { club: g.club } : {}) };
};

let temporada: number | null = null;
const cambios: string[] = [];
const libres = new Set<string>();
for (const crudo of readFileSync(lista, "utf8").split("\n")) {
	const l = crudo.trim();
	if (!l || l.startsWith("(")) {
		continue;
	}
	const cab = l.match(/^(?:premios\s+)?(\d{4})\s*:?$/i);
	if (cab) {
		temporada = Number(cab[1]);
		continue;
	}
	if (temporada === null) {
		throw new Error(`Falta la temporada antes de "${l}"`);
	}
	const lista = (aMano.temporadas[temporada] ??= []);
	const quitar = l.match(/^quitar\s*[·:-]\s*(.+)$/i);
	if (quitar) {
		const g = GALA.find((x) => norm(cortoInterno(x.k)) === norm(cortoInterno(quitar[1])) || norm(x.n) === norm(quitar[1]));
		const clave = g ? cortoInterno(g.k) : quitar[1].trim();
		const i = lista.findIndex((x: any) => norm(x.premio) === norm(clave));
		if (i < 0) {
			throw new Error(`${temporada}: no hay "${clave}" para quitar`);
		}
		lista.splice(i, 1);
		cambios.push(`${temporada} − ${clave}`);
		continue;
	}
	const m = l.match(/^(?:otro\s*[·:-]\s*)?([^:]+):\s*(.+)$/i);
	if (!m) {
		throw new Error(`${temporada}: no entiendo "${l}"`);
	}
	// En a-mano.json, el nombre de siempre (premios-cortos.ts): la lista puede
	// traer el del juego (GoldenGlove, TOTSD...) o el de antes
	const g = GALA.find((x) => norm(cortoInterno(x.k)) === norm(cortoInterno(m[1].trim())) || norm(x.n) === norm(m[1]));
	const premio = g ? cortoInterno(g.k) : m[1].trim();
	if (!g) {
		libres.add(premio);
	}
	const ganadores = m[2].split(";").filter((x) => x.trim()).map(ganador);
	const i = lista.findIndex((x: any) => norm(x.premio) === norm(premio));
	if (i >= 0) {
		lista[i] = { premio, ganadores };
	} else {
		lista.push({ premio, ganadores });
	}
	cambios.push(`${temporada} ${i >= 0 ? "~" : "+"} ${premio}: ${ganadores.map((x) => x.nombre).join(", ")}`);
}
for (const [s, xs] of Object.entries(aMano.temporadas)) {
	if ((xs as any[]).length === 0) {
		delete aMano.temporadas[s];
	} else {
		// Orden: los de la gala como en la gala, después los libres
		(xs as any[]).sort((a, b) => {
			const ia = GALA.findIndex((x) => cortoInterno(x.k) === a.premio);
			const ib = GALA.findIndex((x) => cortoInterno(x.k) === b.premio);
			return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.premio.localeCompare(b.premio, "es");
		});
	}
}
aMano.temporadas = Object.fromEntries(Object.entries(aMano.temporadas).sort(([a], [b]) => Number(a) - Number(b)));
writeFileSync(rutaAMano, `${JSON.stringify(aMano, null, "\t")}\n`);
console.log(cambios.join("\n"));
console.log(`\n${cambios.length} cambios; premios libres (no de la gala): ${[...libres].join(", ") || "ninguno"}`);
