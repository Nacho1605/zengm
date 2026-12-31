// Datos de la página de premios por temporada (desde la v3.5.2; pedido del
// usuario del 04/12/2026: "dime los Awards que tenemos disponibles para darle
// a cada jugador y qué tengo que decirte, temporada por temporada"). Escribe
// data/argentina/premios/premios.json, que la página lee. Uso:
//
//   node tools/argentina/premios-web.ts ARCHIVO.json
//
// De cada temporada anterior a 2026: campeón y subcampeón, si tuvo llave
// (1967-1985) o final, los jugadores que la jugaron (con PJ y goles reales de
// las planillas, si se conocen, y desde la v3.5.6 los pases de gol de
// 1932-1966 y el año de debut de cada jugador, para avisar en ROY y
// All-Rookie), los premios ya cargados (premios/a-mano.json)
// y los que traía la base hasta la v3.5.1 (premios/borrados-v3.5.1.json), como
// referencia. Más todos los jugadores del archivo (menos los prospectos del
// draft), para los que no tienen carrera cargada esa temporada.
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { cortoInterno, cortoJuego, cortoVista } from "./premios-cortos.ts";

const [archivo] = process.argv.slice(2);
if (!archivo) {
	throw new Error("Uso: node premios-web.ts ARCHIVO.json");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const leer = (ruta: string | URL) => JSON.parse(readFileSync(ruta, "utf8"));
const L = leer(archivo);
const version = (archivo.match(/v\.([\d.]+)_futbol/) ?? [])[1] ?? "";
const ga = Array.isArray(L.gameAttributes)
	? Object.fromEntries(L.gameAttributes.map((x: any) => [x.key, x.value]))
	: L.gameAttributes;
// Primera temporada sin premios a mano: 2027 (desde el 29/12/2026: 2026 ya
// está en la historia y el usuario mandó sus premios). Hasta el 29/12/2026
// salía del año de inicio de la liga (ga.startingSeason), que desde entonces
// es 1931 (cierre.ts)
const TEMPORADA: number = 2027;
const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();
const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const abbrevDe = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));

// Los premios de la gala que se pueden dar antes de 2027. El de cada zona
// (ZPOY), desde el 30/12/2026, uno por zona ("ZPOY Metropolitano", "ZPOY
// Federal"), en los años con dos zonas (desde 1967): hasta entonces no iba
const ES: Record<string, [string, string?]> = {
	BDO: ["El mejor jugador del año: el Balón de Oro (en el juego, MVP)"],
	"Golden Boot": ["El goleador"],
	"Playmaker Award": ["El mejor asistidor, el que más hizo jugar"],
	"Golden Glove": ["El mejor arquero"],
	DPOY: ["El mejor defensor (centrales, laterales y volantes de marca)"],
	ROY: ["La revelación: el mejor en su primera temporada (para el juego, el ROY)"],
	SUB: ["El mejor suplente o jugador de rotación (antes de 1950 no había cambios: el que jugaba cuando faltaba un titular)"],
	MIP: ["El que más mejoró contra el año anterior"],
	STR: ["El mejor delantero centro"],
	WNG: ["El mejor extremo o puntero"],
	N10: ["El mejor enganche o mediapunta"],
	MID: ["El mejor volante (central o mediocampista)"],
	FB: ["El mejor lateral"],
	CB: ["El mejor central"],
	// (LMVP, "La figura de la liguilla", hasta el 30/12/2026: el usuario, "Eliminaremos por completo el LMVP")
	FMVP: ["La figura de la final", "final"],
	"TOTS-D": ["Equipo ideal: los 5 de la defensa (centrales y laterales)"],
	"TOTS-M": ["Equipo ideal: los 5 del medio"],
	"TOTS-A": ["Equipo ideal: los 5 del ataque (extremos y delanteros)"],
	"All-Rookie": ["Las 5 revelaciones del año"],
};
// Las zonas de cada temporada (historia de "confs": desde 1967, Metropolitano
// y Federal)
const confsDe = (s: number): any[] => {
	const h = ga.confs as any[];
	if (!Array.isArray(h) || h.length === 0 || !("value" in h[0])) {
		return h ?? [];
	}
	let v = h[0].value;
	for (const x of h) {
		if (x.start === null || x.start <= s) {
			v = x.value;
		}
	}
	return v;
};
const ZONAS = confsDe(TEMPORADA - 1);
const premios = (ga.awards as any[]).flatMap((a) => {
	// Desde la v3.5.14 el archivo trae los nombres cortos del juego
	// (premios-cortos.ts); la página muestra esos
	const interno = cortoInterno(a.shortName);
	if (a.group === "conf") {
		return ZONAS.map((c: any) => ({
			k: `${cortoJuego(a.shortName)} ${c.name}`,
			n: `${c.name} ${a.name}`,
			es: `El mejor jugador de la zona ${c.name} (desde 1967; hasta 1966 había una sola zona). El MVP es siempre el de su zona`,
			cuando: "zonas",
			eq: 1,
		}));
	}
	if (a.group) {
		return [];
	}
	if (!ES[interno]) {
		throw new Error(`Premio ${a.shortName} sin descripción en premios-web.ts`);
	}
	// (v, desde el 31/12/2026: como se ve y como se copia, "PMK", "TOTS-R",
	// "TOTS-D"; k, el del juego, es la clave de lo que el usuario anotó)
	return [{ k: cortoJuego(a.shortName), v: cortoVista(a.shortName), n: a.name, es: ES[interno][0], cuando: ES[interno][1] ?? "", eq: a.numTeams ? 5 : 1 }];
});

// Temporadas
const campeones = leer(new URL("campeones.json", dir)).temporadas;
// Clubes de la llave de cada año (1967-1985, playoffs-historicos.json; desde
// el 14/12/2026 también 1931-1966 y 1986-2025, llaves-de-8-historicas.json;
// desde la v3.7.3.5, todas de 8: llaves-de-8-historicas.json manda)
const llaves = new Map<number, number>([
	...leer(new URL("playoffs-historicos.json", dir)).llaves.map((x: any) => [x.temporada, x.equipos.length]),
	...leer(new URL("llaves-de-8-historicas.json", dir)).llaves.map((x: any) => [x.temporada, x.equipos.length]),
]);
const finales = new Set(leer(new URL("finales-historicas.json", dir)).finales.map((x: any) => x.temporada));
const conPagina = new Set((L.awards ?? []).map((e: any) => e.season));

// Jugadores: todos menos los prospectos del draft. "id" = el nombre, o con el
// año de nacimiento si hay otro igual (así lo escribe la lista)
const jugs = L.players.filter((p: any) => p.tid !== -2);
const veces = new Map<string, number>();
for (const p of jugs) {
	veces.set(norm(nombreDe(p)), (veces.get(norm(nombreDe(p))) ?? 0) + 1);
}
const estadoDe = (p: any) => (p.tid === -3 ? "RET" : p.tid === -1 ? "LIB" : abbrevDe.get(p.tid));
const idx = new Map<number, number>();
const jug = jugs.map((p: any, i: number) => {
	idx.set(p.pid, i);
	const ult = p.ratings.at(-1);
	// Debut: su primera temporada con partidos en el archivo (null si no tiene)
	const debut = Math.min(...(p.stats ?? []).filter((r: any) => !r.playoffs && r.gp > 0).map((r: any) => r.season));
	return [nombreDe(p), p.born.year, veces.get(norm(nombreDe(p)))! > 1 ? 1 : 0, ult?.pos ?? "", estadoDe(p), Number.isFinite(debut) ? debut : null];
});

// PJ y goles reales: las carreras de las tandas de históricos (por nombre,
// temporada y club); pases de gol de 1932-1966 (desde la v3.5.6)
const PASES: Record<string, number> = leer(new URL("historicos/pases-de-gol-1932-1966.json", dir)).pases;
const reales = new Map<string, { pj: number; gol: number; arq: boolean; pas: number | null }>();
const dirHist = new URL("historicos/", dir);
for (const f of readdirSync(dirHist).filter((f) => /^tanda-\d+\.json$/.test(f)).sort()) {
	for (const e of leer(new URL(f, dirHist)).jugadores) {
		for (const c of e.carrera) {
			const k = `${norm(`${e.nombre} ${e.apellido}`)}|${c.temporada}|${c.club}`;
			const r = reales.get(k) ?? { pj: 0, gol: 0, arq: e.pos === "C", pas: c.temporada <= 1966 ? 0 : null };
			r.pj += c.pj;
			r.gol += c.goles;
			if (r.pas !== null) {
				r.pas += PASES[`${e.anuario}|${c.temporada}|${c.clubAnuario}`] ?? 0;
			}
			reales.set(k, r);
		}
	}
}

// Los que jugaron cada temporada (en el archivo)
const cand: Record<number, (number | string | null)[][]> = {};
for (const p of jugs) {
	const vistos = new Set<string>();
	for (const r of p.stats ?? []) {
		if (r.playoffs || !(r.gp > 0) || r.season >= TEMPORADA) {
			continue;
		}
		const eq = abbrevDe.get(r.tid)!;
		const k = `${r.season}|${eq}`;
		if (vistos.has(k)) {
			continue;
		}
		vistos.add(k);
		const re = reales.get(`${norm(nombreDe(p))}|${r.season}|${eq}`);
		// El puesto de esa temporada (desde la v3.5.8 los históricos tienen uno
		// por temporada; la página lo muestra en lugar del de la carrera)
		const posTemp = p.ratings.find((x: any) => x.season === r.season)?.pos ?? null;
		// (2026, los de hoy: sin carrera de las tandas; los partidos, los de
		// la Liga estimada del archivo, actuales-2026.ts)
		const pj = re?.pj ?? (r.season >= 2026 ? r.gp : null);
		(cand[r.season] ??= []).push([idx.get(p.pid)!, eq, pj, re && !re.arq ? re.gol : null, re ? re.pas : null, posTemp]);
	}
}

// Ya cargados y los de la base (referencia)
// Con los nombres cortos del juego (en a-mano.json van los de siempre)
const aMano = Object.fromEntries(
	Object.entries(leer(new URL("premios/a-mano.json", dir)).temporadas).map(([s, xs]: [string, any]) => [
		s,
		xs.map((x: any) => ({ ...x, premio: cortoJuego(x.premio) })),
	]),
);
const borrados = leer(new URL("premios/borrados-v3.5.1.json", dir));
const antes: Record<number, [string, string][]> = {};
const BASQUET = /^(All-Star|(First|Second|Third) Team All-(League|Defensive)|Most Valuable Player|Defensive Player of the Year|Rookie of the Year)$/;
const libresVistos = new Set<string>();
for (const e of borrados.jugadores) {
	for (const x of e.premios) {
		(antes[x.temporada] ??= []).push([e.nombre, x.premio]);
		if (!BASQUET.test(x.premio)) {
			libresVistos.add(x.premio);
		}
	}
}
for (const s of Object.keys(aMano)) {
	for (const x of aMano[s]) {
		if (!premios.some((p) => norm(p.k) === norm(x.premio) || norm(p.n) === norm(x.premio))) {
			libresVistos.add(x.premio);
		}
	}
}

const temporadas = [];
const primera = Math.min(...campeones.map((c: any) => c.temporada));
for (let s = primera; s < TEMPORADA; s += 1) {
	const c = campeones.find((x: any) => x.temporada === s);
	temporadas.push({
		s,
		camp: c?.campeon ?? "",
		sub: c?.subcampeon ?? [],
		// Desde el 14/12/2026, el número de clubes de la llave (0: sin llave);
		// toda llave termina en una final
		llave: llaves.get(s) ?? 0,
		final: finales.has(s) || llaves.has(s),
		pagina: conPagina.has(s),
		// (desde el 30/12/2026: con dos zonas, el ZPOY de cada una)
		zonas: confsDe(s).length >= 2,
	});
}
const equipos = L.teams
	.map((t: any) => ({ eq: t.abbrev, nombre: `${t.region} ${t.name}`.trim() }))
	.sort((a: any, b: any) => a.eq.localeCompare(b.eq));
const hoy = new Date();
writeFileSync(
	new URL("premios/premios.json", dir),
	JSON.stringify({
		version: `v${version}`,
		fecha: `${hoy.getDate()}/${hoy.getMonth() + 1}/${hoy.getFullYear()}`,
		premios,
		libres: [...libresVistos].sort((a, b) => a.localeCompare(b, "es")),
		equipos,
		temporadas,
		jug,
		cand,
		antes,
		hechos: aMano,
	}),
);
const filas = Object.values(cand).reduce((n, xs) => n + xs.length, 0);
console.log(
	`premios.json: ${premios.length} premios de la gala, ${temporadas.length} temporadas (${temporadas[0].s}-${temporadas.at(-1)!.s}), ${jug.length} jugadores, ${filas} filas de temporada, ${Object.keys(aMano).length} temporadas con premios a mano`,
);
