// Estrellas (All-Star) de las temporadas con premios a mano (1931-1989; desde
// el 08/12/2026). El usuario: "Vamos a darles All-Star a todos los BDO, FMVP,
// TOTS-A, TOTS-M, TOTS-D, Golden Boot, Golden Glove y Playmaker Award. (Salvo
// el 1948 FMVP que fue elegido por motivos especiales – ese no es All-Star)
// Luego, rellenaremos cada año con la fórmula tradicional hasta llegar al
// límite."
//
// - Cada temporada antes de la primera del juego (2026): los ganadores de esos
//   premios (los de premios-a-mano.ts, el paso anterior).
// - Hasta el límite del juego con una sola zona (antes de 2026 había una):
//   2 × allStarNum (36). Desde el 11/12/2026 (revisión que pidió el usuario),
//   por el OVR de la temporada, como dos planteles de 18: 4 arqueros, y
//   defensores, medios y atacantes en la proporción en que jugaron de
//   titulares ese año (los 11 con más titularidades de cada club: con la
//   2-3-5, más atacantes; con la 4-3-3, más defensores); los de los premios
//   ocupan el lugar de su línea y los 12 de más OVR del año entran siempre;
//   con un tercio de los partidos del año como mínimo; desempate por
//   titularidades. Hasta el 11/12/2026 (ESTRELLAS=cuenta
//   arma así), con la cuenta del juego (src/worker/core/allStar/create.ts):
//   2,5 × EWA + WS de la temporada, con todos sus clubes, y desempate por OVR.
// - El EWA es el de la carrera, sin el retoque de puesto-oficial.ts (solo
//   sirve para el puesto que muestra la ficha): por eso este paso va antes.
// - Veiga 1948 (el FMVP de la huelga) no era Estrella: ni por el premio ni por
//   la cuenta. Desde el 10/12/2026 el FMVP de 1948 es Cerviño (el usuario:
//   "considero necesario realizar un cambio en el FMVP de 1948") y no hay
//   excepciones: SIN_ESTRELLA queda vacío, por si vuelve a hacer falta.
//
// El juego guarda la Estrella como premio del jugador ({season, type:
// "All-Star"}): sale en la ficha y cuenta en el GOAT (allStar). Desde la
// v3.7.4, también los dos equipos de cada temporada, por capitanes (tienda
// "allStars", la que lee la página All-Star del juego; al final del archivo).
//
// Uso (lo corre armar-v2.sh): node tools/argentina/estrellas.ts ENTRADA.json SALIDA.json
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { cortoInterno } from "./premios-cortos.ts";
import { azar } from "./ratings-futbol.ts";

const [entrada, salida, informeArchivo] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node estrellas.ts ENTRADA.json SALIDA.json");
}
const L = JSON.parse(readFileSync(entrada, "utf8"));
const ga = Array.isArray(L.gameAttributes) ? Object.fromEntries(L.gameAttributes.map((x: any) => [x.key, x.value])) : L.gameAttributes;
// Primera temporada sin Estrellas a mano: 2027 (desde el 30/12/2026; el
// usuario: "Me acabo de dar cuenta de que 2026 no tiene All-Stars": 2026 ya
// está en la historia y el juego arranca en 2027). ESTRELLAS_2026=no arma sin
// las de 2026, como hasta la v3.11.8 (los premios a mano llegaban a 2026 desde
// el 29/12/2026, sin All-Star). Hasta el 29/12/2026 salía del año de inicio de
// la liga (ga.startingSeason), que desde entonces es 1931 (cierre.ts)
const TEMPORADA: number = process.env.ESTRELLAS_2026 === "no" ? 2026 : 2027;
const LIMITE = 2 * ga.allStarNum;
const PREMIOS = ["BDO", "FMVP", "TOTS-A", "TOTS-M", "TOTS-D", "Golden Boot", "Golden Glove", "Playmaker Award"];
// Premios que no dan la Estrella: temporada y premio
// Hasta el 10/12/2026: [{ temporada: 1948, premio: "FMVP", motivo: "la huelga de 1948: las últimas cinco fechas, con suplentes" }]
const SIN_ESTRELLA: { temporada: number; premio: string; motivo: string }[] = [];

const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const premioDe = (a: any) => (typeof a.shortName === "string" ? cortoInterno(a.shortName) : undefined);

if (L.players.some((p: any) => (p.awards ?? []).some((a: any) => a.type === "All-Star" && a.season < TEMPORADA))) {
	throw new Error("Ya hay Estrellas antes de la primera temporada del juego: este paso va después de premios-a-mano.ts, que las borra");
}

// Temporadas: las que tienen alguno de esos premios
const temporadas = [
	...new Set(
		L.players.flatMap((p: any) => (p.awards ?? []).filter((a: any) => a.season < TEMPORADA && PREMIOS.includes(premioDe(a)!)).map((a: any) => a.season as number)),
	),
].sort((a, b) => a - b);

// Desde el 11/12/2026 (el usuario: "Ahora es momento de que revises la
// asignación de All-Stars"): la cuenta del juego (2,5 × EWA + WS) no sirve
// para el fútbol: en la v3.6.9, de los 1.137 que entraban por la cuenta, 445
// estaban fuera de los 100 mejores OVR de su año (delanteros de OVR 50 por sus
// goles) y quedaban afuera figuras como Sastre 1931 o Moreno 1935; 2 de cada 3
// Estrellas eran atacantes. Ahora el resto entra por el OVR de esa temporada
// (el del análisis del 11/12), por línea. ESTRELLAS=cuenta arma con la cuenta
// del juego (como hasta la v3.6.9).
// Desde el 25/12/2026 (el usuario: "Para el All-Star, cambiamos el criterio.
// En la NBA, el All-Star se decide a mitad de la temporada regular, mientras
// que el All-NBA evalúa toda la campaña completa. Si un jugador explota
// después del parón, vuelve de una lesión o su equipo levanta en el tramo
// final, entra en el radar de fin de año"): sin Estrella por los premios de
// fin de año, y el OVR del año con lo que pasó en la primera mitad
// (historicos/primera-mitad.json, de primera-mitad.py): cuánto jugó de
// titular, sus goles (los arqueros, los goles que le hicieron a su club; de
// 1992 a 1998, también el promedio de El Gráfico) y cómo le iba a su club,
// contra la temporada entera; con partidos de la primera mitad como mínimo.
// ESTRELLAS=fin arma como hasta el 25/12/2026 (los de los premios y el resto
// por el OVR del año); ESTRELLAS=cuenta, como hasta el 11/12/2026.
const MODO = process.env.ESTRELLAS ?? "mitad";
const CUENTA_DEL_JUEGO = MODO === "cuenta";
const A_MITAD = MODO === "mitad";
const LINEA: Record<string, string> = { C: "ARQ", FC: "DEF", PF: "DEF", GF: "DEF", G: "MED", SG: "MED", PG: "ATA", SF: "ATA", F: "ATA" };
const LINEAS = ["ARQ", "DEF", "MED", "ATA"];
// Desde el 25/12/2026 (con la primera mitad), las líneas de cada época, como
// los equipos ideales: con la 2-3-5 (hasta 1961) los medios laterales (GF) son
// medios y el enganche (PG) es delantero; con la 4-2-4 (1962-1966) y después,
// el lateral es defensor y el enganche, medio. Hasta el 25/12/2026, las de hoy
// (LINEA) en todos los años: los centrohalves de los equipos ideales quedaban
// afuera por el cupo de su línea
const lineaDe = (pos: string | undefined, s: number) =>
	!A_MITAD
		? (LINEA[pos as string] ?? "ATA")
		: pos === "C"
			? "ARQ"
			: s <= 1961
				? ({ FC: "DEF", PF: "DEF", GF: "MED", G: "MED", SG: "MED" } as Record<string, string>)[pos as string] ?? "ATA"
				: ({ FC: "DEF", PF: "DEF", GF: "DEF", G: "MED", SG: "MED", PG: "MED" } as Record<string, string>)[pos as string] ?? "ATA";
const ARQUEROS = 4; // dos por plantel de 18
const FIGURAS = 12; // los de más OVR del año, siempre
let porFigura = 0;
type Fila = { p: any; gp: number; gs: number; ovr: number; pos: string; linea: string; porClub: Map<number, number>; puntaje?: number; ajuste?: number; minimo?: boolean; detalle?: string; club1?: number; seleccion?: number; sinSeleccion?: number; motivo?: string };
const deTemporada = new Map<number, Fila[]>();
for (const p of L.players) {
	const porTemporada = new Map<number, Fila>();
	for (const r of p.stats ?? []) {
		if (r.playoffs || !(r.gp > 0) || r.season >= TEMPORADA) {
			continue;
		}
		let x = porTemporada.get(r.season);
		if (!x) {
			const rt = (p.ratings ?? []).find((q: any) => q.season === r.season);
			x = { p, gp: 0, gs: 0, ovr: rt?.ovr ?? 0, pos: rt?.pos ?? p.pos, linea: lineaDe(rt?.pos, r.season), porClub: new Map() };
			porTemporada.set(r.season, x);
		}
		x.gp += r.gp;
		x.gs += r.gs ?? 0;
		x.porClub.set(r.tid, (x.porClub.get(r.tid) ?? 0) + (r.gs ?? 0));
	}
	for (const [s, x] of porTemporada) {
		deTemporada.set(s, [...(deTemporada.get(s) ?? []), x]);
	}
}
// La primera mitad de cada temporada (desde el 25/12/2026)
const PM = A_MITAD ? JSON.parse(readFileSync(new URL("../../data/argentina/historicos/primera-mitad.json", import.meta.url), "utf8")).temporadas : {};
const norm = (x: string) =>
	x
		.normalize("NFD")
		.replace(/[\u0300-\u036f]/g, "")
		.toLowerCase()
		.replace(/\s+/g, " ")
		.trim();
const tidDe = new Map<string, number>(L.teams.map((t: any) => [t.abbrev, t.tid]));
const abrevDe = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
const porNombre = new Map<string, any[]>();
for (const p of L.players) {
	const k = norm(nombreDe(p));
	porNombre.set(k, [...(porNombre.get(k) ?? []), p]);
}
const clamp = (x: number, a: number, b: number) => Math.max(a, Math.min(b, x));
const PESO_GOL: Record<string, number> = { F: 8, SF: 6, PG: 6, SG: 4, G: 3, GF: 2, FC: 2, PF: 2 };
let sinMitad = 0;
let conMitad = 0;
const conCorte = new Set<number>();
for (const [s, filas] of deTemporada) {
	const t = PM[String(s)];
	if (!A_MITAD || !t || !t.corte) {
		continue;
	}
	conCorte.add(s);
	const clubes = t.clubes as Record<string, Record<string, number>>;
	const deJugador = new Map<any, Record<string, number> & { c1: Map<string, number>; c: Map<string, number> }>();
	for (const j of t.jugadores ?? []) {
		const tid = tidDe.get(j.club);
		let ps = (porNombre.get(norm([j.nombre, j.apellido].filter(Boolean).join(" "))) ?? []).filter((p: any) =>
			(p.stats ?? []).some((r: any) => r.season === s && !r.playoffs && r.tid === tid),
		);
		if (ps.length > 1 && j.nacimiento) {
			const d = Math.min(...ps.map((p: any) => Math.abs((p.born?.year ?? 0) - j.nacimiento)));
			ps = ps.filter((p: any) => Math.abs((p.born?.year ?? 0) - j.nacimiento) === d);
		}
		if (ps.length !== 1) {
			continue;
		}
		const y = deJugador.get(ps[0]) ?? ({ pj: 0, pj1: 0, tit: 0, tit1: 0, goles: 0, goles1: 0, prom: 0, promN: 0, prom1: 0, prom1N: 0, c1: new Map(), c: new Map() } as any);
		for (const k of ["pj", "pj1", "tit", "tit1", "goles", "goles1"]) {
			y[k] += j[k] ?? 0;
		}
		if (j.prom) {
			y.prom += j.prom * j.pj;
			y.promN += j.pj;
		}
		if (j.prom1) {
			y.prom1 += j.prom1 * j.pj1;
			y.prom1N += j.pj1;
		}
		y.c1.set(j.club, (y.c1.get(j.club) ?? 0) + (j.pj1 ?? 0));
		y.c.set(j.club, (y.c.get(j.club) ?? 0) + (j.pj ?? 0));
		deJugador.set(ps[0], y);
	}
	const maxPj1 = Math.max(...Object.values(clubes).map((c) => c.pj1 ?? 0));
	const maxPj = Math.max(...filas.map((x) => x.gp));
	for (const x of filas) {
		const y = deJugador.get(x.p);
		// El club de la primera mitad (el de más partidos)
		const principal = (m: Map<string, number>) => [...m].sort((a, b) => b[1] - a[1])[0]?.[0];
		const clubAnio = abrevDe.get([...x.porClub].sort((a, b) => b[1] - a[1])[0]?.[0] ?? -1);
		const deClub = (c: string | undefined) => (c ? clubes[c] : undefined);
		const tasa = (c: Record<string, number> | undefined, k: string) => (c && c["pj" + k] ? ((c["g" + k] ?? 0) + 0.5 * (c["e" + k] ?? 0)) / c["pj" + k] : undefined);
		let part = 0;
		let forma = 0;
		let club = 0;
		let c1: string | undefined = clubAnio;
		if (t.jugadores && y) {
			conMitad += 1;
			c1 = principal(y.c1) ?? clubAnio;
			// (el club de la primera mitad, para el partido de las Estrellas: desde
			// el 29/12/2026, el que cambió de club a mitad de año juega con el que
			// tenía en el corte, no con el de más partidos del año)
			if ([...y.c1.values()].some((n) => n > 0)) {
				x.club1 = tidDe.get(principal(y.c1)!);
			}
			const g1 = [...y.c1].filter(([, n]) => n > 0).reduce((a, [c]) => a + (clubes[c]?.pj1 ?? 0), 0);
			const g = [...y.c].reduce((a, [c]) => a + (clubes[c]?.pj ?? 0), 0);
			x.minimo = y.pj1 >= Math.ceil(maxPj1 / 3);
			// (con las formaciones de los anuarios, las titularidades; con El Gráfico, los partidos)
			const conTit = s < 1990;
			if (g1 > 0 && g > 0) {
				part = clamp(6 * ((conTit ? y.tit1 : y.pj1) / g1 - (conTit ? y.tit : y.pj) / g), -3, 3);
			}
			if (x.linea === "ARQ") {
				const c = deClub(c1);
				if (c && c.pj1 && c.pj) {
					forma = clamp(4 * (c.gc / c.pj - c.gc1 / c.pj1), -3, 3);
				}
			} else if (y.pj1 > 0 && y.pj > 0) {
				forma = clamp((PESO_GOL[x.pos] ?? 3) * (y.goles1 / y.pj1 - y.goles / y.pj), -3, 3);
				if (y.prom1N > 0 && y.promN > 0) {
					forma += clamp(3 * (y.prom1 / y.prom1N - y.prom / y.promN), -2, 2);
				}
			}
		} else {
			// (sin el corte de los jugadores: 1991 y 1997, o el que no está en las planillas)
			sinMitad += t.jugadores ? 1 : 0;
			x.minimo = x.gp >= Math.ceil(maxPj / 3);
		}
		const t1 = tasa(deClub(c1), "1");
		const t0 = tasa(deClub(c1), "");
		if (t1 !== undefined && t0 !== undefined) {
			club = clamp(5 * (t1 - t0), -2, 2);
		}
		x.ajuste = clamp(part + forma + club, -6, 6);
		x.puntaje = x.ovr + x.ajuste;
		x.detalle = `titular ${part >= 0 ? "+" : ""}${part.toFixed(1)}, forma ${forma >= 0 ? "+" : ""}${forma.toFixed(1)}, club ${club >= 0 ? "+" : ""}${club.toFixed(1)}`;
	}
}
// 2026, el año de los de hoy (desde el 30/12/2026; el usuario: "Me acabo de
// dar cuenta de que 2026 no tiene All-Stars"), con la misma cuenta. La primera
// mitad es el Apertura; las capturas de los planteles suman el año entero, así
// que no hay goles ni titularidades por mitad. Lo que sí hay:
// - el club: cómo le fue en el Apertura contra el año (tablas-2026.json), ±2,
//   como en 1991 y 1997;
// - la forma: el equipo ideal del Apertura que mandó el usuario
//   (tablas-2026.json): titular +2, su Mejor Jugador +3, suplente +1. El del
//   Clausura no cuenta, ni a favor ni en contra: fue después del parón (con
//   él en contra, Montero, el arquero de los dos, quedaba afuera);
// - los partidos: el que llegó de afuera a mitad de año (fichado de julio en
//   adelante, sin partidos en 2026 en otro club de la liga) no jugó la primera
//   mitad y no entra; el resto, con un tercio de los partidos del año;
// - el club del partido: el que cambió de club en el año juega con el de la
//   primera mitad, el que dejó (salidas-2026.json), como en la historia.
const ACTUAL = 2026;
const deMitadActual: string[] = [];
const llegaronDespues: string[] = [];
if (A_MITAD && ACTUAL < TEMPORADA && deTemporada.has(ACTUAL)) {
	const leer = (r: string) => JSON.parse(readFileSync(new URL(`../../data/argentina/${r}`, import.meta.url), "utf8"));
	const T26 = leer("tablas-2026.json");
	const tasa = (r: any) => (r.g + 0.5 * r.e) / r.j;
	const ap = new Map<string, any>(Object.values(T26.apertura as Record<string, any[]>).flat().map((r: any) => [r.equipo, r]));
	const an = new Map<string, any>((T26.anual as any[]).map((r: any) => [r.equipo, r]));
	const clubAdj = (c: string | undefined) => (c && ap.has(c) && an.has(c) ? clamp(5 * (tasa(ap.get(c)) - tasa(an.get(c))), -2, 2) : 0);
	// (nombre normalizado → club de ese torneo)
	const xi = (xs: any[] | undefined) => (xs ?? []).map((x: any) => ({ n: norm(x.jugador), club: x.equipo as string, mvp: x.mvp === true }));
	const apTit = xi(T26.equipoIdealApertura?.titulares);
	const apSup = xi(T26.equipoIdealApertura?.suplentes);
	const salidas = leer("salidas-2026.json").jugadores as any[];
	const salio = new Map<string, any[]>();
	for (const j of salidas) {
		const k = norm([j.nombre, j.apellido].filter(Boolean).join(" "));
		salio.set(k, [...(salio.get(k) ?? []), j]);
	}
	const fichado = new Map<string, string>();
	const dirP = new URL("../../data/argentina/planteles/", import.meta.url);
	for (const f of readdirSync(dirP).filter((f) => f.endsWith(".json"))) {
		const d = JSON.parse(readFileSync(new URL(f, dirP), "utf8"));
		for (const j of d.jugadores ?? []) {
			if (j.fichado) {
				fichado.set(`${norm([j.nombre, j.apellido].filter(Boolean).join(" "))}|${d.equipo}`, j.fichado);
			}
		}
	}
	const filas = deTemporada.get(ACTUAL)!;
	const maxPj = Math.max(...filas.map((x) => x.gp));
	conCorte.add(ACTUAL);
	for (const x of filas) {
		const n = norm(nombreDe(x.p));
		const clubes = [...x.porClub.keys()].map((tid) => abrevDe.get(tid)!);
		// El club de la primera mitad: con dos clubes, el que dejó
		const dejo = (salio.get(n) ?? []).filter((j) => clubes.includes(j.club)).map((j) => j.club as string);
		const anio = abrevDe.get([...x.porClub].sort((a, b) => b[1] - a[1])[0]?.[0] ?? -1);
		// (el club que dejó, si el pase fue a mitad de año: fichado en julio o
		// después en el otro; si no, el de más partidos, Ascacíbar: 1 en EST y
		// 28 en BOC)
		const nuevo = clubes.find((c) => !dejo.includes(c));
		const fNuevo = nuevo ? fichado.get(`${n}|${nuevo}`) : undefined;
		const [, mesN, anN] = (fNuevo ?? "").split("/").map(Number);
		const c1 = clubes.length > 1 && dejo.length === 1 && anN === ACTUAL && mesN >= 7 ? dejo[0] : anio;
		// (con dos clubes, siempre: el del partido sale de acá y no del de más
		// partidos del año)
		if (clubes.length > 1) {
			x.club1 = tidDe.get(c1!);
		}
		// Llegó de afuera a mitad de año: fichado en julio o después en su club
		// (el único con partidos en 2026)
		const fecha = clubes.length === 1 ? fichado.get(`${n}|${clubes[0]}`) : undefined;
		const [, mes, an_] = (fecha ?? "").split("/").map(Number);
		const despues = fecha !== undefined && an_ === ACTUAL && mes >= 7 && !(salio.get(n) ?? []).some((j) => (j.pj ?? 0) > 0 && j.club !== clubes[0]);
		if (despues) {
			llegaronDespues.push(`${nombreDe(x.p)} (${clubes[0]}, ${fecha})`);
		}
		x.minimo = !despues && x.gp >= Math.ceil(maxPj / 3);
		const en = (xs: { n: string; club: string; mvp: boolean }[]) => xs.find((y) => y.n === n && (clubes.includes(y.club) || filas.filter((z) => norm(nombreDe(z.p)) === n).length === 1));
		const a = en(apTit);
		const forma = a ? (a.mvp ? 3 : 2) : en(apSup) ? 1 : 0;
		const club = clubAdj(c1);
		x.ajuste = clamp(forma + club, -6, 6);
		x.puntaje = x.ovr + x.ajuste;
		x.detalle = `forma ${forma >= 0 ? "+" : ""}${forma.toFixed(1)} (equipo ideal del Apertura), club ${club >= 0 ? "+" : ""}${club.toFixed(1)}${despues ? "; llegó a mitad de año" : ""}`;
		conMitad += 1;
		if (forma !== 0) {
			deMitadActual.push(`${nombreDe(x.p)} ${forma > 0 ? "+" : ""}${forma}`);
		}
	}
}
// La Selección y los clubes que solo jugaron el Nacional (desde el 02/01/2027
// (7); el usuario: "Ahora que tenemos los datos de todos los jugadores que
// jugaron en torneos para la Selección Argentina – ¿no debería modificar eso
// algunos All-Stars...? ¿no hace ruido un José Daniel Valencia con 41 partidos
// a lo largo de ocho temporadas en la Selección Nacional que solo tenga un
// All-Star en toda su carrera?", y después "Aplicar a las Estrellas"), hasta
// 2000 (2026 queda como estaba). Propuesta con los cambios año por año:
// data/argentina/premios/propuesta-estrellas-seleccion-2027-01-02.md.
// - El Nacional se jugaba en la segunda mitad del año: en 1967-1984, el club
//   que no llegó a un tercio de los partidos de la primera mitad (Talleres
//   hasta 1979, Instituto, San Martín...) no podía tener Estrellas. Su jugador
//   se mide con su propio torneo: titular en la mitad de los partidos de su
//   club, sin ajuste de la primera mitad.
// - La Selección suma (seleccion/lista.json): medio punto por cada partido por
//   año que jugó en ella (partidos / años entre el primero y el último; el
//   anexo no los da por año), hasta 2,5, en los años en que estuvo; desde 1986
//   la temporada termina a mitad de año, así que también la que sigue a su
//   último año. Y 1 más la temporada de un Mundial o de una Copa América
//   ganada, si estuvo en el plantel.
// - El del plantel de ese torneo que no llegó al mínimo de la primera mitad
//   entra con un quinto de los partidos de su club, sin descuento por lo que
//   faltó (Passarella y Fillol 1978, concentrados para el Mundial).
// - Los capitanes y el orden de elección de los dos equipos siguen saliendo del
//   puntaje sin la Selección.
// ESTRELLAS_SELECCION=no arma como hasta la v3.13.0.
const SELECCION = A_MITAD && process.env.ESTRELLAS_SELECCION !== "no";
const SEL = { porPartido: 0.5, tope: 2.5, torneo: 1, minimo: 1 / 5, hasta: 2000 };
const conSeleccion: string[] = [];
if (SELECCION) {
	const lista = JSON.parse(readFileSync(new URL("../../data/argentina/seleccion/lista.json", import.meta.url), "utf8"));
	const clave = (nombre: string, nacimiento: number) => `${nombre}|${nacimiento}`;
	const deSeleccion = new Map<string, any>(lista.jugadores.filter((j: any) => j.archivo).map((j: any) => [clave(j.archivo[0], j.archivo[1]), j]));
	const torneoDe = new Map<string, string>();
	for (const [nombre, de] of [["Mundial", lista.mundiales], ["Copa América", Object.fromEntries(Object.entries(lista.copasAmerica).map(([s, c]: any) => [s, c.plantel]))]] as [string, Record<string, any[]>][]) {
		for (const [s, plantel] of Object.entries(de)) {
			for (const j of plantel) {
				if (j.archivo) {
					torneoDe.set(`${clave(j.archivo[0], j.archivo[1])}|${s}`, nombre);
				}
			}
		}
	}
	const visto = new Set<string>();
	for (const [s, filas] of deTemporada) {
		if (s > SEL.hasta) {
			continue;
		}
		const clubes = (PM[String(s)]?.clubes ?? {}) as Record<string, Record<string, number>>;
		const maxPj1 = Math.max(0, ...Object.values(clubes).map((c) => c.pj1 ?? 0));
		const maxPj = Math.max(...filas.map((x) => x.gp));
		for (const x of filas) {
			const club = abrevDe.get([...x.porClub].sort((a, b) => b[1] - a[1])[0]?.[0] ?? -1)!;
			const delClub = clubes[club]?.pj ?? maxPj;
			if (s >= 1967 && s <= 1984 && maxPj1 > 0 && (clubes[club]?.pj1 ?? 0) < maxPj1 / 3) {
				x.minimo = x.gs >= Math.ceil(delClub / 2);
				x.ajuste = 0;
				x.puntaje = x.ovr;
				x.detalle = "su club jugó solo el Nacional";
				x.motivo = "solo el Nacional";
			}
			x.sinSeleccion = x.puntaje ?? x.ovr;
			const k = clave(nombreDe(x.p), x.p.born?.year);
			const j = deSeleccion.get(k);
			const torneo = torneoDe.get(`${k}|${s}`);
			if (j || torneo) {
				visto.add(k);
			}
			const estuvo = j !== undefined && j.desde <= s && s <= (j.hasta ?? SEL.hasta) + (s >= 1986 ? 1 : 0);
			if (!estuvo && !torneo) {
				continue;
			}
			x.seleccion = (estuvo ? Math.min(SEL.tope, (SEL.porPartido * j.partidos) / ((j.hasta ?? 2026) - j.desde + 1)) : 0) + (torneo ? SEL.torneo : 0);
			const min = conCorte.has(s) ? x.minimo === true : x.gp >= Math.ceil(maxPj / 3);
			if (torneo && !min && x.gp >= Math.ceil(delClub * SEL.minimo)) {
				x.minimo = true;
				x.ajuste = Math.max(0, x.ajuste ?? 0);
				x.motivo = `con la Selección (${torneo})`;
			} else {
				x.minimo = min;
			}
			x.puntaje = x.ovr + (x.ajuste ?? 0) + x.seleccion;
			x.detalle = `${x.detalle ? `${x.detalle}, ` : ""}Selección +${x.seleccion.toFixed(1)}${torneo ? ` (${torneo})` : ""}`;
		}
	}
	conSeleccion.push(...visto);
}
const puntajeDe = (x: Fila) => x.puntaje ?? x.ovr;
// Reparte un total entero en proporción (los restos más grandes primero)
const repartir = (cuota: Map<string, number>, total: number) => {
	const r = new Map<string, number>([...cuota].map(([l, v]) => [l, Math.floor(v)]));
	const resto = total - [...r.values()].reduce((a, b) => a + b, 0);
	for (const [l] of [...cuota].sort((a, b) => b[1] - Math.floor(b[1]) - (a[1] - Math.floor(a[1])) || LINEAS.indexOf(a[0]) - LINEAS.indexOf(b[0])).slice(0, resto)) {
		r.set(l, r.get(l)! + 1);
	}
	return r;
};
// Cupos de una temporada: 4 arqueros y el resto como los titulares de ese
// año (los 11 con más titularidades de cada club)
const cuposDe = (filas: Fila[]) => {
	const porClub = new Map<number, { gs: number; linea: string }[]>();
	for (const x of filas) {
		for (const [tid, gs] of x.porClub) {
			porClub.set(tid, [...(porClub.get(tid) ?? []), { gs, linea: x.linea }]);
		}
	}
	const cuenta = new Map<string, number>(LINEAS.map((l) => [l, 0]));
	for (const xs of porClub.values()) {
		for (const x of xs.sort((a, b) => b.gs - a.gs).slice(0, 11)) {
			cuenta.set(x.linea, cuenta.get(x.linea)! + 1);
		}
	}
	const campo = LINEAS.filter((l) => l !== "ARQ");
	const totalCampo = campo.reduce((a, l) => a + cuenta.get(l)!, 0);
	const r = repartir(new Map(campo.map((l) => [l, ((LIMITE - ARQUEROS) * cuenta.get(l)!) / totalCampo])), LIMITE - ARQUEROS);
	r.set("ARQ", ARQUEROS);
	return r;
};
const porLinea = new Map<string, number>();

const errores: string[] = [];
let porPremio = 0;
let porCuenta = 0;
const avisos: string[] = [];
const estrellasDe = new Map<number, any[]>();
for (const s of temporadas) {
	// Los excluidos: el jugador del premio sin Estrella, en esa temporada
	const fuera = new Set<any>();
	for (const x of SIN_ESTRELLA.filter((x) => x.temporada === s)) {
		const ps = L.players.filter((p: any) => (p.awards ?? []).some((a: any) => a.season === s && premioDe(a) === x.premio));
		if (ps.length !== 1) {
			errores.push(`${s}: ${x.premio}: ${ps.length} ganadores (se esperaba uno, sin Estrella)`);
			continue;
		}
		fuera.add(ps[0]);
		const otros = (ps[0].awards ?? []).filter((a: any) => a.season === s && PREMIOS.includes(premioDe(a)!) && premioDe(a) !== x.premio);
		if (otros.length > 0) {
			errores.push(`${s}: ${nombreDe(ps[0])} no es Estrella por el ${x.premio}, pero también ganó ${otros.map(premioDe).join(", ")}`);
		}
		avisos.push(`${s}: ${nombreDe(ps[0])} (${x.premio}) sin Estrella: ${x.motivo}`);
	}

	// Los de los premios (hasta el 25/12/2026; ESTRELLAS=fin)
	const elegidos = new Set<any>();
	for (const p of A_MITAD ? [] : L.players) {
		if (!fuera.has(p) && (p.awards ?? []).some((a: any) => a.season === s && PREMIOS.includes(premioDe(a)!))) {
			elegidos.add(p);
		}
	}
	const deP = elegidos.size;
	if (deP > LIMITE) {
		errores.push(`${s}: ${deP} Estrellas por los premios, más que el límite (${LIMITE})`);
		continue;
	}

	// El resto, hasta el límite
	if (CUENTA_DEL_JUEGO) {
		// Hasta el 11/12/2026: la cuenta del juego, 2,5 × EWA + WS de la temporada
		const candidatos: { p: any; puntaje: number; ovr: number }[] = [];
		for (const p of L.players) {
			if (elegidos.has(p) || fuera.has(p)) {
				continue;
			}
			const filas = (p.stats ?? []).filter((r: any) => r.season === s && !r.playoffs && r.gp > 0);
			if (filas.length === 0) {
				continue;
			}
			const ewa = filas.reduce((a: number, r: any) => a + (r.ewa ?? 0), 0);
			const ws = filas.reduce((a: number, r: any) => a + (r.ows ?? 0) + (r.dws ?? 0), 0);
			const ovr = (p.ratings ?? []).find((r: any) => r.season === s)?.ovr ?? 0;
			candidatos.push({ p, puntaje: 2.5 * ewa + ws, ovr });
		}
		candidatos.sort((a, b) => b.puntaje - a.puntaje || b.ovr - a.ovr);
		for (const c of candidatos.slice(0, LIMITE - deP)) {
			elegidos.add(c.p);
		}
	} else {
		// Desde el 11/12/2026: por el OVR de la temporada, como dos planteles de
		// 18 (4 arqueros; defensores, medios y atacantes en la proporción en que
		// jugaron de titulares ese año), con un tercio de los partidos del año
		const filas = deTemporada.get(s) ?? [];
		const maxPj = Math.max(...filas.map((x) => x.gp));
		const minPj = Math.ceil(maxPj / 3);
		// (con la primera mitad, el mínimo es de los partidos de la primera mitad)
		const alcanza = (x: Fila) => (conCorte.has(s) ? x.minimo === true : (x.minimo ?? x.gp >= minPj));
		const porPuntaje = (a: Fila, b: Fila) => puntajeDe(b) - puntajeDe(a) || b.ovr - a.ovr || b.gs - a.gs || b.gp - a.gp || a.p.pid - b.p.pid;
		const cupo = cuposDe(filas);
		// Las figuras del año entran siempre: los 12 de más OVR (con los
		// partidos mínimos), aunque su línea ya esté llena (Sastre 1932 y 1933,
		// el segundo de la liga, quedaba afuera porque los medios de la 2-3-5
		// tienen 3 lugares y los ocupaban los premiados)
		for (const x of filas
			.filter((x) => alcanza(x) && !fuera.has(x.p))
			.sort(porPuntaje)
			// (desde el 25/12/2026, como mucho 4 arqueros también entre las figuras)
			.filter((x, i, xs) => !A_MITAD || x.linea !== "ARQ" || xs.slice(0, i).filter((y) => y.linea === "ARQ").length < ARQUEROS)
			.slice(0, FIGURAS)) {
			if (!elegidos.has(x.p) && elegidos.size < LIMITE) {
				elegidos.add(x.p);
				porFigura += 1;
			}
		}
		const yaHay = new Map<string, number>(LINEAS.map((l) => [l, 0]));
		for (const p of elegidos) {
			const x = filas.find((f) => f.p === p);
			const l = x ? x.linea : lineaDe((p.ratings ?? []).find((r: any) => r.season === s)?.pos, s);
			yaHay.set(l, yaHay.get(l)! + 1);
		}
		// Lo que falta en cada línea; si los premios pasan el cupo de una, las
		// demás ceden en proporción (el total es siempre el límite)
		let faltan = new Map<string, number>(LINEAS.map((l) => [l, Math.max(0, cupo.get(l)! - yaHay.get(l)!)]));
		const lugares = LIMITE - elegidos.size;
		const suma = [...faltan.values()].reduce((a, b) => a + b, 0);
		if (suma > lugares) {
			faltan = repartir(new Map([...faltan].map(([l, v]) => [l, (v * lugares) / suma])), lugares);
		}
		const libres = filas.filter((x) => !elegidos.has(x.p) && !fuera.has(x.p) && alcanza(x)).sort(porPuntaje);
		for (const l of LINEAS) {
			for (const x of libres.filter((x) => x.linea === l).slice(0, faltan.get(l)!)) {
				elegidos.add(x.p);
				porLinea.set(l, (porLinea.get(l) ?? 0) + 1);
			}
		}
		// Si una línea no tenía a quién, o si los de los premios o las figuras
		// pasaron el cupo de una, el mejor de las otras (desde el 25/12/2026,
		// sin pasar los 4 arqueros: en 1978 entraban 8)
		let arqueros = [...elegidos].filter((p) => (filas.find((f) => f.p === p)?.linea ?? "") === "ARQ").length;
		for (const x of libres) {
			if (elegidos.size >= LIMITE) {
				break;
			}
			if (A_MITAD && x.linea === "ARQ" && arqueros >= ARQUEROS) {
				continue;
			}
			if (!elegidos.has(x.p)) {
				arqueros += x.linea === "ARQ" ? 1 : 0;
				elegidos.add(x.p);
				avisos.push(`${s}: ${nombreDe(x.p)} entra fuera del cupo de su línea (faltaban candidatos)`);
			}
		}
	}
	if (elegidos.size !== LIMITE) {
		errores.push(`${s}: ${elegidos.size} Estrellas (el límite es ${LIMITE})`);
	}
	estrellasDe.set(s, [...elegidos]);
	for (const p of elegidos) {
		p.awards.push({ season: s, type: "All-Star" });
		p.awards.sort((a: any, b: any) => a.season - b.season);
	}
	porPremio += deP;
	porCuenta += elegidos.size - deP;
}
// Los dos equipos de cada temporada (desde la v3.7.4, 17/12/2026; el usuario:
// "cuando uno quiere ingresar al apartado 'All-Star' desde el juego, este no
// tiene cargado nada", y "Me parece una buena idea hacerlo por capitanes"):
// la página All-Star del juego lee la tienda "allStars" y sin una entrada de
// la temporada dice "All-Star teams not found". Por conferencias quedaban
// disparejos (1967-1989: 630 Estrellas de clubes metropolitanos y 198 del
// interior; 1969, 35 a 1), así que es por capitanes, como el tipo "draft" del
// juego (src/worker/core/allStar/create.ts y draftOne.ts): los dos de más OVR
// del año son los capitanes y eligen por turno (el equipo con menos jugadores;
// empate, el del primer capitán) entre los demás, ordenados por el OVR del
// año: el primero el 40 % de las veces, el segundo el 30 %, el tercero el 20 %
// y el cuarto el 10 %, con azar de semilla fija por temporada. Nombre del
// equipo: "Team" y el apellido del capitán (el juego usa el nombre de pila);
// un solo nombre, ese; dos iguales, " 2" al segundo. Sin partido: el juego
// muestra los equipos, sin resultado ni MVP del partido. El club de cada uno
// es el de la temporada regular con más partidos ese año.
const ovrDe = (p: any, s: number) => (p.ratings ?? []).find((r: any) => r.season === s)?.ovr ?? 0;
const clubDe = (p: any, s: number) => {
	const filas = (p.stats ?? []).filter((r: any) => r.season === s && !r.playoffs && r.gp > 0);
	if (filas.length === 0) {
		throw new Error(`${s}: ${nombreDe(p)} es Estrella y no tiene partidos de temporada regular ese año`);
	}
	return filas.reduce((a: any, b: any) => (b.gp > a.gp || (b.gp === a.gp && (b.gs ?? 0) > (a.gs ?? 0)) ? b : a)).tid as number;
};
const partidosDe = (p: any, s: number) =>
	(p.stats ?? []).filter((r: any) => r.season === s && !r.playoffs).reduce((a: number[], r: any) => [a[0]! + (r.gp ?? 0), a[1]! + (r.gs ?? 0)], [0, 0]);
const equipoDe = (p: any) => (p.lastName ? p.lastName : p.firstName);
// (los capitanes y el orden de elección, con el puntaje de la primera mitad,
// sin la Selección)
const ptsDe = (p: any, s: number) => {
	const f = (deTemporada.get(s) ?? []).find((f) => f.p === p);
	return f ? (f.sinSeleccion ?? puntajeDe(f)) : ovrDe(p, s);
};
L.allStars = [];
const conClubDeMitad: string[] = [];
for (const s of temporadas) {
	const orden = (estrellasDe.get(s) ?? []).sort((a, b) => {
		const [gpA, gsA] = partidosDe(a, s);
		const [gpB, gsB] = partidosDe(b, s);
		return ptsDe(b, s) - ptsDe(a, s) || ovrDe(b, s) - ovrDe(a, s) || gsB - gsA || gpB - gpA || a.pid - b.pid;
	});
	const info = (p: any) => {
		const anio = clubDe(p, s);
		const mitad = (deTemporada.get(s) ?? []).find((f) => f.p === p)?.club1;
		const tid = mitad !== undefined && (p.stats ?? []).some((r: any) => r.season === s && !r.playoffs && r.tid === mitad && r.gp > 0) ? mitad : anio;
		if (tid !== anio) {
			conClubDeMitad.push(`${s} ${nombreDe(p)} (${abrevDe.get(tid)}, no ${abrevDe.get(anio)})`);
		}
		return { pid: p.pid, tid, name: nombreDe(p) };
	};
	const [c1, c2, ...resto] = orden.map(info);
	const teams: [any[], any[]] = [[c1], [c2]];
	const r = azar(`allstars-${s}`);
	while (resto.length > 0) {
		const lado = teams[0].length > teams[1].length ? 1 : 0;
		const x = r();
		const i = Math.min(resto.length - 1, x < 0.4 ? 0 : x < 0.7 ? 1 : x < 0.9 ? 2 : 3);
		teams[lado].push(resto.splice(i, 1)[0]);
	}
	const n1 = `Team ${equipoDe(orden[0])}`;
	let n2 = `Team ${equipoDe(orden[1])}`;
	if (n2 === n1) {
		n2 = `${n2} 2`;
	}
	if (teams[0].length !== LIMITE / 2 || teams[1].length !== LIMITE / 2) {
		errores.push(`${s}: equipos de ${teams[0].length} y ${teams[1].length} (tienen que ser de ${LIMITE / 2})`);
	}
	L.allStars.push({ season: s, teamNames: [n1, n2], teams, remaining: [], finalized: true, type: "draft" });
}
if (errores.length > 0) {
	throw new Error(`Estrellas, ${errores.length} problemas:\n${errores.join("\n")}`);
}
// El informe (con un tercer argumento): las Estrellas de cada año con su
// ajuste de la primera mitad, y los de los equipos ideales de fin de año que
// no fueron Estrellas (y al revés)
let idealesSin = 0;
let estrellasSinIdeal = 0;
if (informeArchivo || A_MITAD) {
	const md: string[] = [
		`# All-Star a mitad de temporada, ${temporadas[0]}-${temporadas.at(-1)}`,
		"",
		"Lo arma `tools/argentina/estrellas.ts` (25/12/2026). El usuario: \"En la NBA, el All-Star se decide a mitad de la temporada regular, mientras que el All-NBA evalúa toda la campaña completa\".",
		"",
		"- Puntaje = OVR del año + el ajuste de la primera mitad (como mucho ±6): titular (cuánto jugó de titular en la primera mitad contra la temporada, ±3), forma (goles por partido de la primera mitad contra la temporada, más pesados en los delanteros; los arqueros, los goles que le hicieron a su club; de 1992 a 1998, también el promedio de El Gráfico; ±3) y club (cómo le iba a su club en la primera mitad contra el año, ±2).",
		"- Con un tercio de los partidos de la primera mitad como mínimo. Sin Estrella automática por los premios de fin de año.",
		...(SELECCION
			? [
					"- La Selección (desde el 02/01/2027, hasta 2000): medio punto por cada partido por año que jugó en ella, hasta 2,5, en los años en que estuvo, y 1 más el año de un Mundial o de una Copa América ganada con él en el plantel; al que faltó por ese torneo no se le descuenta y le alcanza con un quinto de los partidos de su club. En 1967-1984, el que jugó en un club que solo tuvo el Nacional se mide con ese torneo (titular en la mitad de sus partidos).",
				]
			: []),
		"- 36 por año: los 12 de más puntaje y el resto por línea (4 arqueros; defensores, medios y atacantes como jugaron de titulares ese año).",
		"- Corte: 1931-1989, la fecha del partido del medio; 1992-1998, el Apertura. 1990 (un solo torneo), 1991 y 1997 (la planilla no separa los torneos de los jugadores): la temporada entera, con el ajuste del club.",
		"- 2026 (desde el 30/12/2026): el Apertura es la primera mitad; las capturas suman el año, así que la forma sale del equipo ideal del Apertura (titular +2, su Mejor Jugador +3, suplente +1; el del Clausura no cuenta: fue después del parón), el club, de la tabla del Apertura contra la anual, y el que llegó de afuera a mitad de año no entra.",
		"",
	];
	for (const s of temporadas) {
		const est = new Set(estrellasDe.get(s) ?? []);
		const ideales = L.players.filter((p: any) => (p.awards ?? []).some((a: any) => a.season === s && ["TOTS-A", "TOTS-M", "TOTS-D", "BDO"].includes(premioDe(a)!)));
		const fila = (p: any) => (deTemporada.get(s) ?? []).find((f) => f.p === p);
		const txt = (p: any) => {
			const f = fila(p);
			return f ? `${nombreDe(p)} (${abrevDe.get([...f.porClub].sort((a, b) => b[1] - a[1])[0]?.[0] ?? -1)}, ${f.pos}, OVR ${f.ovr}${f.ajuste ? ` ${f.ajuste >= 0 ? "+" : ""}${f.ajuste.toFixed(1)}` : ""}${f.seleccion ? `, Selección +${f.seleccion.toFixed(1)}` : ""}${f.motivo ? `, ${f.motivo}` : ""})` : nombreDe(p);
		};
		const sin = ideales.filter((p: any) => !est.has(p));
		const solo = [...est].filter((p) => !ideales.includes(p));
		idealesSin += sin.length;
		estrellasSinIdeal += solo.length;
		md.push(`## ${s}${PM[String(s)]?.corte ? ` (corte: ${PM[String(s)].corte})` : ""}`, "");
		md.push(`- Estrellas: ${[...est].sort((a, b) => (fila(b) ? puntajeDe(fila(b)!) : 0) - (fila(a) ? puntajeDe(fila(a)!) : 0)).map(txt).join(" · ")}`);
		if (sin.length) {
			md.push(`- De los equipos ideales (o MVP), sin Estrella: ${sin.map((p: any) => `${txt(p)}${fila(p)?.detalle ? ` [${fila(p)!.detalle}${fila(p)!.minimo === false ? "; pocos partidos en la primera mitad" : ""}]` : ""}`).join(" · ")}`);
		}
		md.push("");
	}
	if (conClubDeMitad.length > 0) {
		md.push("## Partido de las Estrellas: el club de la primera mitad", "", `Los que cambiaron de club en el año juegan con el que tenían a mitad de temporada (${conClubDeMitad.length}): ${conClubDeMitad.join(" · ")}.`, "");
	}
	if (informeArchivo) {
		writeFileSync(informeArchivo, md.join("\n"));
	}
}
writeFileSync(salida, JSON.stringify(L));
console.log(
	`Estrellas: ${temporadas.length} temporadas (${temporadas[0]}-${temporadas.at(-1)}), ${LIMITE} por temporada: ${porPremio} por los premios (${PREMIOS.join(", ")}) y ${porCuenta} ${CUENTA_DEL_JUEGO ? "por la cuenta del juego (2,5 × EWA + WS; ESTRELLAS=cuenta)" : `por el OVR del año (${porFigura} entre los ${FIGURAS} mejores; por línea, ${LINEAS.map((l) => `${l} ${porLinea.get(l) ?? 0}`).join(", ")})`}`,
);
if (deMitadActual.length + llegaronDespues.length > 0) {
	console.log(`All-Star ${ACTUAL}: forma por el equipo ideal del Apertura: ${deMitadActual.join(", ")}; llegaron a mitad de año, sin primera mitad (${llegaronDespues.length}): ${llegaronDespues.slice(0, 8).join(", ")}${llegaronDespues.length > 8 ? "..." : ""}`);
}
if (A_MITAD) {
	console.log(`All-Star a mitad de temporada: ${conMitad} jugadores-temporada con la primera mitad (${conCorte.size} temporadas con corte); ${sinMitad} sin su fila de la primera mitad; ${idealesSin} de los equipos ideales o MVP sin Estrella y ${estrellasSinIdeal} Estrellas fuera de ellos${informeArchivo ? `; informe: ${informeArchivo}` : ""}`);
}
console.log(
	`All-Star por capitanes: ${L.allStars.length} temporadas, dos equipos de ${LIMITE / 2} (${L.allStars.slice(0, 2).map((a: any) => `${a.season} ${a.teamNames.join(" vs. ")}`).join("; ")}...); con el club de la primera mitad y no el del año: ${conClubDeMitad.length}${conClubDeMitad.length ? ` (${conClubDeMitad.slice(0, 4).join("; ")}...)` : ""}`,
);
for (const a of avisos) {
	console.log(`  ${a}`);
}
if (SELECCION) {
	const conMotivo = temporadas.flatMap((s) => (estrellasDe.get(s) ?? []).flatMap((p: any) => ((m) => (m ? [`${s} ${nombreDe(p)} (${m})`] : []))((deTemporada.get(s) ?? []).find((f) => f.p === p)?.motivo)));
	console.log(`All-Star con la Selección (hasta ${SEL.hasta}): ${conSeleccion.length} jugadores de la Selección en el archivo; entran sin el mínimo de la primera mitad: ${conMotivo.length} (${conMotivo.slice(0, 6).join("; ")}...)`);
}
