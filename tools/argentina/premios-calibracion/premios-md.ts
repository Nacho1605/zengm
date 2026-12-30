// Genera data/argentina/premios.md desde premios.ts (texto de cada premio en QUE).
// Uso: node tools/argentina/premios-calibracion/premios-md.ts; después se le
// agrega la tabla de comparar.ts si hay una liga simulada.
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { PREMIOS, PESOS, FACTORES } from "../premios.ts";
const QUE: Record<string, string> = {
	BDO: "El mejor jugador de la temporada (cuenta como MVP para el juego). Rendimiento según el puesto, cuánto jugó y cuánto ganó su equipo. Desde el 29/12/2026, el peso de cada puesto hace que se reparta como los Balones de Oro del usuario de 1967-2026 (centrales 1,05, mediocentros 0,99, nueves 0,95, arqueros y pivotes 0,92, laterales 0,78, extremos 0,77, enganches 0,71): en el motor, los enganches, los extremos y los nueves sacan mucho más que el resto (en las ligas simuladas ganaban todos los años).",
	ZPOY: "El mejor de cada zona, con la fórmula del Ballon d'Or: dos ganadores. El juego le antepone la zona: \"Metropolitano Player of the Year\" y \"Federal Player of the Year\". Desde el 30/12/2026 también en la historia (1967-1998 y 2026, los años con las dos zonas y jugadores cargados): el primero de cada zona en el orden de la temporada, el mismo de todas las votaciones; el MVP es siempre el de su zona.",
	"Golden Boot": "El goleador: los puntos del motor en toda la temporada, con un plus por la eficacia.",
	PMK: "El asistidor: asistencias de toda la temporada, con un plus por el porcentaje de jugadas que asiste y un descuento por pérdidas.",
	"Golden Glove": "El mejor arquero (solo arqueros): defensa, atajadas (tapones), rebotes y robos, minutos y victorias.",
	DPOY: "El mejor defensor, sin arqueros (tienen el Guante): centrales, laterales (−5%) y pivotes (−11%), por defensa, titularidad y victorias. Desde el 29/12/2026, como los DPOY del usuario de 1967-2026 sin los arqueros (en las ligas simuladas, los laterales ganaban uno de cada tres).",
	ROY: "La revelación (solo novatos; cuenta como ROY): como el Ballon d'Or, con menos minutos exigidos y, desde el 29/12/2026, los pesos de los ROY del usuario de 1967-2026 (extremos 1,36, mediocentros 1,10, laterales 1,09, nueves 1,03, pivotes 0,91, enganches 0,75, centrales 0,65, arqueros 0,45).",
	SUB: "El mejor suplente (titular en menos de la mitad de sus partidos): rendimiento, con 15 partidos y 670 minutos para sumar completo (los 20 y 900 de 43 partidos, llevados a 32). Sin arqueros. Desde el 29/12/2026, los enganches con 0,59 (en las ligas simuladas ganaban 8 de cada 10) y los volantes y laterales con más peso, como los SUB del usuario de 1967-2026.",
	MIP: "El que más mejoró su nivel contra la temporada anterior (PER y BPM); los minutos solo cuentan hasta 600', así pasar de suplente a titular no es \"progreso\".",
	STR: "El mejor delantero centro.",
	WNG: "El mejor extremo.",
	N10: "El mejor mediapunta (el diez).",
	MID: "El mejor del medio: pivotes (−10%) y volantes. Desde el 29/12/2026, mitad y mitad, como los del usuario (en las ligas simuladas, los pivotes ganaban 8 de cada 10).",
	FB: "El mejor lateral.",
	CB: "El mejor central (#2 y #6).",
	// (LMVP, el mejor de la liguilla, hasta el 30/12/2026: el usuario, "Eliminaremos por completo el LMVP"; LMVP=si arma con él)
	LMVP: "El mejor de la liguilla: rendimiento, cuántos partidos jugó (llegar lejos suma) y minutos por partido. Arquero y centrales, con menos peso (solo con LMVP=si).",
	FMVP: "La figura de la final: puntaje del partido, robos, tapones y asistencias; vale casi el doble si ganó; 45 minutos para sumar completo. Arquero (−60%) y centrales (−20%), con menos peso: sus rebotes inflan el puntaje.",
	"TOTS-D": "Los 5 mejores de la defensa: centrales y laterales (+13%). Desde el 29/12/2026, en promedio 3 centrales y 2 laterales (la regla del usuario desde 1962; en un equipo de 5 no se pueden fijar puestos): con +50% salían 3,7 laterales por equipo en las ligas simuladas.",
	"TOTS-M": "Los 5 mejores del medio: pivotes (−7%), volantes y mediapuntas (−33%: en el motor sacan mucho más que un pivote). Desde el 29/12/2026, como los del usuario de 1967-2026: casi dos enganches y medio por equipo (antes, uno).",
	"TOTS-A": "Los 5 mejores del ataque: extremos y delanteros (+12%): mitad y mitad, como los del usuario.",
	"All-Rookie": "Los 5 mejores novatos, con la fórmula de la revelación y, desde el 29/12/2026, los pesos de los All-Rookie del usuario de 1967-2026 (con arquero 0,58).",
};
let t = `# Premios de la liga (gala; pesos por puesto del 29/12/2026)\n\nGenerado desde \`tools/argentina/premios.ts\` (con 32 partidos por temporada, desde la v3.7.4). Las estadísticas son del motor (básquet por dentro) y por partido; "gp" = partidos, "min" = minutos por partido, "winp" = % de victorias del equipo, "seasonFraction" = parte de la temporada que jugó. Ninguna fórmula usa las WS (ver \`analisis-premios.md\`).\n\nPeso de ataque y defensa por puesto: ${Object.entries(PESOS).map(([p, [o, d]]) => `${p} ${o}/${d}`).join(", ")}. Peso del puesto en el Ballon d'Or (desde el 29/12/2026, calibrado con las dos ligas simuladas del usuario para que cada premio se reparta por puesto como los suyos de 1967-2026: \`premios-calibracion/sim-calibrar-puestos.ts\`): ${Object.entries(FACTORES.BDO!).map(([p, v]) => `${p} ${v}`).join(", ")}.\n\n`;
for (const a of PREMIOS as any[]) {
	t += `## ${a.name} (${a.shortName})\n\n${QUE[a.shortName]}\n\n`;
	const extra = [a.numTeams ? `equipo de 5` : "", a.rookie ? "solo novatos" : "", a.bench ? "solo suplentes" : "", a.mip ? "mejora contra el año anterior" : "", a.statRange === "playoffs" ? "solo playoffs" : a.statRange === -1 ? "la final" : a.statRange === -2 ? "las semifinales" : "", a.actAs ? `cuenta como ${a.actAs.toUpperCase()} para el juego` : ""].filter(Boolean);
	if (extra.length) t += `Condiciones: ${extra.join("; ")}.\n\n`;
	if (a.formulaByPos) {
		const grupos = new Map<string, string[]>();
		for (const [p, f] of Object.entries(a.formulaByPos)) grupos.set(f as string, [...(grupos.get(f as string) ?? []), p]);
		for (const [f, ps] of grupos) t += `- ${ps.join(", ")}: \`${f}\`${f.startsWith("-1000") ? " (no participan)" : ""}\n`;
		t += "\n";
	} else t += `\`${a.formula}\`\n\n`;
}
// Lo que se agregó a mano al final (la comparación con una liga del usuario), se conserva
const destino = new URL("../../../data/argentina/premios.md", import.meta.url);
const COLA = "## Comprobación con la liga del usuario";
if (existsSync(destino)) {
	const antes = readFileSync(destino, "utf8");
	if (antes.includes(COLA)) t += antes.slice(antes.indexOf(COLA));
}
writeFileSync(destino, t);
console.log(t.length);
