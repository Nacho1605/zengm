// Salón de la Fama propio (desde la v3.5.17; el usuario, 07/12/2026: "Borrar
// el Hall of Fame de todos los jugadores que lo tienen en el archivo... armar
// tu propio Hall of Fame con los jugadores que tenemos cargados en el
// archivo"). Borra el que traía la base (hof y el premio "Inducted into the
// Hall of Fame"; la lista de los 32 quedó en
// data/argentina/salon-de-la-fama/salon-de-la-base-2023.md) y pone a los de
// data/argentina/salon-de-la-fama/miembros.json (los elige
// salon-de-la-fama.py), con la temporada de su inducción. Busca entre los
// retirados por el pid (desde la v3.6.10, si el nombre o el nacimiento
// coinciden: así no se pierde al que el usuario le corrige uno de los dos en
// el juego) o, si no, por nombre y año de nacimiento.
//
// Uso: node tools/argentina/salon-de-la-fama.ts ENTRADA.json SALIDA.json
// SALON=base arma con el de la base (como la v3.5.16)
import { readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node salon-de-la-fama.ts ENTRADA.json SALIDA.json");
}
const L = JSON.parse(readFileSync(entrada, "utf8"));
const TIPO = "Inducted into the Hall of Fame";

if (process.env.SALON === "base") {
	console.log("Salón de la Fama: el de la base (SALON=base)");
	writeFileSync(salida, JSON.stringify(L));
	process.exit(0);
}

const { miembros } = JSON.parse(
	readFileSync(new URL("../../data/argentina/salon-de-la-fama/miembros.json", import.meta.url), "utf8"),
);

let borrados = 0;
const porClave = new Map<string, any[]>();
const porPid = new Map<number, any>();
for (const p of L.players) {
	if (p.hof || (p.awards ?? []).some((a: any) => a.type === TIPO)) {
		borrados += 1;
	}
	delete p.hof;
	if (p.awards) {
		p.awards = p.awards.filter((a: any) => a.type !== TIPO);
	}
	if (p.tid === -3) {
		const clave = `${`${p.firstName} ${p.lastName}`.trim()} (${p.born.year})`;
		porClave.set(clave, [...(porClave.get(clave) ?? []), p]);
		porPid.set(p.pid, p);
	}
}

const errores: string[] = [];
const porPuerta = new Map<string, number>();
for (const m of miembros) {
	const clave = `${m.nombre} (${m.nacimiento})`;
	const porSuPid = m.pid === undefined ? undefined : porPid.get(m.pid);
	const ps =
		porSuPid &&
		(`${porSuPid.firstName} ${porSuPid.lastName}`.trim() === m.nombre || porSuPid.born.year === m.nacimiento)
			? [porSuPid]
			: (porClave.get(clave) ?? []);
	if (ps.length !== 1) {
		errores.push(`${clave}: ${ps.length === 0 ? "no está entre los retirados" : `hay ${ps.length}`}`);
		continue;
	}
	const p = ps[0];
	p.hof = 1;
	p.awards = [...(p.awards ?? []), { season: m.induccion, type: TIPO }];
	porPuerta.set(m.puerta, (porPuerta.get(m.puerta) ?? 0) + 1);
}
// En pausa desde la v3.5.19 (el usuario, 07/12/2026: "vamos a poner en pausa
// la actualización constante del Salón de la Fama para que no de más
// errores"): el que no se encuentra (cambió su nombre o su nacimiento) queda
// afuera con un aviso, sin frenar el armado
if (errores.length > 0) {
	console.log(`Salón de la Fama, aviso (${errores.length} sin encontrar, quedan afuera):\n${errores.join("\n")}`);
}
console.log(
	`Salón de la Fama: ${borrados} borrados (los de la base); ${miembros.length} miembros propios (${[...porPuerta].map(([k, v]) => `${k} ${v}`).join(", ")})`,
);
writeFileSync(salida, JSON.stringify(L));
