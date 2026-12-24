// Ascensos y descensos programados en el archivo (eventos programados del
// juego, "scheduledEvents"; pedido del usuario, 30/11/2026). Uso:
//
//   node tools/argentina/eventos-programados.ts ENTRADA.json SALIDA.json
//
// Lo corre armar-v2.sh al final. Cómo funciona en el juego
// (core/phase/processScheduledEvents.ts):
//
// - Descenso = "contraction": el equipo deja de jugar y TODOS sus jugadores
//   quedan libres (el juego no tiene segunda división). Si el usuario dirige
//   ese equipo, se le termina la partida.
// - Ascenso = "expansionDraft" con el tid de un equipo inactivo del archivo:
//   el juego lo reactiva con sus datos (escudo, colores, estadio) y arma su
//   plantel con un draft de expansión (cada club protege minRosterSize menos
//   la cantidad de ascendidos y puede perder hasta 2; cada ascendido elige
//   minRosterSize jugadores), más la agencia libre.
//
// Fase: el sorteo del draft (4, DRAFT_LOTTERY), justo después de los playoffs
// de la temporada que termina. El juego solo procesa los eventos programados
// al entrar en la pretemporada (0), el sorteo del draft (4) o la agencia libre
// (8) (core/phase/finalize.ts); los de otras fases los borra sin aplicarlos
// (en la v2.30.10 estaban en 6, "después del draft", y no pasó nada: el
// usuario simuló hasta 2028). El draft de expansión está pensado para el
// sorteo (expansionDraft/finalize.ts rehace el sorteo si todavía no hubo
// draft), así que los nuevos entran al draft de ese año. Después del draft
// de expansión el juego vuelve a esa misma fase.

import { readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node eventos-programados.ts ENTRADA.json SALIDA.json");
}

const SORTEO_DEL_DRAFT = 4;

// Temporada que termina -> equipos (abreviaturas)
// Hasta el 24/12/2026: al terminar 2026 bajaban ERC y ALD y subían GOD y COL
// (provisorio). Desde entonces (el usuario: "se confirmó el ascenso de MAD,
// por lo que actualizaremos el archivo al año 2027, sin ALD/ERC y con GOD/MAD
// en Primera División"), el cambio va en el archivo (ascensos.ts) y no hay
// eventos programados.
const DESCENSOS: Record<number, string[]> = {};
const ASCENSOS: Record<number, string[]> = {
	// Hasta el 24/12/2026: 2026: ["GOD", "COL"] (COL, provisorio: "El segundo
	// ascenso de 2026 no está confirmado (el usuario, 30/11): MAD, COL, TSU o
	// ATL. Mientras tanto, Colón, el club del usuario, como provisorio")
};

const league = JSON.parse(readFileSync(entrada, "utf8"));
const porAbrev = new Map(league.teams.map((t: any) => [t.abbrev, t]));
const equipo = (abbrev: string) => {
	const t: any = porAbrev.get(abbrev);
	if (!t) {
		throw new Error(`No existe el equipo ${abbrev}`);
	}
	return t;
};

const eventos: any[] = [];
for (const season of Object.keys(DESCENSOS).map(Number)) {
	for (const abbrev of DESCENSOS[season]!) {
		const t = equipo(abbrev);
		if (t.disabled) {
			throw new Error(`${abbrev} desciende en ${season} pero ya está inactivo`);
		}
		eventos.push({
			type: "contraction",
			season,
			phase: SORTEO_DEL_DRAFT,
			info: { tid: t.tid },
		});
		console.log(`Desciende al terminar ${season}: ${abbrev} (${t.region} ${t.name})`);
	}
}
for (const season of Object.keys(ASCENSOS).map(Number)) {
	const teams = ASCENSOS[season]!.map((abbrev) => {
		const t = equipo(abbrev);
		if (!t.disabled) {
			throw new Error(`${abbrev} asciende en ${season} pero ya está activo`);
		}
		console.log(`Asciende al terminar ${season}: ${abbrev} (${t.region} ${t.name})`);
		return {
			tid: t.tid,
			abbrev: t.abbrev,
			region: t.region,
			name: t.name,
			imgURL: t.imgURL,
			imgURLSmall: t.imgURLSmall,
			colors: t.colors,
			jersey: t.jersey,
			pop: String(t.pop),
			stadiumCapacity: String(t.stadiumCapacity),
			did: String(t.did),
			takeControl: false,
		};
	});
	if (teams.length > 0) {
		eventos.push({
			type: "expansionDraft",
			season,
			phase: SORTEO_DEL_DRAFT,
			info: { teams },
		});
	}
}

league.scheduledEvents = eventos;
writeFileSync(salida, JSON.stringify(league));
console.log(`Eventos programados: ${eventos.length}`);
