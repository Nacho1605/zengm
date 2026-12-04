// Datos de la página de retirados e históricos del usuario (pedido del
// 04/12/2026: "solo será sobre jugadores retirados/históricos", con el
// formato de la escalera). Escribe data/argentina/retirados/retirados.json,
// que la página lee. Uso:
//
//   node tools/argentina/retirados-web.ts ARCHIVO.json [ANTERIOR.json]
//
// Todos los retirados del archivo (tid -3), ordenados en la página por el
// mejor OVR de su carrera: los históricos de los anuarios
// (historicos/tanda-*.json), las leyendas de la base (leyendas.json) y los
// retirados de la planilla de libres (libres-2026.json, "retirado"). De cada
// uno, lo que el usuario puede corregir (foto, puesto, país, nacimiento,
// muerte, altura, peso, College, draft, personalidad, jerarquía y rasgos), tal como
// está en el archivo, y su carrera (OVR por temporada y clubes). PJ y goles:
// los reales (planillas de los anuarios o capturas de la carrera), si se
// conocen. Con ANTERIOR, el OVR que tenía cada uno en esa versión.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { DEFECTOS, FORMA_VIGENTE, RASGOS_AMBOS, RASGOS_ARQUERO } from "./ratings-futbol.ts";

const [archivo, baseArchivo] = process.argv.slice(2);
if (!archivo) {
	throw new Error("Uso: node retirados-web.ts ARCHIVO.json [ANTERIOR.json]");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const leer = (ruta: string | URL) => JSON.parse(readFileSync(ruta, "utf8"));
const L = leer(archivo);
const base = baseArchivo ? leer(baseArchivo) : null;
const version = (archivo.match(/v\.([\d.]+)_futbol/) ?? [])[1] ?? "";
const versionBase = baseArchivo ? ((baseArchivo.match(/v\.([\d.]+)_futbol/) ?? [])[1] ?? "") : "";
const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
const GRUPO: Record<string, string> = { C: "ARQ", FC: "CEN", PF: "CEN", GF: "LAT", G: "MED", SG: "MED", PG: "OFE", SF: "OFE", F: "DEL" };
const abbrevDe = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
const nombre = (p: any) => (p.firstName ? `${p.firstName} ${p.lastName}`.trim() : p.lastName);

// Origen de cada retirado y sus números reales
const origen = new Map<number, { o: string; pj: number | null; gol: number | null; cm: number | null }>();
const buscar = (n: string, a: string, nac: number) => {
	const ps = L.players.filter((p: any) => p.tid === -3 && norm(`${p.firstName} ${p.lastName}`) === norm(`${n} ${a}`) && p.born.year === nac);
	if (ps.length !== 1) {
		throw new Error(`${n} ${a} (${nac}): ${ps.length} retirados en el archivo`);
	}
	return ps[0];
};
const libres = leer(new URL("libres-2026.json", dir));
for (const e of (libres.jugadores ?? libres).filter((e: any) => e.retirado)) {
	const p = buscar(e.nombre, e.apellido, e.nuevoNacimiento ?? e.nacimiento);
	let pj: number | null = null;
	let gol: number | null = null;
	if (e.carrera) {
		const { filas } = leer(new URL(`carreras/${e.carrera}.json`, dir));
		pj = filas.reduce((s: number, f: any) => s + (f.pj ?? 0), 0);
		gol = e.pos === "C" ? null : filas.reduce((s: number, f: any) => s + (f.goles ?? 0), 0);
	}
	origen.set(p.pid, { o: "planilla", pj, gol, cm: e.altura ?? null });
}
for (const e of leer(new URL("leyendas.json", dir)).jugadores) {
	const p = L.players.find((x: any) => x.pid === e.pid);
	if (!p || p.tid !== -3 || p.firstName !== e.nombre || p.lastName !== e.apellido) {
		throw new Error(`Leyenda ${e.nombre} ${e.apellido} (pid ${e.pid}): no coincide con el archivo`);
	}
	origen.set(p.pid, { o: "base", pj: null, gol: null, cm: null });
}
const dirHist = new URL("historicos/", dir);
const desdeJuegoHist = leer(new URL("desde-juego.json", dirHist)).jugadores;
for (const f of readdirSync(dirHist).filter((f) => /^tanda-\d+\.json$/.test(f)).sort()) {
	for (const e of leer(new URL(f, dirHist)).jugadores) {
		const tot = e.carrera.reduce((a: any, x: any) => ({ pj: a.pj + x.pj, gol: a.gol + x.goles }), { pj: 0, gol: 0 });
		const p = e.pid !== undefined ? L.players.find((x: any) => x.pid === e.pid) : buscar(e.nombre, e.apellido, desdeJuegoHist[`${e.nombre} ${e.apellido}`]?.nacimiento ?? e.nacimiento);
		const antes = origen.get(p.pid);
		origen.set(p.pid, { o: antes ? `${antes.o}+anuarios` : "anuarios", pj: tot.pj, gol: e.pos === "C" ? null : tot.gol, cm: e.altura ?? null });
	}
}

// Jerarquía (historicos/jerarquia.json, por el nombre del anuario): lo que se
// suma a cada temporada de los históricos. La página la muestra y deja
// anotarla (pedido del usuario del 04/12/2026: "un apartado que permita
// agregar jerarquía a los jugadores").
const JER = leer(new URL("jerarquia.json", dirHist)).jugadores;
const anuarioDe = new Map<number, string>();
for (const e of leer(new URL("leyendas.json", dir)).jugadores) {
	if (e.nombreAnuario) {
		anuarioDe.set(e.pid, e.nombreAnuario);
	}
}
for (const f of readdirSync(dirHist).filter((f) => /^tanda-\d+\.json$/.test(f)).sort()) {
	for (const e of leer(new URL(f, dirHist)).jugadores) {
		const p = e.pid !== undefined ? L.players.find((x: any) => x.pid === e.pid) : buscar(e.nombre, e.apellido, desdeJuegoHist[`${e.nombre} ${e.apellido}`]?.nacimiento ?? e.nacimiento);
		anuarioDe.set(p.pid, e.anuario);
	}
}

// Rasgos de cada uno, de donde los toma el armado
const rasgosHist = leer(new URL("rasgos.json", dirHist)).jugadores;
const rasgosDe = (p: any) => {
	const ley = leer(new URL("leyendas.json", dir)).jugadores.find((x: any) => x.pid === p.pid);
	if (ley) {
		return ley.rasgos ?? [];
	}
	const lib = (libres.jugadores ?? libres).find((e: any) => e.retirado && norm(`${e.nombre} ${e.apellido}`) === norm(`${p.firstName} ${p.lastName}`));
	if (lib) {
		return lib.rasgos ?? [];
	}
	return rasgosHist[`${p.firstName} ${p.lastName}`] ?? [];
};

const ovrAntes = new Map<string, number>();
for (const p of base?.players ?? []) {
	if (p.tid === -3) {
		ovrAntes.set(norm(nombre(p)), Math.max(...p.ratings.map((r: any) => r.ovr)));
	}
}

const jugadores: any[] = [];
const vistos = new Set<string>();
for (const p of L.players.filter((x: any) => x.tid === -3)) {
	const o = origen.get(p.pid);
	if (!o) {
		throw new Error(`${nombre(p)} (pid ${p.pid}): retirado sin origen conocido`);
	}
	const id = nombre(p);
	if (vistos.has(norm(id))) {
		throw new Error(`${id}: dos retirados con el mismo nombre (la página los identifica por nombre)`);
	}
	vistos.add(norm(id));
	const pos = p.ratings.at(-1).pos ?? p.pos;
	const club = new Map<number, string>();
	for (const s of p.stats ?? []) {
		if (!s.playoffs && s.gp > 0) {
			club.set(s.season, [club.get(s.season), abbrevDe.get(s.tid)].filter(Boolean).join("/"));
		}
	}
	const temporadas = p.ratings.map((r: any) => [r.season, r.ovr, club.get(r.season) ?? ""]);
	const mejor = temporadas.reduce((m: any, t: any) => (t[1] > m[1] ? t : m));
	const clubes = [...new Set((p.stats ?? []).filter((s: any) => !s.playoffs).map((s: any) => abbrevDe.get(s.tid)))];
	jugadores.push({
		id,
		n: p.firstName,
		a: p.lastName,
		o: o.o,
		pos,
		g: GRUPO[pos],
		ovr: mejor[1],
		ovrAnio: mejor[0],
		antes: ovrAntes.get(norm(id)) ?? null,
		temporadas,
		nac: p.born.year,
		muerte: p.diedYear ?? null,
		pais: p.born.loc ?? "",
		cm: o.cm ?? Math.round(p.hgt * 2.54),
		kg: p.weight ? Math.round(p.weight * 0.45359237) : null,
		college: p.college ?? "",
		draft: p.draft && p.draft.tid >= 0 ? { anio: p.draft.year, eq: abbrevDe.get(p.draft.tid) } : { anio: p.draft?.year ?? null, eq: "" },
		pers: p.moodTraits ?? [],
		foto: p.imgURL ?? "",
		r: rasgosDe(p),
		retiro: p.retiredYear,
		clubes,
		pj: o.pj,
		gol: o.gol,
		jer: JER[anuarioDe.get(p.pid) ?? ""]?.jerarquia ?? 0,
		jerEst: JER[anuarioDe.get(p.pid) ?? ""] ? (JER[anuarioDe.get(p.pid)!].estado ? "propuesta" : "aceptada") : "",
		jerPor: JER[anuarioDe.get(p.pid) ?? ""]?.por ?? "",
		anillos: (p.awards ?? []).filter((a: any) => a.type === "Won Championship").length,
		hof: !!p.hof,
	});
}
jugadores.sort((a, b) => b.ovr - a.ovr || a.a.localeCompare(b.a));
const equipos = L.teams
	.map((t: any) => ({ eq: t.abbrev, nombre: `${t.region} ${t.name}`.trim(), activo: !t.disabled }))
	.sort((a: any, b: any) => a.eq.localeCompare(b.eq));
const hoy = new Date();
writeFileSync(
	new URL("retirados/retirados.json", dir),
	JSON.stringify({
		version: `v${version}`,
		versionBase: versionBase ? `v${versionBase}` : "",
		fecha: `${hoy.getDate()}/${hoy.getMonth() + 1}/${hoy.getFullYear()}`,
		equipos,
		paises: [...new Set(L.players.map((p: any) => p.born?.loc).filter(Boolean))].sort(),
		rasgos: Object.keys(FORMA_VIGENTE.rasgos)
			.filter((k) => k !== "pegador")
			.map((k) => ({
				k,
				arquero: RASGOS_ARQUERO.includes(k) ? true : RASGOS_AMBOS.includes(k) ? undefined : false,
				defecto: DEFECTOS.includes(k),
			})),
		jugadores,
	}),
);
const cuenta = (o: string) => jugadores.filter((j) => j.o.split("+").includes(o)).length;
console.log(`${jugadores.length} retirados: ${cuenta("anuarios")} de los anuarios, ${cuenta("base")} leyendas de la base, ${cuenta("planilla")} de la planilla de libres`);
