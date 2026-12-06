// OVR de los históricos acorde a los premios a mano (desde la v3.5.5; el
// usuario, 06/12/2026: "Los valores (tanto de OVR como internos y
// estadísticas) tendrán que seguir una cierta lógica con lo que estamos
// evaluando en los awards"). Lo usa historicos.ts antes de armar los ratings y
// la carrera de cada temporada, así los ratings (internos) y las estadísticas
// salen del OVR ya acomodado.
//
// El premio pone un piso al OVR de esa temporada (nunca lo baja): el ganador
// queda, como mínimo, un punto por encima del que ocupa ese puesto entre los
// demás (de a rondas: si otro sube por su premio, se vuelve a mirar):
// - Ballon d'Or: entre los 3 mejores de la temporada (todas las líneas);
// - los de un puesto: entre los 2 mejores de ese puesto (Golden Glove, los
//   arqueros; DPOY, centrales, laterales y volantes centrales; CB, centrales;
//   FB, laterales; MID, volantes y, hasta 1961, los medios de la pirámide, que
//   están como laterales; N10, enganches; WNG, extremos; STR,
//   centrodelanteros). Si el ganador figura en otro puesto (Ferreyra, extremo,
//   DPOY 1943), no se acomoda: queda en la revisión, para el usuario;
// - equipos ideales (TOTS-D, TOTS-M, TOTS-A): entre los 5 mejores de su línea
//   (arqueros, centrales, laterales, volantes, ofensivos, delanteros, como en
//   historicos-ovr-temporada.py);
// - ROY: entre los 3 mejores de los que debutaron esa temporada; All-Rookie,
//   entre los 8 mejores (si no debutó ese año según su carrera, no hay piso:
//   queda en la revisión);
// - MIP: 3 más que la temporada anterior.
// Las temporadas de al lado (año anterior y siguiente) suben la mitad, como el
// "ovrFijado" de los retirados de la planilla (sin "montaña rusa"); el MIP,
// solo la siguiente.
// Las asistencias del Playmaker Award (el más asistidor de la temporada) las
// acomoda historicos.ts con las estadísticas ya armadas. Golden Boot (los
// goles son los reales), FMVP, LMVP, SUB y los premios libres no tocan nada.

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
export type Historico = { e: any; nombre: string; nac: number };

export const ajustarPorPremios = (hs: Historico[], aMano: any, gala: { name: string; shortName: string }[]) => {
	const corto = (premio: string) => gala.find((a) => norm(a.shortName) === norm(premio) || norm(a.name) === norm(premio))?.shortName;
	const porNombre = new Map<string, Historico[]>();
	for (const h of hs) {
		const k = norm(h.nombre);
		porNombre.set(k, [...(porNombre.get(k) ?? []), h]);
	}
	const fila = (h: Historico, s: number) => h.e.temporadas.find((t: any) => t.temporada === s);
	const clubes = (h: Historico, s: number) => new Set(h.e.carrera.filter((c: any) => c.temporada === s).map((c: any) => c.club));
	const debut = (h: Historico) => Math.min(...h.e.carrera.map((c: any) => c.temporada));
	// OVR de la tanda, antes de los pisos, y el de ahora (sube de a rondas)
	const original = new Map<any, number>();
	for (const h of hs) {
		for (const t of h.e.temporadas) {
			original.set(t, t.ovr);
		}
	}
	const actual = new Map(original);
	const motivo = new Map<any, string>();
	const avisos: string[] = [];
	const playmaker: { h: Historico; temporada: number }[] = [];

	// 1. Cada premio, con su ganador y lo que pide
	type Pide = { h: Historico; t: any; s: number; sn: string; grupo?: Historico[]; clave?: string; puesto?: number; texto?: string };
	const pedidos: Pide[] = [];
	const temporadas = Object.keys(aMano.temporadas ?? {}).map(Number).sort((a, b) => a - b);
	for (const s of temporadas) {
		const jugaron = hs.filter((h) => fila(h, s));
		for (const { premio, ganadores } of aMano.temporadas[s]) {
			const sn = corto(premio);
			if (!sn) {
				continue; // premio libre
			}
			for (const g of ganadores) {
				let cands = (porNombre.get(norm(g.nombre)) ?? []).filter((h) => !g.nac || h.nac === g.nac);
				if (cands.length > 1 && g.club) {
					const ahi = cands.filter((h) => clubes(h, s).has(g.club));
					if (ahi.length > 0) {
						cands = ahi;
					}
				}
				if (cands.length > 1) {
					cands = cands.filter((h) => fila(h, s));
				}
				if (cands.length !== 1) {
					avisos.push(`${s} ${sn}: ${g.nombre} no es un histórico de las tandas (no se acomoda)`);
					continue;
				}
				const h = cands[0]!;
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
					if (!ps.pos.includes(h.e.pos)) {
						avisos.push(`${s} ${sn}: ${h.nombre} figura como ${h.e.pos}, fuera de los ${ps.texto} (no se acomoda)`);
						continue;
					}
					const grupo = jugaron.filter((x) => ps.pos.includes(x.e.pos));
					pedidos.push({ h, t, s, sn, grupo, clave: `${s}|${ps.pos.join(",")}`, puesto: regla.puesto, texto: `de los ${ps.texto}` });
				} else if (regla.entre === "linea") {
					const lin = LINEA[h.e.pos]!;
					const grupo = jugaron.filter((x) => LINEA[x.e.pos] === lin);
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

	// 2. Pisos, de a rondas hasta que nada cambia: cuando uno sube, los
	// umbrales de los demás se miran con los OVR de ahora (Lacasia, STR 1950,
	// quedaba 5.º de los centrodelanteros porque subían otros con sus premios).
	// Cada ganador se compara con los que no tienen premio en ese grupo: tiene
	// que quedar un punto arriba del que ocupa su lugar entre ellos, descontando
	// los lugares de los otros premiados del grupo (con seis medios en los
	// equipos ideales no entran todos entre los 5 mejores: quedan arriba de
	// todos los demás). Así los premiados no se empujan entre ellos
	const ganadores = new Map<string, Set<Historico>>();
	for (const x of pedidos) {
		if (x.clave) {
			ganadores.set(x.clave, (ganadores.get(x.clave) ?? new Set()).add(x.h));
		}
	}
	const subir = (t: any, ovr: number, texto: string) => {
		if (ovr > actual.get(t)!) {
			actual.set(t, ovr);
			motivo.set(t, texto);
			return true;
		}
		return false;
	};
	let ronda = 0;
	for (let cambio = true; cambio && ronda < 50; ronda++) {
		cambio = false;
		for (const x of pedidos) {
			if (x.sn === "MIP") {
				const antes = x.h.e.temporadas.filter((y: any) => y.temporada < x.s).at(-1);
				if (antes) {
					cambio = subir(x.t, actual.get(antes)! + MIP_SUBA, `MIP ${x.s}: ${MIP_SUBA} más que en ${antes.temporada} (${actual.get(antes)})`) || cambio;
				}
				continue;
			}
			const premiados = ganadores.get(x.clave!)!;
			const otros = x
				.grupo!.filter((y) => !premiados.has(y))
				.map((y) => actual.get(fila(y, x.s))!)
				.sort((a, b) => b - a);
			// Un punto más que el que ocupa ese lugar (empatado, en las listas del
			// juego podía quedar 5.º)
			const lugar = Math.max(1, x.puesto! - (premiados.size - 1));
			const umbral = otros[lugar - 1];
			if (umbral !== undefined) {
				cambio = subir(x.t, umbral + 1, `${x.sn} ${x.s}: entre los ${x.puesto} mejores ${x.texto} (${umbral + 1})`) || cambio;
			}
		}
		// Las temporadas de al lado, la mitad de lo que subió la del premio (el
		// MIP, solo la siguiente)
		for (const x of pedidos) {
			const d = actual.get(x.t)! - original.get(x.t)!;
			if (d <= 0) {
				continue;
			}
			for (const dif of x.sn === "MIP" ? [1] : [-1, 1]) {
				const v = fila(x.h, x.s + dif);
				if (v) {
					cambio = subir(v, original.get(v)! + Math.round(d / 2), `al lado de ${x.s} (${x.sn}), la mitad`) || cambio;
				}
			}
		}
	}
	if (ronda >= 50) {
		throw new Error("premios-valores: los pisos no se estabilizan");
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
	return { cambios, avisos, playmaker, rondas: ronda };
};
