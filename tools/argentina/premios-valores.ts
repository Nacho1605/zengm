// OVR de los históricos acorde a los premios a mano (desde la v3.5.5; el
// usuario, 06/12/2026: "Los valores (tanto de OVR como internos y
// estadísticas) tendrán que seguir una cierta lógica con lo que estamos
// evaluando en los awards"). Lo usa historicos.ts antes de armar los ratings y
// la carrera de cada temporada, así los ratings (internos) y las estadísticas
// salen del OVR ya acomodado.
//
// Desde la v3.5.6, empujones y no pisos (el usuario, 06/12: "no debe ser una
// cuestión tan rígida como 'TOTS-D = cinco mejores defensores'. Hay veces que
// grandes jugadores no tienen temporadas merecedoras de premios All-League o
// que jugadores menores tienen grandes años. Los premios son ayudas para dar
// buffs y nerfs, no una lista de reglas talladas en cemento"). Todo se mide
// con los OVR de la tanda, antes de los premios (una sola pasada):
// - Empujón (buff): cada premio marca dónde "debería" estar el ganador y sube
//   la MITAD de lo que le falta (sin tope: el premio lo dio el usuario):
//   - Ballon d'Or: entre los 3 mejores de la temporada (todas las líneas);
//   - los de un puesto: entre los 2 mejores de ese puesto (Golden Glove, los
//     arqueros; DPOY, centrales, laterales y volantes centrales; CB, centrales;
//     FB, laterales; MID, volantes y, hasta 1961, los medios de la pirámide,
//     que están como laterales; N10, enganches; WNG, extremos; STR,
//     centrodelanteros). Desde la v3.5.8 cada temporada tiene su puesto (archivo
//     de puestos del proyecto "Anuarios") y el premio de un puesto manda sobre
//     él (puestosPorPremios); si aun así figura en otro (DPOY), no se acomoda:
//     queda como aviso, para el usuario;
//   - equipos ideales (TOTS-D, TOTS-M, TOTS-A): entre los 5 mejores de su línea;
//   - ROY: entre los 3 mejores de los que debutaron; All-Rookie, entre los 8
//     (si no debutó ese año, aviso);
//   - MIP: 3 más que la temporada anterior (y, al final, nunca menos de uno
//     más: el premio dice que mejoró).
//   "Entre los N mejores" = un punto arriba del que ocupa ese lugar entre los
//   que no tienen ese premio. Con varios premios el mismo año, cuenta el que
//   más pide.
//   Desde el 02/01/2027, un premio suma como mucho EMPUJON_TOPE (4, como el
//   freno) al que no tiene otro respaldo (el usuario: "Asegurate que los que no
//   figuran en esta lista no estén desproporcionadamente sobrevalorados"): si
//   una figura del año quedaba sin ese premio, el elegido subía 7 u 8 puntos
//   para pasarla (José Luis Rodríguez 1988, 69 → 76). Respaldo: las leyendas
//   (abajo; cuentan las listas mundiales), la lista de los mejores argentinos de
//   Glavisted (historicos/glavisted.json), 10 partidos en la Selección
//   (seleccion/lista.json) o el MVP de ese año. EMPUJON=libre arma como antes.
// - Freno (nerf): el titular (al menos la mitad de los partidos del que más
//   jugó ese año) sin ningún premio que estaba por encima de los premiados de
//   su línea en los equipos ideales (los arqueros: del Golden Glove) baja la
//   mitad de lo que se pasaba, como mucho 4 (la falta de premio dice menos que
//   un premio).
//   Las leyendas (tandas 1 y 2, las de la base y las de jerarquia.json) no tienen freno
//   (desde la v3.5.7).
// - Las temporadas de al lado (año anterior y siguiente) se mueven la mitad
//   (un año con premio no baja por estar al lado de un freno, desde la v3.5.7),
//   como el "ovrFijado" de los retirados de la planilla (sin "montaña rusa");
//   el MIP, solo la siguiente.
// Solo en las temporadas con premios a mano. Golden Boot (los goles son los
// reales), Playmaker (las asistencias son los pases de gol reales desde la
// v3.5.6), FMVP, LMVP, SUB y los premios libres no mueven el OVR (sí cuentan
// como premio para el freno).
export const FRENO_TOPE = 4;
export const EMPUJON_TOPE = process.env.EMPUJON === "libre" ? Infinity : 4;

const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().replace(/\s+/g, " ").trim();

export const LINEA: Record<string, string> = { C: "ARQ", FC: "CEN", PF: "CEN", GF: "LAT", G: "MED", SG: "MED", PG: "OFE", SF: "OFE", F: "DEL" };
const NOMBRE_LINEA: Record<string, string> = { ARQ: "arqueros", CEN: "centrales", LAT: "laterales", MED: "volantes", OFE: "ofensivos", DEL: "delanteros" };

type Regla = { entre: "temporada" | "linea" | "puesto" | "debutantes"; puesto: number };
export const REGLAS: Record<string, Regla> = {
	BDO: { entre: "temporada", puesto: 3 },
	"Golden Glove": { entre: "puesto", puesto: 2 },
	DPOY: { entre: "puesto", puesto: 2 },
	STR: { entre: "puesto", puesto: 2 },
	WNG: { entre: "puesto", puesto: 2 },
	N10: { entre: "puesto", puesto: 2 },
	MID: { entre: "puesto", puesto: 2 },
	FB: { entre: "puesto", puesto: 2 },
	CB: { entre: "puesto", puesto: 2 },
	"TOTS-D": { entre: "linea", puesto: 5 },
	"TOTS-M": { entre: "linea", puesto: 5 },
	"TOTS-A": { entre: "linea", puesto: 5 },
	ROY: { entre: "debutantes", puesto: 3 },
	"All-Rookie": { entre: "debutantes", puesto: 8 },
};
export const MIP_SUBA = 3;
// Puestos de cada premio de un puesto (MID: hasta 1961 también los medios de la
// pirámide, que en el archivo están como laterales, GF)
export const PUESTOS = (premio: string, s: number): { pos: string[]; texto: string } | undefined =>
	({
		"Golden Glove": { pos: ["C"], texto: "arqueros" },
		DPOY: { pos: ["FC", "PF", "GF", "G"], texto: "defensores (centrales, laterales y volantes centrales)" },
		CB: { pos: ["FC", "PF"], texto: "centrales" },
		FB: { pos: ["GF"], texto: "laterales" },
		MID: s < 1962 ? { pos: ["G", "SG", "GF"], texto: "volantes y medios" } : { pos: ["G", "SG"], texto: "volantes" },
		N10: { pos: ["PG"], texto: "enganches" },
		WNG: { pos: ["SF"], texto: "extremos" },
		STR: { pos: ["F"], texto: "centrodelanteros" },
	})[premio];

// Un histórico de las tandas, con el nombre y el año de nacimiento que tiene en
// el archivo (los que usa la lista de premios)
// "leyenda": sin frenos (desde la v3.5.7; el usuario, 06/12: "Sin frenos para
// las leyendas"; Moreno no ganó el de 1938 "solo porque existió Arsenio Erico")
// "respaldo": el empujón de un premio, sin tope (desde el 02/01/2027)
export type Historico = { e: any; nombre: string; nac: number; leyenda?: boolean; respaldo?: boolean };

// Puesto de una temporada (desde la v3.5.8: "posTemp", del archivo de puestos
// del proyecto "Anuarios"; si no, el de la carrera)
export const posDe = (h: Historico, s: number): string => h.e.posTemp?.[s] ?? h.e.pos;
// Las temporadas de los históricos en premios/a-mano.json: desde el
// 29/12/2026 también está 2026 (el usuario mandó sus premios), que es de los
// jugadores de hoy: sus premios no mueven a nadie de las tandas
export const PRIMERA_DE_HOY = 2026;
const temporadasHistoricas = (aMano: any) =>
	Object.keys(aMano.temporadas ?? {})
		.map(Number)
		.filter((s) => s < PRIMERA_DE_HOY)
		.sort((a, b) => a - b);
const filaDe = (h: Historico, s: number) => h.e.temporadas.find((t: any) => t.temporada === s);
const clubesDe = (h: Historico, s: number) => new Set(h.e.carrera.filter((c: any) => c.temporada === s).map((c: any) => c.club));
const indice = (hs: Historico[]) => {
	const porNombre = new Map<string, Historico[]>();
	for (const h of hs) {
		const k = norm(h.nombre);
		porNombre.set(k, [...(porNombre.get(k) ?? []), h]);
	}
	return porNombre;
};
// El histórico de un ganador de la lista (por nombre, año y club); undefined
// si no es uno solo
const ganadorDe = (porNombre: Map<string, Historico[]>, g: { nombre: string; club?: string; nac?: number }, s: number) => {
	let cands = (porNombre.get(norm(g.nombre)) ?? []).filter((h) => !g.nac || h.nac === g.nac);
	if (cands.length > 1 && g.club) {
		const ahi = cands.filter((h) => clubesDe(h, s).has(g.club));
		if (ahi.length > 0) {
			cands = ahi;
		}
	}
	if (cands.length > 1) {
		cands = cands.filter((h) => filaDe(h, s));
	}
	return cands.length === 1 ? cands[0] : undefined;
};

// Los ganadores de un premio (por su nombre corto de la gala), temporada por
// temporada (desde el 12/12/2026: el FMVP, para los playoffs de 1931-1989)
export const ganadoresDelPremio = (hs: Historico[], aMano: any, gala: { name: string; shortName: string }[], sn: string) => {
	const corto = (premio: string) => gala.find((a) => norm(a.shortName) === norm(premio) || norm(a.name) === norm(premio))?.shortName;
	const porNombre = indice(hs);
	const res = new Map<number, Historico[]>();
	for (const s of temporadasHistoricas(aMano)) {
		for (const { premio, ganadores } of aMano.temporadas[s]) {
			if (corto(premio) !== sn) {
				continue;
			}
			for (const g of ganadores) {
				const h = ganadorDe(porNombre, g, s);
				if (!h) {
					throw new Error(`${s} ${sn}: no encuentro a ${g.nombre} en las tandas`);
				}
				res.set(s, [...(res.get(s) ?? []), h]);
			}
		}
	}
	return res;
};

// Un premio de un puesto dice dónde jugó el ganador ese año (desde la v3.5.8):
// si el archivo de puestos lo pone en otro, la temporada pasa al puesto del
// premio (el segundo puesto de ese año, si es uno del premio; si no, el
// principal del premio) y el de antes queda como segundo puesto. Los arqueros
// no se mueven
const PUESTO_DEL_PREMIO: Record<string, string> = { CB: "FC", FB: "GF", MID: "SG", N10: "PG", WNG: "SF", STR: "F" };
export const puestosPorPremios = (hs: Historico[], aMano: any, gala: { name: string; shortName: string }[]) => {
	const corto = (premio: string) => gala.find((a) => norm(a.shortName) === norm(premio) || norm(a.name) === norm(premio))?.shortName;
	const porNombre = indice(hs);
	const cambios: string[] = [];
	for (const s of temporadasHistoricas(aMano)) {
		for (const { premio, ganadores } of aMano.temporadas[s]) {
			const sn = corto(premio);
			if (!sn || !PUESTO_DEL_PREMIO[sn]) {
				continue;
			}
			const ps = PUESTOS(sn, s)!;
			for (const g of ganadores) {
				const h = ganadorDe(porNombre, g, s);
				if (!h || !filaDe(h, s) || ps.pos.includes(posDe(h, s)) || posDe(h, s) === "C") {
					continue;
				}
				const otro = h.e.posOtro?.[s];
				const antes = posDe(h, s);
				const pos = otro && ps.pos.includes(otro) ? otro : PUESTO_DEL_PREMIO[sn]!;
				cambios.push(`${s} ${sn}: ${h.nombre} (${h.nac}) ${antes}${otro ? `/${otro}` : ""} → ${pos}/${antes}`);
				h.e.posTemp[s] = pos;
				// El de antes queda como segundo puesto de ese año
				h.e.posOtro ??= {};
				h.e.posOtro[s] = antes;
				// (desde el 21/12/2026 (2): el dorsal de ese año va con el puesto
				// del premio, no con el lugar de la formación; el usuario: "darle
				// la #5 a un jugador que ese mismo año ganó el premio al mejor N10")
				h.e.posPorPremio ??= {};
				h.e.posPorPremio[s] = sn;
			}
		}
	}
	return cambios;
};

export const ajustarPorPremios = (hs: Historico[], aMano: any, gala: { name: string; shortName: string }[]) => {
	const corto = (premio: string) => gala.find((a) => norm(a.shortName) === norm(premio) || norm(a.name) === norm(premio))?.shortName;
	const porNombre = indice(hs);
	const fila = filaDe;
	const debut = (h: Historico) => Math.min(...h.e.carrera.map((c: any) => c.temporada));
	// OVR de la tanda, antes de los premios
	const original = new Map<any, number>();
	for (const h of hs) {
		for (const t of h.e.temporadas) {
			original.set(t, t.ovr);
		}
	}
	const motivo = new Map<any, string>();
	const avisos: string[] = [];
	const playmaker: { h: Historico; temporada: number }[] = [];

	// 1. Cada premio, con su ganador y lo que pide
	type Pide = { h: Historico; t: any; s: number; sn: string; grupo?: Historico[]; clave?: string; puesto?: number; texto?: string };
	const pedidos: Pide[] = [];
	// Quién tuvo algún premio cada temporada (para el freno) y los premiados de
	// los equipos ideales por línea (y el Golden Glove)
	const premiadosDe = new Map<number, Set<Historico>>();
	const idealesDe = new Map<string, Historico[]>();
	const temporadas = temporadasHistoricas(aMano);
	for (const s of temporadas) {
		const jugaron = hs.filter((h) => fila(h, s));
		for (const { premio, ganadores } of aMano.temporadas[s]) {
			const sn = corto(premio);
			if (!sn) {
				continue; // premio libre
			}
			for (const g of ganadores) {
				const h = ganadorDe(porNombre, g, s);
				if (!h) {
					avisos.push(`${s} ${sn}: ${g.nombre} no es un histórico de las tandas (no se acomoda)`);
					continue;
				}
				premiadosDe.set(s, (premiadosDe.get(s) ?? new Set()).add(h));
				if (sn.startsWith("TOTS-") || sn === "Golden Glove") {
					const k = sn === "Golden Glove" ? `${s}|Golden Glove` : `${s}|${LINEA[posDe(h, s)]}`;
					idealesDe.set(k, [...(idealesDe.get(k) ?? []), h]);
				}
				const t = fila(h, s);
				if (!t) {
					avisos.push(`${s} ${sn}: ${g.nombre} no tiene esa temporada en su carrera`);
					continue;
				}
				if (sn === "Playmaker Award") {
					playmaker.push({ h, temporada: s });
					continue;
				}
				if (sn === "MIP") {
					pedidos.push({ h, t, s, sn });
					continue;
				}
				const regla = REGLAS[sn];
				if (!regla) {
					continue;
				}
				if (regla.entre === "temporada") {
					pedidos.push({ h, t, s, sn, grupo: jugaron, clave: `${s}|temporada`, puesto: regla.puesto, texto: "de la temporada" });
				} else if (regla.entre === "puesto") {
					const ps = PUESTOS(sn, s)!;
					if (!ps.pos.includes(posDe(h, s))) {
						avisos.push(`${s} ${sn}: ${h.nombre} figura como ${posDe(h, s)}, fuera de los ${ps.texto} (no se acomoda)`);
						continue;
					}
					const grupo = jugaron.filter((x) => ps.pos.includes(posDe(x, s)));
					pedidos.push({ h, t, s, sn, grupo, clave: `${s}|${ps.pos.join(",")}`, puesto: regla.puesto, texto: `de los ${ps.texto}` });
				} else if (regla.entre === "linea") {
					const lin = LINEA[posDe(h, s)]!;
					const grupo = jugaron.filter((x) => LINEA[posDe(x, s)] === lin);
					pedidos.push({ h, t, s, sn, grupo, clave: `${s}|${lin}`, puesto: regla.puesto, texto: `de los ${NOMBRE_LINEA[lin]}` });
				} else {
					if (debut(h) !== s) {
						avisos.push(`${s} ${sn}: ${h.nombre} debutó en ${debut(h)} (no se acomoda)`);
						continue;
					}
					const grupo = jugaron.filter((x) => debut(x) === s);
					pedidos.push({ h, t, s, sn, grupo, clave: `${s}|debut`, puesto: regla.puesto, texto: "de los que debutaron" });
				}
			}
		}
	}

	// 2. Empujones, con los OVR de la tanda. Cada ganador se compara con los que
	// no tienen ese premio en ese grupo: un punto arriba del que ocupa su lugar
	// entre ellos, descontando los lugares de los otros premiados del grupo
	const ganadores = new Map<string, Set<Historico>>();
	for (const x of pedidos) {
		if (x.clave) {
			ganadores.set(x.clave, (ganadores.get(x.clave) ?? new Set()).add(x.h));
		}
	}
	const propio = new Map<any, number>(); // cambio de la temporada por sus premios
	const mover = (t: any, d: number, texto: string) => {
		if (d !== 0 && Math.abs(d) > Math.abs(propio.get(t) ?? 0)) {
			propio.set(t, d);
			motivo.set(t, texto);
		}
	};
	const conMvp = new Set(pedidos.filter((x) => x.sn === "BDO").map((x) => x.t));
	let conTope = 0;
	for (const x of pedidos) {
		let meta: number | undefined;
		let texto: string;
		if (x.sn === "MIP") {
			const antes = x.h.e.temporadas.filter((y: any) => y.temporada < x.s).at(-1);
			if (!antes) {
				continue;
			}
			meta = original.get(antes)! + MIP_SUBA;
			texto = `MIP ${x.s}: ${MIP_SUBA} más que en ${antes.temporada} (${meta})`;
		} else {
			const premiados = ganadores.get(x.clave!)!;
			const otros = x
				.grupo!.filter((y) => !premiados.has(y))
				.map((y) => original.get(fila(y, x.s))!)
				.sort((a, b) => b - a);
			const lugar = Math.max(1, x.puesto! - (premiados.size - 1));
			const umbral = otros[lugar - 1];
			if (umbral === undefined) {
				continue;
			}
			meta = umbral + 1;
			texto = `${x.sn} ${x.s}: entre los ${x.puesto} mejores ${x.texto} sería ${meta}`;
		}
		const falta = meta - original.get(x.t)!;
		if (falta > 0) {
			const mitad = Math.ceil(falta / 2);
			if (mitad > EMPUJON_TOPE && !x.h.leyenda && !x.h.respaldo && !conMvp.has(x.t)) {
				conTope += 1;
				mover(x.t, EMPUJON_TOPE, `${texto}; sube ${EMPUJON_TOPE} (el tope sin otro respaldo; la mitad eran ${mitad})`);
			} else {
				mover(x.t, mitad, `${texto}; sube la mitad`);
			}
		}
	}

	// 3. Frenos: titulares sin ningún premio por encima de los premiados de su
	// línea en los equipos ideales (arqueros: el Golden Glove)
	let frenos = 0;
	for (const s of temporadas) {
		const jugaron = hs.filter((h) => fila(h, s));
		const pj = (h: Historico) => h.e.carrera.filter((c: any) => c.temporada === s).reduce((a: number, c: any) => a + c.pj, 0);
		const maxPj = Math.max(...jugaron.map(pj));
		const conPremio = premiadosDe.get(s) ?? new Set();
		const finalDe = (h: Historico) => original.get(fila(h, s))! + (propio.get(fila(h, s)) ?? 0);
		for (const lin of Object.keys(NOMBRE_LINEA)) {
			const premiados = (lin === "ARQ" ? idealesDe.get(`${s}|Golden Glove`) : idealesDe.get(`${s}|${lin}`)) ?? [];
			if (premiados.length === 0) {
				continue;
			}
			const ref = Math.min(...premiados.map(finalDe));
			for (const h of jugaron) {
				if (LINEA[posDe(h, s)] !== lin || conPremio.has(h) || h.leyenda || pj(h) < maxPj / 2) {
					continue;
				}
				const t = fila(h, s);
				const exceso = original.get(t)! - ref;
				if (exceso > 0) {
					const d = -Math.min(FRENO_TOPE, Math.ceil(exceso / 2));
					mover(t, d, `sin premios en ${s} y por encima de los premiados de su línea (${ref}); baja la mitad, como mucho ${FRENO_TOPE}`);
					frenos += 1;
				}
			}
		}
	}

	// 4. Las temporadas de al lado, la mitad (el MIP, solo la siguiente); si
	// tienen su propio cambio, queda el suyo
	const actual = new Map(original);
	for (const [t, d] of propio) {
		actual.set(t, original.get(t)! + d);
	}
	const alLado = new Map<any, number>();
	for (const h of hs) {
		for (const t of h.e.temporadas) {
			const d = propio.get(t);
			if (!d) {
				continue;
			}
			const esMip = motivo.get(t)!.startsWith("MIP");
			for (const dif of esMip ? [1] : [-1, 1]) {
				const v = fila(h, t.temporada + dif);
				const m = Math.round(d / 2);
				// Un año con premio no baja por estar al lado de un freno (desde la
				// v3.5.7: Rattín, MID 1962 y 1964, bajaba por el freno de 1963)
				if (m < 0 && premiadosDe.get(t.temporada + dif)?.has(h)) {
					continue;
				}
				if (v && !propio.has(v) && m !== 0 && Math.abs(m) > Math.abs(alLado.get(v) ?? 0)) {
					alLado.set(v, m);
					motivo.set(v, `al lado de ${t.temporada} (${d > 0 ? "+" : ""}${d}), la mitad`);
				}
			}
		}
	}
	for (const [v, m] of alLado) {
		actual.set(v, original.get(v)! + m);
	}
	// El MIP tiene que mostrar una mejora: al menos un punto más que el año
	// anterior, con los valores ya movidos
	for (const x of pedidos) {
		if (x.sn !== "MIP") {
			continue;
		}
		const antes = x.h.e.temporadas.filter((y: any) => y.temporada < x.s).at(-1);
		if (antes && actual.get(x.t)! <= actual.get(antes)!) {
			actual.set(x.t, actual.get(antes)! + 1);
			motivo.set(x.t, `MIP ${x.s}: al menos uno más que en ${antes.temporada} (${actual.get(antes)})`);
		}
	}
	const cambios: string[] = [];
	for (const h of hs) {
		for (const t of h.e.temporadas) {
			if (actual.get(t) !== t.ovr) {
				cambios.push(`${h.nombre} (${h.nac}) ${t.temporada}: OVR ${t.ovr} → ${actual.get(t)}; ${motivo.get(t)}`);
				t.ovrSinPremios = t.ovr;
				t.ovr = actual.get(t);
			}
		}
	}
	return {
		cambios,
		avisos,
		playmaker,
		frenos,
		conTope,
		// quién tuvo algún premio cada temporada (desde el 14/12/2026: la
		// corrección de la montaña rusa mueve esas temporadas lo menos posible)
		premiadosDe,
		subidas: [...propio.values()].filter((d) => d > 0).length,
		bajadas: [...propio.values()].filter((d) => d < 0).length,
		alLado: alLado.size,
	};
};
