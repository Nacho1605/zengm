// Escala abierta (desde la v2.34.0; propuesta y valores aceptados por el
// usuario el 01/12/2026: `escala-y-economia-propuesta-2026-12-01.md` y
// `escala-abierta-valores-2026-12-01.md`).
//
// Curva sobre la escala anterior (la de 20 a 80):
// - de 50 a 80 se estira ×7/6 (≈1,17), anclada en 82: 80 → 82, 70 → 70,33;
// - de 20 a 50 baja 3 puntos: 50 → 47, 20 → 17 (el piso nuevo, solo para los
//   que estaban en 20 a 22).
// Los planteles y la lista de libres ya están guardados en la escala nueva (se
// reescribieron una vez, con los valores que fijó el usuario encima de la
// curva). Este módulo la aplica a los libres de 2023 que todavía no se
// revisaron y deshace la curva para calcular los sueldos con el OVR de antes
// (la economía de los sueldos iniciales no cambia).
//
// Los que caen justo en la mitad (53, 59, 65, 71 y 77 → x,5) se repartieron a
// criterio en los planteles; a los libres de 2023 les toca la mitad de abajo.

// OVR en la escala nueva para un OVR de la escala anterior. "mitad": qué hacer
// con los que caen justo en x,5 ("abajo" por defecto)
export const aEscalaAbierta = (viejo: number, mitad: "arriba" | "abajo" = "abajo") => {
	if (viejo < 50) {
		return viejo - 3;
	}
	// 47 + 7·(viejo − 50)/6, con aritmética entera
	const n = 6 * 47 + 7 * (viejo - 50);
	const entero = Math.floor(n / 6);
	const resto = n - 6 * entero;
	if (resto * 2 === 6) {
		return mitad === "arriba" ? entero + 1 : entero;
	}
	return resto * 2 > 6 ? entero + 1 : entero;
};

// OVR de la escala anterior para un OVR de la escala nueva (deshace la curva;
// da el entero de antes para todos los que siguen la curva, también los
// repartidos en x,5)
export const deEscalaAbierta = (nuevo: number) =>
	nuevo >= 47 ? Math.round(50 + ((nuevo - 47) * 6) / 7) : nuevo + 3;
