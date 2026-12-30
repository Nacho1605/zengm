// Carga los planteles reales desde data/argentina/planteles/XXX.json. Uso:
//
//   node tools/argentina/cargar-plantel.ts ENTRADA.json SALIDA.json RIE.json [OTRO.json ...]
//
// Los planteles se cargan en el orden dado, siempre sobre la v2.0, para que el
// orden de los picks del draft sea reproducible.
//
// - Planteles de 22 a 36 jugadores (en 2026, Belgrano tiene 25 y Platense 36).
// - Los jugadores que hoy tiene el equipo pasan a ser libres.
// - Los jugadores de "reemplaza" se borran del archivo (se crean de nuevo, sin
//   historial).
// - Cada jugador nuevo: posición fija según Transfermarkt, altura real, rating
//   hgt según la regla de tres (156 cm = 0, 200 cm = 100), contrato con la
//   escala comprimida y ratings con la norma de su posición y la forma 2 (ver
//   ratings-futbol.ts), ajustados para que el OVR oficial dé exactamente el
//   OVR buscado.
// - Draft y College:
//   - Debut en un club de la base: draft de ese club en el año de debut. Los
//     picks de cada año van en orden de carga (dentro de cada plantel, del
//     mejor al peor OVR), 30 por ronda. College: el club de inferiores, si es
//     otro.
//   - Debut en el exterior o en un club que no está en la base: sin draft, y
//     ese club va como College.
//
// OVR buscado: el que diga el plantel ("ovr") o, si no hay, la fórmula de
// ovrSugerido() (valor de mercado, minutos jugados y edad).

import { nombresCompletos } from "./equipos-csv.ts";
import { aEscalaAbierta, deEscalaAbierta } from "./escala-abierta.ts";
import { PREMIOS } from "./premios.ts";
import { EN_INGLES } from "./lesiones.ts";
import { MARCA, menosFama } from "./personalidad.ts";
import { readFileSync, writeFileSync } from "node:fs";
import {
	azar,
	FORMA_1,
	SIN_TIRO,
	FORMA_2,
	FORMA_VIGENTE,
	NUMERO_FORMA,
	generarRatings,
	hgtRating,
	KEYS,
	MINUTOS_TEMPORADA,
	ovrOficial,
	posicion,
	type Key,
	type Ratings,
} from "./ratings-futbol.ts";

const [input, output, ...plantelFiles] = process.argv.slice(2);
if (!input || !output || plantelFiles.length === 0) {
	throw new Error(
		"Uso: node cargar-plantel.ts ENTRADA.json SALIDA.json PLANTEL.json [...]",
	);
}

const league = JSON.parse(readFileSync(input, "utf8"));
const ga = league.gameAttributes;
const SEASON: number = ga.season;
ga.minRosterSize = 22;
ga.maxRosterSize = 36;

// Economía achicada (para la paridad): con planteles de 30 jugadores, el
// contrato máximo de la NBA ($34M) no entra en ningún tope. Con $10M, los
// sueldos que calcula el juego al renovar alcanzan para los chicos y aprietan
// a los grandes
const CONTRATO_MAXIMO_ANTERIOR: number = ga.maxContract;
ga.maxContract = 10000;
ga.minContract = 1000;

// Tope estricto: aprieta a los clubes más caros, que no pueden renovar ni
// fichar a todos, y deja margen a los chicos. Impuesto al lujo apenas arriba
// del tope (lo pagan los que arrancan pasados) y planilla mínima a la altura
// de los clubes más chicos. Se recalibra a medida que se cargan los planteles.
// Desde la v2.34.0 (pedido del usuario, 01/12/2026: "un poco más de
// realismo, pero a la vez que haya financial fair play, quizás un luxury
// tax"): tope blando (arriba del tope se puede renovar a los propios y firmar
// mínimos, pero no fichar libres) e impuesto al lujo desde 130 M, ×1,5. El
// contrato máximo sigue en 10 M (nadie se acerca al renovar: con más, subían
// todos parejo)
const ECONOMIA = {
	salaryCapType: "soft",
	salaryCap: 115000,
	luxuryPayroll: 130000,
	luxuryTax: 1.5,
	minPayroll: 55000,
};
Object.assign(ga, ECONOMIA);

// Premios con sus nombres originales del juego (pedido del usuario, 23/11:
// "momentáneamente"; las fórmulas de fútbol se mantienen). Clave: el nombre
// en español que tenían desde la fase 1
const PREMIOS_ORIGINALES: Record<string, [string, string]> = {
	"Jugador Más Valioso": ["Most Valuable Player", "MVP"],
	"Mejor Defensor": ["Defensive Player of the Year", "DPOY"],
	"Revelación del Año": ["Rookie of the Year", "ROY"],
	"Mejor Suplente": ["Sixth Man of the Year", "SMOY"],
	"Jugador de Mayor Progreso": ["Most Improved Player", "MIP"],
	"Figura de la Final": ["Finals MVP", "FMVP"],
	"Figura de Semifinal": ["Semifinals MVP", "SFMVP"],
	"Equipo Ideal": ["All-League", "ALL"],
	"Equipo Ideal Defensivo": ["All-Defensive", "DEF"],
	"Equipo Ideal de Revelaciones": ["All-Rookie", "ALR"],
};
for (const a of ga.awards ?? []) {
	const o = PREMIOS_ORIGINALES[a.name];
	if (o) {
		[a.name, a.shortName] = o;
	}
}
// Premios propios de la liga (desde la v2.24.2, ver premios.ts).
// PREMIOS=viejos arma con los anteriores (nombres originales en inglés)
// Salón de la Fama (v2.27.10; el usuario, con sus dos ligas simuladas: en 20
// temporadas no entró nadie con el 1,2 que traía la base). El juego exige
// puntaje de carrera > 120 × duración de temporada (0,718 con 43 partidos de
// 2 × 45') × hofFactor. Con 0,5 el umbral es 43,1: entran Di María y Paredes
// con el promedio de sus puntajes en las dos simulaciones (57,8 y 43,9).
// HOF_FACTOR=1.2 arma como la v2.27.9. Desde la v2.30.8, 0,46 (umbral 39,6):
// lo cambió el usuario en el juego (liga del 30/11)
ga.hofFactor = Number(process.env.HOF_FACTOR ?? 0.46);
// Números de camiseta por puesto (v3.5.17; el usuario, 07/12: "Prioridad
// arqueros: #1... laterales: #3, #4... centrales: #2, #6... pivotes: #5...
// mediocentros: #8... mediocentros ofensivos: #10... extremos: #7, #11...
// delanteros centro: #9", "quedan prohibidos el #0 y el #00, y se intentará
// limitar los números mayores a cincuenta"). Los pesos los arma
// tools/argentina/camisetas.py en data/argentina/camisetas.json. CAMISETAS=no
// arma sin el ajuste (como la v3.5.16)
if (process.env.CAMISETAS !== "no") {
	const { _nota, ...camisetas } = JSON.parse(
		readFileSync(new URL("../../data/argentina/camisetas.json", import.meta.url), "utf8"),
	);
	ga.jerseyNumbers = camisetas;
}
// Fórmula del GOAT (v3.5.13; el usuario, 06/12: "una BUENA fórmula... que
// sea relativamente paritaria entre posiciones"; desde la v3.5.14, "más
// avanzada y compleja. Mientras más variables y funciones utilices, mejor.
// (Incluyendo las nuevas abreviaturas de los premios customizables)"). Tres
// partes, todas con la misma vara para todos los puestos:
// - premios: el Balón de Oro arriba; los de puesto, más los que se ganan
//   contra dos titulares por equipo (CB, FB, MID, WNG: 7) que contra uno
//   (Golden Glove, N10, STR: 4); equipos ideales, finales y los chicos;
// - títulos (3 cada uno);
// - nivel × titularidades: el nivel de su carrera estimado con 13
//   estadísticas del juego (ajuste contra el OVR de los históricos, la misma
//   cuenta para todos; el arquero lleva un freno por rebotes, max(drbp − 11,
//   0), porque si no salía inflado), lo que pase de 45 elevado a 1,5 (el
//   crack vale más que dos buenos), por las titularidades (hasta 700).
// Sin WS (el motor las infla con 11 en cancha). Detalle y comprobación:
// premios/goat-2026-12-06.md. GOAT=base arma con la de la base del juego y
// GOAT=v3.5.13 con la de la v3.5.13.
// Desde la v3.6.3 (el usuario, 08/12: "la idea de la representatividad por
// posición es buena, pero se vuelve contraproducente cuando es masiva...
// algo así como: Labruna, Erico, Moreno, Maradona, Pedernera, Bochini,
// Alonso, Carrizo, Sanfilippo, Fillol para un top 10... Te doy libertad
// creativa... igual de compleja que la actual, utilizando todas las variables
// que el juego permite"), diez partes: los premios grandes (el Balón de Oro
// arriba, el Guante de Oro como el premio mayor del arquero, finales), los de
// puesto y los equipos ideales con rendimiento decreciente (^0,6: el primero
// pesa, juntar muchos no), títulos según el protagonismo (VORP), VORP de la
// carrera (y de los playoffs), el nivel × titularidades de la v3.5.14 (con
// menos peso: la representatividad que queda), el pico (PER, OBPM y puntos por
// partido de la mejor temporada, con tope y solo con 150 titularidades),
// producción (goles y asistencias), ganador (más/menos) y temporadas; las
// Estrellas y los playoffs cuentan desde 2026. Sin WS ni EWA. Detalle:
// premios/goat-2026-12-08.md (GOAT=v3.5.14 arma con la anterior).
const NIVEL =
	"56.73 + 0.074*ptsPerGame + 0.48*astPerGame + 1.39*drbPerGame + 0.17*orbPerGame + 6.39*stlPerGame - 2.06*blkPerGame - 4.48*tovPerGame + 0.29*minPerGame - 0.037*drtg - 0.17*ortg + 0.29*pm100 - 0.18*onOff100 + 1.4*per - 2.76*max(drbp - 11, 0)";
const GOAT = {
	"v3.5.13":
		"2*champ + 10*awards.BDO + 8*awards.DPOY + 6*(awards.FB + awards.MID) + 5*(awards.CB + awards.N10 + awards.WNG) + 4*awards.STR + 2*awards.FMVP + awards.ROY + 6*gs/100",
	"v3.5.14": [
		"10*awards.BDO + 8*awards.DPOY + 7*(awards.CB + awards.FB + awards.MID + awards.WNG) + 6*awards.ZPOY + 4*(awards.GoldenGlove + awards.N10 + awards.STR)",
		"3*awards.TOTSM + 2*(awards.TOTSD + awards.TOTSA + awards.FMVP + awards.LMVP)",
		"awards.GoldenBoot + awards.PlaymakerAward + awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie",
		"3*champ",
		`0.05*max(${NIVEL} - 45, 0)^1.5*min(gs, 700)/100`,
	].join(" + "),
	"v3.6.3": [
		// Premios grandes
		"12*awards.BDO + 4*awards.ZPOY + 4*awards.GoldenBoot + 5*awards.GoldenGlove + 3*awards.PlaymakerAward + 5*(awards.FMVP + awards.LMVP) + 2*allStarMvp",
		// Premios de puesto y equipos ideales, con rendimiento decreciente
		"7*(awards.DPOY + awards.CB + awards.FB + awards.MID + awards.WNG + awards.N10 + awards.STR)^0.6",
		"3*(awards.TOTSA + awards.TOTSM + awards.TOTSD + allStar)^0.6 + awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie",
		// Títulos según el protagonismo
		"champ*(2 + min(max(vorp, 0), 40)/20)",
		// Valor de la carrera
		"0.3*max(vorp, 0) + 0.3*max(vorpPlayoffs, 0)",
		`0.03*max(${NIVEL} - 45, 0)^1.5*min(gs, 700)/100`,
		// Pico
		"(0.35*max(min(perPeak, 40) - 15, 0) + 0.35*max(min(obpmPeak, 30) - 10, 0) + 0.15*max(min(ptsPeakPerGame, 65) - 25, 0))*min(gs, 150)/150",
		// Producción, ganador y temporadas
		"0.4*pts/1000 + 0.8*ast/1000 + ptsPlayoffs/1000",
		"pm/500 + pmPlayoffs/250",
		"0.3*numSeasons",
	].join(" + "),
	// Desde el 10/12/2026 (el usuario: "rearma la fórmula del GOAT para incluir
	// ahora a los All-Star de los jugadores. Si se puede lograr algo para que el
	// top 3 sea: #1 Labruna, #2 Erico/Moreno, sería espectacular"): las
	// Estrellas con su propio término (antes iban sumadas a los equipos
	// ideales); ganar finales siendo figura (FMVP, y títulos × FMVP); premios
	// de puesto defensivos (DPOY, CB, FB, MID) más pesados y de ataque (N10,
	// STR, WNG) más livianos (a los de ataque ya les suman los goles y el
	// pico); Balón de Oro con algo de rendimiento decreciente; el pico, el
	// doble. Detalle: premios/goat-2026-12-10.md (GOAT=v3.6.3 arma con la
	// anterior; en el archivo desde el borrador v.3.6.5.2 hasta el v.3.6.5.11)
	"v3.6.5.2": [
		// Premios grandes y finales
		"14*awards.BDO^0.9 + 4*awards.ZPOY + 2.5*awards.GoldenBoot + 8*awards.GoldenGlove + 3*awards.PlaymakerAward + 14*(awards.FMVP + awards.LMVP) + 2*allStarMvp",
		"2.5*champ*(awards.FMVP + awards.LMVP)",
		// Premios de puesto (defensa y ataque), equipos ideales y Estrellas
		"10*(awards.DPOY + awards.CB + awards.FB + awards.MID)^0.6 + 2*(awards.N10 + awards.STR + awards.WNG)^0.6",
		"2.5*(awards.TOTSA + awards.TOTSM + awards.TOTSD)^0.6 + 3*allStar^0.5 + awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie",
		// Títulos según el protagonismo
		"1.3*champ*(2 + min(max(vorp, 0), 40)/20)",
		// Valor de la carrera
		"0.2*max(vorp, 0) + 0.2*max(vorpPlayoffs, 0)",
		`0.03*max(${NIVEL} - 45, 0)^1.5*min(gs, 700)/100`,
		// Pico
		"2*(0.35*max(min(perPeak, 40) - 15, 0) + 0.35*max(min(obpmPeak, 30) - 10, 0) + 0.15*max(min(ptsPeakPerGame, 65) - 25, 0))*min(gs, 150)/150",
		// Producción, ganador y temporadas
		"1.2*pts/1000 + 0.8*ast/1000 + ptsPlayoffs/1000",
		"pm/500 + pmPlayoffs/250",
		"0.3*numSeasons",
	].join(" + "),
	// Desde el borrador v.3.6.5.12 (10/12/2026; con las estadísticas avanzadas
	// calculadas como el juego, conversion/avanzadas.ts, Bochini caía del 2.º
	// al 5.º: su +/- estaba inflado y el pico premia a los goleadores; el
	// usuario: "para mí Bochini debería estar arriba de Erico siempre"): la
	// creación pesa más (Playmaker 6, era 3; asistencias 4 por mil, eran 0,8),
	// el pico vale la mitad (×1, era ×2) y los títulos según el protagonismo
	// ×2,5 (era ×1,3). Detalle: premios/goat-2026-12-10-b.md (GOAT=v3.6.5.2
	// arma con la anterior, la de las Estrellas)
	"v3.6.6": [
		// Premios grandes y finales
		"14*awards.BDO^0.9 + 4*awards.ZPOY + 2.5*awards.GoldenBoot + 8*awards.GoldenGlove + 6*awards.PlaymakerAward + 14*(awards.FMVP + awards.LMVP) + 2*allStarMvp",
		"2.5*champ*(awards.FMVP + awards.LMVP)",
		// Premios de puesto (defensa y ataque), equipos ideales y Estrellas
		"10*(awards.DPOY + awards.CB + awards.FB + awards.MID)^0.6 + 2*(awards.N10 + awards.STR + awards.WNG)^0.6",
		"2.5*(awards.TOTSA + awards.TOTSM + awards.TOTSD)^0.6 + 3*allStar^0.5 + awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie",
		// Títulos según el protagonismo
		"2.5*champ*(2 + min(max(vorp, 0), 40)/20)",
		// Valor de la carrera
		"0.2*max(vorp, 0) + 0.2*max(vorpPlayoffs, 0)",
		`0.03*max(${NIVEL} - 45, 0)^1.5*min(gs, 700)/100`,
		// Pico
		"(0.35*max(min(perPeak, 40) - 15, 0) + 0.35*max(min(obpmPeak, 30) - 10, 0) + 0.15*max(min(ptsPeakPerGame, 65) - 25, 0))*min(gs, 150)/150",
		// Producción, ganador y temporadas
		"1.2*pts/1000 + 4*ast/1000 + ptsPlayoffs/1000",
		"pm/500 + pmPlayoffs/250",
		"0.3*numSeasons",
	].join(" + "),
	// 21/12/2026 (el usuario, con el corte en 1997: "1. Labruna 2. Moreno/Bochini
	// 3. Bochini/Moreno 4. Erico 5. Maradona 6. Pedernera/Sanfilippo. Del 7 al 12
	// ... el Bloque River (Alonso/Francescoli/Passarella/Carrizo/Fillol) + José
	// Sanfilippo"). Premios por temporada jugada (dominio), titularidades, +/- de
	// la carrera y de las finales; sin goles, pases, nivel ni pico (subían a
	// Méndez y a Ferreyra). Informe: premios/goat-2026-12-21.md (GOAT=v3.6.6
	// arma con la anterior).
	"v3.9.1": [
		// MVP: un poco por cantidad y mucho por temporada jugada (dominio)
		"3*awards.BDO^0.9 + 207*awards.BDO/max(numSeasons, 8) + 4*awards.ZPOY",
		// Finales y premios grandes
		"3*(awards.FMVP + awards.LMVP) + 2*allStarMvp + 1.9*awards.GoldenBoot + 3*awards.GoldenGlove + 2.9*awards.PlaymakerAward",
		"0.25*champ*(awards.FMVP + awards.LMVP)",
		// Premios de puesto defensivos y equipos ideales por temporada jugada
		"2.8*(awards.DPOY + awards.CB + awards.FB + awards.MID)^0.6",
		"29*(awards.TOTSA + awards.TOTSM + awards.TOTSD)/max(numSeasons, 8)",
		"allStar^0.5 + awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie",
		// Títulos según el protagonismo
		"2.1*champ*(2 + min(max(vorp, 0), 40)/20)",
		// Titularidades, +/- de la carrera y de las finales
		"0.098*min(gs, 700)",
		"6.7*pm/500 + 2*pmPlayoffs/250 + 3.9*max(vorpPlayoffs, 0)",
	].join(" + "),
	// 26/12/2026 (el usuario, con los premios de la v3.11.1: "actualices la GOAT
	// Formula de BBGM y del visualizador (que me gustaría que no estuviera tan
	// apretada)"): el mismo top 12 del 21/12 con el mayor margen entre sus
	// escalones (Labruna; Bochini y Moreno; Erico; Maradona; Sanfilippo; el
	// bloque River con Pedernera) y lo más parecida a la v3.9.1; el Guante y
	// los premios de puesto defensivos también por temporada jugada; un poco
	// de pases. Informe: premios/goat-2026-12-26.md (GOAT=v3.9.1 arma con la
	// anterior).
	"v3.11.2": [
		// Dominio: MVP, Guante, premios de puesto defensivos y equipos ideales por temporada jugada
		"1.2*awards.BDO^0.9 + 182*awards.BDO/max(numSeasons, 8) + 4*awards.ZPOY",
		"98*awards.GoldenGlove/max(numSeasons, 8) + 20*(awards.DPOY + awards.CB + awards.FB + awards.MID)/max(numSeasons, 8)",
		"49*(awards.TOTSA + awards.TOTSM + awards.TOTSD)/max(numSeasons, 8)",
		// Finales y premios grandes
		"1.2*(awards.FMVP + awards.LMVP) + 2.3*champ*(awards.FMVP + awards.LMVP) + 2*allStarMvp",
		"3.1*awards.GoldenBoot + 2.8*awards.GoldenGlove^0.6 + 5*awards.PlaymakerAward^0.6",
		"0.6*allStar^0.5 + 0.6*(awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie)",
		// Títulos según el protagonismo
		"0.56*champ*(2 + min(max(vorp, 0), 40)/20)",
		// Titularidades, pases, +/- de la carrera y de las finales
		"0.105*min(gs, 700) + 1.85*ast/1000",
		"4.3*pm/500 + 15.7*pmPlayoffs/250 + 3.1*max(vorpPlayoffs, 0)",
	].join(" + "),
	// 29/12/2026 (el usuario, con las asistencias, rebotes, tapones, robos y
	// DWS nuevos: "Rehacé la fórmula del GOAT para el simulador y para el
	// visualizador... Total libertad creativa"): el mismo top 12, con el orden
	// libre dentro de cada escalón (Bochini y Moreno; el bloque del 7 al 12),
	// el mayor margen que da y lo más parecida a la v3.11.2, sin perder los
	// títulos. Pesan más las finales (FMVP y +/- de los playoffs), el Botín,
	// los equipos ideales por temporada jugada y los pases; menos el +/- de la
	// carrera y los títulos. Informe: premios/goat-2026-12-29.md (GOAT=v3.11.2
	// arma con la anterior).
	"v3.11.7": [
		// Dominio: MVP, Guante, premios de puesto defensivos y equipos ideales por temporada jugada
		"1.34*awards.BDO^0.9 + 155*awards.BDO/max(numSeasons, 8) + 4*awards.ZPOY",
		"135*awards.GoldenGlove/max(numSeasons, 8) + 22*(awards.DPOY + awards.CB + awards.FB + awards.MID)/max(numSeasons, 8)",
		"73.5*(awards.TOTSA + awards.TOTSM + awards.TOTSD)/max(numSeasons, 8)",
		// Finales y premios grandes
		"7.85*(awards.FMVP + awards.LMVP) + 0.44*champ*(awards.FMVP + awards.LMVP) + 2*allStarMvp",
		"6.04*awards.GoldenBoot + 3.16*awards.GoldenGlove^0.6 + 5.4*awards.PlaymakerAward^0.6",
		"0.7*allStar^0.5 + 1.2*(awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie)",
		// Títulos según el protagonismo
		"0.26*champ*(2 + min(max(vorp, 0), 40)/20)",
		// Titularidades, pases, +/- de la carrera y de las finales
		"0.13*min(gs, 700) + 5*ast/1000",
		"1.86*pm/500 + 35.7*pmPlayoffs/250 + 1.6*max(vorpPlayoffs, 0)",
	].join(" + "),
	// 29/12/2026 (11), con las dos ligas simuladas del usuario (2027 → 2040 y
	// 2027 → 2068; el usuario: "Libertad creativa para corregir cosas"): la
	// v3.11.7 sin el LMVP (el MVP de la Liguilla: la historia no lo tiene y
	// los de la simulación lo sumaban dos veces con el FMVP) y con topes en el
	// máximo de la historia en lo que el motor infla (con 16 equipos en los
	// playoffs y diferencias de gol más grandes): +/- de la carrera 4.200
	// (Labruna 4.163), +/- de los playoffs 570 (Labruna 560) y VORP de los
	// playoffs 8,5 (Labruna 8). Ningún puntaje de la historia cambia
	// (tools/argentina/simulacion/sim-goat-topes.py); GOAT=v3.11.7 arma con la
	// anterior. Informe: simulacion-2068-analisis.md
	"v3.11.8": [
		// Dominio: MVP, Guante, premios de puesto defensivos y equipos ideales por temporada jugada
		"1.34*awards.BDO^0.9 + 155*awards.BDO/max(numSeasons, 8) + 4*awards.ZPOY",
		"135*awards.GoldenGlove/max(numSeasons, 8) + 22*(awards.DPOY + awards.CB + awards.FB + awards.MID)/max(numSeasons, 8)",
		"73.5*(awards.TOTSA + awards.TOTSM + awards.TOTSD)/max(numSeasons, 8)",
		// Finales y premios grandes (sin el LMVP)
		"7.85*awards.FMVP + 0.44*champ*awards.FMVP + 2*allStarMvp",
		"6.04*awards.GoldenBoot + 3.16*awards.GoldenGlove^0.6 + 5.4*awards.PlaymakerAward^0.6",
		"0.7*allStar^0.5 + 1.2*(awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie)",
		// Títulos según el protagonismo
		"0.26*champ*(2 + min(max(vorp, 0), 40)/20)",
		// Titularidades, pases, +/- de la carrera y de las finales, con los topes
		"0.13*min(gs, 700) + 5*ast/1000",
		"1.86*min(pm, 4200)/500 + 35.7*min(pmPlayoffs, 570)/250 + 1.6*min(max(vorpPlayoffs, 0), 8.5)",
	].join(" + "),
	// 30/12/2026, con los ZPOY de la historia (el usuario: "Tenemos que
	// calcular el ZPOY histórico tanto para Metropolitano como para Federal"):
	// la v3.11.8 con el ZPOY que no es también MVP (el MVP es siempre el de su
	// zona: la misma fórmula; contado dos veces, Maradona pasaba al 3.º, arriba
	// de Moreno y Erico). Los 26 primeros, iguales; GOAT=v3.11.8 arma con la
	// anterior
	"v3.11.9": [
		// Dominio: MVP, Guante, premios de puesto defensivos y equipos ideales por temporada jugada
		"1.34*awards.BDO^0.9 + 155*awards.BDO/max(numSeasons, 8) + 4*max(awards.ZPOY - awards.BDO, 0)",
		"135*awards.GoldenGlove/max(numSeasons, 8) + 22*(awards.DPOY + awards.CB + awards.FB + awards.MID)/max(numSeasons, 8)",
		"73.5*(awards.TOTSA + awards.TOTSM + awards.TOTSD)/max(numSeasons, 8)",
		// Finales y premios grandes (sin el LMVP)
		"7.85*awards.FMVP + 0.44*champ*awards.FMVP + 2*allStarMvp",
		"6.04*awards.GoldenBoot + 3.16*awards.GoldenGlove^0.6 + 5.4*awards.PlaymakerAward^0.6",
		"0.7*allStar^0.5 + 1.2*(awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie)",
		// Títulos según el protagonismo
		"0.26*champ*(2 + min(max(vorp, 0), 40)/20)",
		// Titularidades, pases, +/- de la carrera y de las finales, con los topes
		"0.13*min(gs, 700) + 5*ast/1000",
		"1.86*min(pm, 4200)/500 + 35.7*min(pmPlayoffs, 570)/250 + 1.6*min(max(vorpPlayoffs, 0), 8.5)",
	].join(" + "),
};
if (process.env.GOAT !== "base") {
	ga.goatFormula = GOAT[(process.env.GOAT ?? "v3.11.9") as keyof typeof GOAT];
	if (ga.goatFormula === undefined) {
		throw new Error(`GOAT=${process.env.GOAT}: no existe`);
	}
	// El Balón de Oro se llama "MVP" en el juego desde el 12/12/2026
	// (premios-cortos.ts): en todas las fórmulas, awards.MVP
	ga.goatFormula = ga.goatFormula.replaceAll("awards.BDO", "awards.MVP");
}
// Traspasos de la IA ×1,15 (el usuario en el juego, liga del 30/11; lo dejó
// a análisis de Claude y se mantiene: con 43 partidos y el cierre de pases a
// mitad de año, la IA intenta un traspaso por día de partido antes del cierre
// y por día de agencia libre, muchos menos días que una liga normal del juego)
ga.aiTradesFactor = 1.15;
// Retiro obligatorio: sin tope (0), como siempre. Propuesto el 29/12/2026 (11)
// con la liga simulada 2027 → 2068 (Paredes jugó hasta los 46, Di María hasta
// los 45 y Nacho Fernández hasta los 43; 31 retiros con 42 o más en 41
// temporadas): a los 42, el que los cumple en la temporada se retira al
// terminarla. El usuario, 30/12/2026: "Armá la v3.11.8 pero sin el retiro
// obligatorio a los 42". RETIRO=42 arma con él, como el borrador v.3.11.7.1
ga.forceRetireAge = Number(process.env.RETIRO ?? 0);
// Expansión automática apagada (v2.30.9). El usuario la había puesto en el
// juego (25%, tope 30) esperando que se sumaran de a poco los clubes inactivos,
// pero el juego la arma con ciudades de su propia lista, no con los equipos
// inactivos del archivo (relocateExpand.ts). Los inactivos se suman a mano
// (God Mode, Expansion Draft) o con eventos programados en el archivo
ga.autoExpandProb = 0;
ga.autoExpandMaxNumTeams = 40;
if (process.env.PREMIOS !== "viejos") {
	ga.awards = PREMIOS;
	// Nombre corto de cada zona: el juego lo pone delante de los premios por
	// zona ("Metropolitano Player of the Year"); sin él, usa la inicial
	for (const conf of ga.confs) {
		conf.abbrev = conf.name;
	}
}

// Ajustes de liga decididos en la fase 2
Object.assign(ga, {
	// Muertes trágicas, pero la mitad de frecuentes que en el juego
	tragicDeathRate: 0.0001,
	// Ventaja de local más fuerte que en el básquet
	homeCourtAdvantage: 2,
	// Partido de las Estrellas sin concursos de volcadas ni de triples
	allStarDunk: false,
	allStarThree: false,
	// Desde el 29/12/2026 (segunda revisión general), el All-Star de las
	// temporadas que juegue el juego, como el de 1931-1998: a mitad de la
	// temporada regular (el usuario, 25/12: "En la NBA, el All-Star se decide
	// a mitad de la temporada regular"; antes 0,7, del archivo base) y por
	// capitanes (el usuario, 17/12, sobre las de la historia: "hacerlo por
	// capitanes"; antes Metropolitano contra Federal)
	allStarGame: 0.5,
	allStarType: "draft",
	// Sin los jugadores "sorpresa" del básquet (LaVar Ball, 1 cada 100.000
	// camadas): no tienen sentido en una liga de fútbol
	easterEggPlayers: false,
});

// Equipo del usuario por defecto: Rosario Central, elegido por el usuario (al
// crear la liga se puede elegir cualquier
// equipo activo; Colón no, porque en 2026 está inactivo)
{
	const tid = league.teams.find((t: any) => t.abbrev === "ROS").tid;
	ga.userTid = [{ start: null, value: tid }];
	ga.userTids = [tid];
}

// Países: el nombre tiene que ser el del juego para que aparezca la bandera, y
// los que no tienen bandera en el juego (o la tienen vieja) llevan una imagen
const PAISES = {
	renombrar: { "São Tomé and Príncipe": "Sao Tome and Principe" } as Record<
		string,
		string
	>,
	banderas: {
		Syria:
			"https://thumb.wikimedia.org/wikipedia/commons/thumb/5/54/Flag_of_Syria_%282025-%29.svg/1280px-Flag_of_Syria_%282025-%29.svg.png",
		// La que puso el usuario en el juego (04/12/2026; antes, la de 1200px)
		"Sao Tome and Principe":
			"https://thumb.wikimedia.org/wikipedia/commons/thumb/0/0a/Flag_of_S%C3%A3o_Tom%C3%A9_and_Pr%C3%ADncipe.svg/960px-Flag_of_S%C3%A3o_Tom%C3%A9_and_Pr%C3%ADncipe.svg.png",
	} as Record<string, string>,
};
const bio = ga.playerBioInfo;
for (const [viejo, nuevo] of Object.entries(PAISES.renombrar)) {
	for (const p of league.players) {
		if (p.born?.loc === viejo) {
			p.born.loc = nuevo;
		} else if (p.born?.loc?.endsWith(`, ${viejo}`)) {
			p.born.loc = p.born.loc.replace(`, ${viejo}`, `, ${nuevo}`);
		}
	}
	for (const key of ["countries", "frequencies"]) {
		if (bio?.[key]?.[viejo] !== undefined) {
			bio[key][nuevo] = bio[key][viejo];
			delete bio[key][viejo];
		}
	}
}
for (const [pais, flag] of Object.entries(PAISES.banderas)) {
	bio.countries ??= {};
	bio.countries[pais] = { ...bio.countries[pais], flag };
}

// Los contratos que ya estaban en el archivo (jugadores de 2023) pasan a la
// escala nueva, en la misma proporción entre el mínimo y el máximo
const reescalar = (amount: number) =>
	Math.round(
		(ga.minContract +
			((amount - ga.minContract) * (ga.maxContract - ga.minContract)) /
				(CONTRATO_MAXIMO_ANTERIOR - ga.minContract)) /
			10,
	) * 10;
if (CONTRATO_MAXIMO_ANTERIOR !== ga.maxContract) {
	for (const p of league.players) {
		for (const c of p.contracts ?? []) {
			c.amounts = c.amounts.map((a: number) =>
				Math.min(ga.maxContract, Math.max(ga.minContract, reescalar(a))),
			);
		}
		if (p.contractDemand) {
			delete p.contractDemand; // el juego le calcula uno nuevo
		}
	}
}


const parseFecha = (s: string) => {
	const [d, m, y] = s.split("/").map(Number);
	return { d: d!, m: m!, y: y! };
};


// OVR sugerido a partir de los datos de Transfermarkt
export const ovrSugerido = (j: any, edad: number) => {
	const valor = Math.max(j.valor ?? 10000, 10000);
	let cuota = j.min / MINUTOS_TEMPORADA;
	if (j.fichado && parseFecha(j.fichado).m >= 7) {
		cuota *= 2; // llegó a mitad de año: tuvo la mitad de los minutos posibles
	}
	cuota = Math.min(cuota, 1);
	// El valor de los menores de 24 incluye lo que se espera que lleguen a ser:
	// se descuenta, más cuanto más joven y más caro (desde 100 mil €; completo
	// desde 10 M€)
	const promesa =
		Math.max(0, 24 - edad) *
		1.5 *
		Math.min(1, Math.max(0, Math.log10(valor / 100000) / 2));
	return Math.round(
		36 +
			13 * Math.log10(valor / 10000) +
			4 * (cuota - 0.5) +
			Math.max(0, 0.6 * (edad - 29)) -
			promesa,
	);
};

// Sueldo inicial: mitad según el valor de mercado (escala comprimida: 10 mil €
// -> mínimo, 15 M€ -> máximo) y mitad según lo que el juego le pagaría por su
// OVR al renovar (genContract, tope estricto, sin azar). Así, al vencer el
// contrato, el sueldo nuevo no da un salto.
const sueldoJuego = (ovr: number) => {
	const amount =
		(ovr / 100 - 0.47) * 1.6 * 1.7 * (ga.maxContract - ga.minContract) +
		ga.minContract;
	return amount < ga.minContract * 1.1
		? ga.minContract
		: Math.min(ga.maxContract, amount);
};
// Escala nueva de OVR (v2.23.1): los planteles pasaron de la escala vieja
// (piso 33, montones de 60 a 66) a una de 20 a 78 sin montones.
// Correspondencia promedio entre las dos, sacada de esa revisión: de 70 para
// arriba no cambia y debajo de 33 es proporcional. Desde la v2.23.2 se usa
// para (1) pasar a la escala nueva al resto del archivo (libres, equipos sin
// cargar y prospectos generados): el juego valora a cada jugador comparándolo
// con todos (promedio y desvío del OVR), así que todos tienen que estar en la
// misma escala; y (2) calcular el sueldo inicial con el OVR equivalente de la
// escala vieja, para que la economía quede como estaba. ESCALA=1 en el
// entorno arma como la v2.23.1 (sin esto), para comprobar.
const ESCALA_TODO = process.env.ESCALA !== "1";
const ESCALA_NUEVA: Record<number, number> = {
	33: 20, 34: 21, 35: 21.5, 36: 23, 37: 25.11, 38: 27.5, 39: 29, 40: 30,
	41: 31, 42: 32.1, 43: 33.38, 44: 34.62, 45: 36.44, 46: 37.92, 47: 39.5,
	48: 41.21, 49: 42.4, 50: 43.38, 51: 44.56, 52: 45.95, 53: 47.29,
	54: 48.08, 55: 49.44, 56: 50.79, 57: 51.94, 58: 53.17, 59: 54.37,
	60: 55.54, 61: 57.03, 62: 58.61, 63: 60.41, 64: 61.93, 65: 63.38,
	66: 64.62, 67: 65.81, 68: 66.89, 69: 68.41, 70: 70,
};
export const aEscalaNueva = (viejo: number) =>
	viejo >= 70
		? viejo
		: viejo >= 33
			? ESCALA_NUEVA[Math.round(viejo)]!
			: (viejo * ESCALA_NUEVA[33]!) / 33;
export const aEscalaVieja = (nuevo: number) => {
	if (nuevo >= 70) {
		return nuevo;
	}
	if (nuevo < ESCALA_NUEVA[33]!) {
		return (nuevo * 33) / ESCALA_NUEVA[33]!;
	}
	for (let v = 33; v < 70; v++) {
		const a = ESCALA_NUEVA[v]!;
		const b = ESCALA_NUEVA[v + 1]!;
		if (nuevo <= b) {
			return v + (nuevo - a) / (b - a);
		}
	}
	return nuevo;
};
// Baja los ratings actuales de un jugador de la base (todos menos la altura,
// parejo, para conservar su forma) hasta el OVR de la escala nueva. El
// potencial y las habilidades los recalcula el juego al importar
const aLaEscalaNueva = (p: any) => {
	const r = p.ratings.at(-1);
	const meta = Math.round(aEscalaNueva(r.ovr));
	if (meta >= r.ovr) {
		return false;
	}
	const ks = KEYS.filter((k) => k !== "hgt");
	for (let i = 0; i < 100 && ovrOficial(r) > meta; i++) {
		for (const k of ks) {
			r[k] = Math.max(0, r[k] - 1);
		}
	}
	const llave: Key = ["C", "PF", "FC", "G", "GF"].includes(r.pos ?? p.pos)
		? "diq"
		: "oiq";
	for (let i = 0; i < 30 && ovrOficial(r) !== meta; i++) {
		r[llave] = Math.max(0, Math.min(100, r[llave] + (ovrOficial(r) < meta ? 1 : -1)));
	}
	r.ovr = ovrOficial(r);
	delete r.pot;
	delete r.skills;
	if (p.draft?.year === r.season) {
		delete p.draft.pot;
		delete p.draft.ovr;
		delete p.draft.skills;
	}
	return true;
};

const sueldo = (valor: number | null, ovr: number) => {
	const c = ga.maxContract / Math.sqrt(15_000_000);
	const mercado = Math.min(
		ga.maxContract,
		Math.max(ga.minContract, c * Math.sqrt(valor ?? 0)),
	);
	const amount = Math.round((mercado + sueldoJuego(ovr)) / 2 / 10) * 10;
	return Math.min(ga.maxContract, Math.max(ga.minContract, amount));
};


// Prospectos generados: el rating de altura salía de la fórmula del juego
// (unos 8 puntos por debajo del ancla 156 cm = 0, 200 cm = 100). Se corrige
// con la regla de tres y se recalcula su OVR oficial
{
	let n = 0;
	for (const p of league.players) {
		if (p.tid !== -2) {
			continue;
		}
		for (const r of p.ratings) {
			const hgt = hgtRating(p.hgt * 2.54);
			if (r.hgt !== hgt) {
				r.hgt = hgt;
				r.ovr = ovrOficial(r);
				n += 1;
			}
		}
		if (p.draft?.year === p.ratings[0].season) {
			p.draft.ovr = p.ratings[0].ovr;
		}
	}
	console.log(`Altura de prospectos corregida: ${n}`);
}

// Jugadores borrados y creados de nuevo: pid viejo -> jugador nuevo, para
// que sus parientes apunten al jugador nuevo
const reemplazados = new Map<number, { nombre: string; nacimiento: number }>();

// Jugadores creados desde los planteles (el resto viene de la base)
// (por jugador, no por pid, desde el 24/12/2026: los de "pidAlFinal" no
// tienen pid, como los prospectos de las camadas futuras)
const creados = new Set<any>();

// Picks por año de debut: cuántos se asignaron hasta ahora
const picksPorAnio = new Map<number, number>();
const PICKS_POR_RONDA = 30;

// Nombre completo de cada club, para el College de los que no tienen club de
// inferiores distinto del de debut (el College repite el club que lo "drafteó")
// Lealtad: debut (draft) o College hasta esta temporada inclusive
const ULTIMO_ANIO_LEALTAD = 2021;

// Nombre completo de cada club (columna "club" de data/argentina/equipos.csv)
const NOMBRE_COMPLETO: Record<string, string> = nombresCompletos();

const norm = (s: string) =>
	s.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();

const cargar = (plantel: any) => {
	const team = league.teams.find((t: any) => t.abbrev === plantel.equipo);
	if (!team) {
		throw new Error(`No existe el equipo ${plantel.equipo}`);
	}

	// 1. El plantel actual pasa a ser libre
	const anteriores = league.players.filter((p: any) => p.tid === team.tid);
	for (const p of anteriores) {
		p.tid = -1;
		const c = p.contracts?.at(-1);
		if (c && !c.endedEarly) {
			c.endedEarly = { season: SEASON, phase: ga.phase };
		}
		delete p.contractDemand; // el juego le calcula uno nuevo
	}

	// 2. Borrar las versiones viejas de los jugadores que se crean de nuevo
	const borrados: string[] = [];
	for (const { nombre, nacimiento } of plantel.reemplaza ?? []) {
		const matches = league.players.filter(
			(p: any) =>
				norm(`${p.firstName} ${p.lastName}`) === norm(nombre) &&
				p.born.year === nacimiento,
		);
		if (matches.length !== 1) {
			throw new Error(
				`"${nombre}" (${nacimiento}): ${matches.length} coincidencias`,
			);
		}
		league.players = league.players.filter((p: any) => p !== matches[0]);
		reemplazados.set(matches[0].pid, { nombre, nacimiento });
		borrados.push(`${nombre} (pid ${matches[0].pid})`);
	}

	// 3. Jugadores nuevos
	// Los prospectos generados no tienen pid (lo asigna el juego al importar)
	let pid =
		Math.max(
			...league.players
				.map((p: any) => p.pid)
				.filter((x: unknown) => typeof x === "number"),
		) + 1;
	const nuevos = [];
	for (const j of plantel.jugadores) {
		const nac = parseFecha(j.nac);
		const edad = SEASON - nac.y;
		const pos = posicion(j.pos, j.pie);
		const ovrMeta = j.ovr ?? ovrSugerido(j, edad);
		if (!j.altura) {
			throw new Error(`${j.nombre} ${j.apellido}: falta la altura`);
		}
		// Ratings exactos (los que el usuario ajustó a mano en el juego) o
		// generados con la norma de la posición
		const r = j.ratings
			? { ...j.ratings, hgt: Math.round(((j.altura * 100 - 156) * 100) / 44) }
			: generarRatings(j, pos, edad, ovrMeta, FORMA_VIGENTE);
		if (j.ratings && ovrOficial(r) !== ovrMeta) {
			throw new Error(
				`${j.nombre} ${j.apellido}: sus ratings dan OVR ${ovrOficial(r)}, no ${ovrMeta}`,
			);
		}
		// Posiciones secundarias en un jugador con ratings a mano (forma 5): el
		// mismo corrimiento que a los demás, sobre sus ratings (el usuario,
		// 24/11: la consistencia del archivo pesa más que un retoque suyo).
		// Salvo que los ratings vengan del juego ("ratingsDelJuego", los anota
		// desde-juego.ts): esos ya lo traen (si no, se suma dos veces)
		if (j.ratings && !j.ratingsDelJuego && FORMA_VIGENTE.secundarias && j.secundarias?.length && pos !== "C") {
			const con = generarRatings(j, pos, edad, ovrMeta, FORMA_VIGENTE);
			const sin = generarRatings({ ...j, secundarias: [] }, pos, edad, ovrMeta, FORMA_VIGENTE);
			for (const k of KEYS) {
				if (k !== "hgt") {
					r[k] = Math.max(0, Math.min(100, r[k] + con[k] - sin[k]));
				}
			}
			const llave = ["PF", "FC", "G", "GF"].includes(pos) ? "diq" : "oiq";
			for (let i = 0; i < 20 && ovrOficial(r) !== ovrMeta; i++) {
				r[llave] += ovrOficial(r) < ovrMeta ? 1 : -1;
			}
			if (ovrOficial(r) !== ovrMeta) {
				throw new Error(`${j.nombre} ${j.apellido}: con secundarias no llega a OVR ${ovrMeta}`);
			}
		}
		// Contrato sin fecha en Transfermarkt ("-"): hasta 2027
		const exp = j.contrato ? parseFecha(j.contrato).y : SEASON + 1;
		// Sueldo inicial con el OVR de antes de la escala abierta (v2.34.0): la
		// economía de los sueldos no cambia. "ovrSueldo": el de los que el
		// usuario movió encima de la curva
		const ovrPrevio = j.prospecto ? ovrMeta : (j.ovrSueldo ?? deEscalaAbierta(ovrMeta));
		const amount = sueldo(
			j.valor,
			ESCALA_TODO ? aEscalaVieja(ovrPrevio) : ovrPrevio,
		);
		const cm = j.altura * 100;

		const clubDebut = j.debut?.club
			? league.teams.find((t: any) => t.abbrev === j.debut.club)
			: undefined;
		if (j.debut?.club && !clubDebut) {
			throw new Error(`${j.nombre} ${j.apellido}: no existe ${j.debut.club}`);
		}

		// En BBGM, el draft de un año se juega al final de esa temporada: los que
		// debutan en la temporada actual vienen del draft del año anterior (y así
		// también pueden ganar la Revelación del Año)
		const anioDraft =
			j.debut?.anio === SEASON ? SEASON - 1 : (j.debut?.anio ?? nac.y + 18);

		const p: any = {
			pid,
			// Agencia libre (desde el 24/12/2026): todo el plantel ("agenciaLibre"
			// en el plantel: ALD y ERC; el usuario: "Todos los jugadores de ALD y
			// ERC pasan a Agencia Libre") o un jugador (Juan Bautista Cascini)
			tid: j.prospecto ? -2 : plantel.agenciaLibre || j.agenciaLibre ? -1 : team.tid,
			firstName: j.nombre,
			lastName: j.apellido,
			pos,
			// Altura en pulgadas enteras, como la muestra el juego (con decimales se
			// veía 5'11.65"; pedido del usuario, 30/11/2026). El rating de altura
			// sigue saliendo de los centímetros exactos (regla de tres)
			hgt: Math.round(cm / 2.54),
			// Peso en libras: el real si el usuario lo da ("peso" en kg); si no,
			// el de un índice de masa corporal de 23,5
			weight: Math.round((j.peso ?? 23.5 * j.altura ** 2) * 2.2046),
			born: { year: nac.y, loc: j.pais },
			college:
				j.college ??
				(clubDebut && !j.prospecto
					? (NOMBRE_COMPLETO[clubDebut.abbrev] ??
						(() => {
							throw new Error(
								`Falta el nombre completo de ${clubDebut.abbrev}`,
							);
						})())
					: ""),
			draft: j.prospecto
				? { round: 0, pick: 0, tid: -1, originalTid: -1, year: SEASON }
				: {
						round: 0,
						pick: 0,
						tid: clubDebut?.tid ?? -1,
						originalTid: clubDebut?.tid ?? -1,
						year: anioDraft,
					},
			imgURL: j.imgURL ?? "",
			// Los prospectos no tienen contrato: lo firman al ser elegidos
			contracts: j.prospecto
				? []
				: [
						{
							type: "unknown",
							start: SEASON,
							amounts: Array.from({ length: exp - SEASON + 1 }, () => amount),
							payments: [],
						},
					],
			ratings: [{ ...r, fuzz: 0, ovr: ovrMeta, pos, season: SEASON }],
			stats: [],
			statsTids: [],
			transactions: [],
			awards: [],
			injuries: [],
			// Lesión actual: partidos que le faltan (1 partido ≈ 1 semana)
			injury: j.lesion
				? { type: j.lesion.tipo, gamesRemaining: j.lesion.partidos }
				: { type: "Healthy", gamesRemaining: 0 },
			relatives: [],
			gamesUntilTradable: 0,
			numDaysFreeAgent: 0,
			ptModifier: 1,
			yearsFreeAgent: 0,
		};
		if (j.n && !j.prospecto) {
			p.jerseyNumber = j.n;
		}
		nuevos.push({
			p,
			j,
			edad,
			amount: j.prospecto ? 0 : amount,
			exp,
			clubDebut: j.prospecto ? undefined : clubDebut,
		});
		// "pidAlFinal" (desde el 24/12/2026, GOD y MAD): sin pid hasta el
		// final (camadas-futuras.ts pid se lo da después de todos), así el pid
		// de las camadas futuras y de los históricos no se corre
		if (plantel.pidAlFinal) {
			delete p.pid;
			p._pidAlFinal = true;
		} else {
			pid += 1;
		}
	}
	// Rasgos de personalidad (F fama, L lealtad, $ plata, W ganar). Leal: el
	// que debutó en 2021 o antes y juega en el club que lo drafteó o en el de su
	// College, o el que el usuario indique ("leal": true, ej.: ídolos que
	// llegaron de afuera). El resto, sorteado como en el juego (uno, y la mitad
	// de las veces un segundo), pero sin lealtad y, desde el 29/12/2026, con la
	// mitad de Fama
	const conVeces = plantel.jugadores.filter((x: any) => x.capitanias);
	const capitanPorVeces = plantel.jugadores.some((x: any) => x.capitan)
		? undefined
		: conVeces.sort((x: any, y: any) => y.capitanias - x.capitanias)[0];
	for (const { p, j } of nuevos) {
		if (j.prospecto) {
			continue;
		}
		const leal =
			j.leal === true ||
			((j.debut?.anio ?? Infinity) <= ULTIMO_ANIO_LEALTAD &&
				(p.draft.tid === team.tid ||
					p.college === NOMBRE_COMPLETO[team.abbrev]));
		const rand = azar(`rasgos ${j.semilla ?? `${j.nombre} ${j.apellido}`} ${j.nac}`);
		const otros = ["F", "$", "W"];
		const elegir = (xs: string[]) => xs[Math.floor(rand() * xs.length)]!;
		let rasgos = leal ? ["L"] : [elegir(otros)];
		if (rand() < 0.5) {
			rasgos.push(elegir(otros.filter((x) => !rasgos.includes(x))));
		}
		// Menos Fama (desde el 29/12/2026; el usuario: "bajá la proporción de
		// 'F' (Fama)"): la mitad de los que tenían F la pierden (personalidad.ts).
		// El sorteo va después de los de antes, así los otros rasgos no cambian
		rasgos = menosFama(rasgos, rand, otros);
		// Capitanes: siempre W (ganador; aceptado por el usuario, 24/11). En un
		// plantel sin capitán fijo, el que más veces lo fue (EST: Carrillo). Si
		// ya tenía dos rasgos, W reemplaza al que no es L
		if (j.capitan || j === capitanPorVeces) {
			if (!rasgos.includes("W")) {
				if (rasgos.length === 2) {
					rasgos.splice(rasgos.findIndex((x) => x !== "L"), 1);
				}
				rasgos.push("W");
			}
		}
		p.moodTraits = rasgos.sort();
		// Para que cierre.ts no los vuelva a sortear (los de ALD y ERC quedan libres)
		p[MARCA] = true;
	}

	nuevos.sort((a, b) => b.p.ratings[0].ovr - a.p.ratings[0].ovr);
	for (const [i, { p, clubDebut }] of nuevos.entries()) {
		p.rosterOrder = i;
		if (clubDebut) {
			const n = (picksPorAnio.get(p.draft.year) ?? 0) + 1;
			picksPorAnio.set(p.draft.year, n);
			p.draft.round = Math.ceil(n / PICKS_POR_RONDA);
			p.draft.pick = ((n - 1) % PICKS_POR_RONDA) + 1;
		}
		creados.add(p);
		league.players.push(p);
	}

	// Resumen
	console.log(
		`\n${team.region} ${team.name}: ${anteriores.length} jugadores anteriores pasan a libres`,
	);
	console.log(`Borrados (se crean de nuevo): ${borrados.join(", ") || "-"}`);
	let payroll = 0;
	const filas = [];
	for (const { p, j, edad, amount, exp, clubDebut } of nuevos) {
		payroll += amount;
		const r = p.ratings[0];
		const draft = j.prospecto
			? `PROSPECTO draft ${p.draft.year}`
			: clubDebut
				? `draft ${p.draft.year} R${p.draft.round} P${p.draft.pick} ${clubDebut.abbrev}${clubDebut.disabled ? " (inactivo)" : ""}`
				: `sin draft (${p.draft.year})`;
		filas.push(
			[
				(p.jerseyNumber ?? "-").padStart(2),
				`${p.firstName} ${p.lastName}`.padEnd(20),
				p.pos.padEnd(2),
				String(edad).padStart(2),
				`OVR ${r.ovr}${j.ovr ? "*" : " "}`,
				j.prospecto
					? "sin contrato"
					: `$${(amount / 1000).toFixed(2)}M hasta ${exp}`,
				draft,
				`college: ${p.college || "-"}`,
				j.lesion
					? `lesión: ${j.lesion.tipo} (${j.lesion.partidos} partidos)`
					: "",
			].join(" | "),
		);
	}
	console.log(filas.join("\n"));
	const enPlantel = nuevos.filter(({ j }) => !j.prospecto).length;
	console.log(
		`${enPlantel} jugadores en el plantel, planilla $${(payroll / 1000).toFixed(1)}M (tope $${ga.salaryCap / 1000}M)`,
	);
};

// Expectativa de la hinchada (hype) y estrategia de la IA según la tabla anual
// 2026 (puntos en 32 fechas). El hype va de 0,10 (último) a 0,90 (primero) y
// mueve la asistencia, los ingresos y el humor de los jugadores; los 15
// primeros arrancan compitiendo y el resto reconstruyendo. Después el juego
// los actualiza solo, temporada a temporada.
const TABLA_ANUAL_2026: Record<string, number> = {
	BOC: 63,
	ROS: 62,
	ARG: 60,
	INR: 57,
	GIM: 57,
	VEL: 56,
	RIV: 55,
	INS: 55,
	LAN: 50,
	BEL: 49,
	EST: 47,
	BAR: 47,
	DYJ: 47,
	IND: 47,
	HUR: 44,
	UNI: 42,
	GEM: 41,
	SLO: 41,
	SAR: 40,
	TIG: 39,
	TAL: 39,
	NOB: 38,
	RAC: 36,
	PLA: 36,
	BAN: 33,
	ATU: 32,
	CCO: 27,
	RIE: 23,
	ALD: 19,
	ERC: 14,
};
{
	const puntos = Object.values(TABLA_ANUAL_2026);
	const max = Math.max(...puntos);
	const min = Math.min(...puntos);
	const orden = Object.entries(TABLA_ANUAL_2026).sort((a, b) => b[1] - a[1]);
	for (const t of league.teams.filter((t2: any) => !t2.disabled)) {
		const pts = TABLA_ANUAL_2026[t.abbrev];
		if (pts === undefined) {
			throw new Error(`${t.abbrev} no está en la tabla anual`);
		}
		const fila = t.seasons.find((s: any) => s.season === SEASON);
		fila.hype =
			Math.round((0.1 + (0.8 * (pts - min)) / (max - min)) * 100) / 100;
		const puesto = orden.findIndex(([ab]) => ab === t.abbrev) + 1;
		t.strategy = puesto <= 15 ? "contending" : "rebuilding";
	}
}

for (const file of plantelFiles) {
	cargar(JSON.parse(readFileSync(file, "utf8")));
}

// Parientes de jugadores reemplazados: pasan al jugador nuevo, en los dos
// sentidos; y se borran los que apuntan a jugadores que no existen
{
	const VUELTA0: Record<string, string> = {
		brother: "brother",
		son: "father",
		father: "son",
	};
	const porPid = new Map(league.players.map((p: any) => [p.pid, p]));
	for (const p of league.players) {
		const nuevos: any[] = [];
		for (const r of p.relatives ?? []) {
			const viejo = reemplazados.get(r.pid);
			if (viejo) {
				const nuevo = league.players.find(
					(q: any) =>
						q.tid !== -3 &&
						norm(`${q.firstName} ${q.lastName}`) === norm(viejo.nombre) &&
						Math.abs(q.born.year - viejo.nacimiento) <= 1,
				);
				if (nuevo) {
					nuevos.push({ ...r, pid: nuevo.pid });
					nuevo.relatives = (nuevo.relatives ?? []).filter(
						(x: any) => x.pid !== p.pid,
					);
					nuevo.relatives.push({
						type: VUELTA0[r.type] ?? r.type,
						pid: p.pid,
						name: `${p.firstName} ${p.lastName}`,
					});
					console.log(
						`Parientes: ${p.firstName} ${p.lastName} -> ${nuevo.firstName} ${nuevo.lastName} (nuevo)`,
					);
					continue;
				}
			}
			if (porPid.has(r.pid)) {
				nuevos.push(r);
			} else {
				console.log(
					`Pariente borrado (no existe): ${p.firstName} ${p.lastName} -> ${r.name}`,
				);
			}
		}
		if (p.relatives) {
			p.relatives = nuevos;
		}
	}
}

// Parientes ("parientes": [{ "tipo": "brother", "nombre": "..." }]), en los dos
// sentidos. Se resuelven al final, cuando ya están todos los planteles
{
	const VUELTA: Record<string, string> = {
		brother: "brother",
		son: "father",
		father: "son",
	};
	const buscar = (nombre: string) =>
		league.players.filter(
			(p: any) =>
				p.tid !== -3 && norm(`${p.firstName} ${p.lastName}`) === norm(nombre),
		);
	// Los de un plantel con "agenciaLibre" (desde el 24/12/2026: ALD y ERC)
	// están libres: su "equipo" es la agencia libre (tid -1)
	const libresPorPlantel = new Set(
		plantelFiles.map((f: string) => JSON.parse(readFileSync(f, "utf8"))).filter((pl: any) => pl.agenciaLibre).map((pl: any) => pl.equipo),
	);
	const tidDeEquipo = (ab: string) => (libresPorPlantel.has(ab) ? -1 : league.teams.find((t: any) => t.abbrev === ab)?.tid);
	for (const file of plantelFiles) {
		const plantel = JSON.parse(readFileSync(file, "utf8"));
		for (const j of plantel.jugadores) {
			// "equipo" (opcional): el equipo del pariente, para cuando hay
			// homónimos (Nicolás Fernández: BEL, un libre y prospectos)
			for (const { tipo, nombre, equipo } of j.parientes ?? []) {
				// Con homónimos, el del propio equipo (o el prospecto de su club)
				const propios = buscar(`${j.nombre} ${j.apellido}`);
				const tidEquipo = j.agenciaLibre ? -1 : tidDeEquipo(plantel.equipo);
				const p =
					propios.length === 1
						? propios[0]
						: propios.find((x: any) => x.tid === (j.prospecto ? -2 : tidEquipo));
				const tidPariente = equipo ? tidDeEquipo(equipo) : undefined;
				const otros = buscar(nombre).filter(
					(x: any) => !equipo || x.tid === tidPariente,
				);
				if (!p || otros.length !== 1) {
					console.log(
						`Pariente sin resolver: ${j.nombre} ${j.apellido} -> ${nombre} (${otros.length})`,
					);
					continue;
				}
				const otro = otros[0];
				const agregar = (a: any, b: any, type: string) => {
					a.relatives = (a.relatives ?? []).filter((r: any) => r.pid !== b.pid);
					a.relatives.push({
						type,
						pid: b.pid,
						name: `${b.firstName} ${b.lastName}`,
					});
				};
				agregar(p, otro, tipo);
				agregar(otro, p, VUELTA[tipo] ?? tipo);
				console.log(
					`Parientes: ${p.firstName} ${p.lastName} (${tipo}) ${otro.firstName} ${otro.lastName}`,
				);
			}
		}
	}
}
console.log(
	"\n* OVR indicado en el plantel; el resto, sugerido por la fórmula",
);

// Escala nueva para el resto del archivo: libres y equipos sin cargar
if (ESCALA_TODO) {
	let n = 0;
	let antes = 0;
	let despues = 0;
	for (const p of league.players) {
		if (creados.has(p) || p.tid < -1) {
			continue;
		}
		const viejo = p.ratings.at(-1).ovr;
		if (aLaEscalaNueva(p)) {
			n += 1;
			antes += viejo;
			despues += p.ratings.at(-1).ovr;
		}
	}
	console.log(
		`\nEscala nueva para libres y equipos sin cargar: ${n} jugadores (OVR medio ${(antes / n).toFixed(1)} -> ${(despues / n).toFixed(1)})`,
	);

	// Escala abierta (v2.34.0) para los libres que todavía no se revisaron: la
	// curva de escala-abierta.ts (los que caen en x,5, a la mitad de abajo).
	// Mueve parejo todos los ratings menos la altura (y el tiro de los
	// arqueros), para conservar la forma. Los de la lista de libres los rehace
	// después libres.ts, con su OVR ya en la escala abierta
	let m = 0;
	let antes3 = 0;
	let despues3 = 0;
	for (const p of league.players) {
		if (creados.has(p) || p.tid !== -1) {
			continue;
		}
		const r = p.ratings.at(-1);
		const meta = aEscalaAbierta(r.ovr);
		antes3 += r.ovr;
		const ks = KEYS.filter((k) => k !== "hgt" && !(p.pos === "C" && SIN_TIRO.includes(k)));
		for (let i = 0; i < 100 && ovrOficial(r) !== meta; i++) {
			const paso = ovrOficial(r) < meta ? 1 : -1;
			for (const k of ks) {
				r[k] = Math.max(0, Math.min(100, r[k] + paso));
			}
			if (Math.sign(meta - ovrOficial(r)) !== paso) {
				break;
			}
		}
		const llave: Key = ["C", "PF", "FC", "G", "GF"].includes(r.pos ?? p.pos) ? "diq" : "oiq";
		for (let i = 0; i < 30 && ovrOficial(r) !== meta; i++) {
			r[llave] = Math.max(0, Math.min(100, r[llave] + (ovrOficial(r) < meta ? 1 : -1)));
		}
		if (ovrOficial(r) !== meta) {
			throw new Error(`${p.firstName} ${p.lastName}: no llega a OVR ${meta} en la escala abierta`);
		}
		r.ovr = meta;
		delete r.pot;
		delete r.skills;
		despues3 += meta;
		m += 1;
	}
	console.log(
		`Escala abierta para los libres sin revisar: ${m} jugadores (OVR medio ${(antes3 / m).toFixed(1)} -> ${(despues3 / m).toFixed(1)})`,
	);
}

const planillas = league.teams
	.filter((t: any) => !t.disabled)
	.map((t: any) => {
		const ps = league.players.filter((p: any) => p.tid === t.tid);
		const total = ps.reduce(
			(sum: number, p: any) => sum + (p.contracts.at(-1)?.amounts[0] ?? 0),
			0,
		);
		return { abbrev: t.abbrev, n: ps.length, total };
	})
	.sort((a: any, b: any) => b.total - a.total);
console.log(
	`\nPlanillas (tope $${ga.salaryCap / 1000}M, lujo $${ga.luxuryPayroll / 1000}M, mínimo $${ga.minPayroll / 1000}M):`,
);
console.log(
	planillas
		.map((x: any) => `${x.abbrev} $${(x.total / 1000).toFixed(1)}M (${x.n})`)
		.join(" | "),
);

// Prospectos generados de los drafts (los ficticios de la fase 1): nivel base
// 3 puntos más bajo (el generador partía de stre 37, spd 40, jmp 40, endu 17,
// ins 27, dnk 27, ft/fg/tp 32, oiq/diq 22, drb/pss/reb 37) y forma 2 (misma
// diferencia entre la forma 2 y la 1 que en los jugadores reales, con su
// techo). Su OVR baja por el nivel; el potencial lo recalcula el juego al
// importar (se borra el guardado, como en los prospectos reales)
{
	const BASE: Record<string, number> = { stre: 37, spd: 40, jmp: 40, endu: 17, ins: 27, dnk: 27, ft: 32, fg: 32, tp: 32, oiq: 22, diq: 22, drb: 37, pss: 37, reb: 37 };
	const BAJA = 3;
	const TECHO = FORMA_2.techo!;
	let n = 0;
	let sinForma = 0;
	let suma = 0;
	for (const p of league.players) {
		if (p.tid !== -2 || creados.has(p)) {
			continue;
		}
		const r0 = p.ratings.at(-1);
		const edad = r0.season - p.born.year;
		const r1: Record<string, number> = { hgt: r0.hgt };
		for (const k of KEYS) {
			if (k !== "hgt") {
				r1[k] = (r0[k] * (BASE[k]! - BAJA)) / BASE[k]!;
			}
		}
		const redondo = (x: Record<string, number>) => {
			const o: Record<string, number> = { hgt: x.hgt! };
			for (const k of KEYS) {
				if (k !== "hgt") {
					const v = x[k]!;
					const w = v > TECHO.desde ? Math.min(TECHO.max, TECHO.desde + (v - TECHO.desde) * TECHO.factor) : v;
					o[k] = Math.max(0, Math.min(100, Math.round(w)));
				}
			}
			return o as Ratings;
		};
		const ovrMeta = ovrOficial(redondo(r1));
		const pseudo = { nombre: p.firstName, apellido: p.lastName, nac: `pid ${p.pid ?? `${p.draft.year}-${p.born.year}`}`, altura: (p.hgt * 2.54) / 100, min: 0, goles: 0 };
		let r2 = r1;
		try {
			const g1 = generarRatings(pseudo, p.pos, edad, ovrMeta, FORMA_1);
			const g2 = generarRatings(pseudo, p.pos, edad, ovrMeta, FORMA_VIGENTE);
			r2 = { ...r1 };
			for (const k of KEYS) {
				if (k !== "hgt" && !(p.pos === "C" && SIN_TIRO.includes(k))) {
					r2[k] = r1[k]! + g2[k] - g1[k];
				}
			}
		} catch {
			sinForma += 1; // OVR tan bajo que el generador no llega: solo baja el nivel
		}
		const r = redondo(r2);
		const llave: Key = ["C", "PF", "FC", "G", "GF"].includes(p.pos) ? "diq" : "oiq";
		for (let i = 0; i < 30 && ovrOficial(r) !== ovrMeta; i++) {
			r[llave] += ovrOficial(r) < ovrMeta ? 1 : -1;
		}
		if (ovrOficial(r) !== ovrMeta) {
			throw new Error(`${p.firstName} ${p.lastName}: no llega a OVR ${ovrMeta}`);
		}
		suma += r0.ovr - ovrMeta;
		for (const k of KEYS) {
			r0[k] = r[k];
		}
		r0.ovr = ovrMeta;
		delete r0.pot;
		delete r0.skills;
		delete p.draft.pot;
		delete p.draft.ovr;
		delete p.draft.skills;
		n += 1;
	}
	console.log(`Prospectos generados con nivel base -${BAJA} y forma ${NUMERO_FORMA}: ${n} (OVR ${(suma / n).toFixed(1)} más bajo en promedio; ${sinForma} solo con el nivel, por OVR muy bajo)`);
}

// Escala nueva para los prospectos generados (drafts futuros), pedido del
// usuario: misma correspondencia que el resto
if (ESCALA_TODO) {
	let n = 0;
	let antes = 0;
	let despues = 0;
	let max = 0;
	for (const p of league.players) {
		if (p.tid !== -2 || creados.has(p)) {
			continue;
		}
		const viejo = p.ratings.at(-1).ovr;
		aLaEscalaNueva(p);
		n += 1;
		antes += viejo;
		despues += p.ratings.at(-1).ovr;
		max = Math.max(max, p.ratings.at(-1).ovr);
	}
	console.log(
		`Escala nueva para los prospectos generados: ${n} (OVR medio ${(antes / n).toFixed(1)} -> ${(despues / n).toFixed(1)}, máximo ${max})`,
	);
}

// Draft generado más fuerte (v2.27.8; el usuario, 26/11, con su liga simulada
// 2026-2042: los chicos generados nunca llegaban al nivel de la Primera, porque
// el juego hace crecer a todos los mismos puntos, y la liga se desinflaba).
// SUBA_DRAFT puntos de OVR más a cada prospecto generado, parejo (menos la
// altura; los arqueros sin tiro), con el mismo techo. SUBA_DRAFT=0 arma como
// la v2.27.7; SUBA_DRAFT=8, como la v2.27.8; SUBA_DRAFT=12, como la v3.11.7.
// Escalonada desde el 29/12/2026 (11) (el usuario: "Libertad creativa para
// corregir cosas", con sus ligas simuladas 2027 → 2040 y 2027 → 2068): con
// +12, el promedio de los 11 mejores de cada equipo bajaba de 62,6 (2027) a
// 51,4 y quedaba ahí desde 2043 (61,5 en 2026). El OVR no es lineal (un punto
// de rating vale 2,1 de OVR entre 37 y 54 y 1,2 entre 54 y 76), así que la
// suba del draft llega achicada a la mejor edad. Pareja, +22 daba 60,7, pero
// con el mejor de cada año en 85 (hoy 79; la escala abierta llega a 81) y el
// 200.º en 58,5 (hoy 61). Escalonada, más a los prospectos más flojos: 38 −
// 0,75 × su OVR sin suba, entre +12 y +38 (los de 35 o más, +12 como antes;
// uno de 20, +23; uno de 0, +38): 61,7, con el mejor en 83, el 10.º en 74, el
// 30.º en 70, el 100.º en 64, el 200.º en 60 y la mediana en 52 (hoy 79, 71,
// 68, 65, 61 y 52), y sin juveniles de 70 en el primer draft
// (tools/argentina/simulacion/sim-suba-exacta.py ... --escalonada;
// simulacion-2068-analisis.md). SUBA_DRAFT=N, pareja como antes.
const SUBA_DRAFT = process.env.SUBA_DRAFT === undefined ? undefined : Number(process.env.SUBA_DRAFT); // +8 en la v2.27.8; +12 desde la v2.27.9 (el usuario, con su segunda simulación); escalonada desde el 29/12/2026 (11)
const subaDraft = (ovrSinSuba: number) =>
	SUBA_DRAFT ?? Math.max(12, Math.min(38, Math.floor(38 - 0.75 * ovrSinSuba + 0.5)));
if (SUBA_DRAFT === undefined || SUBA_DRAFT > 0) {
	const TECHO = FORMA_2.techo!;
	let n = 0;
	let antes = 0;
	let despues = 0;
	let max = 0;
	for (const p of league.players) {
		if (p.tid !== -2 || creados.has(p)) {
			continue;
		}
		const r = p.ratings.at(-1);
		const pos = r.pos ?? p.pos;
		const meta = r.ovr + subaDraft(r.ovr);
		// el OVR sin la suba, para recortar-camadas.ts (que lo borra): con la
		// suba escalonada, dos de distinto OVR pueden quedar iguales, y el
		// recorte tiene que sacar a los más flojos de antes de la suba
		p.ovrSinSuba = r.ovr;
		const ks = KEYS.filter((k) => k !== "hgt" && !(pos === "C" && SIN_TIRO.includes(k)));
		antes += r.ovr;
		for (let i = 0; i < 100 && ovrOficial(r) < meta; i++) {
			for (const k of ks) {
				r[k] = Math.min(TECHO.max, r[k] + 1);
			}
		}
		const llave: Key = ["C", "PF", "FC", "G", "GF"].includes(pos) ? "diq" : "oiq";
		for (let i = 0; i < 30 && ovrOficial(r) !== meta; i++) {
			r[llave] = Math.max(0, Math.min(TECHO.max, r[llave] + (ovrOficial(r) < meta ? 1 : -1)));
		}
		if (ovrOficial(r) !== meta) {
			throw new Error(`${p.firstName} ${p.lastName}: no llega a OVR ${meta}`);
		}
		r.ovr = meta;
		delete r.pot;
		delete r.skills;
		if (p.draft?.year === r.season) {
			delete p.draft.pot;
			delete p.draft.ovr;
			delete p.draft.skills;
		}
		n += 1;
		despues += r.ovr;
		max = Math.max(max, r.ovr);
	}
	console.log(
		`Draft generado más fuerte: ${n} prospectos ${SUBA_DRAFT === undefined ? "escalonada (+12 a +38)" : `+${SUBA_DRAFT}`} (OVR medio ${(antes / n).toFixed(1)} -> ${(despues / n).toFixed(1)}, máximo ${max})`,
	);
}

// Techo para el resto de los jugadores (prospectos generados, libres y
// equipos sin cargar): ningún rating actual llega a 100. Mismo techo que la
// forma 2 (desde 93, cada punto cuenta la mitad, tope 95) y retoque fino para
// que el OVR guardado siga dando exacto
{
	const TECHO = FORMA_2.techo!;
	let n = 0;
	for (const p of league.players) {
		if (creados.has(p) || p.tid === -3 || p.tid === -2) {
			continue;
		}
		const r = p.ratings.at(-1);
		const antes = JSON.stringify(r);
		for (const k of KEYS) {
			if (k !== "hgt" && r[k] > TECHO.desde) {
				r[k] = Math.round(Math.min(TECHO.max, TECHO.desde + (r[k] - TECHO.desde) * TECHO.factor));
			}
		}
		const llave: Key = ["C", "PF", "FC", "G", "GF"].includes(p.pos) ? "diq" : "oiq";
		for (let i = 0; i < 20 && ovrOficial(r) !== r.ovr; i++) {
			r[llave] += ovrOficial(r) < r.ovr ? 1 : -1;
		}
		if (ovrOficial(r) !== r.ovr) {
			throw new Error(`${p.firstName} ${p.lastName}: el techo le cambia el OVR`);
		}
		if (JSON.stringify(r) !== antes) {
			n += 1;
		}
	}
	console.log(`Techo de ratings aplicado a ${n} jugadores de la base`);
}

// Sin eventos guardados: así el juego escribe la bienvenida ("Welcome to your
// new league!") con el escudo del equipo que elige el usuario al crear la liga.
// La v2.0 traía una sola, vieja, con el escudo de Unión
delete league.events;

// Lesiones en inglés, el idioma del juego (v2.27.11, pedido del usuario): la
// lista de la liga y las de los jugadores (actuales y su historial)
if (process.env.INGLES !== "no") {
	const sinTraducir = new Set<string>();
	const en = (t: string) => {
		if (!t || t === "Healthy") return t;
		if (EN_INGLES[t]) return EN_INGLES[t]!;
		if (Object.values(EN_INGLES).includes(t)) return t;
		sinTraducir.add(t);
		return t;
	};
	for (const i of ga.injuries ?? []) i.name = en(i.name);
	for (const p of league.players) {
		if (p.injury) p.injury.type = en(p.injury.type);
		for (const i of p.injuries ?? []) i.type = en(i.type);
	}
	if (sinTraducir.size) throw new Error(`Lesiones sin traducir: ${[...sinTraducir].join(", ")}`);
	console.log("Lesiones en inglés");
}
writeFileSync(output, JSON.stringify(league));
