// Personalidad de los jugadores: los rasgos de ánimo del juego (F fama, L
// lealtad, $ plata, W ganar; moodComponents.ts).
//
// Desde el 29/12/2026, menos Fama. El usuario: "bajá la proporción de 'F'
// (Fama) en los arquetipos". Pasa en la segunda revisión general, que mostró
// cuánto pesa F: con F, el tamaño de mercado del club, el bombo y los minutos
// pesan 2,5 veces en el ánimo del jugador. El tamaño de mercado es la población
// de la ciudad (el usuario lo dejó así), así que un jugador con F quería ir a un
// club porteño y no a Racing, Independiente o los del interior. Tenían F el 50 %
// de los activos (la regla de los planteles: F, $ o W, y la mitad de las veces
// un segundo; L solo los leales), el 42 % de los libres y el 38 % de los
// juveniles (el juego sortea uno de los cuatro).
//
// Regla: cada jugador con F la conserva con probabilidad 1/2, con un sorteo
// fijo por jugador. Si F era su único rasgo, queda con otro de los que se
// sortean para él. Los demás rasgos no cambian.
// - Activos: cargar-plantel.ts, con el azar de cada jugador del plantel, que
//   sigue a la "semilla" si se corrigió el nombre. El sorteo nuevo va después
//   de los de antes, así sus otros rasgos quedan iguales.
// - Libres y juveniles (los de la base y los generados): cierre.ts, sembrado
//   por nombre, nacimiento y draft. A los que no tenían ninguno (los 44
//   juveniles reales y un libre), el juego les sorteaba uno distinto en cada
//   importación; ahora llevan uno fijo, sorteado como en el juego
//   (genMoodTraits.ts) y con la misma regla.
// - Retirados: sin cambios. Los rasgos no les hacen nada y muchos los anotó el
//   usuario en la página de retirados.
import { azar } from "./ratings-futbol.ts";

export const RASGOS = ["F", "L", "$", "W"] as const;

// Probabilidad de que un jugador con F la conserve
export const QUEDA_FAMA = 0.5;

// Marca de cargar-plantel.ts para que cierre.ts no los vuelva a sortear (los
// de ALD y ERC pasan a la agencia libre); cierre.ts la borra
export const MARCA = "_personalidad";

const elegir = <T>(xs: readonly T[], rand: () => number) => xs[Math.floor(rand() * xs.length)]!;

// Menos Fama, con el azar ya sembrado del jugador. "reemplazos": los rasgos que
// se le pueden sortear si F era el único
export const menosFama = (rasgos: string[], rand: () => number, reemplazos: readonly string[]) => {
	if (!rasgos.includes("F") || rand() < QUEDA_FAMA) {
		return rasgos;
	}
	const otros = rasgos.filter((x) => x !== "F");
	if (otros.length === 0) {
		otros.push(elegir(reemplazos.filter((x) => x !== "F"), rand));
	}
	return otros.sort();
};

// Como el juego (genMoodTraits.ts): uno de los cuatro y, la mitad de las
// veces, un segundo distinto
export const sortearComoElJuego = (rand: () => number) => {
	const rasgos: string[] = [elegir(RASGOS, rand)];
	if (rand() < 0.5) {
		rasgos.push(elegir(RASGOS.filter((x) => x !== rasgos[0]), rand));
	}
	return rasgos.sort();
};

// Libres y juveniles (cierre.ts): semilla por nombre, nacimiento y draft
export const personalidadLibreOJuvenil = (p: any) => {
	const rand = azar(`personalidad ${p.firstName} ${p.lastName} ${p.born?.year} ${p.draft?.year}`);
	const antes: string[] = [...(p.moodTraits ?? [])];
	const base = antes.length > 0 ? antes : sortearComoElJuego(rand);
	return { antes, despues: menosFama(base, rand, RASGOS) };
};
