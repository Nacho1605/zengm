// Camadas del draft al mínimo que pide el juego (desde la v2.32.7, pedido del
// usuario del 30/11/2026: quería camadas de 30, una por equipo). Uso (lo corre
// armar-v2.sh después de cargar-plantel.ts):
//
//   node tools/argentina/recortar-camadas.ts ENTRADA.json SALIDA.json
//
// El juego completa cada camada hasta round(2 × equipos activos × 7 / 6)
// juveniles (70 con 30 equipos), aunque el draft tenga una sola ronda: toma
// las 2 rondas de fábrica del básquet (draft/genPlayersWithoutSaving.ts). Si
// faltan, agrega jugadores de básquet al azar, sin las reglas del archivo. Por
// eso una camada no puede tener menos de 70.
//
// A una camada que tiene más (la de 2026, con los juveniles reales de los
// planteles), le saca los inventados más flojos hasta dejarla en 70. Los
// juveniles reales (los "prospecto" de los planteles) no se sacan nunca.

import { readdirSync, readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node recortar-camadas.ts ENTRADA.json SALIDA.json");
}

const dir = new URL("../../data/argentina/planteles/", import.meta.url);
const norm = (s: string) => s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
const reales = new Set<string>();
for (const f of readdirSync(dir).filter((x) => x.endsWith(".json"))) {
	const p = JSON.parse(readFileSync(new URL(f, dir), "utf8"));
	for (const j of p.jugadores) {
		if (j.prospecto) {
			reales.add(`${norm(`${j.nombre} ${j.apellido}`)}|${j.nac.slice(-4)}`);
		}
	}
}

const league = JSON.parse(readFileSync(entrada, "utf8"));
const activos = league.teams.filter((t: any) => !t.disabled).length;
const MINIMO = Math.round((2 * activos * 7) / 6);
const esReal = (p: any) => reales.has(`${norm(`${p.firstName} ${p.lastName}`)}|${p.born.year}`);

const porCamada = new Map<number, any[]>();
for (const p of league.players) {
	if (p.tid === -2) {
		const xs = porCamada.get(p.draft.year) ?? [];
		xs.push(p);
		porCamada.set(p.draft.year, xs);
	}
}

const fuera = new Set<any>();
let realesVistos = 0;
for (const [anio, xs] of [...porCamada].sort((a, b) => a[0] - b[0])) {
	const r = xs.filter(esReal).length;
	realesVistos += r;
	if (xs.length <= MINIMO) {
		continue;
	}
	// Los inventados, del más flojo al mejor (a igual OVR, el de pid más alto).
	// Desde el 29/12/2026 (11), con el OVR de antes de la suba del draft
	// (ovrSinSuba, de cargar-plantel.ts; lo borra paso-2027.ts, que también
	// recorta): la suba escalonada deja iguales a algunos que eran distintos
	const ovrDe = (p: any) => p.ovrSinSuba ?? p.ratings.at(-1).ovr;
	const inventados = xs
		.filter((p) => !esReal(p))
		.sort((a, b) => ovrDe(a) - ovrDe(b) || (b.pid ?? 1e9) - (a.pid ?? 1e9));
	const sobran = Math.min(xs.length - MINIMO, inventados.length);
	for (const p of inventados.slice(0, sobran)) {
		fuera.add(p);
	}
	console.log(`Camada ${anio}: ${xs.length} → ${xs.length - sobran} (${r} reales; salen ${sobran} inventados, OVR sin la suba ${inventados[0] ? ovrDe(inventados[0]) : "-"} a ${inventados[sobran - 1] ? ovrDe(inventados[sobran - 1]) : "-"})`);
}
if (realesVistos !== reales.size) {
	throw new Error(`Juveniles reales: ${reales.size} en los planteles, ${realesVistos} en las camadas`);
}

const pids = new Set([...fuera].map((p) => p.pid));
league.players = league.players.filter((p: any) => !fuera.has(p));
for (const p of league.players) {
	if (p.relatives?.some((r: any) => pids.has(r.pid))) {
		p.relatives = p.relatives.filter((r: any) => !pids.has(r.pid));
	}
}
console.log(`Camadas con al menos ${MINIMO} (el mínimo del juego); ${fuera.size} inventados fuera`);
writeFileSync(salida, JSON.stringify(league));
