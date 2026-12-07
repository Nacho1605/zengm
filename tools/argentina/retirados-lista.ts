// Aplica la lista que el usuario copia de la página de retirados e históricos
// (https://claude.ai/artifact/SmkqSYD7QYiJ6iPDzXSpT4; desde la v3.5.18, con su
// primera lista, del 07/12/2026). Cada línea:
//
//   RET Nombre (nacimiento): campo viejo → nuevo; ...; + rasgo, − rasgo; foto → link; nota: texto
//
// Uso: node tools/argentina/retirados-lista.ts data/argentina/retirados/listas/FECHA.txt
//
// A dónde va cada cosa (las tandas se rehacen con historicos-tanda.py, por eso
// nada se escribe en ellas):
// - foto, país, nacimiento, muerte, altura (cm), peso (kg), College, draft
//   (club y año) y personalidad → historicos/desde-juego.json, por el nombre
//   del jugador en la tanda (lo aplica historicos.ts, también a las leyendas
//   de la base);
// - jerarquía → historicos/jerarquia.json, por el nombre del anuario (la usa
//   historicos-tanda.py: hay que rehacer las tandas);
// - puesto → historicos/puestos.json, por nombre y nacimiento;
// - dorsal ("numero") y parientes ("parientes" y, para sacar uno que ya
//   estaba, "parientesQuitar"; "parientes: + hermano Nombre (1946), − padre
//   Nombre (1920)") → historicos/desde-juego.json (desde la v3.5.19; los
//   aplica historicos.ts);
// - rasgos → historicos/rasgos.json (históricos) o leyendas.json (leyendas de
//   la base);
// - nota → se muestra al final: se resuelve a mano (temporadas que faltan,
//   nombres, parientes...).
// Cada valor viejo se controla contra la página (retirados/retirados.json, la
// versión que vio el usuario): si no coincide, avisa.
// Los retirados de la planilla de libres (libres-2026.json) todavía no: frena.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { claveHistorico } from "./historicos-usuario.ts";

const [archivoLista] = process.argv.slice(2);
if (!archivoLista) {
	throw new Error("Uso: node retirados-lista.ts LISTA.txt");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const dirHist = new URL("historicos/", dir);
const leer = (u: URL) => JSON.parse(readFileSync(u, "utf8"));
// Escribe con la sangría que ya tenía el archivo (tabulador o dos espacios)
const escribir = (u: URL, datos: any) => {
	const sangria = readFileSync(u, "utf8").startsWith("{\n\t") ? "\t" : 2;
	writeFileSync(u, `${JSON.stringify(datos, null, sangria)}\n`);
};
const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();

const pagina = leer(new URL("retirados/retirados.json", dir));
const RASGOS_VALIDOS = new Set<string>(pagina.rasgos.map((r: any) => r.k));
const rutaDJ = new URL("desde-juego.json", dirHist);
const DJ = leer(rutaDJ);
const rutaJer = new URL("jerarquia.json", dirHist);
const JER = leer(rutaJer);
const rutaRasgos = new URL("rasgos.json", dirHist);
const RASGOS = leer(rutaRasgos);
const rutaPuestos = new URL("puestos.json", dirHist);
const PUESTOS = leer(rutaPuestos);
const rutaLeyendas = new URL("leyendas.json", dir);
const LEYENDAS = leer(rutaLeyendas);
const LIBRES = leer(new URL("libres-2026.json", dir));
let puestosCambiados = false;
let leyendasCambiadas = false;
const tandas = readdirSync(dirHist)
	.filter((f) => /^tanda-\d+\.json$/.test(f))
	.flatMap((f) => leer(new URL(f, dirHist)).jugadores as any[]);
const nombreDe = (e: any) => [e.nombre, e.apellido].filter(Boolean).join(" ");

const fecha = (archivoLista.match(/(\d{4}-\d{2}-\d{2})/) ?? [])[1] ?? "";
const fechaTexto = fecha ? fecha.split("-").reverse().join("/") : "";
const lineas = readFileSync(archivoLista, "utf8")
	.split("\n")
	.map((l) => l.trim())
	.filter((l) => l.startsWith("RET "));

const avisos: string[] = [];
// Nacimientos que cambia la lista: los parientes anotados con el año viejo
// pasan al nuevo (al final)
const nacCambiado = new Map<string, number>();
const TIPO_PARIENTE: Record<string, string> = { hermano: "brother", padre: "father", hijo: "son" };
const notas: string[] = [];
const resumen: string[] = [];
const numero = (s: string) => {
	const t = s.replace("−", "-").replace("+", "").trim();
	if (t === "–" || t === "") {
		return null;
	}
	const n = Number(t);
	if (!Number.isFinite(n)) {
		throw new Error(`"${s}" no es un número`);
	}
	return n;
};
const texto = (s: string) => (s.trim() === "–" ? "" : s.trim());

for (const linea of lineas) {
	const m = linea.match(/^RET (.+?) \((\d{4})\): (.*)$/);
	if (!m) {
		throw new Error(`No entiendo la línea: ${linea}`);
	}
	const [, nombre, nacTxt, resto] = m;
	const nac = Number(nacTxt);
	// En la página (lo que vio el usuario)
	const js = pagina.jugadores.filter((j: any) => norm(j.nom ?? j.id) === norm(nombre!) && j.nac === nac);
	if (js.length !== 1) {
		throw new Error(`${nombre} (${nac}): ${js.length} en la página de retirados`);
	}
	const j = js[0];
	if (LIBRES.jugadores.some((e: any) => e.retirado && norm(`${e.nombre} ${e.apellido}`) === norm(nombre!))) {
		throw new Error(`${nombre}: es un retirado de la planilla de libres (falta escribir cómo se aplican)`);
	}
	// En las tandas: por su nombre (o el de antes, "semilla") y su nacimiento
	const es = tandas.filter((e) => {
		const nombres = [nombreDe(e), e.semilla].filter(Boolean).map(norm);
		if (!nombres.includes(norm(nombre!))) {
			return false;
		}
		const ley = e.pid !== undefined ? LEYENDAS.jugadores.find((x: any) => x.pid === e.pid) : null;
		const o = DJ.jugadores[claveHistorico(e)] ?? (e.semilla ? DJ.jugadores[e.semilla] : undefined) ?? {};
		return (o.nacimiento ?? ley?.nacimiento ?? e.nacimiento) === nac;
	});
	if (es.length !== 1) {
		throw new Error(`${nombre} (${nac}): ${es.length} en las tandas de históricos`);
	}
	const e = es[0];
	// Con homónimos en las tandas, el nombre y el nacimiento de la tanda
	const clave = claveHistorico(e);
	const ley = e.pid !== undefined ? LEYENDAS.jugadores.find((x: any) => x.pid === e.pid) : null;
	if (nombreDe(e) !== nombre && e.semilla === nombre && DJ.jugadores[nombre!]) {
		// Nombre corregido: lo de antes pasa al nombre nuevo
		DJ.jugadores[clave] = { ...DJ.jugadores[nombre!], ...DJ.jugadores[clave] };
		delete DJ.jugadores[nombre!];
	}
	const o = (DJ.jugadores[clave] ??= {});
	const hechos: string[] = [];
	const controlar = (campo: string, viejo: string, actual: unknown) => {
		const a = actual === null || actual === undefined || actual === "" ? "–" : Array.isArray(actual) ? actual.slice().sort().join(" ") || "–" : String(actual);
		if (norm(a) !== norm(viejo)) {
			avisos.push(`${nombre} (${nac}), ${campo}: la lista dice "${viejo}" y la página tenía "${a}"`);
		}
	};
	let nacNuevo = nac;
	for (const parte of resto!.split(/;\s*(?=(?:foto|puesto|dorsal|jerarquía|país|nacimiento|muerte|altura|peso|college|draft \(club\)|draft \(año\)|personalidad|parientes:|nota:|[+−] ))/)) {
		const p = parte.trim();
		if (p.startsWith("nota:")) {
			notas.push(`${nombre} (${nac}): ${p.slice(5).trim()}`);
			continue;
		}
		if (/^[+−] /.test(p)) {
			const antes: string[] = ley ? (ley.rasgos ?? []) : (RASGOS.jugadores[clave] ?? (e.semilla ? RASGOS.jugadores[e.semilla] : undefined) ?? []);
			controlar("rasgos", j.r?.slice().sort().join(" ") || "–", antes);
			const mas: string[] = [];
			const menos: string[] = [];
			for (const r of p.split(/,\s*/)) {
				const [signo, ...nombreRasgo] = r.trim().split(" ");
				const k = nombreRasgo.join(" ");
				if (!RASGOS_VALIDOS.has(k.replace(/\+$/, ""))) {
					throw new Error(`${nombre}: rasgo desconocido "${k}"`);
				}
				(signo === "+" ? mas : menos).push(k);
			}
			const fin = [...antes.filter((r) => !menos.includes(r)), ...mas.filter((r) => !antes.includes(r))];
			for (const r of menos) {
				if (!antes.includes(r)) {
					avisos.push(`${nombre}: quita "${r}", que no tenía`);
				}
			}
			if (ley) {
				ley.rasgos = fin;
				leyendasCambiadas = true;
			} else {
				if (e.semilla && RASGOS.jugadores[e.semilla]) {
					delete RASGOS.jugadores[e.semilla];
				}
				RASGOS.jugadores[clave] = fin;
			}
			hechos.push(`rasgos [${antes.join(", ")}] → [${fin.join(", ")}] (${ley ? "leyendas.json" : "historicos/rasgos.json"})`);
			continue;
		}
		if (p.startsWith("parientes:")) {
			const items = [...p.slice("parientes:".length).matchAll(/([+−]) (hermano|padre|hijo) (.+?) \((\d{4})\)(?=,\s*[+−] |\s*$)/g)];
			if (!items.length) {
				throw new Error(`${nombre}: no entiendo "${p}"`);
			}
			for (const [, signo, tipoEs, nomPar, nacPar] of items) {
				const tipo = TIPO_PARIENTE[tipoEs!]!;
				const pj = pagina.jugadores.find((x: any) => norm(x.nom ?? x.id) === norm(nomPar!) && x.nac === Number(nacPar));
				if (!pj) {
					throw new Error(`${nombre}: el pariente ${nomPar} (${nacPar}) no está en la página`);
				}
				const tenia = (j.par ?? []).some((r: any) => r.t === tipo && r.id === pj.id);
				if (signo === "+" && tenia) {
					avisos.push(`${nombre}: ${tipoEs} ${nomPar} ya figuraba en la página`);
				}
				if (signo === "−" && !tenia) {
					avisos.push(`${nombre}: quita a ${tipoEs} ${nomPar}, que no figuraba en la página`);
				}
				const ent = { tipo, nombre: pj.nom ?? pj.id, nacimiento: pj.nac, nota: `el usuario, ${fechaTexto}, en la página de retirados` };
				const mismo = (r: any) => r.tipo === ent.tipo && norm(r.nombre) === norm(ent.nombre) && r.nacimiento === ent.nacimiento;
				if (signo === "+") {
					o.parientesQuitar = (o.parientesQuitar ?? []).filter((r: any) => !mismo(r));
					if (!(o.parientes ?? []).some(mismo)) {
						(o.parientes ??= []).push(ent);
					}
				} else {
					const antes = (o.parientes ?? []).length;
					o.parientes = (o.parientes ?? []).filter((r: any) => !mismo(r));
					if (o.parientes.length === antes) {
						(o.parientesQuitar ??= []).push(ent);
					}
				}
				for (const k of ["parientes", "parientesQuitar"]) {
					if (o[k]?.length === 0) {
						delete o[k];
					}
				}
				hechos.push(`${signo === "+" ? "pariente nuevo" : "pariente quitado"}: ${tipoEs} ${ent.nombre} (${ent.nacimiento})`);
			}
			continue;
		}
		if (p.startsWith("foto → ")) {
			o.foto = p.slice("foto → ".length).trim();
			hechos.push("foto");
			continue;
		}
		const c = p.match(/^(puesto|dorsal|jerarquía|país|nacimiento|muerte|altura|peso|college|draft \(club\)|draft \(año\)|personalidad) (.*?) → (.*)$/);
		if (!c) {
			throw new Error(`${nombre}: no entiendo "${p}"`);
		}
		const [, campo, viejo, nuevo] = c as unknown as [string, string, string, string];
		switch (campo) {
			case "jerarquía": {
				controlar(campo, viejo === "0" ? "0" : viejo.replace("+", "").replace("−", "-"), j.jer ?? 0);
				const v = numero(nuevo) ?? 0;
				const actual = JER.jugadores[e.anuario];
				const cambio = `${fechaTexto}: ${viejo} → ${nuevo} (el usuario, en la página de retirados)`;
				if (actual) {
					actual.jerarquia = v;
					actual.cambios = [...(actual.cambios ?? []), cambio];
				} else {
					JER.jugadores[e.anuario] = { jerarquia: v, por: `el usuario, en la página de retirados (${fechaTexto})`, cambios: [cambio] };
				}
				hechos.push(`jerarquía ${viejo} → ${nuevo} (historicos/jerarquia.json, "${e.anuario}")`);
				break;
			}
			case "puesto":
				controlar(campo, viejo, j.pos);
				PUESTOS.jugadores[`${clave} (${nacNuevo})`] = nuevo.trim();
				puestosCambiados = true;
				hechos.push(`puesto ${viejo} → ${nuevo} (historicos/puestos.json)`);
				break;
			case "dorsal": {
				controlar(campo, viejo, j.num);
				const n = numero(nuevo);
				if (n !== null && !(Number.isInteger(n) && n >= 1 && n <= 99)) {
					throw new Error(`${nombre}: dorsal "${nuevo}" (va de 1 a 99)`);
				}
				o.numero = n === null ? null : String(n);
				hechos.push(`dorsal ${viejo} → ${nuevo}`);
				break;
			}
			case "país":
				controlar(campo, viejo, j.pais);
				o.pais = texto(nuevo);
				hechos.push(`país ${viejo} → ${nuevo}`);
				break;
			case "nacimiento":
				controlar(campo, viejo, j.nac);
				o.nacimiento = numero(nuevo);
				nacNuevo = o.nacimiento;
				nacCambiado.set(`${norm(nombre!)}|${nac}`, o.nacimiento);
				hechos.push(`nacimiento ${viejo} → ${nuevo}`);
				break;
			case "muerte":
				controlar(campo, viejo, j.muerte);
				o.muerte = numero(nuevo);
				hechos.push(`muerte ${viejo} → ${nuevo}`);
				break;
			case "altura":
				controlar(campo, viejo, j.cm);
				o.altura = numero(nuevo);
				hechos.push(`altura ${viejo} → ${nuevo} cm`);
				break;
			case "peso":
				controlar(campo, viejo, j.kg);
				o.peso = numero(nuevo);
				hechos.push(`peso ${viejo} → ${nuevo} kg`);
				break;
			case "college":
				controlar(campo, viejo, j.college);
				o.college = texto(nuevo);
				hechos.push(`College "${viejo}" → "${nuevo}"`);
				break;
			case "draft (club)":
				controlar(campo, viejo === "sin draft" ? "–" : viejo, j.draft?.eq);
				o.draftClub = nuevo.trim() === "sin draft" || nuevo.trim() === "–" ? null : nuevo.trim();
				hechos.push(`draft (club) ${viejo} → ${nuevo}`);
				break;
			case "draft (año)":
				controlar(campo, viejo, j.draft?.anio);
				o.draftAnio = numero(nuevo);
				hechos.push(`draft (año) ${viejo} → ${nuevo}`);
				break;
			case "personalidad":
				controlar(campo, viejo, j.pers ?? []);
				o.personalidad = texto(nuevo) ? texto(nuevo).split(/\s+/) : [];
				hechos.push(`personalidad ${viejo} → ${nuevo}`);
				break;
		}
	}
	if (Object.keys(o).length === 0) {
		delete DJ.jugadores[clave];
	}
	resumen.push(`${nombre} (${nac})${clave !== nombre ? ` [clave: ${clave}]` : ""}: ${hechos.join("; ") || "solo nota"}`);
}

// Parientes anotados con un nacimiento que la misma lista cambió
for (const o of Object.values(DJ.jugadores) as any[]) {
	for (const r of [...(o.parientes ?? []), ...(o.parientesQuitar ?? [])]) {
		const nuevo = nacCambiado.get(`${norm(r.nombre)}|${r.nacimiento}`);
		if (nuevo !== undefined) {
			r.nacimiento = nuevo;
		}
	}
}
escribir(rutaDJ, DJ);
escribir(rutaJer, JER);
escribir(rutaRasgos, RASGOS);
// puestos.json, solo si cambió (con claves como "1948", JavaScript cambia el
// orden al escribirlo)
if (puestosCambiados) {
	escribir(rutaPuestos, PUESTOS);
}
// leyendas.json: el formato del archivo, una línea por leyenda (como
// aplicar-listas.ts)
if (leyendasCambiadas) {
	const filas = LEYENDAS.jugadores.map((x: any, i: number) => `\t\t${JSON.stringify(x).replace(/":/g, '": ').replace(/,"/g, ', "')}${i < LEYENDAS.jugadores.length - 1 ? "," : ""}`);
	writeFileSync(rutaLeyendas, `{\n\t"_nota": ${JSON.stringify(LEYENDAS._nota)},\n\t"jugadores": [\n${filas.join("\n")}\n\t]\n}\n`);
}
console.log(`${lineas.length} líneas aplicadas:`);
for (const r of resumen) {
	console.log(`- ${r}`);
}
console.log(`\nAvisos (${avisos.length}):`);
for (const a of avisos) {
	console.log(`- ${a}`);
}
console.log(`\nNotas para resolver a mano (${notas.length}):`);
for (const n of notas) {
	console.log(`- ${n}`);
}
