// Pasa la lista de la página de escudos por época a data/argentina/escudos/
// escudos.json (desde el 10/12/2026; primera lista del usuario: "Con esto,
// quiero que cargues una nueva versión/parche. (El resto de los períodos no
// modificados quedan exactamente igual que ahora)"). Uso:
//
//   node tools/argentina/escudos-lista.ts data/argentina/escudos/listas/FECHA.txt
//
// Cada línea: "ABR DESDE-HASTA: link" o "ABR DESDE-HASTA: link | chico: link"
// (HASTA vacío = hasta hoy: también cambia el escudo de hoy). Lo que no está
// en la lista queda como estaba. Un período nuevo manda sobre los años que
// pisa de uno ya cargado (el viejo se recorta, o sale si queda vacío). Dentro
// de una misma lista, dos períodos de un club que se pisan frenan todo. Los
// links sin los parámetros de rastreo (utm_...: no cambian la imagen; la
// auditoría los marca), con el escrito en "original".
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { basename } from "node:path";

const [rutaLista] = process.argv.slice(2);
if (!rutaLista) {
	throw new Error("Uso: node escudos-lista.ts LISTA.txt");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const rutaEscudos = new URL("escudos/escudos.json", dir);
const DESDE = 1931;
const HASTA = 2027; // 2027 desde la v3.10.1 (la temporada de hoy)
const lista = basename(rutaLista, ".txt");

type Periodo = {
	abr: string;
	desde: number;
	hasta: number | null;
	link: string;
	chico: string | null;
	original?: string;
	lista: string;
};

const abreviaturas = new Set(
	readFileSync(new URL("equipos.csv", dir), "utf8")
		.split(/\r?\n/)
		.slice(1)
		.filter(Boolean)
		.map((l) => l.split(",")[1]),
);
const limpiar = (u: string) =>
	u.replaceAll(/[&?]utm_[^&]*/g, "").replace(/^([^?]*)&/, "$1?");
const esLink = (u: string) => /^https?:\/\/\S+$/i.test(u);

const errores: string[] = [];
const nuevos: Periodo[] = [];
for (const [i, crudo] of readFileSync(rutaLista, "utf8").split(/\r?\n/).entries()) {
	const linea = crudo.trim();
	const m = linea.match(
		/^([A-Z0-9]{2,5})\s+(\d{4})\s*-\s*(\d{4})?\s*:\s*(\S+)(?:\s*\|\s*chico:\s*(\S+))?\s*$/,
	);
	if (!m) {
		if (/^[A-Z0-9]{2,5}\s+\d{4}/.test(linea)) {
			errores.push(`línea ${i + 1}: no se entiende "${linea}"`);
		}
		continue;
	}
	const [, abr, d, h, link, chico] = m;
	const desde = Number(d);
	const hasta = h ? Number(h) : null;
	const donde = `línea ${i + 1} (${abr} ${d}-${h ?? ""})`;
	if (!abreviaturas.has(abr)) errores.push(`${donde}: no hay club ${abr}`);
	if (desde < DESDE || desde > HASTA) errores.push(`${donde}: desde fuera de ${DESDE}-${HASTA}`);
	if (hasta !== null && (hasta < desde || hasta > HASTA)) {
		errores.push(`${donde}: hasta antes que desde o después de ${HASTA}`);
	}
	if (!esLink(link) || (chico && !esLink(chico))) errores.push(`${donde}: link que no empieza con http`);
	const p: Periodo = {
		abr,
		desde,
		hasta,
		link: limpiar(link),
		chico: chico ? limpiar(chico) : null,
		lista,
	};
	if (p.link !== link) p.original = link;
	nuevos.push(p);
}
const fin = (p: Periodo) => p.hasta ?? Number.POSITIVE_INFINITY;
const sePisan = (a: Periodo, b: Periodo) => a.desde <= fin(b) && b.desde <= fin(a);
for (const [i, a] of nuevos.entries()) {
	for (const b of nuevos.slice(i + 1)) {
		if (a.abr === b.abr && sePisan(a, b)) {
			errores.push(`${a.abr}: ${a.desde}-${a.hasta ?? ""} y ${b.desde}-${b.hasta ?? ""} se pisan`);
		}
	}
}
if (!nuevos.length) errores.push("la lista no trae ningún período");
if (errores.length) {
	console.error(`Escudos: la lista tiene problemas, no se aplicó nada:\n  ${errores.join("\n  ")}`);
	process.exit(1);
}

let cargados: Periodo[] = existsSync(rutaEscudos)
	? JSON.parse(readFileSync(rutaEscudos, "utf8"))
	: [];
const recortes: string[] = [];
for (const p of nuevos) {
	const quedan: Periodo[] = [];
	for (const v of cargados) {
		if (v.abr !== p.abr || !sePisan(v, p)) {
			quedan.push(v);
			continue;
		}
		const partes: Periodo[] = [];
		if (v.desde < p.desde) partes.push({ ...v, hasta: p.desde - 1 });
		if (p.hasta !== null && fin(v) > p.hasta) partes.push({ ...v, desde: p.hasta + 1 });
		recortes.push(
			`${v.abr} ${v.desde}-${v.hasta ?? ""} → ${partes.length ? partes.map((x) => `${x.desde}-${x.hasta ?? ""}`).join(" y ") : "sale"}`,
		);
		quedan.push(...partes);
	}
	cargados = [...quedan, p];
}
const orden = [...abreviaturas];
cargados.sort((a, b) => orden.indexOf(a.abr) - orden.indexOf(b.abr) || a.desde - b.desde);
writeFileSync(rutaEscudos, `${JSON.stringify(cargados, null, "\t")}\n`);

const limpios = nuevos.filter((p) => p.original).map((p) => `${p.abr} ${p.desde}`);
console.log(
	`Escudos: ${nuevos.length} períodos de ${new Set(nuevos.map((p) => p.abr)).size} clubes (${lista}); en total ${cargados.length}`,
);
if (recortes.length) console.log(`  recortados por la lista: ${recortes.join("; ")}`);
if (limpios.length) console.log(`  links sin los parámetros de rastreo (utm): ${limpios.join(", ")}`);
const abiertos = nuevos.filter((p) => p.hasta === null).map((p) => `${p.abr} ${p.desde}-`);
if (abiertos.length) console.log(`  hasta hoy (cambian también el escudo de hoy): ${abiertos.join(", ")}`);
