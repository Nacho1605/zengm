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

import { readFileSync, writeFileSync } from "node:fs";
import { FORMA_VIGENTE, generarRatings, hgtRating, KEYS, ovrOficial } from "./ratings-futbol.ts";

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

let cambiados = 0;
const fuera = new Set<number>();
for (const e of jugadores) {
	const nombre = `${e.nombre} ${e.apellido}`;
	const ps = league.players.filter(
		(p: any) => p.tid === -1 && norm(`${p.firstName} ${p.lastName}`) === norm(nombre) && p.born.year === e.nacimiento,
	);
	if (ps.length !== 1) {
		throw new Error(`${nombre} (${e.nacimiento}): ${ps.length} libres con ese nombre y año`);
	}
	const p = ps[0];
	if (e.fuera) {
		fuera.add(p.pid);
		console.log(`Sale del archivo: ${nombre} (${e.fuera})`);
		continue;
	}
	const s = salidas.find((x: any) => x.club === e.salida && norm(`${x.nombre} ${x.apellido}`) === norm(nombre));
	if (!s) {
		throw new Error(`${nombre}: no está en salidas-2026.json con ${e.salida}`);
	}
	if (e.nuevoNacimiento) {
		p.born.year = e.nuevoNacimiento;
	}
	const edad = season - p.born.year;
	// Altura en cm enteros, como la de los planteles (el archivo la guarda en pulgadas)
	const cm = Math.round(p.hgt * 2.54);
	// Datos para la forma: semilla propia (nombre y año), su altura y sus números de 2026
	const j = { nombre: e.nombre, apellido: e.apellido, nac: `libre ${e.nacimiento}`, altura: cm / 100, min: s.min ?? 0, goles: s.goles ?? 0 };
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

console.log(`Libres con números de 2026: ${cambiados} con OVR, puesto y forma nuevos; ${fuera.size} fuera del archivo`);
writeFileSync(salida, JSON.stringify(league));
