// Sin "montaña rusa" con la regla del visualizador del usuario (desde el
// 14/12/2026). El usuario, con la tarjeta "Roller-coaster" de su visualizador
// (bbgm-league-explorer, js/views/development.js): "Habíamos quedado en que no
// debían haber 'roller-coasters' en el juego – hay diez... el número ideal
// sigue siendo cero".
//
// La regla del visualizador, tal cual: en la curva de OVR (una fila de ratings
// por temporada, hasta su última temporada con partidos), los saltos de 3
// puntos o más entre una temporada y la siguiente; si cambian de dirección
// (sube y después baja, o al revés) 4 veces o más, es una montaña rusa. Los
// saltos de 1 o 2 no cuentan ni cortan la cuenta.
//
// La corrección: el menor cambio posible que deja 3 cambios de dirección o
// menos (programación dinámica sobre la serie; cada temporada puede moverse
// hasta 6 puntos). Cuesta más mover una temporada con muchos partidos, una con
// premio y la mejor de la carrera; las que puso el usuario a mano no se mueven,
// y ninguna pasa su tope. A igual costo, la serie con saltos más chicos.

export const MAX_CAMBIOS = 3;
const SALTO = 3;

// Cambios de dirección como los cuenta el visualizador
export const cambiosDeDireccion = (ovrs: number[]): number => {
	const signos: number[] = [];
	for (let i = 1; i < ovrs.length; i++) {
		const d = ovrs[i]! - ovrs[i - 1]!;
		if (Math.abs(d) >= SALTO) {
			signos.push(Math.sign(d));
		}
	}
	let cambios = 0;
	for (let i = 1; i < signos.length; i++) {
		if (signos[i] !== signos[i - 1]) {
			cambios++;
		}
	}
	return cambios;
};

export type Temporada = { ovr: number; peso: number; fija?: boolean; tope?: number };

// La serie corregida (los mismos valores si ya está bien)
export const sinMontanaRusa = (serie: Temporada[], rango = 6): number[] => {
	const orig = serie.map((t) => t.ovr);
	if (cambiosDeDireccion(orig) <= MAX_CAMBIOS) {
		return orig;
	}
	const n = serie.length;
	const cands = serie.map((t) => {
		if (t.fija) {
			return [t.ovr];
		}
		const out: number[] = [];
		for (let v = t.ovr - rango; v <= t.ovr + rango; v++) {
			if (v >= 1 && (t.tope === undefined || v <= t.tope)) {
				out.push(v);
			}
		}
		return out.length ? out : [t.ovr];
	});
	// estado: valor, último signo (-1, 0, 1) y cambios hechos (0..MAX)
	type Nodo = { costo: number; previo: string | null; v: number };
	const clave = (v: number, s: number, c: number) => `${v}|${s}|${c}`;
	let capa = new Map<string, Nodo>();
	for (const v of cands[0]!) {
		capa.set(clave(v, 0, 0), { costo: serie[0]!.peso * Math.abs(v - orig[0]!), previo: null, v });
	}
	const capas: Map<string, Nodo>[] = [capa];
	for (let i = 1; i < n; i++) {
		const nueva = new Map<string, Nodo>();
		for (const [k, nodo] of capa) {
			const [, sTxt, cTxt] = k.split("|");
			const s = Number(sTxt);
			const c = Number(cTxt);
			for (const v of cands[i]!) {
				const d = v - nodo.v;
				let s2 = s;
				let c2 = c;
				if (Math.abs(d) >= SALTO) {
					const t = Math.sign(d);
					if (s !== 0 && t !== s) {
						c2++;
					}
					s2 = t;
				}
				if (c2 > MAX_CAMBIOS) {
					continue;
				}
				const costo = nodo.costo + serie[i]!.peso * Math.abs(v - orig[i]!) + 0.001 * Math.abs(d);
				const k2 = clave(v, s2, c2);
				const ya = nueva.get(k2);
				if (!ya || costo < ya.costo - 1e-9) {
					nueva.set(k2, { costo, previo: k, v });
				}
			}
		}
		capas.push(nueva);
		capa = nueva;
	}
	let mejor: string | null = null;
	for (const [k, nodo] of capa) {
		if (mejor === null || nodo.costo < capa.get(mejor)!.costo - 1e-9) {
			mejor = k;
		}
	}
	if (mejor === null) {
		if (rango >= 20) {
			throw new Error("sin montaña rusa: no hay serie posible");
		}
		return sinMontanaRusa(serie, rango + 4);
	}
	const res: number[] = new Array(n);
	let k: string | null = mejor;
	for (let i = n - 1; i >= 0; i--) {
		const nodo: Nodo = capas[i]!.get(k!)!;
		res[i] = nodo.v;
		k = nodo.previo;
	}
	return res;
};
