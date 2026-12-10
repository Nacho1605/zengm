// Datos de la página de escudos por época (desde el 10/12/2026; el usuario:
// "arma un artefacto express para cargar los escudos de cada club por
// períodos temporales. (Ej. Boca 1931-1939, River Plate 1981-1985, etc.)").
// Escribe data/argentina/escudos/clubes.json, que la página lee. Uso:
//
//   node tools/argentina/escudos-web.ts ARCHIVO.json [VERSION]
//
// De cada club del archivo: tid, abreviatura, nombre oficial y ciudad (de
// equipos.csv), colores, escudo de hoy (grande y chico) y las temporadas que
// tiene en el archivo (las que el juego muestra con su escudo de ese año).
// Lo ya aplicado (escudos/escudos.json, cuando exista) va en "aplicados": la
// página lo borra solo de lo que anotó el usuario.
import { existsSync, readFileSync, writeFileSync } from "node:fs";

const [archivo, versionArg] = process.argv.slice(2);
if (!archivo) {
	throw new Error("Uso: node escudos-web.ts ARCHIVO.json [VERSION]");
}
const dir = new URL("../../data/argentina/", import.meta.url);
const L = JSON.parse(readFileSync(archivo, "utf8"));
const version =
	versionArg ?? (archivo.match(/v\.([\d.]+)_futbol/) ?? [])[1] ?? "";

// equipos.csv: campos entre comillas con comas adentro
const filasCsv = (texto: string) => {
	const filas: string[][] = [];
	for (const linea of texto.split(/\r?\n/)) {
		if (!linea.trim()) continue;
		const campos: string[] = [];
		let actual = "";
		let comillas = false;
		for (let i = 0; i < linea.length; i++) {
			const c = linea[i];
			if (comillas) {
				if (c === '"' && linea[i + 1] === '"') {
					actual += '"';
					i++;
				} else if (c === '"') comillas = false;
				else actual += c;
			} else if (c === '"') comillas = true;
			else if (c === ",") {
				campos.push(actual);
				actual = "";
			} else actual += c;
		}
		campos.push(actual);
		filas.push(campos);
	}
	return filas;
};
const [cab, ...resto] = filasCsv(readFileSync(new URL("equipos.csv", dir), "utf8"));
const csv = new Map(
	resto.map((f) => {
		const o = Object.fromEntries(cab.map((k, i) => [k, f[i] ?? ""]));
		return [Number(o.tid), o];
	}),
);

const clubes = L.teams.map((t: any) => {
	const c = csv.get(t.tid) ?? {};
	const temporadas = [
		...new Set<number>((t.seasons ?? []).map((s: any) => s.season)),
	].sort((a, b) => a - b);
	return {
		tid: t.tid,
		abr: t.abbrev,
		club: c.club || `${t.region} ${t.name}`,
		ciudad: c.ciudad || t.region,
		activo: !t.disabled,
		colores: t.colors,
		logo: t.imgURL ?? "",
		logoChico: t.imgURLSmall && t.imgURLSmall !== t.imgURL ? t.imgURLSmall : "",
		temporadas,
	};
});

const rutaAplicados = new URL("escudos/escudos.json", dir);
const aplicados = existsSync(rutaAplicados)
	? JSON.parse(readFileSync(rutaAplicados, "utf8"))
	: [];

writeFileSync(
	new URL("escudos/clubes.json", dir),
	`${JSON.stringify({ version: version ? `v${version}` : "", clubes, aplicados })}\n`,
);
const conTemporadas = clubes.filter((c: any) => c.temporadas.length).length;
const total = clubes.reduce((s: number, c: any) => s + c.temporadas.length, 0);
console.log(
	`Escudos: ${clubes.length} clubes (${conTemporadas} con temporadas en el archivo, ${total} temporadas); ${aplicados.length} períodos aplicados`,
);
