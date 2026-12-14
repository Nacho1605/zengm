// Escudos por época (desde la v3.6.5; el usuario, 10/12/2026: "arma un
// artefacto express para cargar los escudos de cada club por períodos
// temporales"). Paso de armar-v2.sh, antes de trayectoria.ts. Uso:
//
//   node tools/argentina/escudos.ts ENTRADA.json SALIDA.json
//
// Lee data/argentina/escudos/escudos.json (lo escribe escudos-lista.ts) y a
// cada temporada guardada del club dentro del período le pone ese escudo
// (imgURL; imgURLSmall = el chico, o el mismo). El juego lo usa al mostrar
// esa temporada: tablas, historial del club, cara a cara, draft. Un período
// sin "hasta" cambia también el escudo de hoy del club (el de la temporada en
// curso y las que vengan). Las temporadas sin período quedan con el de hoy.
import { readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node escudos.ts ENTRADA.json SALIDA.json");
}
const L = JSON.parse(readFileSync(entrada, "utf8"));
const periodos: {
	abr: string;
	desde: number;
	hasta: number | null;
	link: string;
	chico: string | null;
}[] = JSON.parse(
	readFileSync(new URL("../../data/argentina/escudos/escudos.json", import.meta.url), "utf8"),
);

const porAbr = new Map(L.teams.map((t: any) => [t.abbrev, t]));
let temporadas = 0;
const sinTemporadas: string[] = [];
const hoy: string[] = [];
const clubes = new Set<string>();
for (const p of periodos) {
	const t: any = porAbr.get(p.abr);
	if (!t) {
		throw new Error(`escudos.json: no hay club ${p.abr}`);
	}
	const chico = p.chico || p.link;
	const fin = p.hasta ?? Number.POSITIVE_INFINITY;
	let n = 0;
	for (const s of t.seasons ?? []) {
		if (s.season >= p.desde && s.season <= fin) {
			s.imgURL = p.link;
			s.imgURLSmall = chico;
			n += 1;
		}
	}
	if (p.hasta === null) {
		t.imgURL = p.link;
		t.imgURLSmall = chico;
		hoy.push(p.abr);
	}
	temporadas += n;
	if (n) clubes.add(p.abr);
	else if (p.hasta !== null) sinTemporadas.push(`${p.abr} ${p.desde}-${p.hasta}`);
}
writeFileSync(salida, JSON.stringify(L));
console.log(
	`Escudos por época: ${periodos.length} períodos; ${temporadas} temporadas de ${clubes.size} clubes con el escudo de su época` +
		(hoy.length ? `; escudo de hoy cambiado: ${hoy.join(", ")}` : "") +
		(sinTemporadas.length
			? `; ${sinTemporadas.length} períodos sin temporadas en el archivo (quedan guardados): ${sinTemporadas.join(", ")}`
			: ""),
);
