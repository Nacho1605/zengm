// Nombres cortos de los premios en el juego (desde la v3.5.14). El usuario,
// 06/12: "modifiques las abreviaturas de los premios, reemplazando los guiones
// o espacios por caracteres legibles para el juego". El lector de fórmulas del
// GOAT corta los nombres en los espacios y los guiones ("awards.TOTS-D" da
// "Invalid variable: D"), así que en el archivo van sin ellos.
//
// Adentro del proyecto (premios/a-mano.json, las listas, premios-valores.ts,
// premios-objetivos.py) siguen los nombres de siempre: el cambio se hace al
// final del armado (premios-a-mano.ts), en la página (premios-web.ts) y en
// premios-para-importar.json. Las listas del usuario valen con cualquiera de
// los dos.
//
// El Balón de Oro (BDO) va como "MVP" desde el 12/12/2026 (el usuario:
// "Cambiale el nombre corto 'BDO' por 'MVP', corregí los premios, las
// herramientas y la fórmula del GOAT"; en el visualizador, un premio con un
// nombre corto propio salía como premio inventado, en rojo, y no dorado como
// el MVP). El nombre largo sigue siendo "Ballon d'Or"; en las listas valen
// "BDO" y "MVP".
//
// Desde el 31/12/2026 (el usuario: "A partir de ahora le cambiamos la
// abreviatura del Playmaker Award a PMK y la del All-Rookie a TOTS-R. Corregir
// todas las fórmulas"), "PMK" (era "PlaymakerAward") y "TOTSR" (era
// "AllRookie"; sin el guion, como TOTSD, TOTSM y TOTSA, porque el lector de
// fórmulas lo corta). Los nombres largos siguen ("Playmaker of the Year" y
// "All-Rookie"). MPOY y FPOY son el ZPOY Metropolitano y el Federal en las
// listas del usuario.
export const CORTO_JUEGO: Record<string, string> = {
	BDO: "MVP",
	"Golden Boot": "GoldenBoot",
	"Playmaker Award": "PMK",
	"Golden Glove": "GoldenGlove",
	"TOTS-D": "TOTSD",
	"TOTS-M": "TOTSM",
	"TOTS-A": "TOTSA",
	"All-Rookie": "TOTSR",
};
const INTERNO: Record<string, string> = {
	...Object.fromEntries(Object.entries(CORTO_JUEGO).map(([a, b]) => [b, a])),
	// los de hasta la v3.12.0 (archivos y listas de antes) y como los escribe el usuario
	PlaymakerAward: "Playmaker Award",
	AllRookie: "All-Rookie",
	"TOTS-R": "All-Rookie",
	MPOY: "ZPOY Metropolitano",
	FPOY: "ZPOY Federal",
};

// El nombre corto del juego
export const cortoJuego = (s: string) => CORTO_JUEGO[s] ?? s;
// El nombre de siempre (el de adentro del proyecto)
export const cortoInterno = (s: string) => INTERNO[s] ?? s;
// Como se muestra en las páginas y en los informes: "MVP", "PMK", "TOTS-R"; los
// demás, el de siempre
const VISTA: Record<string, string> = { BDO: "MVP", "Playmaker Award": "PMK", "All-Rookie": "TOTS-R" };
export const cortoVista = (s: string) => VISTA[cortoInterno(s)] ?? cortoInterno(s);
