// Genera data/argentina/premios.md desde premios.ts (texto de cada premio en QUE).
// Uso: node tools/argentina/premios-calibracion/premios-md.ts; después se le
// agrega la tabla de comparar.ts si hay una liga simulada.
import { existsSync, readFileSync, writeFileSync } from "node:fs";
import { cortoVista } from "../premios-cortos.ts";
import { PREMIOS, NIVEL, VENTAJAS, EQUIPO, EQUIPO_JUVENILES, PISO } from "../premios.ts";
const NOMBRE_PUESTO: Record<string, string> = { C: "arqueros", FC: "centrales #2", PF: "centrales #6", GF: "laterales", G: "pivotes", SG: "mediocentros", PG: "enganches", SF: "extremos", F: "delanteros" };
const ventajas = (k: string) =>
	Object.entries(VENTAJAS[k]!)
		.sort((a, b) => b[1] - a[1])
		.map(([p, v]) => `${NOMBRE_PUESTO[p]} ${v > 0 ? "+" : ""}${String(v).replace(".", ",")}`)
		.join(", ");
const QUE: Record<string, string> = {
	BDO: `El mejor jugador de la temporada (cuenta como MVP para el juego): el nivel de la temporada de su puesto, por la parte de la temporada que jugó y con el equipo. La ventaja de cada puesto hace que se reparta como los MVP del usuario de 1967-2026: ${ventajas("MVP")}.`,
	ZPOY: `El mejor de cada zona, con la fórmula del MVP: dos ganadores. El juego le antepone la zona: "Metropolitano Player of the Year" y "Federal Player of the Year". Desde el 30/12/2026 también en la historia (1967-1998 y 2026, los años con las dos zonas y jugadores cargados).`,
	"Golden Boot": "El goleador: los puntos del motor de toda la temporada (en fútbol, los goles). Sin el plus por la eficacia de antes: con él, en la historia, el Botín no era siempre del que más goles hizo.",
	"Playmaker Award": "El asistidor: las asistencias de toda la temporada. Sin el plus ni el descuento de antes (con ellos, en la historia, 8 de los 68 Playmaker no eran del que más pases dio).",
	"Golden Glove": "El mejor arquero (solo arqueros): el nivel de arquero (quites, pases, rebotes, pérdidas, la diferencia de gol con él en cancha y su parte de la defensa, dbpm), por la parte de la temporada que jugó (elevada a 1,2) y con el equipo.",
	DPOY: `El mejor defensor, sin arqueros (tienen el Guante): el nivel de su puesto, con la ventaja que hace que se reparta como los DPOY del usuario de 1967-2026 sin los arqueros: ${ventajas("DPOY")}.`,
	ROY: `La revelación (solo novatos; cuenta como ROY): el nivel de su puesto, con 1000' para sumar completo y el equipo a la mitad (el novato no elige dónde juega); ventaja como los ROY del usuario: ${ventajas("ROY")}.`,
	SUB: `El mejor suplente (titular en menos de la mitad de sus partidos): el nivel de su puesto, con 15 partidos y 670' para sumar completo (los 20 y 900' de 43 partidos, llevados a 32) y el equipo a la mitad. Sin arqueros. Ventaja como los SUB del usuario: ${ventajas("SUB")}.`,
	MIP: "El que más mejoró: la cuenta del juego (2 × el nivel de hoy − el del año anterior − el de su mejor año), con el nivel de su puesto y sin el equipo; los minutos solo cuentan hasta 600' (raíz cuadrada), así pasar de suplente a titular no es \"progreso\".",
	STR: "El mejor delantero centro: el nivel de nueve, por la parte de la temporada que jugó y con el equipo.",
	WNG: "El mejor extremo: el nivel de extremo, por la parte de la temporada que jugó y con el equipo.",
	N10: "El mejor mediapunta (el diez): el nivel de enganche, por la parte de la temporada que jugó y con el equipo.",
	MID: `El mejor del medio: pivotes y mediocentros, mitad y mitad como los del usuario (${ventajas("MID")}).`,
	FB: "El mejor lateral: el nivel de lateral, por la parte de la temporada que jugó y con el equipo.",
	CB: "El mejor central (#2 y #6), sin ventaja entre ellos.",
	// (LMVP, el mejor de la liguilla, hasta el 30/12/2026: el usuario, "Eliminaremos por completo el LMVP"; LMVP=si arma con él)
	LMVP: "El mejor de la liguilla (solo con LMVP=si, con las fórmulas de antes).",
	FMVP: "La figura de la final: el nivel de su puesto con los números de la serie (la diferencia de gol por partido en lugar de cada 100 posesiones), 45' por partido para sumar completo; × 1,5 el que ganó y × 0,5 el que perdió.",
	"TOTS-D": `Los 5 mejores de la defensa: el nivel de su puesto, con la ventaja que da en promedio 3 centrales y 2 laterales, como la regla del usuario desde 1962 (en un equipo de 5 no se pueden fijar puestos): ${ventajas("TOTS-D")}.`,
	"TOTS-M": `Los 5 mejores del medio: pivotes, mediocentros y enganches, como los del usuario de 1967-2026: ${ventajas("TOTS-M")}.`,
	"TOTS-A": `Los 5 mejores del ataque: extremos y delanteros, mitad y mitad como los del usuario: ${ventajas("TOTS-A")}.`,
	"All-Rookie": `Los 5 mejores novatos, con la fórmula de la revelación y la ventaja de los All-Rookie del usuario: ${ventajas("All-Rookie")}.`,
};
const nivelTexto = (m: { base: number; peso: [string, number][] }) =>
	`${String(m.base).replace(".", ",")} ${m.peso.map(([k, b]) => `${b >= 0 ? "+" : "−"} ${String(Math.abs(b)).replace(".", ",")} × ${k}`).join(" ")}`;
let t = `# Premios de la liga (gala desde cero, 30/12/2026 (4))\n\nGenerado desde \`tools/argentina/premios.ts\` (con 32 partidos por temporada, desde la v3.7.4). La gala de antes (pesos de ataque y defensa y factores por puesto del 29/12/2026): \`PREMIOS_FORMULAS=v3.11.9\` arma con ella. Las estadísticas son del motor (básquet por dentro) y por partido; "gp" = partidos, "min" = minutos por partido, "winp" = % de victorias del equipo, "pm100" = la diferencia de gol con él en cancha cada 100 posesiones. Ninguna fórmula usa las WS (ver \`analisis-premios.md\`).\n\n## Cómo se calculan\n\nTodos los premios salen de una sola medida: **el nivel de la temporada de cada jugador, en la escala del OVR**, con los números que en el motor distinguen a los buenos de cada puesto. Los pesos se aprendieron de las 54 temporadas de las dos ligas simuladas del usuario (2027-2039 y 2027-2067), solo con su signo lógico (lo bueno suma, las pérdidas restan), con \`tools/argentina/premios-calibracion/formulas-desde-cero/\`. Los números que terminan en 90 son cada 90 minutos (en la fórmula, \`X*90/max(min, 1)\`):\n\n${Object.entries(NIVEL).map(([p, m]) => `- ${NOMBRE_PUESTO[p]} (${p}): ${nivelTexto(m)}`).join("\n")}\n\nEl premio = participación × (nivel − ${PISO} + ventaja del puesto + equipo):\n\n- participación: los minutos de la temporada sobre un umbral, con tope 1, elevados a 1,5 (1450' con 32 partidos; en el motor los mejores juegan unos 60' por partido); los novatos, 1000'; el suplente, 670' y 15 partidos, elevados a 1,2;\n- ${PISO}: el nivel de un suplente de la liga (así el que jugó pocos minutos no gana por números de pocos minutos);\n- ventaja del puesto (puntos de OVR): la que hace que cada premio se reparta por puesto como los premios del usuario de 1967-2026;\n- equipo: ${EQUIPO} × (% de victorias − 0,5): el club que ganó el 75 % de los puntos le suma 5; los premios de novatos y el del suplente, ${EQUIPO_JUVENILES}; el MIP, nada.\n\n`;
for (const a of PREMIOS as any[]) {
	t += `## ${a.name} (${cortoVista(a.shortName)})\n\n${QUE[a.shortName]}\n\n`;
	const extra = [a.numTeams ? `equipo de 5` : "", a.rookie ? "solo novatos" : "", a.bench ? "solo suplentes" : "", a.mip ? "mejora contra el año anterior" : "", a.statRange === "playoffs" ? "solo playoffs" : a.statRange === -1 ? "la final" : a.statRange === -2 ? "las semifinales" : "", a.actAs ? `cuenta como ${a.actAs.toUpperCase()} para el juego` : ""].filter(Boolean);
	if (extra.length) t += `Condiciones: ${extra.join("; ")}.\n\n`;
	if (a.formulaByPos) {
		const grupos = new Map<string, string[]>();
		for (const [p, f] of Object.entries(a.formulaByPos)) grupos.set(f as string, [...(grupos.get(f as string) ?? []), p]);
		for (const [f, ps] of grupos) t += `- ${ps.join(", ")}: \`${f}\`${f.startsWith("-1000") ? " (no participan)" : ""}\n`;
		t += "\n";
	} else t += `\`${a.formula}\`\n\n`;
}
t += `## Comprobación de la gala nueva (30/12/2026 (4))

Con la cuenta del juego (la de \`premios-calibracion/formulas-desde-cero/gala.py\`, que con la gala de antes da los mismos ganadores que dio el juego en los 968 premios-año de las dos ligas simuladas del usuario):

| En las ligas simuladas: el ganador es el de más OVR de los que jugaron la mitad / está entre los 3 / entre los 10 | Gala de antes | Gala nueva |
|---|---|---|
| MVP | 37 % / 56 % / 81 % | 61 % / 74 % / 85 % |
| DPOY | 35 / 52 / 76 | 46 / 72 / 96 |
| CB | 28 / 63 / 83 | 41 / 80 / 93 |
| N10 | 52 / 74 / 98 | 63 / 85 / 98 |
| WNG | 43 / 72 / 96 | 50 / 81 / 98 |
| STR | 41 / 80 / 96 | 44 / 80 / 96 |
| FB | 63 / 74 / 96 | 57 / 80 / 96 |
| MID | 50 / 67 / 91 | 41 / 76 / 96 |
| Guante | 31 / 56 / 93 | 26 / 56 / 81 |
| ROY | 30 / 65 / 93 | 31 / 48 / 80 |

El MVP de un club de los tres primeros: 38 % antes, 61 % ahora (en la historia del usuario, el 82 %).

| En la historia del usuario (1931-1998): premios-año en que la fórmula da el mismo ganador que el usuario (\`premios-formula.ts\`) | Gala de antes | Gala nueva |
|---|---|---|
| MVP | 21 de 68 | 26 |
| DPOY | 4 | 11 |
| Guante | 14 | 34 |
| Botín de Oro | 52 | 56 |
| Playmaker | 60 | 68 |
| ROY | 33 | 36 |
| SUB | 31 | 30 |
| MIP | 19 | 18 |
| STR | 37 | 43 |
| WNG | 31 | 39 |
| N10 | 43 | 48 |
| MID | 15 | 26 |
| FB | 7 de 37 | 8 |
| CB | 10 | 18 |
| Todos los individuales | 377 de 920 | 461 |
| Equipos ideales (lugares) | 562 de 1360 | 635 |

Detalle, dudas y lo que queda abierto: \`data/argentina/premios/formulas-desde-cero-2026-12-30.md\`.

`;
// Lo que se agregó a mano al final (la comparación con una liga del usuario), se conserva
const destino = new URL("../../../data/argentina/premios.md", import.meta.url);
const COLA = "## Comprobación con la liga del usuario";
if (existsSync(destino)) {
	const antes = readFileSync(destino, "utf8");
	if (antes.includes(COLA)) t += antes.slice(antes.indexOf(COLA));
}
writeFileSync(destino, t);
console.log(t.length);
