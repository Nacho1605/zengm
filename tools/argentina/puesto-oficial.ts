// Puesto oficial de los retirados (desde la v3.5.17). El usuario, 07/12/2026:
// "Corregir la posición oficial de los jugadores con más de una posición a lo
// largo de su carrera. El ejemplo de la imagen es Juan José López, que figura
// como 'main GF' a pesar de haber jugado quince temporadas como 'SG'. Esto
// sucede con una gran cantidad de jugadores."
//
// El juego no lee el puesto del jugador (p.pos): a un retirado le muestra el
// puesto de las temporadas que más EWA suman (processPlayersHallOfFame,
// "bestPos": suma el EWA de cada fila de estadísticas según el puesto de esa
// temporada y elige el mayor). En fútbol el EWA es casi siempre negativo, así
// que el puesto que más jugó suma más negativo y pierde. Acá, a cada retirado
// cuyo puesto de carrera (p.pos, el de historicos.ts) no gana esa cuenta, se le
// sube el EWA de las temporadas de ese puesto lo justo (lo que le falta más
// 0,1, repartido según los partidos de cada fila). El EWA no se usa en nada más
// del archivo (premios, GOAT, OVR, Salón de la Fama). Efectos que se ven: el
// equipo de sus colores en la ficha (el de más EWA) y la temporada "Peak" del
// resumen (la de más EWA) pueden cambiar.
//
// Si su puesto de carrera no es el de ninguna temporada (históricos de pocos
// partidos: el de la carrera salía del archivo de puestos, y en sus temporadas
// figura como segundo puesto), pasa a ser el de más partidos. A las leyendas
// de la base no se les cambia el puesto de carrera: si el suyo no figura en
// ninguna temporada, el juego muestra el de sus temporadas (se listan).
//
// Uso: node tools/argentina/puesto-oficial.ts ENTRADA.json SALIDA.json
import { readFileSync, readdirSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node puesto-oficial.ts ENTRADA.json SALIDA.json");
}
const L = JSON.parse(readFileSync(entrada, "utf8"));
const dir = new URL("../../data/argentina/", import.meta.url);

// Las leyendas de la base (pid en las tandas): su puesto de carrera es el suyo
const leyendas = new Set<number>();
for (const f of readdirSync(new URL("historicos/", dir)).filter((f) => /^tanda-\d+\.json$/.test(f))) {
	const t = JSON.parse(readFileSync(new URL(`historicos/${f}`, dir), "utf8"));
	for (const e of Array.isArray(t) ? t : t.jugadores) {
		if (e.pid !== undefined) {
			leyendas.add(e.pid);
		}
	}
}

const MARGEN = 0.1;
const r1 = (x: number) => Math.round(x * 10) / 10;
const nombre = (p: any) => `${p.firstName} ${p.lastName}`.trim();

// Lo mismo que el juego (processPlayersHallOfFame): puesto por temporada de
// los ratings (el último de cada temporada) y EWA por puesto de las filas con
// club
const cuenta = (p: any) => {
	const posTemp: Record<number, string> = {};
	for (const r of p.ratings) {
		if (r.pos !== undefined && r.season !== undefined) {
			posTemp[r.season] = r.pos;
		}
	}
	const ewa = new Map<string, number>();
	const pj = new Map<string, number>();
	for (const s of p.stats) {
		// (desde el 10/12/2026 hay filas de playoffs en 1931-1989: el juego no
		// las mira para el puesto, solo la temporada regular)
		if (s.tid < 0 || s.playoffs) {
			continue;
		}
		const pos = posTemp[s.season];
		if (pos === undefined) {
			continue;
		}
		ewa.set(pos, (ewa.get(pos) ?? 0) + s.ewa);
		pj.set(pos, (pj.get(pos) ?? 0) + s.gp);
	}
	// maxBy del juego: el primero con el mayor valor
	let elegido: string | undefined;
	let mejor = -Infinity;
	for (const [pos, v] of ewa) {
		if (v > mejor) {
			mejor = v;
			elegido = pos;
		}
	}
	return { posTemp, ewa, pj, elegido };
};

let revisados = 0;
let subidos = 0;
let cambiados = 0;
const leyendasSinPuesto: string[] = [];
const cambios: string[] = [];
const ejemplos: string[] = [];
let maxPorPartido = 0;
for (const p of L.players) {
	if (p.tid !== -3) {
		continue;
	}
	let { posTemp, ewa, pj, elegido } = cuenta(p);
	if (elegido === undefined) {
		continue;
	}
	revisados += 1;
	if (elegido === p.pos) {
		continue;
	}
	const antes = elegido;
	if (!ewa.has(p.pos)) {
		if (leyendas.has(p.pid)) {
			leyendasSinPuesto.push(`${nombre(p)} (${p.pos}; en sus temporadas: ${[...pj].map(([k, v]) => `${k} ${v} PJ`).join(", ")})`);
			continue;
		}
		const masPJ = [...pj].sort((a, b) => b[1] - a[1] || ewa.get(b[0])! - ewa.get(a[0])!)[0]![0];
		cambios.push(`${nombre(p)} (${p.born.year}): ${p.pos} → ${masPJ}`);
		p.pos = masPJ;
		cambiados += 1;
		if (masPJ === elegido) {
			continue;
		}
	}
	// Lo que le falta al puesto de carrera para ganar, repartido en sus filas
	// según los partidos
	const filas = p.stats.filter((s: any) => s.tid >= 0 && !s.playoffs && posTemp[s.season] === p.pos);
	const pjPos = filas.reduce((a: number, s: any) => a + s.gp, 0);
	const otro = Math.max(...[...ewa].filter(([k]) => k !== p.pos).map(([, v]) => v));
	let falta = otro - ewa.get(p.pos)! + MARGEN;
	const porPartido = pjPos > 0 ? falta / pjPos : 0;
	for (const s of filas) {
		s.ewa = r1(s.ewa + (pjPos > 0 ? porPartido * s.gp : falta / filas.length));
	}
	// Con el redondeo, controlar y, si hace falta, sumar 0,1 a la fila de más
	// partidos hasta que gane
	for (let i = 0; i < 1000; i++) {
		({ elegido } = cuenta(p));
		if (elegido === p.pos) {
			break;
		}
		const f = filas.reduce((a: any, s: any) => (s.gp > a.gp ? s : a));
		f.ewa = r1(f.ewa + 0.1);
	}
	if (cuenta(p).elegido !== p.pos) {
		throw new Error(`${nombre(p)}: no se pudo dejar su puesto de carrera (${p.pos})`);
	}
	maxPorPartido = Math.max(maxPorPartido, porPartido);
	subidos += 1;
	if (["Juan José López", "Roberto Perfumo", "Adolfo Pedernera", "Mario Alberto Kempes"].includes(nombre(p))) {
		ejemplos.push(`${nombre(p)} ${p.pos}: el juego mostraba ${antes}; +${porPartido.toFixed(3)} de EWA por partido en ${filas.length} temporadas`);
	}
}
console.log(
	`Puesto oficial: ${revisados} retirados con puesto por temporada; ${subidos} con el EWA de su puesto subido (máximo ${maxPorPartido.toFixed(3)} por partido); ${cambiados} con el puesto de carrera de más partidos`,
);
for (const e of ejemplos) {
	console.log(`  ${e}`);
}
console.log(`  Puesto de carrera cambiado (${cambios.length}): ${cambios.join("; ")}`);
console.log(`  Leyendas de la base con un puesto que no tiene ninguna de sus temporadas (${leyendasSinPuesto.length}; el juego muestra el de sus temporadas): ${leyendasSinPuesto.join("; ")}`);
writeFileSync(salida, JSON.stringify(L));
