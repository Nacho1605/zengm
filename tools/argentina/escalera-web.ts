// Datos de la escalera por puesto que ve el usuario (página en
// data/argentina/escalera/, publicada como artifact). Uso:
//
//   node tools/argentina/escalera-web.ts ARCHIVO.json [BASE.json]
//
// ARCHIVO: la versión armada que se muestra (nombres y colores de los
// equipos). BASE: una versión anterior para la columna de cambio ("Δ"); si no
// se da, no hay cambio. Escribe data/argentina/escalera/escalera.json.
//
// Desde la v2.34.2, también los libres valorados (libres-2026.json), como el
// equipo "LIB"; desde el 02/12/2026, los retirados (equipo "RET"), para
// anotarles rasgos.
//
// Desde el 24/12/2026 (el usuario: "Se eliminarán los retirados, porque estos
// ya tienen su propio artefacto, 'retirados e históricos', y se permitirá
// editar a los jugadores actuales directamente desde el artefacto.
// Principalmente, para facilitar la carga de las imágenes"): sin RET (RET=si
// los vuelve a poner) y con la ficha de cada jugador (foto, camiseta,
// nacimiento, país, altura, peso, pie, College y debut), que la página deja
// editar; la lista la aplica aplicar-listas.ts.
//
// Los que jugaron en dos clubes en 2026: si el club anterior está en
// salidas-2026.json (mismo nombre y edad ±1, otro club), se suman sus números
// y se guarda el detalle ("otros").

import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { DEFECTOS, FORMA_VIGENTE, RASGOS_AMBOS, RASGOS_ARQUERO } from "./ratings-futbol.ts";
import { carreraConUsuario, claveHistorico } from "./historicos-usuario.ts";

const [archivo, baseArchivo] = process.argv.slice(2);
if (!archivo) {
	throw new Error("Uso: node escalera-web.ts ARCHIVO.json [BASE.json]");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const leer = (ruta: string | URL) => JSON.parse(readFileSync(ruta, "utf8"));
const L = leer(archivo);
const base = baseArchivo ? leer(baseArchivo) : null;
const version = (archivo.match(/v\.([\d.]+)_futbol/) ?? [])[1] ?? "";
const versionBase = baseArchivo ? ((baseArchivo.match(/v\.([\d.]+)_futbol/) ?? [])[1] ?? "") : "";
const tablas = leer(new URL("tablas-2026.json", dir));
const rank = Object.fromEntries(tablas.anual.map((r: any) => [r.equipo, r]));
const salidas = leer(new URL("salidas-2026.json", dir)).jugadores;
const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();
const G: Record<string, string> = {
	Portero: "ARQ",
	"Defensa central": "CEN",
	"Lateral izquierdo": "LAT",
	"Lateral derecho": "LAT",
	Pivote: "MED",
	Mediocentro: "MED",
	"Interior derecho": "MED",
	"Interior izquierdo": "MED",
	"Mediocentro ofensivo": "OFE",
	Mediapunta: "OFE",
	"Extremo izquierdo": "OFE",
	"Extremo derecho": "OFE",
	"Delantero centro": "DEL",
	"Segundo delantero": "DEL",
};

// OVR de la versión base, por nombre y año de nacimiento
const ovrBase = new Map<string, number>();
for (const p of base?.players ?? []) {
	if (p.tid >= -2) {
		ovrBase.set(`${norm(p.firstName)}|${norm(p.lastName)}|${p.born.year}`, p.ratings.at(-1).ovr);
	}
}

// Jugadores del archivo (activos y prospectos), por nombre y año: la ficha
// muestra lo que tiene el archivo (foto, College, peso)
const delArchivo = new Map<string, any[]>();
for (const p of L.players) {
	if (p.tid >= -2) {
		const k = `${norm(`${p.firstName} ${p.lastName}`)}|${p.born.year}`;
		delArchivo.set(k, [...(delArchivo.get(k) ?? []), p]);
	}
}
const abrevTid = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
const archivoDe = (nombre: string, anio: number, tids: number[]) => {
	const ps = (delArchivo.get(`${norm(nombre)}|${anio}`) ?? []).filter((p) => tids.includes(p.tid));
	return ps.length === 1 ? ps[0] : null;
};
const kg = (p: any) => (p ? Math.round(p.weight / 2.2046) : null);

const jugadores: any[] = [];
const equipos: any[] = [];
const plantelDir = new URL("planteles/", dir);
for (const f of readdirSync(plantelDir).filter((f) => f.endsWith(".json")).sort()) {
	const p = leer(new URL(f, plantelDir));
	const eq = p.equipo;
	const t = L.teams.find((x: any) => x.abbrev === eq);
	// Sin fila en la tabla de 2026: los que subieron (GOD y MAD, desde el
	// 24/12/2026). Los que bajaron ("agenciaLibre": ALD y ERC) siguen con su
	// plantel, con sus jugadores libres
	const r = rank[eq] ?? null;
	const etiqueta = p.agenciaLibre ? "descendió" : r ? undefined : "ascendió";
	const maxMin = Math.max(...p.jugadores.map((j: any) => j.min ?? 0));
	const tieneEntro = p.jugadores.some((j: any) => j.entro !== undefined);
	const tieneAsist = p.jugadores.some((j: any) => j.asist !== undefined);
	for (const j of p.jugadores) {
		const y = Number(j.nac.split("/")[2]);
		const edad = 2026 - y;
		const fich = j.fichado ? j.fichado.split("/").map(Number) : null;
		const otros = salidas
			.filter(
				(s: any) =>
					s.club !== eq &&
					norm(`${s.nombre} ${s.apellido}`) === norm(`${j.nombre} ${j.apellido}`) &&
					Math.abs((s.edad ?? edad) - edad) <= 1 &&
					(s.pj ?? 0) > 0,
			)
			.map((s: any) => ({ club: s.club, pj: s.pj ?? 0, min: s.min ?? 0, gol: s.goles ?? 0, as: s.asist ?? null }));
		const pj = j.pj ?? 0;
		const min = j.min ?? 0;
		const gol = j.goles ?? 0;
		const as = tieneAsist ? (j.asist ?? 0) : null;
		const libre = !!(p.agenciaLibre || j.agenciaLibre);
		const pa = archivoDe(`${j.nombre} ${j.apellido}`, y, libre ? [-1] : [t.tid, -2]);
		jugadores.push({
			eq,
			...(libre ? { club: "libre" } : {}),
			// Ficha (la página la deja editar)
			foto: j.imgURL ?? pa?.imgURL ?? "",
			num: j.n ?? "",
			nac: j.nac,
			pais: j.pais ?? "",
			cm: Math.round(j.altura * 100),
			kg: j.peso ?? kg(pa),
			kgEst: j.peso == null,
			col: j.college ?? pa?.college ?? "",
			dEq: j.debut?.club ?? "",
			dAnio: j.debut?.anio ?? "",
			g: G[j.pos],
			pos: j.pos,
			n: j.nombre,
			a: j.apellido,
			ovr: j.ovr,
			antes: base ? (ovrBase.get(`${norm(j.nombre)}|${norm(j.apellido)}|${y}`) ?? null) : null,
			edad,
			// En el club (columnas propias) y en el año (con el otro club)
			pjClub: pj,
			minClub: min,
			pj: pj + otros.reduce((a: number, o: any) => a + o.pj, 0),
			tit: tieneEntro ? pj - (j.entro ?? 0) : null,
			min: min + otros.reduce((a: number, o: any) => a + o.min, 0),
			pct: maxMin ? Math.round((min / maxMin) * 100) : 0,
			gol: gol + otros.reduce((a: number, o: any) => a + o.gol, 0),
			as: as === null ? null : as + otros.reduce((a: number, o: any) => a + (o.as ?? 0), 0),
			otros,
			val: j.valor ?? null,
			sofa: j.sofascore ?? null,
			ppp: j.ppp ?? null,
			r: j.rasgos ?? [],
			medio: !!(fich && fich[2] === 2026 && fich[1] >= 7),
			les: j.lesion?.partidos ?? null,
			pros: !!j.prospecto,
			cap: !!j.capitan,
			mano: !!j.ratings,
			pie: j.pie ?? null,
			// Posiciones secundarias (Transfermarkt), si están cargadas
			sec: j.secundarias ?? [],
		});
	}
	const once = p.jugadores
		.filter((j: any) => !j.prospecto && !j.agenciaLibre)
		.map((j: any) => j.ovr)
		.sort((a: number, b: number) => b - a)
		.slice(0, 11);
	equipos.push({
		eq,
		nombre: `${t.region} ${t.name}`,
		colores: t.colors,
		pos: r?.pos ?? null,
		pts: r?.pts ?? null,
		gf: r?.gf ?? null,
		gc: r?.gc ?? null,
		...(etiqueta ? { etiqueta } : {}),
		once: Number((once.reduce((a: number, b: number) => a + b) / 11).toFixed(1)),
	});
}
equipos.sort((a, b) => b.once - a.once);

// Libres valorados (libres-2026.json, desde la v2.34.2, pedido del usuario):
// van como un equipo más, "LIB", con sus números de la planilla (o los del
// club que dejaron, en salidas-2026.json) y sus rasgos. El club donde juegan
// va en "club"; los de liga bianual llevan "bianual" (números de medio año)
const CODIGO: Record<string, [string, string]> = {
	C: ["ARQ", "Portero"],
	FC: ["CEN", "Defensa central"],
	PF: ["CEN", "Defensa central"],
	GF: ["LAT", "Lateral"],
	G: ["MED", "Pivote"],
	SG: ["MED", "Mediocentro"],
	PG: ["OFE", "Mediapunta"],
	SF: ["OFE", "Extremo"],
	F: ["DEL", "Delantero centro"],
};
const ovrBasePid = new Map<number, number>();
for (const p of base?.players ?? []) {
	ovrBasePid.set(p.pid, p.ratings.at(-1).ovr);
}
const libres = leer(new URL("libres-2026.json", dir)).jugadores;
const lib: any[] = [];
for (const e of libres) {
	if (e.fuera || e.retirado || e.firmo) {
		continue;
	}
	const nac = e.nuevoNacimiento ?? e.nacimiento;
	const ps = L.players.filter(
		(p: any) => p.tid === -1 && norm(`${p.firstName} ${p.lastName}`) === norm(`${e.nombre} ${e.apellido}`) && p.born.year === nac,
	);
	if (ps.length !== 1) {
		throw new Error(`Libre ${e.nombre} ${e.apellido} (${nac}): ${ps.length} en el archivo`);
	}
	const p = ps[0];
	const pl = e.planilla;
	const s = pl
		? null
		: salidas.find((x: any) => x.club === e.salida && norm(`${x.nombre} ${x.apellido}`) === norm(`${e.nombre} ${e.apellido}`));
	const puesto: string | undefined = pl?.puesto ?? s?.pos;
	const g = (puesto && G[puesto]) ?? CODIGO[e.pos]![0];
	const pj = pl ? (pl.pj ?? 0) : (s?.pj ?? 0);
	const min = pl ? (pl.min ?? 0) : (s?.min ?? 0);
	const entro = pl ? pl.entro : s?.entro;
	lib.push({
		eq: "LIB",
		foto: e.foto ?? p.imgURL ?? "",
		num: e.numero ?? "",
		nac: String(nac),
		pais: e.pais ?? p.born.loc ?? "",
		cm: e.altura ?? Math.round(p.hgt * 2.54),
		kg: kg(p),
		kgEst: true,
		col: p.college ?? "",
		dEq: p.draft?.tid >= 0 ? (abrevTid.get(p.draft.tid) ?? "") : "",
		dAnio: p.draft?.tid >= 0 ? p.draft.year : (e.draft?.anio ?? ""),
		g,
		pos: puesto ?? CODIGO[e.pos]![1],
		n: e.nombre,
		a: e.apellido,
		ovr: e.ovr,
		antes: base ? (ovrBasePid.get(p.pid) ?? null) : null,
		edad: 2026 - nac,
		pjClub: pj,
		minClub: min,
		pj,
		tit: entro == null ? null : pj - entro,
		min,
		pct: null,
		gol: pl ? (pl.goles ?? 0) : (s?.goles ?? 0),
		as: pl ? (pl.asist ?? null) : (s?.asist ?? null),
		otros: [],
		val: pl?.valor ?? null,
		sofa: pl?.sofa ?? null,
		ppp: s?.ppp ?? null,
		r: e.rasgos ?? [],
		medio: false,
		bianual: !!pl?.bianual,
		les: e.lesion?.partidos ?? null,
		pros: false,
		cap: !!e.capitan,
		mano: false,
		pie: e.pie ?? null,
		sec: e.secundarias ?? [],
		club: pl ? `${pl.club} · ${pl.pais}` : `dejó ${e.salida}`,
	});
}
jugadores.push(...lib);
const onceLib = lib.map((j) => j.ovr).sort((a, b) => b - a).slice(0, 11);
equipos.push({
	eq: "LIB",
	nombre: "Libres valorados",
	colores: ["#6b7280", "#d1d5db"],
	pos: null,
	pts: null,
	gf: null,
	gc: null,
	once: onceLib.length ? Number((onceLib.reduce((a, b) => a + b) / onceLib.length).toFixed(1)) : 0,
});
// Retirados (desde el 02/12/2026, fase 3, pedido del usuario: anotarles
// arquetipos y defectos): los de la planilla (libres-2026.json, "retirado")
// y las leyendas de la base (leyendas.json), como el equipo "RET". OVR: el
// mejor de su carrera en el archivo (las leyendas tienen una sola fila, la de
// la liga del usuario de 2023); edad: al retirarse; PJ, G y A: los de su
// carrera cargada (todas las competiciones), si la hay. Solo rasgos: el OVR
// de un retirado se ve con su carrera, no en la escalera.
// En pausa desde la v3.6.10 (retirados/en-pausa.json): las 30 leyendas de la
// base sin anuario y los 12 retirados de la planilla, fuera del archivo y de
// la escalera
const PAUSA = leer(new URL("retirados/en-pausa.json", dir)).jugadores;
const pidsPausa = new Set<number>(PAUSA.map((j: any) => j.pid));
const clavesPausa = new Set<string>(PAUSA.map((j: any) => `${norm(j.nombre)}|${j.nacimiento}`));
const leyendas = leer(new URL("leyendas.json", dir)).jugadores.filter((e: any) => !pidsPausa.has(e.pid));
const abbrevDe = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
const ret: any[] = [];
const agregarRetirado = (p: any, n: string, a: string, pos: string, rasgos: string[], carrera: string | null, totales?: { pj: number; gol: number }) => {
	if (p.tid !== -3) {
		throw new Error(`Retirado ${n} ${a}: no está retirado en el archivo (tid ${p.tid})`);
	}
	let pj: number | null = totales?.pj ?? null;
	let gol: number | null = totales && pos !== "C" ? totales.gol : null;
	let as: number | null = null;
	if (carrera) {
		const { filas } = leer(new URL(`carreras/${carrera}.json`, dir));
		pj = filas.reduce((s: number, f: any) => s + (f.pj ?? 0), 0);
		if (pos !== "C") {
			gol = filas.reduce((s: number, f: any) => s + (f.goles ?? 0), 0);
			as = filas.some((f: any) => "asistencias" in f) ? filas.reduce((s: number, f: any) => s + (f.asistencias ?? 0), 0) : null;
		}
	}
	const clubes = [...new Set((p.stats ?? []).map((s: any) => abbrevDe.get(s.tid)))];
	const debut = p.draft?.tid >= 0 ? abbrevDe.get(p.draft.tid) : null;
	const ovr = Math.max(...p.ratings.map((r: any) => r.ovr));
	ret.push({
		eq: "RET",
		g: CODIGO[pos]![0],
		pos: CODIGO[pos]![1],
		n,
		a,
		ovr,
		antes: ovr,
		edad: p.retiredYear - p.born.year,
		pjClub: pj,
		minClub: null,
		pj,
		tit: null,
		min: null,
		pct: null,
		gol,
		as,
		otros: [],
		val: null,
		sofa: null,
		ppp: null,
		r: rasgos,
		medio: false,
		les: null,
		pros: false,
		cap: false,
		mano: false,
		pie: null,
		sec: [],
		club: `retiro ${p.retiredYear}${clubes.length ? ` · ${clubes.join(", ")}` : debut ? ` · debutó en ${debut}` : ""}`,
		ret: true,
		hof: !!p.hof,
	});
};
for (const e of libres.filter((e: any) => e.retirado)) {
	const nac = e.nuevoNacimiento ?? e.nacimiento;
	if (clavesPausa.has(`${norm(`${e.nombre} ${e.apellido}`)}|${nac}`)) {
		continue;
	}
	const ps = L.players.filter(
		(p: any) => norm(`${p.firstName} ${p.lastName}`) === norm(`${e.nombre} ${e.apellido}`) && p.born.year === nac && p.tid === -3,
	);
	if (ps.length !== 1) {
		throw new Error(`Retirado ${e.nombre} ${e.apellido} (${nac}): ${ps.length} en el archivo`);
	}
	agregarRetirado(ps[0], e.nombre, e.apellido, e.pos, e.rasgos ?? [], e.carrera ?? null);
}
for (const e of leyendas) {
	const p = L.players.find((x: any) => x.pid === e.pid);
	if (!p || p.firstName !== e.nombre || p.lastName !== e.apellido) {
		throw new Error(`Leyenda ${e.nombre} ${e.apellido} (pid ${e.pid}): no coincide con el archivo`);
	}
	agregarRetirado(p, e.nombre, e.apellido, e.pos, e.rasgos ?? [], null);
}
// Desde la v3.3: los históricos de los anuarios (historicos/tanda-*.json; los
// que eran leyendas de la base ya están arriba), con sus partidos y goles de
// las planillas y sus rasgos de historicos/rasgos.json
const dirHist = new URL("historicos/", dir);
const rasgosHist = leer(new URL("rasgos.json", dirHist)).jugadores;
// Desde la v3.3.4: lo que el usuario corrigió en el juego (nacimiento y demás;
// historicos/desde-juego.json, por nombre) manda sobre la tanda
const desdeJuegoHist = leer(new URL("desde-juego.json", dirHist)).jugadores;
const puestosHist: Record<string, string> = leer(new URL("puestos.json", dirHist)).jugadores;
// La tanda 3 (los 9.666 de las planillas, v3.5.0) va solo a la página de
// retirados e históricos (pedido del usuario del 04/12/2026): en la escalera,
// RET sigue con los de antes (y las leyendas de la base de la tanda 4, desde
// la v3.5.16: ya estaban, se les suman sus partidos y goles)
for (const f of readdirSync(dirHist).filter((f) => /^tanda-[124]\.json$/.test(f)).sort()) {
	for (const e of leer(new URL(f, dirHist)).jugadores) {
		if (e.pid !== undefined) {
			// Leyenda de la base con su carrera de los anuarios: sus partidos y goles
			const r = ret.find((x) => x.n === e.nombre && x.a === e.apellido);
			// (con las temporadas que agregó el usuario, desde la v3.5.18)
			const tot = carreraConUsuario(e).reduce((a: any, x: any) => ({ pj: a.pj + x.pj, gol: a.gol + x.goles }), { pj: 0, gol: 0 });
			Object.assign(r, { pj: tot.pj, pjClub: tot.pj, ...(e.pos === "C" ? {} : { gol: tot.gol }) });
			continue;
		}
		const nac = desdeJuegoHist[claveHistorico(e)]?.nacimiento ?? e.nacimiento;
		const ps = L.players.filter((p: any) => p.firstName === e.nombre && p.lastName === e.apellido && p.born.year === nac && p.tid === -3);
		if (ps.length !== 1) {
			throw new Error(`Histórico ${e.nombre} ${e.apellido} (${nac}): ${ps.length} en el archivo`);
		}
		const tot = carreraConUsuario(e).reduce((a: any, x: any) => ({ pj: a.pj + x.pj, gol: a.gol + x.goles }), { pj: 0, gol: 0 });
		// Desde la v3.5.6, el puesto que corrigió el usuario (historicos/puestos.json);
		// desde la v3.5.8, el de su carrera en el archivo (historicos.ts: el que
		// más jugó según el archivo de puestos, o el del usuario)
		const pos = ps[0].pos ?? puestosHist[`${e.nombre} ${e.apellido} (${nac})`] ?? e.pos;
		agregarRetirado(ps[0], e.nombre, e.apellido, pos, rasgosHist[claveHistorico(e)] ?? [], null, tot);
	}
}
if (new Set(ret.map((j) => `${j.n}|${j.a}`)).size !== ret.length) {
	throw new Error("Dos retirados con el mismo nombre: la escalera no los distingue");
}
const conRet = process.env.RET === "si";
if (!conRet) ret.length = 0;
else jugadores.push(...ret);
const onceRet = ret.map((j) => j.ovr).sort((a, b) => b - a).slice(0, 11);
if (conRet) equipos.push({
	eq: "RET",
	nombre: "Retirados",
	colores: ["#78716c", "#e7e5e4"],
	pos: null,
	pts: null,
	gf: null,
	gc: null,
	once: Number((onceRet.reduce((a, b) => a + b) / onceRet.length).toFixed(1)),
});

const hoy = new Date();
const salida = new URL("escalera/escalera.json", dir);
writeFileSync(
	salida,
	JSON.stringify({
		version: version ? `v${version}` : "",
		versionBase: versionBase ? `v${versionBase}` : "",
		fecha: `${hoy.getDate()}/${hoy.getMonth() + 1}/${hoy.getFullYear()}`,
		equipos,
		jugadores,
		// Todos los clubes del archivo, para el debut de la ficha
		clubes: L.teams
			.map((t: any) => ({ eq: t.abbrev, nombre: `${t.region} ${t.name}` }))
			.sort((a: any, b: any) => a.eq.localeCompare(b.eq)),
		// Rasgos que se pueden elegir en la página (los de la forma vigente).
		// arquero: true solo arqueros, false solo jugadores de campo, sin dato
		// los dos; defecto: va en el grupo "Defectos"
		rasgos: Object.keys(FORMA_VIGENTE.rasgos)
			.filter((k) => k !== "pegador")
			.map((k) => ({
				k,
				arquero: RASGOS_ARQUERO.includes(k) ? true : RASGOS_AMBOS.includes(k) ? undefined : false,
				defecto: DEFECTOS.includes(k),
			})),
	}),
);
const dos = jugadores.filter((j) => j.otros.length);
console.log(
	`${jugadores.length - lib.length - ret.length} jugadores de ${equipos.length - (conRet ? 2 : 1)} equipos, ${lib.length} libres valorados (LIB) y ${ret.length} retirados (RET); con números en dos clubes: ${dos.length}`,
);
console.log(dos.map((j) => `${j.a} (${j.eq} + ${j.otros.map((o: any) => o.club).join(", ")})`).join(", "));
