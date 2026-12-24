// Aplica las listas que el usuario copia de la escalera (OVR y rasgos). Uso:
//
//   node tools/argentina/aplicar-listas.ts data/argentina/escalera/listas/FECHA.txt
//
// Líneas que entiende (el resto se ignora):
//   EQUIPO Nombre Apellido: 70 → 69                 (OVR, con ajustar-ovr.ts)
//   EQUIPO Nombre Apellido: + gambeta+, − pase      (rasgos: + agrega, − quita)
//
//   EQUIPO Nombre Apellido: foto → LINK; altura 175 → 177; nota: ...
//                                                 (ficha, desde el 24/12/2026)
//
// Fichas (desde el 24/12/2026; el usuario: "se permitirá editar a los
// jugadores actuales directamente desde el artefacto. Principalmente, para
// facilitar la carga de las imágenes"): foto, camiseta, nacimiento, país,
// altura (cm), peso (kg), pie, college, debut club y debut año ("–" = vacío).
// En los planteles van a imgURL, n, nac, pais, altura (m), peso, pie, college
// y debut; en libres-2026.json, a foto, numero, nuevoNacimiento (el año),
// pais, altura, peso, pie, college y draft. La nota va a "notasUsuario" (con
// la lista de donde salió), para leerla a mano. Si el valor viejo no es el que
// hay, avisa y aplica el nuevo igual.
//
// EQUIPO "LIB" (desde la v2.34.2): los libres valorados, que la escalera
// muestra como un equipo más; los cambios van a data/argentina/libres-2026.json
// ("ovr", con "ovrUsuario" y "ovrPropuesto", y "rasgos").
//
// EQUIPO "RET" (desde el 02/12/2026, fase 3): los retirados, solo rasgos. Los
// de la planilla van a libres-2026.json ("retirado"; libres.ts los usa para
// la forma de su progresión) y las leyendas de la base, a leyendas.json (se
// aplican cuando se cargue su carrera). Desde la v3.3, los históricos de los
// anuarios (historicos/tanda-*.json), a historicos/rasgos.json (historicos.ts
// los usa para la forma de sus ratings).
//
// Primero los OVR, después los rasgos. A un jugador con ratings a mano, un
// rasgo que cambia le suma el mismo corrimiento que le daría el generador
// (con el OVR exacto), como las secundarias: el usuario prefiere la
// consistencia del archivo a sus retoques (24/11).

import { execFileSync } from "node:child_process";
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { escribirPlantel, leerPlantel, nombreCompleto, norm } from "./plantel-io.ts";
import {
	FORMA_VIGENTE,
	generarRatings,
	KEYS,
	ovrOficial,
	posicion,
	RASGOS_ARQUERO,
	RASGOS_AMBOS,
	SIN_TIRO,
} from "./ratings-futbol.ts";

const SEASON = 2026;
// Nombres que la escalera mostraba distinto (corregidos después)
const ALIAS: Record<string, string> = { "walter mazzanti": "walter mazzantti" };

const archivo = process.argv[2];
if (!archivo) {
	throw new Error("Uso: node aplicar-listas.ts LISTA.txt");
}
const lineas = readFileSync(archivo, "utf8").split("\n").map((l) => l.trim());
const ovr = lineas
	.map((l) => l.match(/^([A-Z]{3}) (.+): (\d+) → (\d+)$/))
	.filter((m) => m)
	.map((m) => ({ eq: m![1]!, nombre: m![2]!, viejo: Number(m![3]), nuevo: Number(m![4]) }));
const CAMPOS_FICHA = "foto|camiseta|nacimiento|país|altura|peso|pie|college|debut club|debut año|nota";
const reFicha = new RegExp(`^([A-Z]{3}) (.+?): ((?:${CAMPOS_FICHA})[ :].*)$`);
const fichas = lineas
	.map((l) => l.match(reFicha))
	.filter((m) => m)
	.map((m) => {
		let resto = m![3]!;
		let nota: string | null = null;
		const i = resto.startsWith("nota: ") ? 0 : resto.indexOf("; nota: ");
		if (i >= 0) {
			nota = resto.slice(i === 0 ? 6 : i + 8).trim();
			resto = resto.slice(0, i);
		}
		const cambios = resto
			.split("; ")
			.filter((x) => x.trim())
			.map((x) => {
				const f = x.match(/^foto → (.*)$/);
				if (f) return { campo: "foto", viejo: null as string | null, nuevo: f[1]!.trim() };
				const c = x.match(/^(camiseta|nacimiento|país|altura|peso|pie|college|debut club|debut año) (.*?) → (.*)$/);
				if (!c) throw new Error(`Ficha ${m![1]} ${m![2]}: no entiendo "${x}"`);
				return { campo: c[1]!, viejo: c[2]!.trim(), nuevo: c[3]!.trim() };
			})
			.map((c) => ({ ...c, viejo: c.viejo === "–" ? "" : c.viejo, nuevo: c.nuevo === "–" ? "" : c.nuevo }));
		return { eq: m![1]!, nombre: m![2]!, cambios, nota };
	});
const rasgos = lineas
	.filter((l) => !reFicha.test(l))
	.map((l) => l.match(/^([A-Z]{3}) (.+?): ([+−-] .+)$/))
	.filter((m) => m)
	.map((m) => ({
		eq: m![1]!,
		nombre: m![2]!,
		cambios: m![3]!.split(",").map((x) => {
			const [signo, ...resto] = x.trim().split(" ");
			return { signo: signo === "+" ? "+" : "−", rasgo: resto.join(" ") };
		}),
	}));

const buscar = (d: any, nombre: string) => {
	const n = ALIAS[norm(nombre)] ?? norm(nombre);
	const js = d.jugadores.filter((j: any) => norm(nombreCompleto(j)) === n);
	if (js.length !== 1) {
		throw new Error(`${d.equipo} ${nombre}: ${js.length} coincidencias`);
	}
	return js[0];
};

// Libres valorados (equipo LIB de la escalera)
const rutaLibres = new URL("../../data/argentina/libres-2026.json", import.meta.url);
const libres = JSON.parse(readFileSync(rutaLibres, "utf8"));
let libresCambiados = false;
const buscarLibre = (nombre: string) => {
	const es = libres.jugadores.filter(
		(e: any) => !e.fuera && !e.retirado && !e.firmo && norm(`${e.nombre} ${e.apellido}`.trim()) === norm(nombre),
	);
	if (es.length !== 1) {
		throw new Error(`LIB ${nombre}: ${es.length} coincidencias en libres-2026.json`);
	}
	return es[0];
};

// Retirados (equipo RET de la escalera): primero los de la planilla, después
// las leyendas de la base
const rutaLeyendas = new URL("../../data/argentina/leyendas.json", import.meta.url);
const leyendasTexto = readFileSync(rutaLeyendas, "utf8");
const leyendas = JSON.parse(leyendasTexto);
let leyendasCambiadas = false;
// Desde la v3.3, también los históricos de los anuarios (historicos/tanda-*.json;
// los que ya eran leyendas de la base siguen en leyendas.json): sus rasgos van
// a historicos/rasgos.json, porque las tandas las rehace historicos-tanda.py
const dirHistoricos = new URL("../../data/argentina/historicos/", import.meta.url);
const historicos = readdirSync(dirHistoricos)
	.filter((f) => /^tanda-\d+\.json$/.test(f))
	.flatMap((f) => JSON.parse(readFileSync(new URL(f, dirHistoricos), "utf8")).jugadores)
	.filter((e: any) => e.pid === undefined);
const rutaRasgosHistoricos = new URL("rasgos.json", dirHistoricos);
const rasgosHistoricos = JSON.parse(readFileSync(rutaRasgosHistoricos, "utf8"));
let historicosCambiados = false;
const buscarRetirado = (nombre: string): { j: any; archivo: "libres" | "leyendas" | "historicos" } => {
	const es = libres.jugadores.filter((e: any) => e.retirado && norm(`${e.nombre} ${e.apellido}`.trim()) === norm(nombre));
	const ls = leyendas.jugadores.filter((e: any) => norm(`${e.nombre} ${e.apellido}`.trim()) === norm(nombre));
	const hs = historicos.filter((e: any) => norm(`${e.nombre} ${e.apellido}`) === norm(nombre));
	if (es.length + ls.length + hs.length !== 1) {
		throw new Error(`RET ${nombre}: ${es.length + ls.length + hs.length} coincidencias en libres-2026.json, leyendas.json y los históricos`);
	}
	if (hs.length) {
		const clave = `${hs[0].nombre} ${hs[0].apellido}`;
		// Un objeto con los rasgos del histórico; se escriben en rasgos.json
		return { j: { pos: hs[0].pos, clave, rasgos: rasgosHistoricos.jugadores[clave] ?? [] }, archivo: "historicos" };
	}
	return es.length ? { j: es[0], archivo: "libres" } : { j: ls[0], archivo: "leyendas" };
};

// 1. OVR
let avisos = 0;
if (ovr.some((c) => c.eq === "RET")) {
	throw new Error("La lista trae OVR de retirados (RET): la escalera solo les toma rasgos");
}
for (const c of ovr.filter((c) => c.eq === "LIB")) {
	const e = buscarLibre(c.nombre);
	if (e.ovr !== c.viejo) {
		console.log(`AVISO LIB ${c.nombre}: tenía ${e.ovr}, la lista dice ${c.viejo}`);
		avisos++;
	}
	e.ovrPropuesto ??= e.ovr;
	e.ovr = c.nuevo;
	e.ovrUsuario = c.nuevo;
	libresCambiados = true;
	console.log(`LIB ${c.nombre}: ${c.viejo} → ${c.nuevo}`);
}
for (const c of ovr.filter((c) => c.eq !== "LIB")) {
	const { d } = leerPlantel(c.eq);
	const j = buscar(d, c.nombre);
	if (j.ovr !== c.viejo) {
		console.log(`AVISO ${c.eq} ${c.nombre}: tenía ${j.ovr}, la lista dice ${c.viejo}`);
		avisos++;
	}
	const args = [new URL("ajustar-ovr.ts", import.meta.url).pathname, c.eq, j.apellido || j.nombre, String(c.nuevo)];
	if (j.apellido) {
		args.push(j.nombre);
	}
	process.stdout.write(execFileSync(process.execPath, args, { encoding: "utf8" }));
}

// 2. Rasgos
const validos = new Set(Object.keys(FORMA_VIGENTE.rasgos));
for (const c of rasgos) {
	const ret = c.eq === "RET" ? buscarRetirado(c.nombre) : null;
	const lib = c.eq === "LIB" || ret !== null;
	const { ruta, original, d } = lib ? { ruta: "", original: "", d: null as any } : leerPlantel(c.eq);
	const j = ret ? ret.j : lib ? buscarLibre(c.nombre) : buscar(d, c.nombre);
	const antes: string[] = j.rasgos ?? [];
	let fin = [...antes];
	const arquero = lib ? j.pos === "C" : j.pos === "Portero";
	for (const { signo, rasgo } of c.cambios) {
		const base = rasgo.replace(/\+$/, "");
		if (!validos.has(base)) {
			throw new Error(`${c.eq} ${c.nombre}: rasgo desconocido "${rasgo}"`);
		}
		if (arquero ? !RASGOS_ARQUERO.includes(base) && !RASGOS_AMBOS.includes(base) : RASGOS_ARQUERO.includes(base)) {
			console.log(`AVISO ${c.eq} ${c.nombre}: "${rasgo}" no es para su puesto`);
			avisos++;
		}
		if (signo === "−") {
			if (!fin.includes(rasgo)) {
				console.log(`AVISO ${c.eq} ${c.nombre}: no tenía "${rasgo}"`);
				avisos++;
			}
			fin = fin.filter((r) => r !== rasgo);
		} else if (fin.includes(rasgo)) {
			console.log(`AVISO ${c.eq} ${c.nombre}: ya tenía "${rasgo}"`);
			avisos++;
		} else {
			fin.push(rasgo);
		}
	}
	if (!lib && j.ratings) {
		// Corrimiento del generador entre los rasgos de antes y los de ahora
		const pos = posicion(j.pos, j.pie ?? null);
		const edad = SEASON - Number(j.nac.split("/")[2]);
		const con = generarRatings({ ...j, rasgos: fin }, pos, edad, j.ovr, FORMA_VIGENTE);
		const sin = generarRatings({ ...j, rasgos: antes }, pos, edad, j.ovr, FORMA_VIGENTE);
		const r: Record<string, number> = { ...j.ratings, hgt: Math.round(((j.altura * 100 - 156) * 100) / 44) };
		for (const k of KEYS) {
			if (k !== "hgt" && !(pos === "C" && SIN_TIRO.includes(k))) {
				r[k] = Math.max(0, Math.min(100, r[k]! + con[k] - sin[k]));
			}
		}
		const llave = ["C", "PF", "FC", "G", "GF"].includes(pos) ? "diq" : "oiq";
		for (let i = 0; i < 20 && ovrOficial(r as any) !== j.ovr; i++) {
			r[llave] = r[llave]! + (ovrOficial(r as any) < j.ovr ? 1 : -1);
		}
		if (ovrOficial(r as any) !== j.ovr) {
			throw new Error(`${c.eq} ${c.nombre}: no llega a OVR ${j.ovr}`);
		}
		const cambios = Object.keys(j.ratings).filter((k) => r[k] !== j.ratings[k]).map((k) => `${k} ${j.ratings[k]}→${r[k]}`);
		j.ratings = Object.fromEntries(Object.keys(j.ratings).map((k) => [k, r[k]]));
		console.log(`${c.eq} ${c.nombre} (ratings tuyos): ${cambios.join(", ")}`);
	}
	if (ret?.archivo === "historicos") {
		if (fin.length) {
			rasgosHistoricos.jugadores[j.clave] = fin;
		} else {
			delete rasgosHistoricos.jugadores[j.clave];
		}
	} else if (ret?.archivo === "leyendas") {
		j.rasgos = fin; // en leyendas.json, todas con su lista (vacía si no tiene)
	} else if (fin.length) {
		j.rasgos = fin;
	} else {
		delete j.rasgos;
	}
	console.log(`${c.eq} ${c.nombre}: [${antes.join(", ")}] → [${fin.join(", ")}]`);
	if (ret?.archivo === "historicos") {
		historicosCambiados = true;
	} else if (ret?.archivo === "leyendas") {
		leyendasCambiadas = true;
	} else if (lib) {
		libresCambiados = true;
	} else {
		escribirPlantel(ruta, original, d);
	}
}
// 3. Fichas
const listaNombre = archivo.split("/").at(-1);
for (const c of fichas) {
	if (c.eq === "RET") {
		throw new Error(`RET ${c.nombre}: las fichas de los retirados van por su página`);
	}
	const lib = c.eq === "LIB";
	const { ruta, original, d } = lib ? { ruta: "", original: "", d: null as any } : leerPlantel(c.eq);
	const j = lib ? buscarLibre(c.nombre) : buscar(d, c.nombre);
	const hoy: Record<string, string> = lib
		? {
				camiseta: String(j.numero ?? ""),
				nacimiento: String(j.nuevoNacimiento ?? j.nacimiento),
				país: j.pais ?? "",
				altura: String(j.altura ?? ""),
				peso: String(j.peso ?? ""),
				pie: j.pie ?? "",
				college: j.college ?? "",
				"debut club": j.draft?.club ?? "",
				"debut año": String(j.draft?.anio ?? ""),
			}
		: {
				camiseta: String(j.n ?? ""),
				nacimiento: j.nac,
				país: j.pais ?? "",
				altura: String(Math.round(j.altura * 100)),
				peso: String(j.peso ?? ""),
				pie: j.pie ?? "",
				college: j.college ?? "",
				"debut club": j.debut?.club ?? "",
				"debut año": String(j.debut?.anio ?? ""),
			};
	for (const { campo, viejo, nuevo } of c.cambios) {
		// Lo que la página muestra sin estar en el plantel (peso estimado,
		// College del club de debut, datos del archivo de un libre) no se avisa
		if (viejo !== null && hoy[campo] !== "" && hoy[campo] !== viejo) {
			console.log(`AVISO ${c.eq} ${c.nombre}: ${campo} era ${hoy[campo] || "–"}, la lista dice ${viejo || "–"}`);
			avisos++;
		}
		const numero = (x: string) => {
			const v = Number(x.replace(",", "."));
			if (!Number.isFinite(v)) throw new Error(`${c.eq} ${c.nombre}: ${campo} "${x}" no es un número`);
			return v;
		};
		const poner = (k: string, v: any) => {
			if (v === "" || v === null) delete j[k];
			else j[k] = v;
		};
		switch (campo) {
			case "foto":
				poner(lib ? "foto" : "imgURL", nuevo);
				break;
			case "camiseta":
				if (lib) poner("numero", nuevo === "" ? null : numero(nuevo));
				else j.n = nuevo === "" ? null : String(numero(nuevo));
				break;
			case "nacimiento": {
				const f = nuevo.match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/);
				if (lib) {
					const y = f ? Number(f[3]) : numero(nuevo);
					if (y !== j.nacimiento) j.nuevoNacimiento = y;
					else delete j.nuevoNacimiento;
					if (f) j.nacimientoFecha = nuevo;
				} else {
					if (!f) throw new Error(`${c.eq} ${c.nombre}: nacimiento "${nuevo}" no es dd/mm/aaaa`);
					j.nac = `${f[1]!.padStart(2, "0")}/${f[2]!.padStart(2, "0")}/${f[3]}`;
				}
				break;
			}
			case "país":
				poner("pais", nuevo);
				break;
			case "altura":
				if (lib) poner("altura", nuevo === "" ? null : numero(nuevo));
				else j.altura = numero(nuevo) / 100;
				break;
			case "peso":
				poner("peso", nuevo === "" ? null : numero(nuevo));
				break;
			case "pie":
				poner("pie", nuevo);
				break;
			case "college":
				poner("college", nuevo);
				break;
			case "debut club":
			case "debut año": {
				const k = lib ? "draft" : "debut";
				const dbt = { club: j[k]?.club ?? null, anio: j[k]?.anio ?? null };
				if (campo === "debut club") dbt.club = nuevo || null;
				else dbt.anio = nuevo === "" ? null : numero(nuevo);
				j[k] = dbt;
				break;
			}
		}
		console.log(`${c.eq} ${c.nombre}: ${campo} ${viejo === null ? "" : `${viejo || "–"} `}→ ${nuevo || "–"}`);
	}
	if (c.nota) {
		j.notasUsuario = [...(j.notasUsuario ?? []), { lista: listaNombre, nota: c.nota }];
		console.log(`${c.eq} ${c.nombre}: NOTA (a mano): ${c.nota}`);
	}
	if (lib) libresCambiados = true;
	else escribirPlantel(ruta, original, d);
}

if (libresCambiados) {
	writeFileSync(rutaLibres, JSON.stringify(libres, null, "\t") + "\n");
}
if (historicosCambiados) {
	writeFileSync(rutaRasgosHistoricos, JSON.stringify(rasgosHistoricos, null, "\t") + "\n");
}
if (leyendasCambiadas) {
	// Mismo formato que el archivo: una línea por leyenda
	const lineas = leyendas.jugadores.map((x: any, i: number) => `\t\t${JSON.stringify(x).replace(/":/g, '": ').replace(/,"/g, ', "')}${i < leyendas.jugadores.length - 1 ? "," : ""}`);
	writeFileSync(rutaLeyendas, `{\n\t"_nota": ${JSON.stringify(leyendas._nota)},\n\t"jugadores": [\n${lineas.join("\n")}\n\t]\n}\n`);
}
console.log(`${ovr.length} OVR, ${rasgos.length} jugadores con rasgos y ${fichas.length} fichas; avisos: ${avisos}`);
