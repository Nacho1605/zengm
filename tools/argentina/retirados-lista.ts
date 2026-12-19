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
// - nombre y apellido (desde la v3.5.19, solo los de los anuarios) →
//   historicos/nombres.json (lo usa historicos-tanda.py: hay que rehacer las
//   tandas); lo anotado con el nombre de antes (desde-juego.json, rasgos.json,
//   puestos.json, los parientes, premios/a-mano.json y, desde el 14/12/2026,
//   premios/lugares-revision2.json) pasa al nuevo;
// - rasgos → historicos/rasgos.json (históricos) o leyendas.json (leyendas de
//   la base);
// - nota → se muestra al final: se resuelve a mano (temporadas que faltan,
//   nombres, parientes...).
// Personalidad (desde la v3.5.19; el usuario, 07/12/2026: "nos aseguraremos
// de que todos los jugadores en los que trabajemos tengan personalidad: si no
// le fue asignada una manualmente, se hará lo propio de manera aleatoria"): a
// cada jugador de esta lista y de las anteriores (retirados/listas/) que no
// tenga, una al azar, como la da el juego (un rasgo y, la mitad de las veces,
// otro), con semilla fija por jugador ("personalidadAzar" en desde-juego.json).
// Cada valor viejo se controla contra la página (retirados/retirados.json, la
// versión que vio el usuario): si no coincide, avisa.
// Los retirados de la planilla de libres (libres-2026.json) todavía no: frena.
// Muerte "?" (desde el 10/12/2026; el usuario: "van a seguir habiendo
// jugadores con fechas de fallecimiento inventadas"): no se sabe; se sortea el
// año con la cuenta de muertes del juego (newPhaseDraft.ts: 0,0001165 ×
// e^(0,0762 × edad) por año), desde el año después del retiro hasta 2025 (de
// 2026 en adelante lo sortea el juego), con semilla fija por jugador; si
// "sobrevive", sigue vivo. Queda "muerteSorteo" en desde-juego.json.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { carreraConUsuario, claveHistorico } from "./historicos-usuario.ts";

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
// A qué histórico se aplicó cada línea (desde el 10/12/2026): la página de
// retirados borra la nota de ese jugador, aunque después cambie su nombre o su
// año (Juan José López, al separarlo del de Banfield, quedaba con la nota)
const rutaResueltas = new URL("retirados/resueltas.json", dir);
const RESUELTAS = leer(rutaResueltas);
const nombreLista = archivoLista.split("/").pop()!.replace(/\.txt$/, "");
const resueltasLista: Record<string, string> = {};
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
const rutaNombres = new URL("nombres.json", dirHist);
const NOMBRES = leer(rutaNombres);
const rutaAMano = new URL("premios/a-mano.json", dir);
const AMANO = leer(rutaAMano);
const rutaSalon = new URL("salon-de-la-fama/miembros.json", dir);
const SALON = leer(rutaSalon);
// Lugares 2 a 5 de los premios (premios-lugares.ts los busca por pid y nombre:
// desde el 14/12/2026, con la lista de los novatos del año, frenaban el armado)
const rutaLugares = new URL("premios/lugares-revision2.json", dir);
const LUGARES = leer(rutaLugares);
let lugaresRenombrados = 0;
// Las votaciones de 1990-1997 (desde el 19/12/2026, premios-lugares-1990-1997.py;
// el mismo formato y la misma búsqueda por pid y nombre)
const rutaLugares90 = new URL("premios/lugares-1990-1997.json", dir);
const LUGARES90 = leer(rutaLugares90);
let lugares90Renombrados = 0;
// Los renombrados de esta lista (desde el 19/12/2026): los parientes que otra
// línea anota después con el nombre de antes (el de la página) pasan al nuevo
const renombrados: { viejo: string; nuevo: string; nacs: number[] }[] = [];
let nombresCambiados = false;
let salonCambiado = false;
let premiosRenombrados = 0;
let puestosCambiados = false;
let leyendasCambiadas = false;
const tandas = readdirSync(dirHist)
	.filter((f) => /^tanda-\d+\.json$/.test(f))
	.flatMap((f) => leer(new URL(f, dirHist)).jugadores as any[]);
const nombreDe = (e: any) => [e.nombre, e.apellido].filter(Boolean).join(" ");

// En las tandas: por su nombre (o el de antes, "semilla") y su nacimiento (el
// de ahora o, si una lista ya lo cambió y la página todavía no se rehízo, el de
// la tanda)
const enTandas = (nombre: string, nac: number) =>
	tandas.filter((e) => {
		const nombres = [nombreDe(e), e.semilla].filter(Boolean).map(norm);
		if (!nombres.includes(norm(nombre))) {
			return false;
		}
		const ley = e.pid !== undefined ? LEYENDAS.jugadores.find((x: any) => x.pid === e.pid) : null;
		const o = DJ.jugadores[claveHistorico(e)] ?? (e.semilla ? DJ.jugadores[e.semilla] : undefined) ?? {};
		return (o.nacimiento ?? ley?.nacimiento ?? e.nacimiento) === nac || e.nacimiento === nac;
	});

// Personalidad al azar, como genMoodTraits del juego, con semilla fija
const azar = (texto: string) => {
	let h = 2166136261;
	for (const ch of texto) {
		h = Math.imul(h ^ ch.codePointAt(0)!, 16777619);
	}
	return () => {
		h = (h + 0x6d2b79f5) | 0;
		let t = Math.imul(h ^ (h >>> 15), 1 | h);
		t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
		return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	};
};
const PERSONALIDADES = ["F", "L", "$", "W"];
const personalidades: string[] = [];
const conPersonalidad = (e: any, clave: string, nombre: string, nac: number) => {
	const o = DJ.jugadores[clave] ?? {};
	if (o.personalidad !== undefined && o.personalidad.length > 0) {
		return;
	}
	if (o.personalidad === undefined) {
		// Lo que tiene en el archivo (las leyendas de la base, la suya)
		// (con el nacimiento de la lista, el de la tanda o el que anotó el
		// usuario: desde el 08/12/2026, a Kempes, con el nacimiento corregido, se
		// le ponía una al azar encima de la suya de la base)
		const nacs = [nac, e.nacimiento, o.nacimiento].filter((x) => x !== undefined);
		const j = pagina.jugadores.find((x: any) => [norm(x.nom ?? x.id), norm([x.n, x.a].filter(Boolean).join(" "))].includes(norm(nombre)) && nacs.includes(x.nac));
		if (j?.pers?.length) {
			return;
		}
	}
	const r = azar(`${e.semilla ?? nombreDe(e)}|${e.nacimiento}|personalidad`);
	const p = [PERSONALIDADES[Math.floor(r() * 4)]!];
	if (r() < 0.5) {
		const otras = PERSONALIDADES.filter((x) => x !== p[0]);
		p.push(otras[Math.floor(r() * 3)]!);
	}
	p.sort();
	DJ.jugadores[clave] = { ...o, personalidad: p, personalidadAzar: `al azar (el usuario, 07/12/2026: "si no le fue asignada una manualmente, se hará lo propio de manera aleatoria")` };
	personalidades.push(`${nombre} (${nac}): ${p.join(" ")}`);
};

// Nombre y apellido nuevos de un histórico de los anuarios: a nombres.json, y lo
// anotado con el nombre de antes pasa al nuevo
const renombrar = (e: any, claveVieja: string, nac: number, no: string, ap: string) => {
	const viejo = nombreDe(e);
	const nuevo = [no, ap].filter(Boolean).join(" ");
	const k = e.homonimo ? `${e.anuario}#${e.homonimo}` : e.anuario;
	NOMBRES.jugadores[k] = { nombre: no, apellido: ap, antes: viejo, por: `el usuario, ${fechaTexto}, en la página de retirados` };
	nombresCambiados = true;
	// Si queda con el nombre de otro histórico (14/12/2026: Alfredo Ricardo
	// Pérez → "Alfredo Pérez", como el de 1951), la clave de los dos lleva el
	// nacimiento ("mismoNombre", que historicos-tanda.py pone al rehacer las
	// tandas); lo anotado para el otro con el nombre solo pasa a su clave nueva
	const otros = tandas.filter((x) => x !== e && !x.homonimo && nombreDe(x) === nuevo);
	const claveNueva = claveHistorico({ ...e, nombre: no, apellido: ap, ...(otros.length && !e.homonimo ? { mismoNombre: true } : {}) });
	for (const x of e.homonimo ? [] : otros) {
		const kx = claveHistorico({ ...x, mismoNombre: true });
		for (const obj of [DJ.jugadores, RASGOS.jugadores]) {
			if (obj[nuevo] !== undefined && obj[kx] === undefined && !x.mismoNombre) {
				obj[kx] = obj[nuevo];
				delete obj[nuevo];
			}
		}
		console.log(`Aviso: ${nuevo} (${e.nacimiento}) queda con el nombre de otro histórico (${nuevo}, ${x.nacimiento}): claves con el nacimiento; rehacer las tandas`);
	}
	for (const obj of [DJ.jugadores, RASGOS.jugadores]) {
		if (obj[claveVieja] !== undefined && claveVieja !== claveNueva) {
			obj[claveNueva] = obj[claveVieja];
			delete obj[claveVieja];
		}
	}
	for (const kk of [`${viejo} (${nac})`, `${viejo} (${e.nacimiento})`]) {
		if (PUESTOS.jugadores[kk] !== undefined && viejo !== nuevo) {
			PUESTOS.jugadores[nuevo + kk.slice(viejo.length)] = PUESTOS.jugadores[kk];
			delete PUESTOS.jugadores[kk];
			puestosCambiados = true;
		}
	}
	for (const o of Object.values(DJ.jugadores) as any[]) {
		for (const r of [...(o.parientes ?? []), ...(o.parientesQuitar ?? [])]) {
			if (norm(r.nombre) === norm(viejo) && (r.nacimiento === nac || r.nacimiento === e.nacimiento)) {
				r.nombre = nuevo;
			}
		}
	}
	// Salón de la Fama (miembros.json va por nombre y nacimiento)
	for (const m of SALON.miembros) {
		if (norm(m.nombre) === norm(viejo) && (m.nacimiento === nac || m.nacimiento === e.nacimiento)) {
			m.nombre = nuevo;
			salonCambiado = true;
		}
	}
	// Premios a mano: los de sus temporadas y clubes
	const suyas = new Set(carreraConUsuario(e).map((f: any) => `${f.temporada}|${f.club}`));
	for (const [s, xs] of Object.entries(AMANO.temporadas) as [string, any[]][]) {
		for (const p of xs) {
			for (const g of p.ganadores) {
				if (norm(g.nombre) === norm(viejo) && (!g.club || suyas.has(`${s}|${g.club}`))) {
					g.nombre = nuevo;
					premiosRenombrados += 1;
				}
			}
		}
	}
	for (const [s, porPremio] of Object.entries(LUGARES.temporadas) as [string, any][]) {
		for (const xs of Object.values(porPremio) as any[][]) {
			for (const g of xs) {
				if (norm(g.nombre) === norm(viejo) && (!g.club || suyas.has(`${s}|${g.club}`))) {
					g.nombre = nuevo;
					lugaresRenombrados += 1;
				}
			}
		}
	}
	for (const [s, porPremio] of Object.entries(LUGARES90.temporadas) as [string, any][]) {
		for (const xs of Object.values(porPremio) as any[][]) {
			for (const g of xs) {
				if (norm(g.nombre) === norm(viejo) && (!g.club || suyas.has(`${s}|${g.club}`))) {
					g.nombre = nuevo;
					lugares90Renombrados += 1;
				}
			}
		}
	}
	renombrados.push({ viejo, nuevo, nacs: [nac, e.nacimiento] });
	return claveNueva;
};

const fecha = (archivoLista.match(/(\d{4}-\d{2}-\d{2})/) ?? [])[1] ?? "";
const fechaTexto = fecha ? fecha.split("-").reverse().join("/") : "";
const lineas = readFileSync(archivoLista, "utf8")
	.split("\n")
	.map((l) => l.trim())
	.filter((l) => l.startsWith("RET "));
// Lo que la página no encontró en su versión (desde la v3.6.3): se avisa
for (const l of readFileSync(archivoLista, "utf8").split("\n")) {
	if (l.trim().startsWith("(ATENCIÓN")) {
		console.log(`AVISO DE LA PÁGINA (resolver a mano): ${l.trim()}`);
	}
}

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
	const es = enTandas(nombre!, nac);
	if (es.length !== 1) {
		throw new Error(`${nombre} (${nac}): ${es.length} en las tandas de históricos`);
	}
	const e = es[0];
	resueltasLista[`${nombre} (${nac})`] = `${e.anuario}#${e.homonimo ?? 1}`;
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
	let muerteSorteo: string | undefined;
	let nombreNuevo: string | undefined;
	let apellidoNuevo: string | undefined;
	for (const parte of resto!.split(/;\s*(?=(?:nombre|apellido|foto|puesto|dorsal|jerarquía|país|nacimiento|muerte|altura|peso|college|draft \(club\)|draft \(año\)|personalidad|parientes:|nota:|[+−] ))/)) {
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
		const c = p.match(/^(nombre|apellido|puesto|dorsal|jerarquía|país|nacimiento|muerte|altura|peso|college|draft \(club\)|draft \(año\)|personalidad) (.*?) → (.*)$/);
		if (!c) {
			throw new Error(`${nombre}: no entiendo "${p}"`);
		}
		const [, campo, viejo, nuevo] = c as unknown as [string, string, string, string];
		switch (campo) {
			case "nombre":
			case "apellido":
				controlar(campo, viejo, campo === "nombre" ? j.n : j.a);
				if (ley || j.o !== "anuarios") {
					avisos.push(`${nombre} (${nac}): ${campo} ${viejo} → ${nuevo}, sin aplicar (por ahora, solo los de los anuarios)`);
					break;
				}
				if (campo === "nombre") {
					nombreNuevo = texto(nuevo);
				} else {
					apellidoNuevo = texto(nuevo);
				}
				break;
			case "jerarquía": {
				controlar(campo, viejo === "0" ? "0" : viejo.replace("+", "").replace("−", "-"), j.jer ?? 0);
				const v = numero(nuevo) ?? 0;
				// El homónimo que no es el primero, con su propia clave (desde la v3.5.19)
				const kJer = (e.homonimo ?? 1) > 1 ? `${e.anuario}#${e.homonimo}` : e.anuario;
				const actual = JER.jugadores[kJer];
				const cambio = `${fechaTexto}: ${viejo} → ${nuevo} (el usuario, en la página de retirados)`;
				if (actual) {
					actual.jerarquia = v;
					actual.cambios = [...(actual.cambios ?? []), cambio];
				} else {
					JER.jugadores[kJer] = { jerarquia: v, por: `el usuario, en la página de retirados (${fechaTexto})`, cambios: [cambio] };
				}
				hechos.push(`jerarquía ${viejo} → ${nuevo} (historicos/jerarquia.json, "${kJer}")`);
				break;
			}
			case "puesto":
				controlar(campo, viejo, j.pos);
				// (por nombre y nacimiento, sin el de la tanda de los homónimos:
				// como lo busca historicos.ts)
				PUESTOS.jugadores[`${nombreDe(e)} (${nacNuevo})`] = nuevo.trim();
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
				if (/^[?¿]+$/.test(nuevo.trim())) {
					muerteSorteo = viejo;
					break;
				}
				o.muerte = numero(nuevo);
				delete o.muerteSorteo;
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
				delete o.personalidadAzar;
				hechos.push(`personalidad ${viejo} → ${nuevo}`);
				break;
		}
	}
	if (muerteSorteo !== undefined) {
		// (con el nacimiento de la lista, si lo cambia)
		const r = azar(`${e.semilla ?? nombreDe(e)}|${e.nacimiento}|muerte`);
		let anio: number | null = null;
		for (let y = (j.retiro ?? nacNuevo + 30) + 1; y <= 2025; y++) {
			if (r() < 0.0001165111 * Math.exp(0.0761889274 * (y - nacNuevo))) {
				anio = y;
				break;
			}
		}
		o.muerte = anio;
		o.muerteSorteo = `el usuario, ${fechaTexto}: "?" (no se sabe); año sorteado con la cuenta de muertes del juego, después del retiro (${j.retiro}) y hasta 2025${anio === null ? ": sigue vivo" : ""}`;
		hechos.push(`muerte ${muerteSorteo} → ? (sorteada: ${anio ?? "sigue vivo"}, a los ${anio === null ? 2025 - nacNuevo + "+" : anio - nacNuevo} años)`);
	}
	if (Object.keys(o).length === 0) {
		delete DJ.jugadores[clave];
	}
	let claveFin = clave;
	if (nombreNuevo !== undefined || apellidoNuevo !== undefined) {
		const no = nombreNuevo ?? e.nombre;
		const ap = apellidoNuevo ?? e.apellido;
		claveFin = renombrar(e, clave, nacNuevo, no, ap);
		// Con el nacimiento cambiado en la misma línea, lo que ya pasó al nombre
		// nuevo también se busca por él (desde el 08/12/2026: Boyé y Morete
		// quedaban fuera del Salón de la Fama)
		const claveNac = `${norm(nombre!)}|${nac}`;
		if (nacCambiado.has(claveNac)) {
			nacCambiado.set(`${norm([no, ap].filter(Boolean).join(" "))}|${nac}`, nacCambiado.get(claveNac)!);
		}
		hechos.push(`nombre ${nombreDe(e)} → ${[no, ap].filter(Boolean).join(" ")} (historicos/nombres.json, "${e.homonimo ? `${e.anuario}#${e.homonimo}` : e.anuario}")`);
	}
	conPersonalidad(e, claveFin, nombre!, nac);
	resumen.push(`${nombre} (${nac})${clave !== nombre ? ` [clave: ${clave}]` : ""}: ${hechos.join("; ") || "solo nota"}`);
}

// Personalidad de los de las listas anteriores
for (const f of readdirSync(new URL("retirados/listas/", dir)).sort()) {
	if (archivoLista.endsWith(f)) {
		continue;
	}
	for (const l of readFileSync(new URL(`retirados/listas/${f}`, dir), "utf8").split("\n")) {
		const m = l.trim().match(/^RET (.+?) \((\d{4})\): /);
		if (!m) {
			continue;
		}
		const es = enTandas(m[1]!, Number(m[2]));
		if (es.length !== 1) {
			avisos.push(`${m[1]} (${m[2]}), de ${f}: ${es.length} en las tandas (personalidad sin revisar)`);
			continue;
		}
		const e = es[0];
		// Un homónimo separado después ("alFinal", desde el 08/12/2026) no existía
		// cuando se escribió la lista: la línea era del otro (Comas, José Luis
		// Rodríguez)
		if (e.alFinal) {
			continue;
		}
		// (desde el 07/12: si esta misma lista le cambió el nombre, la clave del
		// nombre nuevo; antes quedaba con la vieja y el control previo frenaba)
		const ren = NOMBRES.jugadores[(e.homonimo ?? 1) > 1 ? `${e.anuario}#${e.homonimo}` : e.anuario];
		const claveV = ren ? claveHistorico({ ...e, nombre: ren.nombre, apellido: ren.apellido }) : claveHistorico(e);
		// Con nombre corregido: la clave ya es la del nombre nuevo
		conPersonalidad(e, claveV, m[1]!, Number(m[2]));
	}
}

// Parientes anotados con el nombre de antes por una línea que va después del
// cambio de nombre (desde el 19/12/2026: Edgar Navarro Montoya anotaba a su
// hermano como "Carlos Fernando Navarro Montoya", que dos líneas antes pasó a
// "Carlos Navarro Montoya"); antes de los nacimientos, que también buscan el
// nombre nuevo
let parientesRenombrados = 0;
for (const o of Object.values(DJ.jugadores) as any[]) {
	for (const r of [...(o.parientes ?? []), ...(o.parientesQuitar ?? [])]) {
		const x = renombrados.find((y) => norm(y.viejo) === norm(r.nombre) && y.nacs.includes(r.nacimiento));
		if (x && x.viejo !== x.nuevo) {
			r.nombre = x.nuevo;
			parientesRenombrados += 1;
		}
	}
}
if (parientesRenombrados) {
	console.log(`Parientes anotados con el nombre de antes, pasados al nuevo: ${parientesRenombrados}`);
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
// puestos.json (va por nombre y nacimiento), lo mismo
for (const kk of Object.keys(PUESTOS.jugadores)) {
	const m = kk.match(/^(.*) \((\d{4})\)$/);
	const nuevo = m ? nacCambiado.get(`${norm(m[1]!)}|${m[2]}`) : undefined;
	if (nuevo !== undefined) {
		PUESTOS.jugadores[`${m![1]} (${nuevo})`] = PUESTOS.jugadores[kk];
		delete PUESTOS.jugadores[kk];
		puestosCambiados = true;
	}
}
// El Salón de la Fama, lo mismo
for (const m of SALON.miembros) {
	const nuevo = nacCambiado.get(`${norm(m.nombre)}|${m.nacimiento}`);
	if (nuevo !== undefined) {
		m.nacimiento = nuevo;
		salonCambiado = true;
	}
}
// Y los premios a mano con el nacimiento de antes (desde la v3.5.19: Colman y
// López, de la segunda lista, frenaron el armado)
for (const xs of Object.values(AMANO.temporadas) as any[][]) {
	for (const p of xs) {
		for (const g of p.ganadores) {
			const nuevo = g.nac !== undefined ? nacCambiado.get(`${norm(g.nombre)}|${g.nac}`) : undefined;
			if (nuevo !== undefined) {
				g.nac = nuevo;
				premiosRenombrados += 1;
			}
		}
	}
}
escribir(rutaDJ, DJ);
escribir(rutaJer, JER);
RESUELTAS.listas[nombreLista] = resueltasLista;
escribir(rutaResueltas, RESUELTAS);
if (nombresCambiados) {
	escribir(rutaNombres, NOMBRES);
}
if (salonCambiado) {
	writeFileSync(rutaSalon, `${JSON.stringify(SALON, null, "\t")}\n`);
}
if (premiosRenombrados) {
	writeFileSync(rutaAMano, `${JSON.stringify(AMANO, null, "\t")}\n`);
}
if (lugaresRenombrados) {
	// con la sangría de un espacio y sin salto final, como lo escribe premios-revision2.py
	writeFileSync(rutaLugares, JSON.stringify(LUGARES, null, 1));
	console.log(`Lugares 2 a 5 de los premios pasados al nombre nuevo: ${lugaresRenombrados}`);
}
if (lugares90Renombrados) {
	// como lo escribe premios-lugares-1990-1997.py
	writeFileSync(rutaLugares90, JSON.stringify(LUGARES90, null, 1));
	console.log(`Votaciones de 1990-1997 pasadas al nombre nuevo: ${lugares90Renombrados}`);
}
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
console.log(`\nPersonalidad al azar (${personalidades.length}):`);
for (const x of personalidades) {
	console.log(`- ${x}`);
}
if (nombresCambiados) {
	console.log(`\nNombres nuevos: ${premiosRenombrados} premios pasados al nombre nuevo. Hay que rehacer las tandas (historicos-tanda.py)`);
}
console.log(`\nAvisos (${avisos.length}):`);
for (const a of avisos) {
	console.log(`- ${a}`);
}
console.log(`\nNotas para resolver a mano (${notas.length}):`);
for (const n of notas) {
	console.log(`- ${n}`);
}
