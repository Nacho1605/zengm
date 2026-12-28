// Sorteo del año de muerte de un retirado con la cuenta del juego
// (newPhaseDraft.ts: 0,0001165111 × e^(0,0761889274 × edad) por año), con
// semilla fija por jugador. Lo usan cierre.ts (los de 100 años o más sin año
// de muerte, desde el 28/12/2026) y retirados-web.ts (para marcarlos en la
// página como sorteados). El "?" de la página de retirados se sortea igual en
// retirados-lista.ts (una sola vuelta: si sobrevive, queda vivo).
import { azar } from "./ratings-futbol.ts";

export const probMuerte = (anio: number, nac: number) => 0.0001165111 * Math.exp(0.0761889274 * (anio - nac));

// Entre el año después del retiro y "hasta", con la condición de que muera en
// ese lapso (si sobrevive una vuelta, sigue con el mismo azar)
export const sortearMuerte = (nombre: string, nac: number, retiro: number, hasta: number) => {
	const r = azar(`${nombre}|${nac}|muerte`);
	for (let vuelta = 0; vuelta < 200; vuelta++) {
		for (let y = retiro + 1; y <= hasta; y++) {
			if (r() < probMuerte(y, nac)) {
				return y;
			}
		}
	}
	return null;
};

// Los que el cierre sortea: nacidos hasta 100 años antes de la temporada
export const nacidosHasta = (temporada: number) => temporada - 100;
