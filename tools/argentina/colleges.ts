// College con los nombres de equipos.csv (desde la v3.5.3; pedido del usuario
// del 05/12/2026: "corrigieras los College/Draft para que los nombres de los
// equipos sean iguales para todos, retirados y no retirados, siguiendo las
// normas de equipos.csv"). Uso (lo corre armar-v2.sh después de
// premios-a-mano.ts):
//
//   node tools/argentina/colleges.ts ENTRADA.json SALIDA.json
//
// El draft ya va por club (tid) y el juego muestra la abreviatura de ese
// club: no cambia. El College es texto libre y venía con muchas formas para el
// mismo club ("Gimnasia (LP)", "La Plata Wolves", "Club de Gimnasia y Esgrima
// La Plata"). A cada jugador:
// 1. si su College es un club del archivo (data/argentina/colleges.json,
//    "club", o el nombre de hoy de un equipo del archivo: "Núñez
//    Millionaires"), el nombre oficial de equipos.csv (columna "club");
// 2. si es un club de afuera de equipos.csv, una liga o un lugar con varias
//    formas ("texto"), la forma única;
// 3. si no tiene College y tiene club de draft, el nombre oficial de ese club
//    (norma de CLAUDE.md: "si el usuario no lo indica, el mismo club del
//    draft"). Sin club de draft (del exterior o sin draft), queda vacío.
//    Desde la v3.7.3.6, tampoco si el usuario lo dejó vacío a propósito en la
//    página de retirados ("college" vacío en historicos/desde-juego.json;
//    Hugo Osvaldo González, lista del 14/12/2026: "No hizo inferiores").
// Lo demás queda como está. No se tocan los planteles ni las tandas: se
// corrige al armar.
import { readFileSync, writeFileSync } from "node:fs";
import { nombresCompletos } from "./equipos-csv.ts";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node colleges.ts ENTRADA.json SALIDA.json");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const L = JSON.parse(readFileSync(entrada, "utf8"));
const mapa = JSON.parse(readFileSync(new URL("colleges.json", dir), "utf8")) as {
	club: Record<string, string>;
	texto: Record<string, string>;
};

const oficial = new Map<string, string>(Object.entries(nombresCompletos()));
const oficiales = new Set(oficial.values());
const abrevDe = new Map<number, string>(L.teams.map((t: any) => [t.tid, t.abbrev]));
const aClub = new Map<string, string>(Object.entries(mapa.club));
for (const t of L.teams) {
	aClub.set(`${t.region} ${t.name}`.trim(), t.abbrev);
}
for (const [texto, abrev] of aClub) {
	if (!oficial.has(abrev)) {
		throw new Error(`colleges.json: "${texto}" → ${abrev}, que no está en equipos.csv`);
	}
	if (oficiales.has(texto) && oficial.get(abrev) !== texto) {
		throw new Error(`colleges.json: "${texto}" ya es el nombre oficial de otro club`);
	}
}
for (const [texto, forma] of Object.entries(mapa.texto)) {
	if (aClub.has(texto) || oficiales.has(texto)) {
		throw new Error(`colleges.json: "${texto}" está en "club" y en "texto"`);
	}
	if (aClub.has(forma) || forma in mapa.texto) {
		throw new Error(`colleges.json: "${texto}" → "${forma}", que también se cambia`);
	}
}

// Retirados con el College vacío a propósito (por nombre; las claves con el
// año de nacimiento, "Nombre (1912)", por nombre y ese año)
const vaciosAProposito = new Set<string>();
for (const [clave, x] of Object.entries(
	JSON.parse(readFileSync(new URL("historicos/desde-juego.json", dir), "utf8")).jugadores,
) as [string, any][]) {
	if (x.college === "") {
		vaciosAProposito.add(clave);
	}
}
const vacioAProposito = (p: any) => {
	if (p.tid !== -3) {
		return false;
	}
	const nombre = [p.firstName, p.lastName].filter(Boolean).join(" ");
	return vaciosAProposito.has(nombre) || vaciosAProposito.has(`${nombre} (${p.born?.year})`);
};
let alClub = 0;
let aForma = 0;
let llenados = 0;
let vacios = 0;
const usados = new Set<string>();
for (const p of L.players) {
	const c: string = p.college ?? "";
	if (c === "" && vacioAProposito(p)) {
		vacios += 1;
	} else if (c === "") {
		const abrev = p.draft?.tid >= 0 ? abrevDe.get(p.draft.tid) : undefined;
		if (abrev) {
			const club = oficial.get(abrev);
			if (!club) {
				throw new Error(`${p.firstName} ${p.lastName}: su club de draft (${abrev}) no está en equipos.csv`);
			}
			p.college = club;
			llenados += 1;
		}
	} else if (aClub.has(c) && !oficiales.has(c)) {
		p.college = oficial.get(aClub.get(c)!);
		usados.add(c);
		alClub += 1;
	} else if (mapa.texto[c] !== undefined) {
		p.college = mapa.texto[c];
		usados.add(c);
		aForma += 1;
	}
}
const sinUso = [...Object.keys(mapa.club), ...Object.keys(mapa.texto)].filter((t) => !usados.has(t));
writeFileSync(salida, JSON.stringify(L));
console.log(
	`College: ${alClub} con el nombre oficial de su club (equipos.csv), ${aForma} de clubes de afuera con una sola forma, ${llenados} vacíos con el club de su draft, ${vacios} vacíos a propósito${sinUso.length ? `; sin uso en colleges.json: ${sinUso.length} (${sinUso.slice(0, 5).join("; ")}${sinUso.length > 5 ? "…" : ""})` : ""}`,
);
