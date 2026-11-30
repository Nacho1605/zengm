// Trae a los archivos de datos los cambios que el usuario hizo dentro del juego
// (su liga exportada), para que no se pierdan al volver a armar el archivo.
// Uso:
//
//   node tools/argentina/desde-juego.ts LIGA_EXPORTADA.json [VERSION_BASE.json]
//
// VERSION_BASE: el archivo del repositorio sobre el que jugó el usuario. Si no
// se da, se usa el más reciente. Darlo siempre que haya una versión más nueva
// que la que usó el usuario: si no, los OVR cambiados después parecerían
// "ratings ajustados a mano" y volverían al valor viejo.
//
// - Planteles (data/argentina/planteles/*.json): fotos, OVR que cambió el
//   usuario (solo el OVR desde el 28/11; con RATINGS_A_MANO=si, los ratings
//   exactos en "ratings") y parientes nuevos (en "parientes", de un solo lado:
//   el cargador los une en los dos sentidos). Las camisetas que el juego les
//   pone a los que no tienen número no se guardan (desde el 30/11).
// - Equipos (data/argentina/equipos.csv): ciudad, apodo,
//   abreviatura, logos, colores, camiseta, población y estadio.
// Imprime todo lo que cambió. La configuración de la liga (gameAttributes) no
// la escribe: la muestra al final ("configuración"), para pasarla a mano a
// cargar-plantel.ts (el usuario la cambia en el juego: v2.30.8).

import { CAMPOS, escribirEquipos, leerEquipos } from "./equipos-csv.ts";
import { readdirSync, readFileSync, writeFileSync } from "node:fs";

const [exportada, versionBase] = process.argv.slice(2);
if (!exportada) {
	throw new Error(
		"Uso: node desde-juego.ts LIGA_EXPORTADA.json [VERSION_BASE.json]",
	);
}

const U = JSON.parse(readFileSync(exportada, "utf8"));
const dir = new URL("../../data/argentina/", import.meta.url);
const KEYS = [
	"stre",
	"spd",
	"jmp",
	"endu",
	"ins",
	"dnk",
	"ft",
	"fg",
	"tp",
	"oiq",
	"diq",
	"drb",
	"pss",
	"reb",
];
const limpiar = (u: string) =>
	u.replaceAll(/[&?]utm_[^&]*/g, "").replace(/^([^?]*)&/, "$1?");

// Los cambios se miden contra la versión que usó el usuario (por defecto, el
// archivo armado más reciente del repositorio)
const armados = readdirSync(dir)
	.filter((f) => /^BBGM_Argentina_2026_v\..*_futbol\.json$/.test(f))
	.sort((a, b) =>
		a.localeCompare(b, undefined, { numeric: true, sensitivity: "base" }),
	);
const rutaBase = versionBase ?? new URL(armados.at(-1)!, dir);
const base = JSON.parse(readFileSync(rutaBase, "utf8"));
const clave = (p: any) => `${p.firstName} ${p.lastName} ${p.born.year}`;
const enBase = new Map(base.players.map((p: any) => [clave(p), p]));

// ---------------------------------------------------------------- Planteles
const resumen: Record<string, string[]> = {
	fotos: [],
	camisetas: [],
	ratings: [],
	parientes: [],
	noEncontrados: [],
};
const planteles = readdirSync(new URL("planteles/", dir))
	.filter((archivo) => archivo.endsWith(".json"))
	.map((archivo) => {
		const ruta = new URL(`planteles/${archivo}`, dir);
		const texto = readFileSync(ruta, "utf8");
		return { ruta, texto, d: JSON.parse(texto), cambios: 0 };
	});
// Parientes ya anotados (en cualquiera de los dos lados), para no repetirlos
const norm = (s: string) =>
	s
		.normalize("NFD")
		.replace(/[\u0300-\u036f]/g, "")
		.toLowerCase();
const pares = new Set<string>();
const par = (a: string, b: string) => [norm(a), norm(b)].sort().join(" | ");
for (const { d } of planteles) {
	for (const j of d.jugadores) {
		for (const r of j.parientes ?? []) {
			pares.add(par(`${j.nombre} ${j.apellido}`, r.nombre));
		}
	}
}
for (const pl of planteles) {
	const { d } = pl;
	const team = U.teams.find((t: any) => t.abbrev === d.equipo);
	for (const j of d.jugadores) {
		const y = Number(j.nac.slice(-4));
		const p = U.players.find(
			(q: any) =>
				q.firstName === j.nombre &&
				q.lastName === j.apellido &&
				q.born.year === y &&
				(q.tid === team?.tid || (j.prospecto && q.tid === -2)),
		);
		if (!p) {
			resumen.noEncontrados!.push(`${j.nombre} ${j.apellido} (${d.equipo})`);
			continue;
		}
		if (p.imgURL && limpiar(p.imgURL) !== j.imgURL) {
			j.imgURL = limpiar(p.imgURL);
			resumen.fotos!.push(`${j.apellido} (${d.equipo})`);
			pl.cambios += 1;
		}
		// Camisetas: las que el juego les pone a los que no tienen número en
		// Transfermarkt NO se guardan (el usuario, 30/11): sin número en el
		// plantel, el juego les da uno al azar cada vez que se carga un archivo
		// nuevo. Solo se cuentan.
		if (!j.n && p.jerseyNumber && !j.prospecto) {
			resumen.camisetas!.push(`${j.apellido} #${p.jerseyNumber} (del juego, no se guarda)`);
		}
		const r = p.ratings.at(-1);
		const bp = enBase.get(clave(p)) as any;
		const b = bp?.ratings.at(-1);
		if (b && KEYS.some((k) => b[k] !== r[k])) {
			// Desde el 28/11 (el usuario: todos autogenerados; sus retoques de forma
			// en el juego no son decisiones firmes) se trae solo el OVR: el jugador
			// sigue con la forma del archivo. Si la forma que dejó parece querer
			// decir algo, se le propone un rasgo. RATINGS_A_MANO=si guarda los
			// ratings exactos, como antes (solo si el usuario lo pide)
			if (process.env.RATINGS_A_MANO === "si") {
				j.ratings = Object.fromEntries(KEYS.map((k) => [k, r[k]]));
				// Los ratings del juego ya traen el corrimiento de las secundarias
				// (forma 5): el cargador no tiene que sumarlo otra vez
				j.ratingsDelJuego = true;
			}
			const dif = KEYS.filter((k) => k !== "hgt").map((k) => r[k] - b[k]);
			const parejo = Math.max(...dif) - Math.min(...dif) <= 2;
			resumen.ratings!.push(`${j.nombre} ${j.apellido} ${j.ovr}→${r.ovr}${parejo ? "" : " (cambió la forma: ver si pide un rasgo)"}`);
			j.ovr = r.ovr;
			pl.cambios += 1;
		}
		// Parientes nuevos (los que el usuario agregó en el juego)
		for (const rel of p.relatives ?? []) {
			if ((bp?.relatives ?? []).some((x: any) => x.pid === rel.pid)) {
				continue;
			}
			const otro = U.players.find((q: any) => q.pid === rel.pid);
			const nombre = otro ? `${otro.firstName} ${otro.lastName}` : rel.name;
			const clavePar = par(`${j.nombre} ${j.apellido}`, nombre);
			if (pares.has(clavePar)) {
				continue;
			}
			pares.add(clavePar);
			j.parientes = [...(j.parientes ?? []), { tipo: rel.type, nombre }];
			resumen.parientes!.push(`${j.nombre} ${j.apellido} (${rel.type}) ${nombre}`);
			pl.cambios += 1;
		}
	}
}
for (const { ruta, texto, d, cambios } of planteles) {
	if (cambios > 0) {
		writeFileSync(
			ruta,
			JSON.stringify(d, null, "\t").replace(
				/"rasgos": \[\n\t+"aereo"\n\t+\]/g,
				'"rasgos": ["aereo"]',
			) + (texto.endsWith("\n") ? "\n" : ""),
		);
	}
}

// ---------------------------------------------------------------- Equipos
// Se escriben en data/argentina/equipos.csv (fuente única de los equipos)
const filasEquipos = leerEquipos();
const equipos: string[] = [];
for (const t of U.teams) {
	const o = base.teams.find((x: any) => x.tid === t.tid);
	const f = filasEquipos.find((x) => x.tid === String(t.tid));
	if (!o || !f) {
		continue;
	}
	for (const [campo, col, tipo] of CAMPOS) {
		const nuevo = campo.startsWith("img") ? limpiar(t[campo] ?? "") : t[campo];
		if (JSON.stringify(nuevo) !== JSON.stringify(o[campo])) {
			f[col] = nuevo === undefined ? "" : tipo === "colores" ? nuevo.join(" ") : String(nuevo);
			equipos.push(`${o.abbrev}.${campo}`);
		}
	}
}
if (equipos.length > 0) {
	escribirEquipos(filasEquipos);
}

console.log(`Comparado contra ${versionBase ?? armados.at(-1)}`);
for (const [k, v] of Object.entries(resumen)) {
	console.log(`${k}: ${v.length}${v.length ? ` — ${v.join(", ")}` : ""}`);
}
console.log(
	`equipos: ${equipos.length}${equipos.length ? ` — ${equipos.join(", ")}` : ""}`,
);

// ---------------------------------------------------------- Configuración
// Lo que el usuario cambió en la configuración de la liga: solo se muestra
const attrs = (L: any) =>
	Array.isArray(L.gameAttributes)
		? Object.fromEntries(L.gameAttributes.map((x: any) => [x.key, x.value]))
		: L.gameAttributes;
const gu = attrs(U);
const gb = attrs(base);
const config = [...new Set([...Object.keys(gu), ...Object.keys(gb)])]
	.filter((k) => JSON.stringify(gu[k]) !== JSON.stringify(gb[k]))
	.map((k) => `${k} ${JSON.stringify(gb[k])} → ${JSON.stringify(gu[k])}`.slice(0, 200));
console.log(
	`configuración (no se escribe; pasarla a cargar-plantel.ts): ${config.length}${config.length ? ` — ${config.join("; ")}` : ""}`,
);
