// Carrera completa de un retirado en la escala del motor (fase 3; desde la
// v3.0). La usa libres.ts para cada temporada de la carrera cargada.
//
// Pedido del usuario (02/12): todas las columnas que guarda el juego,
// inventadas pero coherentes, sin los récords de un partido (Game Highs).
// Método ("gemelos del motor", data/argentina/fase3/modelo-carrera-2026-12-02.md):
// 1. Los datos reales pasan a la escala del motor como en la v2.35
//    (escala.ts: partidos ×43/34, puntos por gol y base por puesto, minutos de
//    un titular), salvo las asistencias, que desde la v3.0 van por ranking
//    (asistenciasEnMotor): en la v2.35 se estiraban en línea recta y un
//    mediapunta pasaba el récord del motor (Rodríguez 18,9 por partido; el
//    récord de las 4 ligas es 13,3).
// 2. Lo que falta de los datos reales (minutos, titularidades, asistencias) y
//    todo lo demás sale de las 37.007 temporadas del motor
//    (motor-temporadas.json.gz) de su mismo puesto:
//    - lo típico: una regresión con lo que se sabe (puntos, asistencias,
//      minutos y titularidades por partido, partidos, OVR y los 15 ratings,
//      que salen de la forma y los rasgos);
//    - lo propio: el desvío de un "gemelo", una de las 25 temporadas del motor
//      más parecidas, elegida con azar de semilla fija (armar dos veces da lo
//      mismo).
// 3. Se cuadra: 2 × FG + 3P + FT = PTS exactos, las zonas suman los tiros de
//    2, nada negativo ni por encima de lo posible.
import { readFileSync } from "node:fs";
import { gunzipSync } from "node:zlib";

const dir = new URL("../../../data/argentina/conversion/", import.meta.url);
const pool = JSON.parse(gunzipSync(readFileSync(new URL("motor-temporadas.json.gz", dir))).toString());
const datos = JSON.parse(readFileSync(new URL("carrera.json", dir), "utf8"));
// Minutos de un titular de 90' en la escala del motor (escala.json, v2.35): el
// techo de los minutos que se estiman, como el de los que se saben
export const MIN_TITULAR: Record<string, number> = JSON.parse(readFileSync(new URL("escala.json", dir), "utf8")).jugadores.minutosTitular;
const RAT = ["hgt", "stre", "spd", "jmp", "endu", "ins", "dnk", "ft", "fg", "tp", "oiq", "diq", "drb", "pss", "reb"];

type Fila = Record<string, number>;
const porPuesto = new Map<string, Fila[]>();
{
	const C: string[] = pool.columnas;
	for (const x of pool.filas) {
		const f: any = {};
		C.forEach((c, i) => (f[c] = x[i]));
		const pos = f.pos as string;
		const gp = f.gp;
		// Lo que se usa como dato, por partido
		f.ppg = f.pts / gp;
		f.apg = f.ast / gp;
		f.mpg = f.min / gp;
		f.gsr = f.gs / gp;
		if (!porPuesto.has(pos)) {
			porPuesto.set(pos, []);
		}
		porPuesto.get(pos)!.push(f);
	}
}

// Azar con semilla: FNV-1a del texto y mulberry32 (como escala.ts)
const azar = (texto: string) => {
	let h = 0x811c9dc5;
	for (let i = 0; i < texto.length; i++) {
		h ^= texto.charCodeAt(i);
		h = Math.imul(h, 0x01000193) >>> 0;
	}
	let a = h || 1;
	return () => {
		a = (a + 0x6d2b79f5) >>> 0;
		let t = a;
		t = Math.imul(t ^ (t >>> 15), t | 1);
		t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
		return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	};
};

// Asistencias: por ranking dentro del puesto. La proporción de jugadores de
// 2026 con menos asistencias por partido (los empates, a la mitad) da la
// misma proporción en el motor
const motorOrdenado = new Map<string, number[]>();
const cuantilMotor = (pos: string, u: number) => {
	if (!motorOrdenado.has(pos)) {
		motorOrdenado.set(pos, porPuesto.get(pos)!.map((f) => f.apg).sort((a, b) => a - b));
	}
	const xs = motorOrdenado.get(pos)!;
	const i = u * (xs.length - 1);
	const a = Math.floor(i);
	const b = Math.min(a + 1, xs.length - 1);
	return xs[a]! + (xs[b]! - xs[a]!) * (i - a);
};
// Desde la v3.5.6, para las asistencias de los históricos
// (asistencias-historicas.ts): las asistencias por partido de todos los de
// campo del motor juntos (sin arqueros), en promedio (total de asistencias
// sobre total de partidos), y el récord de las 4 ligas (temporadas de 10
// partidos o más, cualquier puesto)
export const motorCampo = (() => {
	let ast = 0;
	let gp = 0;
	let record = 0;
	for (const [pos, fs] of porPuesto) {
		for (const f of fs) {
			if (pos !== "C") {
				ast += f.ast;
				gp += f.gp;
			}
			if (f.gp >= 10) {
				record = Math.max(record, f.apg);
			}
		}
	}
	return { media: ast / gp, record };
})();
export const asistenciasEnMotor = (pos: string, asistPorPJ: number) => {
	const xs: number[] | undefined = datos.asistenciasFutbol[pos];
	if (!xs) {
		throw new Error(`Puesto sin asistencias del fútbol: ${pos}`);
	}
	const menos = xs.filter((x) => x < asistPorPJ).length;
	const iguales = xs.filter((x) => x === asistPorPJ).length;
	let u = (menos + iguales / 2) / xs.length;
	// Por encima del mejor de 2026 (que queda en 1 − 1/(2n)): se acerca al
	// récord del motor de a poco, sin llegar (las muestras de 2026 son chicas,
	// 30 a 90 por puesto, y su máximo no es el techo del fútbol)
	const maximo = xs.at(-1)!;
	if (asistPorPJ > maximo && maximo > 0) {
		const techo = 1 - 1 / (2 * xs.length);
		u = techo + (1 - techo) * (1 - maximo / asistPorPJ);
	}
	return cuantilMotor(pos, Math.min(Math.max(u, 0), 1));
};

// Regresión lineal (con constante y un poco de ridge, sobre variables
// estandarizadas), por puesto, variables y objetivo; se guarda
type Modelo = { medias: number[]; desvios: number[]; beta: number[] };
const modelos = new Map<string, Modelo>();
const clavesXs = new WeakMap<string[], string>();
const resolver = (A: number[][], b: number[]) => {
	const n = b.length;
	const M = A.map((fila, i) => [...fila, b[i]!]);
	for (let c = 0; c < n; c++) {
		let piv = c;
		for (let r = c + 1; r < n; r++) {
			if (Math.abs(M[r]![c]!) > Math.abs(M[piv]![c]!)) {
				piv = r;
			}
		}
		[M[c], M[piv]] = [M[piv]!, M[c]!];
		for (let r = 0; r < n; r++) {
			if (r !== c) {
				const k = M[r]![c]! / M[c]![c]!;
				for (let j = c; j <= n; j++) {
					M[r]![j]! -= k * M[c]![j]!;
				}
			}
		}
	}
	return M.map((fila, i) => fila[n]! / fila[i]!);
};
const vars = (f: Fila, xs: string[]) => xs.map((x) => f[x]!);
const modelo = (pos: string, xs: string[], y: string, valida: (f: Fila) => boolean, valor: (f: Fila) => number): Modelo => {
	let k = clavesXs.get(xs);
	if (k === undefined) {
		k = xs.join(",");
		clavesXs.set(xs, k);
	}
	const clave = `${pos}|${k}|${y}`;
	const hecho = modelos.get(clave);
	if (hecho) {
		return hecho;
	}
	const filas = porPuesto.get(pos)!.filter(valida);
	const p = xs.length;
	// (las mismas cuentas, sin armar un arreglo por fila y por dato; v3.5.19)
	const medias = xs.map((x) => filas.reduce((s, f) => s + f[x]!, 0) / filas.length);
	const desvios = xs.map((x, j) => Math.sqrt(filas.reduce((s, f) => s + (f[x]! - medias[j]!) ** 2, 0) / filas.length) || 1);
	const A = Array.from({ length: p + 1 }, () => new Array(p + 1).fill(0));
	const b = new Array(p + 1).fill(0);
	for (const f of filas) {
		const z = [1, ...vars(f, xs).map((v, j) => (v - medias[j]!) / desvios[j]!)];
		const yv = valor(f);
		for (let i = 0; i <= p; i++) {
			b[i] += z[i]! * yv;
			for (let j = 0; j <= p; j++) {
				A[i]![j] += z[i]! * z[j]!;
			}
		}
	}
	for (let i = 1; i <= p; i++) {
		A[i]![i] += 1; // ridge
	}
	const m = { medias, desvios, beta: resolver(A, b) };
	modelos.set(clave, m);
	return m;
};
const predecir = (m: Modelo, x: number[]) => m.beta.reduce((s, bj, j) => s + bj * (j === 0 ? 1 : (x[j - 1]! - m.medias[j - 1]!) / m.desvios[j - 1]!), 0);

// Objetivos: valor de una temporada del motor y si sirve para ajustar (los
// porcentajes, solo con intentos suficientes)
const siempre = () => true;
type Objetivo = { valor: (f: Fila) => number; valida: (f: Fila) => boolean; min?: number; max?: number };
const porMin = (k: string): Objetivo => ({ valor: (f) => f[k]! / f.min!, valida: siempre, min: 0 });
const porPJ = (k: string): Objetivo => ({ valor: (f) => f[k]! / f.gp!, valida: siempre });
const pct = (hechos: (f: Fila) => number, intentos: (f: Fila) => number, minimo: number): Objetivo => ({
	valor: (f) => hechos(f) / intentos(f),
	valida: (f) => intentos(f) >= minimo,
	min: 0,
	max: 1,
});
const dos = (f: Fila) => f.fga! - f.tpa!;
const OBJETIVOS: Record<string, Objetivo> = {
	fga: porMin("fga"),
	tpaParte: { valor: (f) => (f.fga! > 0 ? f.tpa! / f.fga! : 0), valida: (f) => f.fga! >= 10, min: 0, max: 1 },
	fta: porMin("fta"),
	fg2p: pct((f) => f.fg! - f.tp!, dos, 20),
	tpp: pct((f) => f.tp!, (f) => f.tpa!, 10),
	ftp: pct((f) => f.ft!, (f) => f.fta!, 3),
	rimParte: pct((f) => f.fgaAtRim!, dos, 20),
	postParte: pct((f) => f.fgaLowPost!, dos, 20),
	rimP: pct((f) => f.fgAtRim!, (f) => f.fgaAtRim!, 10),
	postP: pct((f) => f.fgLowPost!, (f) => f.fgaLowPost!, 10),
	orb: porMin("orb"),
	drb: porMin("drb"),
	tov: porMin("tov"),
	stl: porMin("stl"),
	blk: porMin("blk"),
	ba: porMin("ba"),
	pf: porMin("pf"),
	pm: { valor: (f) => f.pm! / f.min!, valida: siempre },
	dd: { ...porPJ("dd"), min: 0, max: 1 },
	td: { ...porPJ("td"), min: 0, max: 1 },
	qd: { ...porPJ("qd"), min: 0, max: 1 },
	fxf: { ...porPJ("fxf"), min: 0, max: 1 },
	per: { valor: (f) => f.per!, valida: siempre },
	ewa: porPJ("ewa"),
	astp: { valor: (f) => f.astp!, valida: siempre, min: 0, max: 100 },
	blkp: { valor: (f) => f.blkp!, valida: siempre, min: 0, max: 100 },
	drbp: { valor: (f) => f.drbp!, valida: siempre, min: 0, max: 100 },
	orbp: { valor: (f) => f.orbp!, valida: siempre, min: 0, max: 100 },
	stlp: { valor: (f) => f.stlp!, valida: siempre, min: 0, max: 100 },
	trbp: { valor: (f) => f.trbp!, valida: siempre, min: 0, max: 100 },
	usgp: { valor: (f) => f.usgp!, valida: siempre, min: 0, max: 100 },
	drtg: { valor: (f) => f.drtg!, valida: siempre, min: 0 },
	ortg: { valor: (f) => f.ortg!, valida: siempre, min: 0 },
	pm100: { valor: (f) => f.pm100!, valida: siempre },
	onOff100: { valor: (f) => f.onOff100!, valida: siempre },
	dws: porPJ("dws"),
	ows: porPJ("ows"),
	obpm: { valor: (f) => f.obpm!, valida: siempre },
	dbpm: { valor: (f) => f.dbpm!, valida: siempre },
	vorp: porPJ("vorp"),
	// Datos reales que pueden faltar
	mpg: { valor: (f) => f.mpg!, valida: siempre, min: 1 },
	gsr: { valor: (f) => f.gsr!, valida: siempre, min: 0, max: 1 },
	apg: { valor: (f) => f.apg!, valida: siempre, min: 0 },
};

// Históricos (desde el 08/12/2026; el usuario: "Me gustaría revisar también
// la asignación de asistencias, robos y tapones en la liga. Creo que hay que
// inflarlas mínimamente. También le daría más valor a los rebotes de las
// posiciones 'menos reboteras' como los delanteros"; aceptó la propuesta:
// fase3/ewa-rebotes-2026-12-08.md):
// - minutos: cada partido de titular, lo que juega un titular del motor de su
//   puesto (MIN_TITULAR), y cada uno que entró de suplente, lo que juega un
//   suplente del motor (SUPLENTE: los de 0 titularidades, 10 partidos o más);
//   la regresión miraba los goles y al defensor titular le daba minutos de
//   suplente (FC 43 por partido; el motor, 56);
// - rebotes y tapones por minuto, al nivel de los titulares del motor de cada
//   puesto (REB_HISTORICO y TAP_HISTORICO: lo que les faltaba, medido con los
//   titulares de 20 partidos o más; la altura estimada los dejaba abajo), y el
//   rasgo aéreo pesa más (opciones.aereo: ×1,2 y ×1,3 con "+");
// - robos +10 % (ROBOS_HISTORICO); las asistencias, +15 %, en
//   asistencias-historicas.ts
export const SUPLENTE: Record<string, number> = {};
for (const [pos, fs] of porPuesto) {
	const sup = fs.filter((f) => f.gp >= 10 && f.gs === 0);
	SUPLENTE[pos] = sup.reduce((a, f) => a + f.min, 0) / sup.reduce((a, f) => a + f.gp, 0);
}
// (medidos el 08/12/2026 con los minutos nuevos y sin el rasgo aéreo: total
// por minuto de los titulares del motor sobre el de los históricos, 90 % de
// titularidades y 20 partidos o más; nunca menos de 1)
export const REB_HISTORICO: Record<string, number> = { C: 1.082, FC: 1.16, PF: 1.127, GF: 1.112, G: 1.183, SG: 1.14, PG: 1.076, SF: 1.039, F: 1.402 };
export const TAP_HISTORICO: Record<string, number> = { C: 1.197, FC: 1.68, PF: 1.293, GF: 1.089, G: 1.256, SG: 1.22, PG: 1.116, SF: 1, F: 2.266 };
export const ROBOS_HISTORICO = 1.1;
// Defensores y volantes de marca de los históricos (desde el 12/12/2026,
// después de la v3.7.3.1; el usuario: "¿qué estrategia presentamos para
// mejorar las estadísticas de los defensores, laterales y mediocentros
// defensivos? Los peores jugadores de la historia de la liga son todos GF";
// aceptó la propuesta: "activá el primer nivel y aumentá levemente los
// minutos, goles y asistencias"). Las avanzadas del juego (PER, BPM, VORP,
// EWA) son de básquet y premian goles, pases, rebotes y tapones; el lateral y
// el pivote quedaban últimos también en el motor (titulares de las ligas
// simuladas: VORP por temporada 0,23 el lateral, 0,64 el pivote, 0,85 el
// central). Lo que el juego cuenta como defensa:
// - quites (robos) y despejes (rebotes defensivos): más por minuto, en cada
//   puesto (DEFENSA_HISTORICA), con el mismo freno al récord del motor;
// - minutos: el titular juega un 5 % más (en el fútbol a los defensores los
//   cambian menos que a los atacantes; queda debajo del cuarto de arriba de
//   los titulares del motor de su puesto);
// - los puntos de base (puntos-base.ts) y las asistencias
//   (asistencias-historicas.ts), un poco más.
// Las del motor (los activos y lo que se juegue) no cambian.
export const DEFENSA_HISTORICA: Record<string, { stl: number; drb: number }> = {
	FC: { stl: 1.2, drb: 1.1 },
	PF: { stl: 1.2, drb: 1.1 },
	GF: { stl: 2.2, drb: 1.4 },
	G: { stl: 1.8, drb: 1.25 },
	// (los mediocentros, desde el mismo día, con lo mismo que los pivotes; el
	// usuario: "Dales el mismo empujón a los mediocentros (SG)")
	SG: { stl: 1.8, drb: 1.25 },
};
export const SUBA_MINUTOS_DEFENSIVOS = 1.05;
export const MIN_TITULAR_HISTORICO: Record<string, number> = Object.fromEntries(
	Object.entries(MIN_TITULAR).map(([pos, m]) => [pos, DEFENSA_HISTORICA[pos] ? m * SUBA_MINUTOS_DEFENSIVOS : m]),
);
// Freno: rebotes, robos, tapones y pérdidas por partido no pasan el récord del
// motor de su puesto (el de control-carrera.ts); arriba del 75 % se le acercan
// de a poco, como las asistencias (asistencias-historicas.ts). Con los minutos
// nuevos, 19 temporadas pasaban el de rebotes, 98 el de robos, 65 el de tapones
// y 145 el de pérdidas
const RECORD_PUESTO = new Map<string, Record<string, number>>();
for (const [pos, fs] of porPuesto) {
	const r = { reb: 0, stl: 0, blk: 0, tov: 0 };
	for (const f of fs) {
		r.reb = Math.max(r.reb, (f.orb! + f.drb!) / f.gp!);
		r.stl = Math.max(r.stl, f.stl! / f.gp!);
		r.blk = Math.max(r.blk, f.blk! / f.gp!);
		r.tov = Math.max(r.tov, f.tov! / f.gp!);
	}
	RECORD_PUESTO.set(pos, r);
}
const frenarAlRecord = (x: number, record: number) => {
	const desde = 0.75 * record;
	return x <= desde ? x : desde + (record - desde) * (1 - Math.exp(-(x - desde) / (record - desde)));
};
export type Opciones = { historico?: { aereo: number } };

// Peso de cada dato para buscar los gemelos (la producción manda; los
// ratings desempatan)
const PESO: Record<string, number> = { ppg: 3, apg: 2, mpg: 2, gsr: 1, gp: 1, ovr: 1 };
const GEMELOS = 25;

export type Entrada = {
	gp: number; // partidos, ya en la escala del motor
	pts: number; // puntos, ya en la escala del motor
	min?: number; // minutos, si se saben (escala del motor)
	gs?: number; // titularidades, si se saben (escala del motor)
	ast?: number; // asistencias, si se saben (escala del motor)
};

// Escala (desvío) de cada dato en las temporadas del motor de un puesto: la
// misma cuenta de siempre, guardada por puesto y datos
// (y los datos de cada temporada en una tabla de números, para medir rápido
// las distancias)
const escalas = new Map<string, { escala: Map<string, number>; matriz: Float64Array }>();
const escalaDe = (pos: string, conocidas: string[], filas: Fila[]) => {
	const clave = `${pos}|${conocidas.join(",")}`;
	let hecho = escalas.get(clave);
	if (!hecho) {
		const escala = new Map<string, number>();
		for (const k of conocidas) {
			const vs = filas.map((f) => f[k]!);
			const m = vs.reduce((s, v) => s + v, 0) / vs.length;
			escala.set(k, Math.sqrt(vs.reduce((s, v) => s + (v - m) ** 2, 0) / vs.length) || 1);
		}
		const matriz = new Float64Array(filas.length * conocidas.length);
		filas.forEach((f, n) => conocidas.forEach((k, i) => (matriz[n * conocidas.length + i] = f[k]!)));
		hecho = { escala, matriz };
		escalas.set(clave, hecho);
	}
	return hecho;
};

// Una temporada completa: todas las columnas que guarda el juego, menos los
// récords de un partido
export const completarTemporada = (pos: string, e: Entrada, ratings: Record<string, number>, semilla: string, opciones: Opciones = {}) => {
	const filas = porPuesto.get(pos);
	if (!filas) {
		throw new Error(`Puesto sin temporadas del motor: ${pos}`);
	}
	if (e.gp <= 0) {
		throw new Error(`${semilla}: temporada sin partidos`);
	}
	const yo: Fila = { gp: e.gp, ppg: e.pts / e.gp, ovr: ratings.ovr! };
	for (const k of RAT) {
		yo[`r_${k}`] = ratings[k]!;
	}
	if (e.min !== undefined) {
		yo.mpg = e.min / e.gp;
	}
	if (e.gs !== undefined) {
		yo.gsr = e.gs / e.gp;
	}
	if (e.ast !== undefined) {
		yo.apg = e.ast / e.gp;
	}
	const ratingsVars = ["ovr", ...RAT.map((k) => `r_${k}`)];

	// El gemelo: una de las 25 temporadas más parecidas en lo que se sabe
	const conocidas = ["ppg", "gp", ...["mpg", "gsr", "apg"].filter((k) => yo[k] !== undefined), ...ratingsVars];
	// (desde la v3.5.19, más rápido y con el mismo resultado: la escala de
	// cada puesto se calcula una sola vez, y de las temporadas del motor se
	// guardan las 25 más cercanas en lugar de ordenarlas todas; el armado
	// tardaba 8 minutos en este paso)
	const { escala, matriz } = escalaDe(pos, conocidas, filas);
	const nk = conocidas.length;
	const pesos = conocidas.map((k) => PESO[k] ?? 0.5);
	const yoV = conocidas.map((k) => yo[k]!);
	const escV = conocidas.map((k) => escala.get(k)!);
	// Las 25 más cercanas, en el mismo orden que daba ordenarlas todas (por
	// distancia y, si empatan, la que viene antes)
	const cercanos: { f: Fila; d: number }[] = [];
	for (let n = 0; n < filas.length; n++) {
		const f = filas[n]!;
		let d = 0;
		for (let i = 0; i < nk; i++) {
			d = d + pesos[i]! * ((matriz[n * nk + i]! - yoV[i]!) / escV[i]!) ** 2;
		}
		if (cercanos.length === GEMELOS && !(d < cercanos[GEMELOS - 1]!.d)) {
			continue;
		}
		let i = cercanos.length;
		while (i > 0 && cercanos[i - 1]!.d > d) {
			i--;
		}
		cercanos.splice(i, 0, { f, d });
		if (cercanos.length > GEMELOS) {
			cercanos.pop();
		}
	}
	const r = azar(semilla);
	const gemelo = cercanos[Math.floor(r() * cercanos.length)]!.f;

	// Lo típico (regresión) más el desvío del gemelo
	const estimar = (y: string, xs: string[]) => {
		const o = OBJETIVOS[y]!;
		const m = modelo(pos, xs, y, o.valida, o.valor);
		let v = predecir(m, vars(yo, xs));
		if (o.valida(gemelo)) {
			v += o.valor(gemelo) - predecir(m, vars(gemelo, xs));
		}
		return Math.min(Math.max(v, o.min ?? -Infinity), o.max ?? Infinity);
	};

	// Primero, los datos reales que faltan
	const base = ["ppg", "gp", ...ratingsVars];
	// Variación de cada temporada (desde la v3.5.5; el usuario, 06/12: "muchos
	// números quedan estáticos a lo largo de todas sus carreras"): con otra
	// semilla, así el gemelo no cambia
	const variar = azar(`${semilla}|variación`);
	const hist = opciones.historico;
	if (yo.mpg === undefined && hist && yo.gsr !== undefined) {
		// Históricos (desde el 08/12/2026): titular y suplente como en el motor,
		// ±3,5 % por temporada (partidos que no terminó, o que jugó de más)
		yo.mpg = (yo.gsr * MIN_TITULAR_HISTORICO[pos]! + (1 - yo.gsr) * SUPLENTE[pos]!) * (0.965 + 0.07 * variar());
	} else if (yo.mpg === undefined) {
		// Los minutos estimados llegaban casi siempre al techo de un titular de
		// 90' (57,9 por partido todos los años): ahora el techo de cada temporada
		// está entre el 93 % y el 100 % (partidos que no terminó: lesiones sin
		// cambio, expulsiones)
		const techo = MIN_TITULAR[pos]! * (0.93 + 0.07 * variar());
		yo.mpg = Math.min(estimar("mpg", [...base, ...(yo.gsr !== undefined ? ["gsr"] : []), ...(yo.apg !== undefined ? ["apg"] : [])]), techo);
	} else {
		variar();
	}
	if (yo.gsr === undefined) {
		yo.gsr = estimar("gsr", [...base, "mpg", ...(yo.apg !== undefined ? ["apg"] : [])]);
	}
	if (yo.apg === undefined) {
		yo.apg = estimar("apg", [...base, "mpg", "gsr"]);
	}
	const todo = [...base, "mpg", "gsr", "apg"];
	const x: Record<string, number> = {};
	for (const y of Object.keys(OBJETIVOS)) {
		if (!["mpg", "gsr", "apg"].includes(y)) {
			x[y] = estimar(y, todo);
		}
	}
	// Tiros libres (penales): con pocos intentos daban 100 % casi todos los años
	// (dos de cada tres temporadas con 4 o más); desde la v3.5.5, el techo de
	// cada temporada está entre el 78 % y el 98 %
	x.ftp = Math.min(x.ftp!, 0.78 + 0.2 * variar());
	if (hist) {
		const reb = REB_HISTORICO[pos]! * hist.aereo;
		const tap = TAP_HISTORICO[pos]! * hist.aereo;
		for (const k of ["orb", "drb", "orbp", "drbp", "trbp"]) {
			x[k]! *= reb;
		}
		x.blk! *= tap;
		x.blkp! *= tap;
		x.stl! *= ROBOS_HISTORICO;
		x.stlp! *= ROBOS_HISTORICO;
		const def = DEFENSA_HISTORICA[pos];
		if (def) {
			const reb = x.orb! + x.drb!;
			x.stl! *= def.stl;
			x.stlp! *= def.stl;
			x.drb! *= def.drb;
			x.drbp! *= def.drb;
			if (reb > 0) {
				x.trbp! *= (x.orb! + x.drb!) / reb;
			}
		}
		// Freno al récord (por partido); los porcentajes, en la misma proporción
		const rec = RECORD_PUESTO.get(pos)!;
		const frenar = (ks: string[], record: number, pcts: string[]) => {
			const porPartido = ks.reduce((a, k) => a + x[k]!, 0) * yo.mpg!;
			if (porPartido > 0) {
				const f = frenarAlRecord(porPartido, record) / porPartido;
				for (const k of [...ks, ...pcts]) {
					x[k]! *= f;
				}
			}
		};
		frenar(["orb", "drb"], rec.reb!, ["orbp", "drbp", "trbp"]);
		frenar(["stl"], rec.stl!, ["stlp"]);
		frenar(["blk"], rec.blk!, ["blkp"]);
		frenar(["tov"], rec.tov!, []);
		for (const k of ["orbp", "drbp", "trbp", "blkp", "stlp"]) {
			x[k] = Math.min(x[k]!, 100);
		}
	}

	// Totales enteros
	const gp = e.gp;
	const min = e.min ?? Math.round(yo.mpg * gp);
	const gs = e.gs ?? Math.min(Math.round(yo.gsr * gp), gp);
	const ast = e.ast ?? Math.round(yo.apg * gp);
	const pts = e.pts;

	// Tiros: el volumen se escala para que los puntos den exactos con los
	// porcentajes estimados
	let fga = x.fga! * min;
	let tpa = fga * x.tpaParte!;
	let fga2 = fga - tpa;
	let fta = x.fta! * min;
	const puntosTiros = 2 * fga2 * x.fg2p! + 3 * tpa * x.tpp! + fta * x.ftp!;
	const s = puntosTiros > 0 ? pts / puntosTiros : 0;
	fga2 *= s;
	tpa *= s;
	fta *= s;
	let tpaI = Math.round(tpa);
	let ftaI = Math.round(fta);
	let fga2I = Math.round(fga2);
	let tp = Math.min(Math.round(tpaI * x.tpp!), tpaI);
	let ft = Math.min(Math.round(ftaI * x.ftp!), ftaI);
	// Lo que queda para los dobles tiene que ser par y no negativo
	while (pts - 3 * tp - ft < 0) {
		if (tp > 0) {
			tp -= 1;
		} else {
			ft -= 1;
		}
	}
	if ((pts - 3 * tp - ft) % 2 !== 0) {
		// Un libre más si hay intentos; si no, un triple menos (o más)
		if (ft < ftaI) {
			ft += 1;
		} else if (tp > 0) {
			tp -= 1;
		} else if (pts - ft >= 3 && tpaI > 0) {
			tp += 1;
		} else {
			ft += 1;
		}
	}
	ftaI = Math.max(ftaI, ft);
	tpaI = Math.max(tpaI, tp);
	const fg2 = (pts - 3 * tp - ft) / 2;
	if (!Number.isInteger(fg2) || fg2 < 0 || tp < 0 || ft < 0) {
		throw new Error(`${semilla}: no cuadran los tiros (${pts} puntos)`);
	}
	fga2I = Math.max(fga2I, fg2);

	// Zonas de los tiros de 2
	let fgaAtRim = Math.round(fga2I * x.rimParte!);
	let fgaLowPost = Math.round(fga2I * x.postParte!);
	if (fgaAtRim + fgaLowPost > fga2I) {
		fgaLowPost = Math.max(fga2I - fgaAtRim, 0);
		fgaAtRim = fga2I - fgaLowPost;
	}
	const fgaMidRange = fga2I - fgaAtRim - fgaLowPost;
	let fgAtRim = Math.min(Math.round(fgaAtRim * x.rimP!), fgaAtRim);
	let fgLowPost = Math.min(Math.round(fgaLowPost * x.postP!), fgaLowPost);
	let fgMidRange = fg2 - fgAtRim - fgLowPost;
	// Si la media distancia no alcanza o se pasa, se corre a las otras zonas
	while (fgMidRange > fgaMidRange) {
		if (fgAtRim < fgaAtRim) {
			fgAtRim += 1;
		} else if (fgLowPost < fgaLowPost) {
			fgLowPost += 1;
		} else {
			throw new Error(`${semilla}: zonas sin lugar`);
		}
		fgMidRange -= 1;
	}
	while (fgMidRange < 0) {
		if (fgAtRim > 0) {
			fgAtRim -= 1;
		} else {
			fgLowPost -= 1;
		}
		fgMidRange += 1;
	}

	const entero = (v: number) => Math.max(0, Math.round(v));
	const dd = Math.min(entero(x.dd! * gp), gp);
	const td = Math.min(entero(x.td! * gp), dd);
	const qd = Math.min(entero(x.qd! * gp), td);
	const r1 = (v: number) => Math.round(v * 10) / 10;
	const r2 = (v: number) => Math.round(v * 100) / 100;
	return {
		gp,
		gs,
		min,
		fg: fg2 + tp,
		fga: fga2I + tpaI,
		fgAtRim,
		fgaAtRim,
		fgLowPost,
		fgaLowPost,
		fgMidRange,
		fgaMidRange,
		tp,
		tpa: tpaI,
		ft,
		fta: ftaI,
		pm: Math.round(x.pm! * min),
		orb: entero(x.orb! * min),
		drb: entero(x.drb! * min),
		ast,
		tov: entero(x.tov! * min),
		stl: entero(x.stl! * min),
		blk: entero(x.blk! * min),
		ba: Math.min(entero(x.ba! * min), fga2I),
		pf: entero(x.pf! * min),
		pts,
		dd,
		td,
		qd,
		fxf: Math.min(entero(x.fxf! * gp), gp),
		per: r1(x.per!),
		ewa: r1(x.ewa! * gp),
		astp: r1(x.astp!),
		blkp: r1(x.blkp!),
		drbp: r1(x.drbp!),
		orbp: r1(x.orbp!),
		stlp: r1(x.stlp!),
		trbp: r1(x.trbp!),
		usgp: r1(x.usgp!),
		drtg: r1(x.drtg!),
		ortg: r1(x.ortg!),
		pm100: r1(x.pm100!),
		onOff100: r1(x.onOff100!),
		dws: r2(x.dws! * gp),
		ows: r2(x.ows! * gp),
		obpm: r1(x.obpm!),
		dbpm: r1(x.dbpm!),
		vorp: r2(x.vorp! * gp),
	};
};
