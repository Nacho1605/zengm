// Control del convertidor de partidos (conversion/escala.ts) sobre los partidos de liga de 1932-1966: el
// ganador y los empates no cambian, la diferencia de puntos crece con la de goles y la época se ve.
// Uso: node tools/argentina/conversion/control-escala.ts
import { readdirSync, readFileSync } from "node:fs";
import { partidoEnPuntos } from "./escala.ts";
const dir = new URL("../../../data/argentina/partidos-historicos/", import.meta.url).pathname;
let n = 0, mal = 0, empates = 0, empOk = 0;
const porDif = new Map<number, number[]>(), porDec = new Map<number, number[]>();
for (const f of readdirSync(dir)) {
	const { temporada, partidos } = JSON.parse(readFileSync(dir + f, "utf8"));
	partidos.forEach((p: any, i: number) => {
		if (p.tipo !== "Liga" || p.estado !== "Jugado" || p.goles.includes(null)) return;
		const [gl, gv] = p.goles;
		const [a, b] = partidoEnPuntos(gl, gv, `${temporada}|${i}`);
		n++;
		if (Math.sign(a - b) !== Math.sign(gl - gv)) mal++;
		if (gl === gv) { empates++; if (a === b) empOk++; }
		const d = Math.min(Math.abs(gl - gv), 5);
		porDif.set(d, [...(porDif.get(d) ?? []), Math.abs(a - b)]);
		const dec = Math.floor(temporada / 10) * 10;
		porDec.set(dec, [...(porDec.get(dec) ?? []), a + b]);
	});
}
const media = (xs: number[]) => (xs.reduce((s, x) => s + x, 0) / xs.length).toFixed(1);
console.log(`partidos ${n}; ganador distinto del de la cancha: ${mal}; empates ${empates}, que quedan empate: ${empOk}`);
console.log("diferencia de goles → diferencia media de puntos:", [...porDif].sort((x, y) => x[0] - y[0]).map(([d, xs]) => `${d}${d === 5 ? "+" : ""}: ${media(xs)}`).join(", "));
console.log("década → puntos por partido (los dos equipos):", [...porDec].sort((x, y) => x[0] - y[0]).map(([d, xs]) => `${d}: ${media(xs)}`).join(", "));
