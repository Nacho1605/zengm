// Siglas y nombres como los dejó el usuario en el juego (26/11, sobre la
// v2.27.6: "All-Defense", "All-Midfield", "All-Attack" y "All-Rookie" para los
// equipos de la temporada; 25/11, sobre la v2.26.1: "Playmaker Award" y "Team of the Season – D/M/A"; antes, sobre la
// v2.24.5): "Golden Boot", "Golden Glove", "ROY", "TOTS-D/M/A", "All-Rookie",
// "Midfielder of the Year", "Finals MVP"; sacó Iron Man y Semifinal MVP.
// Premios de fin de temporada de la liga ("gala"; desde la v2.24.2, segunda
// versión en la v2.24.3 con lo que mostraron dos temporadas simuladas por el
// usuario). Nombres en inglés por ahora (pedido del usuario, 24/11). Ver
// data/argentina/premios.md.
//
// Bases (el motor juega básquet por dentro, ver activar-futbol.ts):
// - Nunca se usan las WS (ws, ows): con 11 en cancha, una cuenta del motor
//   (qAst, con un 5 fijo) las dispara en jugadores de pocos minutos que
//   convierten mucho (caso Barbieri, All-Star con 12 minutos).
// - Medidas en la escala de la liga: PER (15 = promedio), BPM ofensivo y
//   defensivo (0 = promedio) y % de victorias.
// - Participación: minutos jugados sobre un umbral, con tope 1 y elevada a una
//   potencia: el que jugó poco no gana aunque sus números por minuto sean
//   enormes. 2700' = 30 partidos completos de 43; desde la v3.7.4 (32
//   partidos por temporada desde 2026, 28 de zona y 4 contra la otra), todos
//   los umbrales de minutos y partidos en la misma proporción (× 32/43, ver
//   enTemporada): 2700' → 2010', 1800' → 1340', 900' → 670', 600' → 445' y
//   20 partidos → 15. Las fórmulas se calibraron con 43.
// - Cada puesto pesa distinto lo ofensivo y lo defensivo. En el motor, los
//   centrales y el arquero juntan rebotes y tapones (su BPM defensivo sube) y
//   los mediapuntas, asistencias: por eso los premios que mezclan puestos
//   llevan un factor por puesto (lo que mostraron las simulaciones: ningún
//   delantero en el equipo ideal de ataque, ningún lateral en el de defensa,
//   un arquero figura de semifinal).

// Peso de lo ofensivo y lo defensivo según el puesto (C arquero, FC/PF
// centrales, GF laterales, G pivote, SG volante, PG mediapunta, SF extremo,
// F delantero)
export const PESOS: Record<string, [number, number]> = {
	F: [0.85, 0.15],
	SF: [0.75, 0.25],
	PG: [0.7, 0.3],
	SG: [0.5, 0.5],
	G: [0.35, 0.65],
	GF: [0.35, 0.65],
	FC: [0.2, 0.8],
	PF: [0.2, 0.8],
	C: [0.1, 0.9],
};
// Peso del puesto en los premios de toda la liga (como en el fútbol: los
// grandes premios los ganan sobre todo los que atacan)
// v2.24.4, con la temporada simulada de la v2.24.3: en el motor los
// mediapuntas juntan muchos números (6 de los 10 primeros del Ballon d'Or) y
// un arquero quedó 7.º. v2.24.6, calibrado con la liga exportada del usuario
// (dos temporadas en la v2.24.5; las cuentas de calibrar.ts dan los mismos
// puestos que el juego): con nueve 1,2, mediapunta 0,88 y arquero 0,6, los 10
// primeros quedan mezclados (2026: 4 extremos, 3 mediapuntas, 2 nueves y un
// pivote; 2027: 5 mediapuntas, 3 extremos y 2 nueves) y los ganadores no cambian
export const PRESTIGIO: Record<string, number> = {
	F: 1.2,
	SF: 1,
	PG: 0.88,
	SG: 0.96,
	G: 0.92,
	GF: 0.88,
	FC: 0.85,
	PF: 0.85,
	C: 0.6,
};
const PUESTOS = Object.keys(PESOS);
// (los de la gala nueva, en el orden de los puestos del juego)
const PUESTOS_JUEGO = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"];
const FUERA = "-1000 + 0*gp";

// Factores por puesto de los premios que mezclan puestos (los puestos que no
// están, afuera). Hasta el 29/12/2026 (11), estos (PREMIOS_FACTORES=v3.11.7
// arma con ellos): Balón de Oro con PRESTIGIO, ROY y All-Rookie con PRESTIGIO
// y el arquero en 0,45, etc.
export const FACTORES_V3_11_7: Record<string, Record<string, number>> = {
	BDO: { ...PRESTIGIO },
	ROY: { ...PRESTIGIO, C: 0.45 },
	"All-Rookie": { ...PRESTIGIO, C: 0.45 },
	// Pivote 0,75: con 0,85 Paredes igual ganó en 2026
	DPOY: { FC: 1, PF: 1, GF: 1.12, G: 0.75 },
	// El revulsivo es casi siempre de mitad de cancha para adelante; el
	// arquero suplente, afuera
	SUB: { F: 1, SF: 1, PG: 1, SG: 0.95, G: 0.95, GF: 0.9, FC: 0.85, PF: 0.85 },
	MID: { G: 1.05, SG: 1 },
	CB: { FC: 1, PF: 1 },
	// Los laterales sacan entre 60% y 66% de lo que sacan los centrales (dos
	// temporadas simuladas): con 1,5 salen en promedio dos o tres de cada uno
	// (en un equipo de 5 no se pueden fijar puestos)
	"TOTS-D": { FC: 1, PF: 1, GF: 1.5 },
	// Los mediapuntas sacan ~1,75 veces lo de pivotes y volantes: con 0,55
	// queda un medio mezclado (en promedio, dos enganches)
	"TOTS-M": { G: 1, SG: 1.05, PG: 0.55 },
	// Con +20%, dos nueves y tres extremos en las dos temporadas de la liga
	// del usuario (con +10%, uno solo en 2026)
	"TOTS-A": { SF: 1, F: 1.2 },
};
// Desde el 29/12/2026 (11) (el usuario: "Libertad creativa para corregir
// cosas", con sus ligas simuladas 2027 → 2040 y 2027 → 2068): en las 54
// temporadas simuladas, con los de arriba, el Balón de Oro iba casi todo a
// enganches, extremos y nueves (ningún arquero ni defensor), el SUB a los
// enganches (81 %), el DPOY y el TOTS-D a los laterales (35 % y 74 %), el
// TOTS-M a los pivotes (48 %, 21 % de enganches) y el ROY a los centrales y
// enganches. Con estos, cada premio se reparte por puesto como los que dio el
// usuario en 1967-2026 (el TOTS-D, 3 centrales y 2 laterales, su regla desde
// 1962): premios-calibracion/sim-calibrar-puestos.ts, con los tres primeros de
// cada año en los premios de uno; los dos centrales con el mismo factor; el
// promedio de cada premio, como antes (así el % de victorias pesa lo mismo).
// El arquero sigue afuera del DPOY y del SUB (en la historia del usuario, uno
// de cada cuatro DPOY es arquero: en las simulaciones, con el arquero adentro,
// ganaba de 15 % a 62 % según la época). Informe: simulacion-2068-analisis.md.
export const FACTORES: Record<string, Record<string, number>> = {
	// arquero 0,92: ~1 de cada 10 Balones de Oro (en la historia, 1 de cada 8)
	BDO: { C: 0.92, FC: 1.05, PF: 1.05, GF: 0.78, G: 0.92, SG: 0.99, PG: 0.71, SF: 0.77, F: 0.95 },
	ROY: { C: 0.45, FC: 0.65, PF: 0.65, GF: 1.09, G: 0.91, SG: 1.1, PG: 0.75, SF: 1.36, F: 1.03 },
	"All-Rookie": { C: 0.58, FC: 0.7, PF: 0.7, GF: 1.1, G: 0.86, SG: 1.11, PG: 0.72, SF: 1.22, F: 1.01 },
	DPOY: { FC: 1.01, PF: 1.01, GF: 0.96, G: 0.9 },
	SUB: { FC: 0.81, PF: 0.81, GF: 1.2, G: 1.14, SG: 1.1, PG: 0.59, SF: 0.87, F: 0.98 },
	MID: { G: 0.97, SG: 1.08 },
	CB: { FC: 1, PF: 1 },
	"TOTS-D": { FC: 1.12, PF: 1.12, GF: 1.27 },
	"TOTS-M": { G: 0.93, SG: 1, PG: 0.67 },
	"TOTS-A": { SF: 1.04, F: 1.16 },
};

// Umbral de minutos calibrado con 43 partidos, llevado a la temporada de hoy
// (redondeado a 5')
const PARTIDOS_CALIBRACION = 43;
const PARTIDOS_TEMPORADA = 32;
// Partidos con los que se arma la lista (conPartidos, al final)
let partidosTemporada = PARTIDOS_TEMPORADA;
const enTemporada = (minutos: number) => Math.round((minutos * partidosTemporada) / PARTIDOS_CALIBRACION / 5) * 5;
const participacion = (umbral: number, potencia: number) =>
	`min(1, gp*min/${enTemporada(umbral)})^${potencia}`;
// Rendimiento según el puesto: ataque (PER y BPM ofensivo) y defensa (BPM
// defensivo), los dos con promedio cerca de 2
const nucleo = (pos: string) => {
	const [o, d] = PESOS[pos]!;
	return `(${o}*(per/15 + (obpm + 3)/3) + ${d}*2*(dbpm + 3)/3)`;
};
// Temporada: rendimiento × participación × éxito del equipo
const temporada = (pos: string, factor: number, umbral = 2700) =>
	`${factor} * ${participacion(umbral, 1.5)} * ${nucleo(pos)} * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`;
// Fórmula por puesto: factor de cada puesto (los que no están, afuera)
const porPuesto = (
	factores: Record<string, number>,
	f: (pos: string, factor: number) => string,
) => Object.fromEntries(PUESTOS.map((p) => [p, p in factores ? f(p, factores[p]!) : FUERA]));
const solo = (pos: string[], factor = 1) => Object.fromEntries(pos.map((p) => [p, factor]));
// La fórmula "por defecto" (formula) de un premio con fórmula por puesto: la
// de su puesto principal. El juego no la usa (formulaByPos trae los 9 puestos
// y processAwards toma formulaByPos[pos] ?? formula), pero el visualizador del
// usuario (bbgm-league-explorer) lee solo "formula": con -1000 para todos veía
// cada carrera como un empate ("Photo finish" por 0,0 %, "lost by <0.1%"; el
// usuario, 13/12/2026). Con la del puesto principal, sus márgenes son los del
// juego en los premios de un puesto y se acercan en los de varios.
const factoresActuales = (): Record<string, Record<string, number>> =>
	process.env.PREMIOS_FACTORES === "v3.11.7" ? FACTORES_V3_11_7 : FACTORES;
const conPrincipal = (principal: string, formulaByPos: Record<string, string>) => ({
	formula: formulaByPos[principal]!,
	formulaByPos,
});

// Partido de playoffs: puntaje del partido, con lo que no entra en él
// (robos, tapones, asistencias), casi el doble si ganó y 45' para sumar
// completo. Arquero y centrales, con menos peso (sus rebotes inflan el
// puntaje del partido)
const SERIE: Record<string, number> = { ...PRESTIGIO, C: 0.4, FC: 0.8, PF: 0.8 };
const partido = (_pos: string, factor: number) =>
	`${factor} * (gmsc + 0.4*(stl + blk) + 0.3*ast) * (1 + 0.75*won) * min(1, min/45)`;

const premio = (
	shortName: string,
	name: string,
	showStats: "offense" | "defense",
	resto: Record<string, unknown>,
) => ({ shortName, name, showStats, ...resto });

// La gala hasta la v3.11.9 (PREMIOS_FORMULAS=v3.11.9 arma con ella; premiosConFactores
// la usa siempre: sus factores por puesto no existen en la nueva)
const armarPremiosV3119 = (F: Record<string, Record<string, number>> = factoresActuales()) => [
	// --- Los grandes
	premio("BDO", "Ballon d'Or", "offense", {
		actAs: "mvp",
		formula: temporada("SG", F.BDO!.SG ?? 1),
		formulaByPos: porPuesto(F.BDO!, temporada),
	}),
	// Uno por zona: el juego antepone el nombre corto de la zona
	// (Metropolitano / Federal, en cargar-plantel.ts)
	premio("ZPOY", "Player of the Year", "offense", {
		group: "conf",
		formula: temporada("SG", F.BDO!.SG ?? 1),
		formulaByPos: porPuesto(F.BDO!, temporada),
	}),
	premio("Golden Boot", "Golden Boot", "offense", {
		formula: "pts*gp*(0.85 + 0.3*tsp/100)",
	}),
	premio("Playmaker Award", "Playmaker of the Year", "offense", {
		formula: "ast*gp*(1 + astp/100) - 0.25*tov*gp",
	}),
	premio("Golden Glove", "Golden Glove", "defense", {
		...conPrincipal(
			"C",
			porPuesto(solo(["C"]), () =>
				`${participacion(2700, 1.2)} * ((dbpm + 3) + 0.3*blk + 0.08*drb + 0.1*stl) * (0.7 + 0.6*winp)`,
			),
		),
	}),
	premio("DPOY", "Defender of the Year", "defense", {
		...conPrincipal(
			"FC",
			porPuesto(
				F.DPOY!,
				(_pos, factor) =>
					`${factor} * ${participacion(2700, 1.5)} * (2*(dbpm + 3)/3 + 0.15*gs/max(gp, 1)) * (0.75 + 0.5*winp) + 0.25*seasonFraction*winp`,
			),
		),
	}),
	premio("ROY", "Breakthrough of the Year", "offense", {
		actAs: "roy",
		rookie: true,
		formula: temporada("SG", F.ROY!.SG ?? 1, 1800),
		formulaByPos: porPuesto(F.ROY!, (pos, f) => temporada(pos, f, 1800)),
	}),
	premio("SUB", "Super Sub of the Year", "offense", {
		bench: true,
		...conPrincipal(
			"F",
			porPuesto(
				F.SUB!,
				(_pos, f) =>
					`${f} * min(1, gp/${Math.round((20 * partidosTemporada) / PARTIDOS_CALIBRACION)}) * ${participacion(900, 1.2)} * (per/15 + (obpm + dbpm + 3)/3) * (0.85 + 0.3*winp)`,
			),
		),
	}),
	premio("MIP", "Most Improved Player", "offense", {
		mip: true,
		// Mejora de nivel, no de minutos: el umbral bajo (600') hace que pasar de
		// suplente a titular no cuente como progreso (en 2027 lo ganaba José
		// Sosa, de 42 años, por haber jugado más)
		formula: `${participacion(600, 0.5)} * (per/15 + (obpm + dbpm + 3)/3)`,
	}),
	// --- Los mejores de cada puesto
	premio("STR", "Striker of the Year", "offense", {
		...conPrincipal("F", porPuesto(solo(["F"]), temporada)),
	}),
	premio("WNG", "Winger of the Year", "offense", {
		...conPrincipal("SF", porPuesto(solo(["SF"]), temporada)),
	}),
	premio("N10", "Number 10 of the Year", "offense", {
		...conPrincipal("PG", porPuesto(solo(["PG"]), temporada)),
	}),
	premio("MID", "Midfielder of the Year", "offense", {
		...conPrincipal("SG", porPuesto(F.MID!, temporada)),
	}),
	premio("FB", "Full-Back of the Year", "defense", {
		...conPrincipal("GF", porPuesto(solo(["GF"]), temporada)),
	}),
	premio("CB", "Center-Back of the Year", "defense", {
		...conPrincipal("FC", porPuesto(F.CB!, temporada)),
	}),
	// --- Liguilla (playoffs). Sin el LMVP desde el 30/12/2026 (el usuario:
	// "Eliminaremos por completo el LMVP"; en la historia no había ninguno y en
	// las ligas simuladas era un segundo FMVP). LMVP=si arma con él, como hasta
	// la v3.11.8
	...(process.env.LMVP === "si"
		? [
				premio("LMVP", "Liguilla MVP", "offense", {
					statRange: "playoffs",
					formula: "(min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)",
					formulaByPos: porPuesto(
						SERIE,
						(_pos, f) => `${f} * (min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)`,
					),
				}),
			]
		: []),
	premio("FMVP", "Finals MVP", "offense", {
		statRange: -1,
		formula: partido("SG", 1),
		formulaByPos: porPuesto(SERIE, partido),
	}),
	// --- Equipos de la temporada (de a 5: así son en el juego). Con el Golden
	// Glove forman 16: arquero, defensa, medio y ataque
	premio("TOTS-D", "All-Defense", "defense", {
		numTeams: 1,
		...conPrincipal("FC", porPuesto(F["TOTS-D"]!, temporada)),
	}),
	premio("TOTS-M", "All-Midfield", "offense", {
		numTeams: 1,
		...conPrincipal("G", porPuesto(F["TOTS-M"]!, temporada)),
	}),
	premio("TOTS-A", "All-Attack", "offense", {
		numTeams: 1,
		...conPrincipal("SF", porPuesto(F["TOTS-A"]!, temporada)),
	}),
	premio("All-Rookie", "All-Rookie", "offense", {
		numTeams: 1,
		rookie: true,
		formula: temporada("SG", F["All-Rookie"]!.SG ?? 1, 1800),
		formulaByPos: porPuesto(F["All-Rookie"]!, (pos, f) => temporada(pos, f, 1800)),
	}),
];

// ---------------------------------------------------------------------------
// Fórmulas desde cero (30/12/2026 (4); el usuario: "Quiero que corrijas las
// fórmulas de los Awards que tenemos en el archivo desde cero"). Con las de
// arriba, en las dos ligas simuladas del usuario (2027-2039 y 2027-2067) el
// Balón de Oro iba al jugador de más OVR de la liga solo en el 37 % de las
// temporadas y al de un club de los tres primeros en el 38 % (en la historia
// del usuario, el 82 %), y en la historia la fórmula dejaba a sus MVP en el
// puesto 3 (mediana) y a sus DPOY en el 52 (Paredes 2026, MVP, en el 63).
// Ahora todos los premios salen de una sola medida, el nivel de la temporada
// de cada jugador en la escala del OVR, con los números que en el motor
// distinguen a los buenos de cada puesto (aprendidos de las 54 temporadas de
// las dos ligas simuladas: premios-calibracion/formulas-desde-cero.py):
//   nivel = base del puesto + peso × cada número (goles y asistencias, quites,
//   tapones, rebotes, pérdidas, cada 90'; y la diferencia de gol con él en
//   cancha, pm100, cada 100 posesiones),
// con los pesos con su signo (lo bueno suma, las pérdidas restan) y sin las
// WS. El premio = participación × (nivel − 40 + ventaja del puesto + equipo):
// - participación: minutos jugados sobre un umbral, con tope 1 y elevada a
//   1,5. 1950' con 43 partidos (1450' con 32: en el motor los mejores juegan
//   unos 60' por partido; con el umbral de antes, 2010', casi nadie sumaba
//   completo); los juveniles, 1345' (1000'), y el suplente, 900' (670') y
//   20 partidos (15), elevada a 1,2;
// - 40: el nivel de un suplente de la liga (así el que jugó la mitad de los
//   minutos no gana por números de pocos minutos);
// - ventaja del puesto (en puntos de OVR): la que hace que cada premio se
//   reparta por puesto como los premios del usuario de 1967-2026 (los tres
//   primeros de cada año en los premios de uno; el TOTS-D, 3 centrales y 2
//   laterales), como el 29/12/2026 con los factores;
// - equipo: 20 × (% de victorias − 0,5): el club que ganó el 75 % de los
//   puntos le suma 5; los premios de juveniles y del suplente, la mitad; el
//   MIP, nada.
// El Botín de Oro, los puntos de la temporada (los goles) y el Playmaker, las
// asistencias. La final (FMVP), el mismo nivel con los números de la serie
// (el +/- por partido), 45' por partido para sumar completo y × 1,5 el que
// ganó (× 0,5 el que perdió). Comprobado con la cuenta del juego sobre las
// dos ligas simuladas (la de arriba da los 968 ganadores de los 968
// premios-año que dio el juego) y contra la historia del usuario: informe
// data/argentina/premios/formulas-desde-cero-2026-12-30.md.
// Nivel de cada puesto, en la escala del OVR: base + peso de cada número (los que terminan en 90, cada 90 minutos)
export const NIVEL: Record<string, { base: number; peso: [string, number][] }> = {
	C: { base: 32.76, peso: [["pm100", 0.082], ["pts90", 0.189], ["ast90", 2.603], ["stl90", 8.313], ["drb90", 0.091], ["orb90", 0.902], ["tov90", -1.773], ["dbpm", 1.972]] },
	FC: { base: 29.64, peso: [["pm100", 0.111], ["pts90", 1.528], ["ast90", 1.527], ["stl90", 7.005], ["blk90", 0.74], ["drb90", 0.319], ["orb90", 1.139], ["tov90", -0.092]] },
	PF: { base: 29.91, peso: [["pm100", 0.128], ["pts90", 1.446], ["ast90", 1.49], ["stl90", 6.802], ["blk90", 1.245], ["drb90", 0.42], ["orb90", 0.921], ["tov90", -1.067]] },
	GF: { base: 33.12, peso: [["pm100", 0.117], ["pts90", 1.29], ["ast90", 0.776], ["stl90", 3.346], ["blk90", 2.466], ["drb90", 1.47], ["orb90", 2.022], ["tov90", -1.682]] },
	G: { base: 33.54, peso: [["pm100", 0.137], ["pts90", 1.189], ["ast90", 0.606], ["stl90", 5.583], ["blk90", 1.093], ["drb90", 1.683], ["orb90", 1.148], ["tov90", -2.275]] },
	SG: { base: 33.78, peso: [["pm100", 0.107], ["pts90", 0.907], ["ast90", 0.764], ["stl90", 5.325], ["blk90", 2.683], ["drb90", 1.434], ["orb90", 1.835], ["tov90", -2.318]] },
	PG: { base: 33.86, peso: [["pm100", 0.139], ["pts90", 0.791], ["ast90", 0.233], ["stl90", 6.002], ["blk90", 2.141], ["drb90", 3.851], ["orb90", 1.506], ["tov90", -3.239], ["obpm", 0.312]] },
	SF: { base: 28.77, peso: [["pm100", 0.131], ["pts90", 0.87], ["ast90", 0.597], ["stl90", 5.006], ["blk90", 3.469], ["drb90", 3.146], ["orb90", 2.278], ["tov90", -2.257], ["tsp", 0.057]] },
	F: { base: 28.84, peso: [["pm100", 0.126], ["pts90", 0.871], ["ast90", 1.982], ["stl90", 4.718], ["blk90", 1.782], ["drb90", 1.55], ["orb90", 2.555], ["tov90", -1.56]] },
};
// El mismo para la final (con los números de la serie: el +/- por partido en lugar del de cada 100 posesiones)
export const NIVEL_SERIE: Record<string, { base: number; peso: [string, number][] }> = {
	C: { base: 32.69, peso: [["pm90", 0.224], ["pts90", 0.071], ["ast90", 3.33], ["stl90", 9.911], ["blk90", 1.018], ["drb90", 0.143], ["orb90", 0.475], ["tov90", -2.087]] },
	FC: { base: 29.39, peso: [["pm90", 0.223], ["pts90", 1.608], ["ast90", 1.491], ["stl90", 6.956], ["blk90", 0.732], ["drb90", 0.329], ["orb90", 1.109], ["tov90", -0.187]] },
	PF: { base: 29.54, peso: [["pm90", 0.257], ["pts90", 1.542], ["ast90", 1.474], ["stl90", 6.756], ["blk90", 1.233], ["drb90", 0.431], ["orb90", 0.88], ["tov90", -1.169]] },
	GF: { base: 32.73, peso: [["pm90", 0.234], ["pts90", 1.313], ["ast90", 0.745], ["stl90", 3.497], ["blk90", 2.439], ["drb90", 1.545], ["orb90", 1.893], ["tov90", -1.707]] },
	G: { base: 32.91, peso: [["pm90", 0.276], ["pts90", 1.209], ["ast90", 0.584], ["stl90", 5.935], ["blk90", 1.109], ["drb90", 1.75], ["orb90", 1.024], ["tov90", -2.268]] },
	SG: { base: 33.48, peso: [["pm90", 0.216], ["pts90", 0.93], ["ast90", 0.758], ["stl90", 5.48], ["blk90", 2.684], ["drb90", 1.449], ["orb90", 1.788], ["tov90", -2.357]] },
	PG: { base: 30.96, peso: [["pm90", 0.277], ["pts90", 1.039], ["ast90", 0.383], ["stl90", 5.634], ["blk90", 2.476], ["drb90", 3.81], ["orb90", 1.603], ["tov90", -3.592]] },
	SF: { base: 31.15, peso: [["pm90", 0.272], ["pts90", 0.971], ["ast90", 0.543], ["stl90", 4.703], ["blk90", 3.537], ["drb90", 3.124], ["orb90", 2.204], ["tov90", -2.448]] },
	F: { base: 27.56, peso: [["pm90", 0.247], ["pts90", 1.032], ["ast90", 1.919], ["stl90", 4.436], ["blk90", 1.964], ["drb90", 1.406], ["orb90", 2.558], ["tov90", -1.993]] },
};
// Ventaja de cada puesto (puntos de OVR) en los premios que mezclan puestos
export const VENTAJAS: Record<string, Record<string, number>> = {
	"MVP": { C: 6.11, FC: -1.39, PF: -1.39, GF: -10.89, G: -2.39, SG: 2.11, PG: 0.61, SF: 1.11, F: 6.11 },
	"ROY": { C: -9.33, FC: -1.83, PF: -1.83, GF: 0.67, G: -0.33, SG: 0.67, PG: 2.67, SF: 4.67, F: 4.67 },
	"All-Rookie": { C: 0.94, FC: -1.56, PF: -1.56, GF: 0.44, G: -3.56, SG: 0.94, PG: 0.44, SF: 1.44, F: 2.44 },
	"DPOY": { FC: 3.0, PF: 3.0, GF: -1.0, G: -5.0 },
	"SUB": { FC: -2.19, PF: -2.19, GF: -0.69, G: -0.69, SG: 2.31, PG: 0.31, SF: 0.81, F: 2.31 },
	"MID": { G: -2.5, SG: 2.5 },
	"TOTS-D": { FC: -0.33, PF: -0.33, GF: 0.67 },
	"TOTS-M": { G: -2.33, SG: 1.17, PG: 1.17 },
	"TOTS-A": { SF: -0.5, F: 0.5 },
};
export const EQUIPO = 20;
export const EQUIPO_JUVENILES = 10;
export const PISO = 40;

const nivelDe = (m: { base: number; peso: [string, number][] }) =>
	"(" +
	[
		m.base.toFixed(2),
		...m.peso.map(([k, b]) => `${b >= 0 ? "+" : "-"} ${Math.abs(b).toFixed(3)}*${k.endsWith("90") ? `${k.slice(0, -2)}*90/max(min, 1)` : k}`),
	].join(" ") +
	")";
const armarPremiosNuevos = () => {
	// umbrales con 43 partidos, llevados a los de la temporada (como enTemporada)
	const P = (umbral: number, potencia: number) => `min(1, gp*min/${enTemporada(umbral)})^${potencia}`;
	const temp = (pos: string, k: number, umbral = 1950, potencia = 1.5, equipo: number = EQUIPO) => {
		const kk = k ? ` ${k >= 0 ? "+" : "-"} ${Math.abs(k)}` : "";
		const t = equipo ? ` + ${equipo}*(winp - 0.5)` : "";
		return `${P(umbral, potencia)} * (${nivelDe(NIVEL[pos]!)} - ${PISO}${kk}${t})`;
	};
	const por = (puestos: string[], f: (pos: string) => string) => Object.fromEntries(PUESTOS_JUEGO.map((p) => [p, puestos.includes(p) ? f(p) : FUERA]));
	const V = VENTAJAS;
	const mvp = por(PUESTOS_JUEGO, (p) => temp(p, V.MVP![p]!));
	const gpSub = Math.round((20 * partidosTemporada) / PARTIDOS_CALIBRACION);
	return [
		premio("BDO", "Ballon d'Or", "offense", { actAs: "mvp", ...conPrincipal("SG", mvp) }),
		premio("ZPOY", "Player of the Year", "offense", { group: "conf", ...conPrincipal("SG", mvp) }),
		premio("Golden Boot", "Golden Boot", "offense", { formula: "pts*gp" }),
		premio("Playmaker Award", "Playmaker of the Year", "offense", { formula: "ast*gp" }),
		premio("Golden Glove", "Golden Glove", "defense", { ...conPrincipal("C", por(["C"], (p) => temp(p, 0, 1950, 1.2))) }),
		premio("DPOY", "Defender of the Year", "defense", { ...conPrincipal("FC", por(Object.keys(V.DPOY!), (p) => temp(p, V.DPOY![p]!))) }),
		premio("ROY", "Breakthrough of the Year", "offense", {
			actAs: "roy",
			rookie: true,
			...conPrincipal("SG", por(PUESTOS_JUEGO, (p) => temp(p, V.ROY![p]!, 1345, 1.5, EQUIPO_JUVENILES))),
		}),
		premio("SUB", "Super Sub of the Year", "offense", {
			bench: true,
			...conPrincipal("F", por(Object.keys(V.SUB!), (p) => `min(1, gp/${gpSub}) * ` + temp(p, V.SUB![p]!, 900, 1.2, EQUIPO_JUVENILES))),
		}),
		premio("MIP", "Most Improved Player", "offense", { mip: true, ...conPrincipal("SG", por(PUESTOS_JUEGO, (p) => temp(p, 0, 600, 0.5, 0))) }),
		premio("STR", "Striker of the Year", "offense", { ...conPrincipal("F", por(["F"], (p) => temp(p, 0))) }),
		premio("WNG", "Winger of the Year", "offense", { ...conPrincipal("SF", por(["SF"], (p) => temp(p, 0))) }),
		premio("N10", "Number 10 of the Year", "offense", { ...conPrincipal("PG", por(["PG"], (p) => temp(p, 0))) }),
		premio("MID", "Midfielder of the Year", "offense", { ...conPrincipal("SG", por(["G", "SG"], (p) => temp(p, V.MID![p]!))) }),
		premio("FB", "Full-Back of the Year", "defense", { ...conPrincipal("GF", por(["GF"], (p) => temp(p, 0))) }),
		premio("CB", "Center-Back of the Year", "defense", { ...conPrincipal("FC", por(["FC", "PF"], (p) => temp(p, 0))) }),
		premio("FMVP", "Finals MVP", "offense", {
			statRange: -1,
			...conPrincipal("SG", por(PUESTOS_JUEGO, (p) => `min(1, min/45) * (${nivelDe(NIVEL_SERIE[p]!)} - ${PISO}) * (0.5 + won)`)),
		}),
		premio("TOTS-D", "All-Defense", "defense", { numTeams: 1, ...conPrincipal("FC", por(["FC", "PF", "GF"], (p) => temp(p, V["TOTS-D"]![p]!))) }),
		premio("TOTS-M", "All-Midfield", "offense", { numTeams: 1, ...conPrincipal("G", por(["G", "SG", "PG"], (p) => temp(p, V["TOTS-M"]![p]!))) }),
		premio("TOTS-A", "All-Attack", "offense", { numTeams: 1, ...conPrincipal("SF", por(["SF", "F"], (p) => temp(p, V["TOTS-A"]![p]!))) }),
		premio("All-Rookie", "All-Rookie", "offense", {
			numTeams: 1,
			rookie: true,
			...conPrincipal("SG", por(PUESTOS_JUEGO, (p) => temp(p, V["All-Rookie"]![p]!, 1345, 1.5, EQUIPO_JUVENILES))),
		}),
	];
};
// La gala del armado: la nueva (desde el 30/12/2026 (4)); PREMIOS_FORMULAS=v3.11.9, la de antes
const armarPremios = (F?: Record<string, Record<string, number>>) =>
	F !== undefined || process.env.PREMIOS_FORMULAS === "v3.11.9" ? armarPremiosV3119(F) : armarPremiosNuevos();
const conPartidos = (partidos: number, F?: Record<string, Record<string, number>>) => {
	const antes = partidosTemporada;
	partidosTemporada = partidos;
	try {
		return armarPremios(F);
	} finally {
		partidosTemporada = antes;
	}
};
// La gala con otros factores por puesto (premios-calibracion/sim-calibrar-puestos.ts)
export const premiosConFactores = (F: Record<string, Record<string, number>>, partidos = PARTIDOS_TEMPORADA) => conPartidos(partidos, F);
// La gala del juego (2026 en adelante): umbrales para 32 partidos
export const PREMIOS = conPartidos(PARTIDOS_TEMPORADA);
// La copia de la gala que guarda la entrada de premios de cada temporada
// anterior a 2026 (premios-a-mano.ts; la lee el visualizador del usuario para
// sus carreras de premios). Desde el 17/12/2026 (el usuario: "Las temporadas
// viejas deberían tener las fórmulas correspondientes a la cantidad de
// partidos que se disputaron en cada año"), con los umbrales de los partidos
// de ese año; en la v3.7.4, con los de 43 (PREMIOS_HISTORIA)
export const premiosConPartidos = (partidos: number) => conPartidos(partidos);
export const PREMIOS_HISTORIA = conPartidos(PARTIDOS_CALIBRACION);
