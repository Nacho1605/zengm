// La última temporada de la historia cargada en las tandas
// (data/argentina/historicos/ultima-temporada.json): un solo lugar para los
// cortes por año de las herramientas (31/12/2026).
import { readFileSync } from "node:fs";

export const ULTIMA_HISTORICA: number = JSON.parse(
	readFileSync(new URL("../../data/argentina/historicos/ultima-temporada.json", import.meta.url), "utf8"),
).ultima;
