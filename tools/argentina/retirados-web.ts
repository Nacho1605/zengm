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
// muerte, altura, peso, College, draft, personalidad, jerarquía, rasgos y,
// desde la v3.5.19, dorsal y parientes), tal como está en el archivo, y su carrera (OVR por temporada y clubes). PJ y goles:
// los reales (planillas de los anuarios o capturas de la carrera), si se
// conocen. Con ANTERIOR, el OVR que tenía cada uno en esa versión.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { cortoInterno, cortoVista } from "./premios-cortos.ts";
import { ULTIMA_HISTORICA } from "./ultima-temporada.ts";
import { carreraConUsuario, claveHistorico, usuarioDe } from "./historicos-usuario.ts";
import { DEFECTOS, FORMA_VIGENTE, RASGOS_AMBOS, RASGOS_ARQUERO } from "./ratings-futbol.ts";
import { nacidosHasta, sortearMuerte } from "./muertes.ts";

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
// En pausa desde la v3.6.10 (retirados/en-pausa.json; el usuario, 11/12/2026:
// "borralos (Guardándolos en alguna parte del repositorio para luego volver
// sobre ellos)"): las 30 leyendas de la base sin anuario y los 12 retirados de
// la planilla, fuera del archivo y de la página
const PAUSA = leer(new URL("retirados/en-pausa.json", dir)).jugadores;
const pidsPausa = new Set<number>(PAUSA.map((j: any) => j.pid));
const clavesPausa = new Set<string>(PAUSA.map((j: any) => `${norm(j.nombre)}|${j.nacimiento}`));
const enPausa = (e: any) => clavesPausa.has(`${norm(`${e.nombre} ${e.apellido}`)}|${e.nuevoNacimiento ?? e.nacimiento}`);
const leyendasVigentes = () => leer(new URL("leyendas.json", dir)).jugadores.filter((e: any) => !pidsPausa.has(e.pid));

// Origen de cada retirado y sus números reales
const origen = new Map<number, { o: string; pj: number | null; gol: number | null; cm: number | null }>();
// Índice de los retirados por nombre y año de nacimiento (desde la v3.5.0, con
// 9.700 retirados: buscarlos uno por uno era lento)
const indice = new Map<string, any[]>();
for (const p of L.players) {
	if (p.tid === -3) {
		const k = `${norm(`${p.firstName} ${p.lastName}`)}|${p.born.year}`;
		indice.set(k, [...(indice.get(k) ?? []), p]);
	}
}
const buscar = (n: string, a: string, nac: number, primera?: number) => {
	let ps = indice.get(`${norm(`${n} ${a}`)}|${nac}`) ?? [];
	// (dos con el mismo nombre y nacimiento, desde el 24/12/2026: Jorge Alberto
	// Comas; los separa la primera temporada de la carrera)
	if (ps.length > 1 && primera !== undefined) {
		ps = ps.filter((x: any) => Math.min(...x.stats.map((r: any) => r.season)) === primera);
	}
	if (ps.length !== 1) {
		throw new Error(`${n} ${a} (${nac}): ${ps.length} retirados en el archivo`);
	}
	return ps[0];
};
const libres = leer(new URL("libres-2026.json", dir));
for (const e of (libres.jugadores ?? libres).filter((e: any) => e.retirado && !enPausa(e))) {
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
for (const e of leyendasVigentes()) {
	const p = L.players.find((x: any) => x.pid === e.pid);
	if (!p || p.tid !== -3 || p.firstName !== e.nombre || p.lastName !== e.apellido) {
		throw new Error(`Leyenda ${e.nombre} ${e.apellido} (pid ${e.pid}): no coincide con el archivo`);
	}
	origen.set(p.pid, { o: "base", pj: null, gol: null, cm: null });
}
const dirHist = new URL("historicos/", dir);
// Tanda de cada histórico (la 3, desde la v3.5.0: los 9.666 de las planillas)
const tandaDe = new Map<number, number>();
// Clave de cada histórico en desde-juego.json y rasgos.json (con homónimos,
// con el nacimiento de la tanda; desde la v3.5.18) y los homónimos que no
// llevan la jerarquía del nombre del anuario (el segundo y los que siguen)
const claveDe = new Map<number, string>();
// El nombre de antes de los que se renombraron (desde la v3.6.3, para que la
// página pase lo anotado con ese nombre al nuevo)
const semillaDe = new Map<number, string>();
const antesNombreDe = new Map<number, string>();
const NOMBRES_HIST = leer(new URL("nombres.json", dirHist)).jugadores as Record<string, { antes?: string }>;
const homonimoSinJer = new Map<number, string>();
// Los que se juntaron (historicos/unir.json, desde el 10/12/2026): el id que
// tenía en la página la forma que se fue pasa a ser un nombre de antes del
// jugador junto (lo anotado con él va al nuevo)
const juntadosDe = new Map<number, string[]>();
const ID_JUNTADO = new Map<string, string[]>();
for (const h of leer(new URL("unir.json", dirHist)).huecos ?? []) {
	if (h.idPagina) {
		ID_JUNTADO.set(h.unidoCon, [...(ID_JUNTADO.get(h.unidoCon) ?? []), h.idPagina]);
	}
}
const desdeJuegoHist = leer(new URL("desde-juego.json", dirHist)).jugadores;
// "ANUARIO#N" → pid (para retirados/resueltas.json: a quién se aplicó cada línea de las listas)
const pidDeAnuario = new Map<string, number>();
const muerteSorteoDe = new Set<number>();
for (const f of readdirSync(dirHist).filter((f) => /^tanda-\d+\.json$/.test(f)).sort()) {
	for (const e of leer(new URL(f, dirHist)).jugadores) {
		// Con las temporadas que agregó el usuario (desde la v3.5.18)
		const tot = carreraConUsuario(e).reduce((a: any, x: any) => ({ pj: a.pj + x.pj, gol: a.gol + x.goles }), { pj: 0, gol: 0 });
		const o = desdeJuegoHist[claveHistorico(e)] ?? {};
		const p = e.pid !== undefined ? L.players.find((x: any) => x.pid === e.pid) : buscar(e.nombre, e.apellido, o.nacimiento ?? e.nacimiento, Math.min(...e.carrera.map((f: any) => f.temporada)));
		const antes = origen.get(p.pid);
		origen.set(p.pid, { o: antes ? `${antes.o}+anuarios` : "anuarios", pj: tot.pj, gol: e.pos === "C" ? null : tot.gol, cm: o.altura ?? e.altura ?? null });
		tandaDe.set(p.pid, Number(f.match(/\d+/)![0]));
		pidDeAnuario.set(`${e.anuario}#${e.homonimo ?? 1}`, p.pid);
		claveDe.set(p.pid, claveHistorico(e));
		// Muerte sorteada por un "?" del usuario (desde el 10/12/2026): la página
		// deja el "?" (desde el 02/01/2027, a la vista; no queda pendiente)
		if (o.muerteSorteo) {
			muerteSorteoDe.add(p.pid);
		}
		// Muerte sorteada al armar (desde el 28/12/2026, cierre.ts: los de 100
		// años o más sin año de muerte): también "?" en la página
		if (!("muerte" in o) && p.born.year <= nacidosHasta(L.gameAttributes.season) && p.diedYear === sortearMuerte(`${p.firstName} ${p.lastName}`.trim(), p.born.year, p.retiredYear, L.gameAttributes.season - 1)) {
			muerteSorteoDe.add(p.pid);
		}
		if (e.semilla) {
			semillaDe.set(p.pid, e.semilla);
		}
		// (y el nombre inmediatamente anterior, de historicos/nombres.json: el
		// de un borrador que no llegó a ser versión)
		const ren = NOMBRES_HIST[(e.homonimo ?? 1) > 1 ? `${e.anuario}#${e.homonimo}` : e.anuario];
		if (ren?.antes) {
			antesNombreDe.set(p.pid, ren.antes);
		}
		if ((e.homonimo ?? 1) > 1) {
			homonimoSinJer.set(p.pid, `${e.anuario}#${e.homonimo}`);
		}
		// ("ANUARIO#N" si se juntó con el segundo de un homónimo: Vicente de la Mata II)
		const claveJunta = (e.homonimo ?? 1) > 1 ? `${e.anuario}#${e.homonimo}` : e.anuario;
		if (ID_JUNTADO.has(claveJunta)) {
			juntadosDe.set(p.pid, ID_JUNTADO.get(claveJunta)!);
		}
	}
}

// Jerarquía (historicos/jerarquia.json, por el nombre del anuario): lo que se
// suma a cada temporada de los históricos. La página la muestra y deja
// anotarla (pedido del usuario del 04/12/2026: "un apartado que permita
// agregar jerarquía a los jugadores").
const JER = leer(new URL("jerarquia.json", dirHist)).jugadores;
const anuarioDe = new Map<number, string>();
for (const e of leyendasVigentes()) {
	if (e.nombreAnuario) {
		anuarioDe.set(e.pid, e.nombreAnuario);
	}
}
for (const f of readdirSync(dirHist).filter((f) => /^tanda-\d+\.json$/.test(f)).sort()) {
	for (const e of leer(new URL(f, dirHist)).jugadores) {
		const p = e.pid !== undefined ? L.players.find((x: any) => x.pid === e.pid) : buscar(e.nombre, e.apellido, desdeJuegoHist[claveHistorico(e)]?.nacimiento ?? e.nacimiento, Math.min(...e.carrera.map((f: any) => f.temporada)));
		anuarioDe.set(p.pid, e.anuario);
	}
}

// Rasgos de cada uno, de donde los toma el armado
const rasgosHist = leer(new URL("rasgos.json", dirHist)).jugadores;
const LEYENDAS = leyendasVigentes();
const LIBRES_RET = (libres.jugadores ?? libres).filter((e: any) => e.retirado && !enPausa(e));
const rasgosDe = (p: any) => {
	const ley = LEYENDAS.find((x: any) => x.pid === p.pid);
	if (ley) {
		return ley.rasgos ?? [];
	}
	const lib = LIBRES_RET.find((e: any) => norm(`${e.nombre} ${e.apellido}`) === norm(`${p.firstName} ${p.lastName}`));
	if (lib) {
		return lib.rasgos ?? [];
	}
	return rasgosHist[claveDe.get(p.pid) ?? `${p.firstName} ${p.lastName}`] ?? [];
};

// OVR en la versión anterior: por nombre y año de nacimiento; si no está (le
// cambiaron el nacimiento), por el nombre solo, cuando no se repite (ni
// antes ni ahora)
const ovrAntes = new Map<string, number>();
const nombresAntes = new Map<string, number>();
for (const p of base?.players ?? []) {
	if (p.tid === -3) {
		const mejor = p.ratings.reduce((m: number, r: any) => Math.max(m, r.ovr), -Infinity);
		ovrAntes.set(`${norm(nombre(p))}|${p.born.year}`, mejor);
		ovrAntes.set(norm(nombre(p)), mejor);
		nombresAntes.set(norm(nombre(p)), (nombresAntes.get(norm(nombre(p))) ?? 0) + 1);
	}
}
// (desde la v3.6.3, si no aparece por el nombre, el de la versión anterior
// con el mismo pid, que no cambia: así el renombrado no figura como "nuevo")
const ovrAntesPid = new Map<number, number>();
const nombreAntesPid = new Map<number, string>();
for (const p of base?.players ?? []) {
	if (p.tid === -3) {
		ovrAntesPid.set(p.pid, p.ratings.reduce((m: number, r: any) => Math.max(m, r.ovr), -Infinity));
		nombreAntesPid.set(p.pid, norm(nombre(p)));
	}
}
// (desde el 24/12/2026, primero el mismo pid con el mismo nombre: dos Jorge
// Alberto Comas de 1960, el de GIM con el OVR del otro)
const antesDe = (p: any) =>
	(nombreAntesPid.get(p.pid) === norm(nombre(p)) ? ovrAntesPid.get(p.pid) : undefined) ??
	ovrAntes.get(`${norm(nombre(p))}|${p.born.year}`) ?? (nombresAntes.get(norm(nombre(p))) === 1 && veces.get(norm(nombre(p))) === 1 ? ovrAntes.get(norm(nombre(p))) : undefined) ?? ovrAntesPid.get(p.pid) ?? null;

// Premios de la gala de cada uno, con los años (desde la v3.5.17, para el
// filtro por premio; el usuario, 07/12: "un filtro por award, para que pueda
// editar en conjunto todos los MVP, todos los DPOY, etcétera"), con los
// nombres cortos de siempre (BDO, DPOY, TOTS-D...)
// (desde el 12/12/2026, con el nombre corto del juego: el BDO es "MVP")
// Los nombres de siempre (Golden Boot, TOTS-D...), salvo el Balón de Oro, que
// desde el 12/12/2026 se llama MVP también acá (como en el juego)
// (el ZPOY, desde el 30/12/2026, uno por zona: "ZPOY Metropolitano" y "ZPOY
// Federal", con las zonas de la historia de "confs")
const ZONAS: any[] = (() => {
	const h = L.gameAttributes.confs as any[];
	return Array.isArray(h) && h.length > 0 && "value" in h[0] ? h.at(-1).value : (h ?? []);
})();
const GALA: { k: string; nombre: string }[] = (L.gameAttributes.awards ?? []).flatMap((a: any) => {
	const k = cortoInterno(a.shortName);
	if (a.group === "conf") {
		return ZONAS.map((c: any) => ({ k: `${k} ${c.name}`, nombre: `${c.name} ${a.name}` }));
	}
	// (desde el 31/12/2026, también PMK y TOTS-R)
	return [{ k: cortoVista(k), nombre: a.name }];
});
const cortoDe = new Map(GALA.map((g) => [g.nombre, g.k]));
const zonaNombre = (cid: number) => ZONAS.find((c: any) => c.cid === cid)?.name;
const premiosDe = (p: any) => {
	const o: Record<string, number[]> = {};
	for (const a of p.awards ?? []) {
		// (sin los lugares 2 a 5 de las votaciones, desde el 12/12/2026: premios-lugares.ts)
		if (a.numTeams === undefined && (a.rank ?? 1) > 1) {
			continue;
		}
		// (desde el 21/12/2026, también el All-Star; el usuario: "agregues el
		// premio All-Star para que eventualmente pueda cargar todas las fichas
		// All-Stars y All-League (TOTS)")
		const k = a.type === "All-Star" ? "All-Star" : a.group?.type === "conf" ? cortoDe.get(`${zonaNombre(a.group.cid)} ${a.name}`) : a.name && cortoDe.get(a.name);
		if (k) {
			o[k] = [...(o[k] ?? []), a.season];
		}
	}
	return o;
};

// Para cargar ahora (01/01/2027; el usuario: "¿Se pueden agregar los 36
// jugadores sin nombre de pila a la ficha de premiados? Para hacer todo más
// rápido y junto"): los premiados sin foto (como fichas-premiados.py: todos los
// premios menos las Estrellas, los títulos y el Salón; sin los que solo tienen
// el TOTS-R) y los de la última temporada sin nombre de pila (un solo nombre o
// una inicial). { f: lo que falta, a: los años de sus premios o su temporada }
const SIN_CONTAR = ["All-Star", "Won Championship", "Inducted into the Hall of Fame"];
const paraCargar = (p: any) => {
	const gana = (p.awards ?? []).filter((x: any) => !SIN_CONTAR.includes(x.type ?? x.name) && x.season <= ULTIMA_HISTORICA && (x.numTeams !== undefined || (x.rank ?? 1) === 1));
	const foto = !p.imgURL && gana.some((x: any) => (x.type ?? x.name) !== "All-Rookie");
	const jugadas = (p.stats ?? []).filter((x: any) => !x.playoffs).map((x: any) => x.season);
	const nombrePila = jugadas.length > 0 && Math.max(...jugadas) === ULTIMA_HISTORICA && (!p.firstName || !p.lastName || /^\p{L}{1,2}\.$/u.test(p.firstName));
	return foto || nombrePila
		? { carg: { f: [...(foto ? ["foto"] : []), ...(nombrePila ? ["nombre"] : [])], a: [...new Set(foto ? gana.map((x: any) => x.season) : [ULTIMA_HISTORICA])].sort() } }
		: {};
};

// Los campos que se omiten cuando valen esto (la página los repone)
const VACIOS: Record<string, unknown> = { antes: null, muerte: null, foto: "", pers: [], r: [], jer: 0, jerEst: "", jerPor: "", anillos: 0, hof: false, hofAnio: null, prem: {}, college: "", pais: "", num: "", par: [] };
const jugadores: any[] = [];
const vistos = new Set<string>();
const retirados = L.players.filter((x: any) => x.tid === -3);
// La página identifica a cada uno por su nombre (lo que el usuario anota queda
// guardado con esa clave). Desde la v3.5.0 hay nombres repetidos (homónimos de
// las planillas, o un histórico con el nombre de otro retirado): a los de la
// tanda 3 con el nombre de otro se les suma el año de nacimiento; los de antes
// conservan su clave
const veces = new Map<string, number>();
for (const p of retirados) {
	veces.set(norm(nombre(p)), (veces.get(norm(nombre(p))) ?? 0) + 1);
}
// El id de cada uno en la página (desde la v3.5.19 se calcula antes, para los
// parientes)
const idDe = new Map<number, string>();
for (const p of retirados) {
	idDe.set(p.pid, veces.get(norm(nombre(p)))! > 1 && tandaDe.get(p.pid) === 3 ? `${nombre(p)} (${p.born.year})` : nombre(p));
}
// (dos con el mismo nombre y nacimiento, desde el 24/12/2026: Jorge Alberto
// Comas; el que no coincide con su clave de la tanda va con ella, "Jorge
// Alberto Comas (1958)", así el otro conserva su id y lo anotado)
{
	const usados = new Map<string, number[]>();
	for (const [pid, id] of idDe) {
		usados.set(norm(id), [...(usados.get(norm(id)) ?? []), pid]);
	}
	for (const pids of usados.values()) {
		for (const pid of pids.length > 1 ? pids : []) {
			const clave = claveDe.get(pid);
			if (clave && norm(clave) !== norm(idDe.get(pid)!)) {
				idDe.set(pid, clave);
			}
		}
	}
}
// Parientes (desde la v3.5.19; el usuario, 07/12: "un apartado para
// seleccionar parientes"): el juego solo tiene padre, hijo y hermano. Con el id
// de la página si el pariente es retirado; si no (un jugador en actividad),
// su nombre y "fuera"
const parientesDe = (p: any) =>
	(p.relatives ?? []).map((r: any) => (idDe.has(r.pid) ? { t: r.type, id: idDe.get(r.pid) } : { t: r.type, id: r.name, fuera: 1 }));
// Los ids que tenía cada uno antes (desde la v3.6.3; el usuario, 07/12: "Hay
// cosas acá que yo no escribí y otras que escribí que no están"): la página
// borraba lo anotado con un id que ya no existía, aunque se hubiera escrito
// después de mandar la lista. Ahora lo pasa al id nuevo: el de la versión
// anterior (por pid) y el nombre de antes de la tanda ("semilla")
const idsAntes = new Map<number, string[]>();
{
	const retAntes = (base?.players ?? []).filter((x: any) => x.tid === -3);
	const vecesAntes = new Map<string, number>();
	for (const p of retAntes) {
		vecesAntes.set(norm(nombre(p)), (vecesAntes.get(norm(nombre(p))) ?? 0) + 1);
	}
	for (const p of retAntes) {
		const idViejo = vecesAntes.get(norm(nombre(p)))! > 1 && tandaDe.get(p.pid) === 3 ? `${nombre(p)} (${p.born.year})` : nombre(p);
		idsAntes.set(p.pid, [idViejo]);
	}
}
// Ids que pasaron a otro jugador (desde el 08/12/2026: al separar a José Luis
// Rodríguez, "José Luis Rodríguez (1963)" era el de Deportivo Español y ahora es
// el de Atlético Santa Rosa): [id, id de hoy del que lo tenía]. La página pasa
// una sola vez lo anotado con ese id al que lo tenía
const reasignados: [string, string][] = [];
{
	const pidDeIdAntes = new Map<string, number>();
	for (const [pid, [idViejo]] of idsAntes) {
		pidDeIdAntes.set(idViejo!, pid);
	}
	for (const [pid, id] of idDe) {
		const antes = pidDeIdAntes.get(id);
		if (antes !== undefined && antes !== pid && idDe.has(antes)) {
			reasignados.push([id, idDe.get(antes)!]);
		}
	}
	for (const [id, a] of reasignados) {
		console.log(`Id que pasó a otro jugador: "${id}" (lo anotado con él va a "${a}")`);
	}
}
const antDe = (p: any, id: string) => {
	const xs = [...(idsAntes.get(p.pid) ?? []), ...(semillaDe.has(p.pid) ? [semillaDe.get(p.pid)!] : []), ...(antesNombreDe.has(p.pid) ? [antesNombreDe.get(p.pid)!] : []), ...(juntadosDe.get(p.pid) ?? [])];
	// (comparado tal cual: un cambio solo de tilde, Marcico → Márcico, también es
	// otro id para la página)
	return [...new Set(xs)].filter((x) => x !== id);
};
let conAnio = 0;
for (const p of retirados) {
	const o = origen.get(p.pid);
	if (!o) {
		throw new Error(`${nombre(p)} (pid ${p.pid}): retirado sin origen conocido`);
	}
	// (las leyendas de la tanda 4, desde la v3.5.16, ya estaban: conservan su clave)
	const id = idDe.get(p.pid)!;
	const repetido = id !== nombre(p);
	conAnio += repetido ? 1 : 0;
	if (vistos.has(norm(id))) {
		throw new Error(`${id}: dos retirados con el mismo nombre y año (la página los identifica por nombre)`);
	}
	vistos.add(norm(id));
	// Los históricos, el puesto de su carrera (desde la v3.5.8 cada temporada
	// tiene el suyo: el de la última no siempre es el que más jugó)
	const pos = (tandaDe.has(p.pid) && p.pos) || (p.ratings.at(-1).pos ?? p.pos);
	const club = new Map<number, string>();
	for (const s of p.stats ?? []) {
		if (!s.playoffs && s.gp > 0) {
			club.set(s.season, [club.get(s.season), abbrevDe.get(s.tid)].filter(Boolean).join("/"));
		}
	}
	const temporadas = p.ratings.map((r: any) => [r.season, r.ovr, club.get(r.season) ?? ""]);
	const mejor = temporadas.reduce((m: any, t: any) => (t[1] > m[1] ? t : m));
	const clubes = [...new Set((p.stats ?? []).filter((s: any) => !s.playoffs).map((s: any) => abbrevDe.get(s.tid)))];
	// La jerarquía va por el nombre del anuario; el homónimo (el segundo y los
	// que siguen) no la lleva (desde la v3.5.18, como historicos-tanda.py)
	// (desde la v3.5.19, el homónimo con la suya: "ANUARIO#N")
	const jerDe = homonimoSinJer.has(p.pid) ? JER[homonimoSinJer.get(p.pid)!] : JER[anuarioDe.get(p.pid) ?? ""];
	const j: any = {
		id,
		...(id === nombre(p) ? {} : { nom: nombre(p) }),
		...(antDe(p, id).length ? { ant: antDe(p, id) } : {}),
		...(anuarioDe.get(p.pid) && norm(anuarioDe.get(p.pid)!) !== norm(nombre(p)) ? { an: anuarioDe.get(p.pid) } : {}),
		n: p.firstName,
		a: p.lastName,
		o: o.o,
		pos,
		g: GRUPO[pos],
		ovr: mejor[1],
		ovrAnio: mejor[0],
		antes: antesDe(p),
		temporadas,
		nac: p.born.year,
		// (desde el 02/01/2027; el usuario: "En los RET que sorteaste de
		// fallecimiento, me gustaría que se mantenga con un ? en esta planilla,
		// debido a que es confuso tener que modificar fechas de fallecimiento que
		// parecen ya haber sido cargadas") el año sorteado queda en el archivo, y
		// la página muestra "?"
		muerte: muerteSorteoDe.has(p.pid) ? "?" : (p.diedYear ?? null),
		...(muerteSorteoDe.has(p.pid) ? { muerteSorteo: true } : {}),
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
		jer: jerDe?.jerarquia ?? 0,
		jerEst: jerDe ? (jerDe.estado ? "propuesta" : "aceptada") : "",
		jerPor: jerDe?.por ?? "",
		anillos: (p.awards ?? []).filter((a: any) => a.type === "Won Championship").length,
		hof: !!p.hof,
		hofAnio: (p.awards ?? []).find((a: any) => a.type === "Inducted into the Hall of Fame")?.season ?? null,
		prem: premiosDe(p),
		...paraCargar(p),
		// Dorsal (desde la v3.5.19): el que muestra el juego (el del jugador o,
		// si no tiene, el de su última temporada)
		num: (p.jerseyNumber ?? p.stats?.at(-1)?.jerseyNumber) || "",
		par: parientesDe(p),
	};
	// Desde la v3.5.0 (9.700 retirados), sin los campos vacíos: la página les
	// pone el valor de siempre al cargar
	for (const [k, vacio] of Object.entries(VACIOS)) {
		if (JSON.stringify(j[k]) === JSON.stringify(vacio)) {
			delete j[k];
		}
	}
	jugadores.push(j);
}
jugadores.sort((a, b) => b.ovr - a.ovr || a.a.localeCompare(b.a));
const equipos = L.teams
	.map((t: any) => ({ eq: t.abbrev, nombre: `${t.region} ${t.name}`.trim(), activo: !t.disabled }))
	.sort((a: any, b: any) => a.eq.localeCompare(b.eq));
// Lo que ya se aplicó de las listas del usuario (desde la v3.5.18): cada línea
// "RET Nombre (nacimiento): ...; nota: texto" de retirados/listas/*.txt, como
// [nombre, nota]. La página borra de lo anotado las notas que ya están acá y
// las anotaciones de un nombre que ya no existe (el que se corrigió: "Norberto
// Doroteo Méndez" → "Norberto Méndez"), así la lista del usuario queda limpia
// Desde el 10/12/2026 cada línea es [nombre, nota, año, lista, cambios]: el
// año que tenía en la lista, el archivo de la lista y los valores nuevos de
// cada campo ({"muerte": "1946", "foto": "https://..."}, con las etiquetas de
// la página). La página busca al jugador también por sus nombres de antes (la
// nota de "Agustín Enrique Irusta" quedaba porque ahora es "Agustín Irusta") y
// borra, una sola vez por lista, lo anotado que ya fue en una lista aunque el
// archivo tenga hoy otro valor porque después se corrigió (Soriano: muerte
// 1946 en la lista de los arqueros y 2011 en la del chat)
const ETIQUETAS = ["nombre", "apellido", "puesto", "dorsal", "jerarquía", "país", "nacimiento", "muerte", "altura", "peso", "college", "draft (club)", "draft (año)", "personalidad"];
// Desde el 10/12/2026, cada línea lleva al final el id de hoy del jugador al
// que se aplicó (retirados/resueltas.json, que escribe retirados-lista.ts): la
// página ya no lo adivina por nombre y año (la nota de Juan José López iba al
// de Banfield, que nació en 1948 como decía la lista). Si el jugador se juntó
// con otro (historicos/unir.json), el del jugador junto
const RESUELTAS = leer(new URL("retirados/resueltas.json", dir)).listas as Record<string, Record<string, string>>;
const UNIDO = new Map<string, string>();
for (const h of leer(new URL("unir.json", dirHist)).huecos ?? []) {
	if (h.unidoCon) {
		UNIDO.set(`${h.anuario}#${h.homonimo ?? 1}`, h.unidoCon.includes("#") ? h.unidoCon : `${h.unidoCon}#1`);
	}
}
const idResuelto = (lista: string, nombre: string, anio: string) => {
	const k = RESUELTAS[lista]?.[`${nombre} (${anio})`];
	const pid = k === undefined ? undefined : (pidDeAnuario.get(k) ?? pidDeAnuario.get(UNIDO.get(k) ?? ""));
	return pid === undefined ? null : (idDe.get(pid) ?? null);
};
const aplicadas: [string, string, number, string, Record<string, string>, string | null][] = [];
for (const f of readdirSync(new URL("retirados/listas/", dir)).filter((x) => x.endsWith(".txt")).sort()) {
	for (const linea of readFileSync(new URL(`retirados/listas/${f}`, dir), "utf8").split("\n")) {
		const m = linea.trim().match(/^RET (.+?) \((\d{4})\): (.*)$/);
		if (m) {
			const resto = m[3]!;
			const nota = resto.match(/(?:^|; )nota: (.*)$/);
			const cambios: Record<string, string> = {};
			const sinNota = nota ? resto.slice(0, nota.index) : resto;
			for (const parte of sinNota.split("; ").map((x) => x.trim())) {
				const flecha = parte.lastIndexOf(" → ");
				if (flecha < 0) continue;
				if (parte.startsWith("foto → ")) cambios.foto = parte.slice(7).trim();
				const etq = ETIQUETAS.find((e) => parte.startsWith(e + " "));
				if (etq) cambios[etq] = parte.slice(flecha + 3).trim();
			}
			aplicadas.push([m[1]!, nota ? nota[1]!.trim() : "", Number(m[2]), f.replace(/\.txt$/, ""), cambios, idResuelto(f.replace(/\.txt$/, ""), m[1]!, m[2]!)]);
		}
	}
}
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
		// (el All-Star, desde el 21/12/2026, antes de los equipos ideales)
		premios: [...GALA.filter((g) => !g.k.startsWith("TOTS")), { k: "All-Star", nombre: "All-Star" }, ...GALA.filter((g) => g.k.startsWith("TOTS"))]
			.map((g) => ({ ...g, n: jugadores.filter((j) => j.prem?.[g.k]).length }))
			.filter((g) => g.n > 0),
		aplicadas,
		...(reasignados.length ? { reasignados } : {}),
		jugadores,
	}),
);
const cuenta = (o: string) => jugadores.filter((j) => j.o.split("+").includes(o)).length;
console.log(
	`${jugadores.length} retirados: ${cuenta("anuarios")} de los anuarios, ${cuenta("base")} leyendas de la base, ${cuenta("planilla")} de la planilla de libres; ${conAnio} con el año de nacimiento en el nombre (nombre repetido)`,
);
