// Control previo al armado (desde la v3.5.19; el usuario, 07/12/2026: "¿Por
// qué no creas herramientas para corregir esos errores? Porque ya aparecieron
// más de una vez en diferentes sesiones y terminan frenando todo"). Tarda unos
// segundos y mira, sin armar, lo que frenó los armados al final (9 minutos
// perdidos cada vez):
// - premios a mano: cada ganador es un solo histórico (nombre de la tanda,
//   nacimiento de hoy y club de esa temporada), como lo busca premios-a-mano.ts;
// - puestos por temporada: cada histórico y cada temporada suya están en
//   historicos/puestos-por-temporada.json;
// - parientes (desde-juego.json): cada uno es un solo retirado;
// - lo anotado (desde-juego.json, rasgos.json, puestos.json,
//   temporadas-usuario.json) llega a un jugador de las tandas: si no, se
//   perdería sin aviso (pasa cuando cambia un nombre o un nacimiento);
// - nada antes de 1931 (drafts y temporadas; desde el 07/12/2026);
// - Salón de la Fama (en pausa desde la v3.5.19): solo avisa.
// Uso: node tools/argentina/control-previo.ts (lo corre armar-v2.sh primero;
// si encuentra un problema, el armado no arranca).
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { carreraConUsuario, claveHistorico, nombreTanda } from "./historicos-usuario.ts";

const dir = new URL("../../data/argentina/", import.meta.url);
const leer = (ruta: string) => JSON.parse(readFileSync(new URL(ruta, dir), "utf8"));
const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();

const DJ: Record<string, any> = leer("historicos/desde-juego.json").jugadores;
const RASGOS: Record<string, any> = leer("historicos/rasgos.json").jugadores;
const PUESTOS: Record<string, any> = leer("historicos/puestos.json").jugadores;
const PPT: Record<string, any> = leer("historicos/puestos-por-temporada.json").jugadores;
const USUARIO: Record<string, any> = leer("historicos/temporadas-usuario.json").jugadores;
const LEYENDAS: any[] = leer("leyendas.json").jugadores;
// (PREMIOS_A_MANO=OTRO.json, como en premios-a-mano.ts)
const AMANO = process.env.PREMIOS_A_MANO ? JSON.parse(readFileSync(process.env.PREMIOS_A_MANO, "utf8")) : leer("premios/a-mano.json");
const SALON = leer("salon-de-la-fama/miembros.json");
const tandas: any[] = readdirSync(new URL("historicos/", dir))
	.filter((f) => /^tanda-\d+\.json$/.test(f))
	.flatMap((f) => leer(`historicos/${f}`).jugadores);

const errores: string[] = [];
const avisos: string[] = [];

// Cada histórico con su nombre y su nacimiento de hoy (como historicos.ts)
const nacDe = (e: any) => DJ[claveHistorico(e)]?.nacimiento ?? (e.pid !== undefined ? LEYENDAS.find((x) => x.pid === e.pid)?.nacimiento : undefined) ?? e.nacimiento;
const porNombre = new Map<string, any[]>();
for (const e of tandas) {
	const k = norm(nombreTanda(e));
	porNombre.set(k, [...(porNombre.get(k) ?? []), e]);
}
const clubesEn = (e: any, s: number) => carreraConUsuario(e).filter((f: any) => f.temporada === s && f.pj > 0).map((f: any) => f.club);

// Premios a mano (desde el 29/12/2026 también 2026, de los jugadores de hoy:
// no son de las tandas; esos los controla premios-a-mano.ts al armar)
for (const [s, xs] of Object.entries(AMANO.temporadas) as [string, any[]][]) {
	if (Number(s) >= 2026) {
		continue;
	}
	for (const p of xs) {
		for (const g of p.ganadores) {
			let es = porNombre.get(norm(g.nombre)) ?? [];
			if (g.nac) {
				es = es.filter((e) => nacDe(e) === g.nac);
			}
			if (es.length > 1 && g.club) {
				const ahi = es.filter((e) => clubesEn(e, Number(s)).includes(g.club));
				es = ahi.length ? ahi : es;
			}
			if (es.length > 1) {
				const jugaron = es.filter((e) => clubesEn(e, Number(s)).length > 0);
				es = jugaron.length ? jugaron : es;
			}
			if (es.length !== 1) {
				const todos = porNombre.get(norm(g.nombre)) ?? [];
				errores.push(
					`Premios ${s} ${p.premio}: ${g.nombre}${g.nac ? ` (${g.nac})` : ""}${g.club ? ` (${g.club})` : ""}: ${es.length === 0 ? "no está" : `hay ${es.length}`}${todos.length ? `; con ese nombre: ${todos.map((e) => `${nacDe(e)}`).join(", ")}` : ""}`,
				);
			}
		}
	}
}

// Puestos por temporada
// (desde la v3.8.0, las de El Gráfico llevan el suyo en la tanda, "posEG"; los
// de la tanda 6, "soloElGrafico", no están en el archivo de puestos)
for (const e of tandas) {
	if (e.soloElGrafico) {
		for (const t of e.temporadas) {
			if (!t.posEG) {
				errores.push(`Puestos por temporada: ${nombreTanda(e)} ${t.temporada}: sin el puesto de El Gráfico`);
			}
		}
		continue;
	}
	const pt = PPT[`${e.anuario}|${e.nacimiento}`];
	if (!pt) {
		errores.push(`Puestos por temporada: falta ${e.anuario}|${e.nacimiento} (${nombreTanda(e)}): correr puestos-temporada.py`);
		continue;
	}
	for (const t of e.temporadas) {
		if (!pt.temporadas[t.temporada] && !t.posEG) {
			errores.push(`Puestos por temporada: falta ${nombreTanda(e)} ${t.temporada}: correr puestos-temporada.py`);
		}
	}
}

// Lo anotado tiene que llegar a un jugador
const claves = new Set(tandas.map(claveHistorico));
// ...y a uno solo (14/12/2026: Alfredo Pérez de 1929 y de 1951 tenían la misma
// clave y la foto de uno le llegaba al otro; historicos-tanda.py los marca con
// "mismoNombre": si esto frena, rehacer las tandas)
{
	const vistas = new Map<string, any>();
	for (const e of tandas) {
		const k = claveHistorico(e);
		const otro = vistas.get(k);
		if (otro) {
			errores.push(`Dos históricos con la misma clave "${k}" (${otro.anuario} ${otro.nacimiento} y ${e.anuario} ${e.nacimiento}): lo anotado se les aplicaría a los dos; rehacer las tandas`);
		}
		vistas.set(k, e);
	}
}
for (const k of Object.keys(DJ)) {
	if (!claves.has(k)) {
		errores.push(`desde-juego.json: "${k}" no es ningún histórico de las tandas (¿cambió el nombre?)`);
	}
}
for (const k of Object.keys(RASGOS)) {
	if (!claves.has(k)) {
		errores.push(`rasgos.json: "${k}" no es ningún histórico de las tandas (¿cambió el nombre?)`);
	}
}
// (puestos.json va por nombre y nacimiento de hoy, como en historicos.ts)
const nombreYNac = new Set([...tandas.map((e) => `${nombreTanda(e)} (${nacDe(e)})`), ...tandas.map((e) => claveHistorico(e))]);
for (const k of Object.keys(PUESTOS)) {
	if (!nombreYNac.has(k)) {
		errores.push(`puestos.json: "${k}" no es ningún histórico de las tandas (¿cambió el nombre o el nacimiento?)`);
	}
}
const clavesUsuario = new Set(tandas.map((e) => `${e.anuario}|${e.nacimiento}`));
for (const k of Object.keys(USUARIO)) {
	if (!clavesUsuario.has(k)) {
		errores.push(`temporadas-usuario.json: "${k}" no es ningún histórico de las tandas`);
	}
}

// Jerarquía: por el nombre del anuario o, para un homónimo que no es el
// primero, "ANUARIO#N"
const JER: Record<string, any> = leer("historicos/jerarquia.json").jugadores;
const LEY_ANUARIO = new Set(LEYENDAS.map((x) => x.nombreAnuario).filter(Boolean));
const clavesJer = new Set(tandas.map((e) => ((e.homonimo ?? 1) > 1 ? `${e.anuario}#${e.homonimo}` : e.anuario)));
for (const k of Object.keys(JER)) {
	if (!clavesJer.has(k) && !LEY_ANUARIO.has(k)) {
		avisos.push(`jerarquia.json: "${k}" no es ningún histórico de las tandas`);
	}
}

// Análisis del OVR (desde el 11/12/2026): cada clave, un histórico de las
// tandas, y las tandas rehechas con lo último (si no, el armado usaría el
// análisis viejo)
const ANALISIS: Record<string, any> = leer("historicos/analisis-ovr.json").jugadores;
for (const k of Object.keys(ANALISIS)) {
	if (!clavesJer.has(k)) {
		errores.push(`analisis-ovr.json: "${k}" no es ningún histórico de las tandas (¿cambió el nombre del anuario o el homónimo?)`);
	}
}
let analisisViejo = 0;
for (const e of tandas) {
	const a = ANALISIS[(e.homonimo ?? 1) > 1 ? `${e.anuario}#${e.homonimo}` : e.anuario];
	for (const t of e.temporadas) {
		const esperado = a ? Math.round(((a.constante ?? 0) + (a.revision ?? 0) + (a.pases?.[t.temporada] ?? 0) + (a.temporadas?.[t.temporada] ?? 0)) * 10) / 10 : 0;
		if (Math.abs((t.analisis ?? 0) - esperado) > 0.051) {
			analisisViejo += 1;
		}
	}
}
if (analisisViejo > 0) {
	errores.push(`analisis-ovr.json cambió y las tandas no: ${analisisViejo} temporadas con otro análisis (rehacer las tandas)`);
}

// Parientes: cada uno, un solo histórico por nombre y nacimiento
for (const [k, o] of Object.entries(DJ)) {
	for (const r of [...(o.parientes ?? []), ...(o.parientesQuitar ?? [])]) {
		// Un pariente en actividad (desde el 19/12/2026, "equipo"): en el
		// plantel de su club
		// ("libre", desde el 24/12/2026: un jugador con "agenciaLibre" en
		// cualquier plantel, como Juan Bautista Cascini)
		if (r.equipo) {
			const rutas = r.equipo === "libre" ? readdirSync(new URL("planteles/", dir)).filter((f: string) => f.endsWith(".json")).map((f: string) => new URL(`planteles/${f}`, dir)) : [new URL(`planteles/${r.equipo}.json`, dir)];
			const jugadores = rutas.flatMap((ruta) => (existsSync(ruta) ? JSON.parse(readFileSync(ruta, "utf8")).jugadores ?? [] : []).filter((j: any) => r.equipo !== "libre" || j.agenciaLibre));
			const n = jugadores.filter((j: any) => norm([j.nombre, j.apellido].filter(Boolean).join(" ")) === norm(r.nombre)).length;
			if (n !== 1) {
				errores.push(`Parientes de ${k}: ${r.nombre} (${r.equipo}): ${n} en el plantel`);
			}
			continue;
		}
		const es = (porNombre.get(norm(r.nombre)) ?? []).filter((e) => r.nacimiento === undefined || nacDe(e) === r.nacimiento);
		if (es.length !== 1) {
			errores.push(`Parientes de ${k}: ${r.nombre} (${r.nacimiento}): ${es.length === 0 ? "no está" : `hay ${es.length}`}`);
		}
	}
}

// Nada antes de 1931, la primera temporada de la liga (el usuario, 07/12/2026:
// "no tiene que haber ningún jugador real ni nada por el estilo que esté
// fuera del rango 1931–2026"): ni drafts ni temporadas
for (const [k, o] of Object.entries(DJ)) {
	if (o.draftAnio !== undefined && o.draftAnio !== null && o.draftAnio < 1931) {
		errores.push(`desde-juego.json: ${k}, draft ${o.draftAnio} (antes de 1931)`);
	}
}
for (const e of tandas) {
	if (e.draft?.anio < 1931 || e.temporadas.some((t: any) => t.temporada < 1931)) {
		errores.push(`Tandas: ${nombreTanda(e)} tiene un draft o una temporada antes de 1931`);
	}
}

// Salón de la Fama (en pausa): solo aviso
const nombreNac = new Set(tandas.map((e) => `${norm(nombreTanda(e))}|${nacDe(e)}`));
for (const m of SALON.miembros) {
	if (!nombreNac.has(`${norm(m.nombre)}|${m.nacimiento}`) && (porNombre.get(norm(m.nombre)) ?? []).length > 0) {
		avisos.push(`Salón de la Fama: ${m.nombre} (${m.nacimiento}) no coincide con su nacimiento de hoy (${(porNombre.get(norm(m.nombre)) ?? []).map(nacDe).join(", ")})`);
	}
}

for (const a of avisos) {
	console.log(`Aviso: ${a}`);
}
if (errores.length) {
	console.error(`Control previo: ${errores.length} problemas (el armado no arranca):\n${errores.map((x) => `- ${x}`).join("\n")}`);
	process.exit(1);
}
console.log(`Control previo: sin problemas (${tandas.length} históricos; premios, puestos por temporada, parientes y lo anotado)${avisos.length ? `; ${avisos.length} avisos` : ""}`);
