// Jugadores en pausa (desde el 11/12/2026; el usuario: "No los pases a la
// misma escala; es más, borralos. (Guardándolos en alguna parte del
// repositorio para luego volver sobre ellos)"): saca del archivo a los de
// data/argentina/retirados/en-pausa.json (las 30 leyendas de la base que
// jugaron después de los anuarios y los 12 retirados de la planilla de
// libres). La copia completa de cada uno, como estaba en la v3.6.9, queda en
// data/argentina/retirados/en-pausa-2026-12-11.json.
//
// - Va después de los pid y de los premios: los demás conservan su pid (la
//   página de retirados sigue a cada uno por su pid).
// - Frena si un pid de la lista no es el jugador anotado (nombre y
//   nacimiento) o no está retirado.
// - Saca los parientes que los nombraban (en los demás jugadores).
// - Números retirados: el de la lista manda ("ahora": el pid que lo hereda;
//   sin "ahora", queda retirado con el nombre en el texto y sin el jugador).
//   Frena si un número retirado de ellos no está en la lista. Si el de antes
//   volvió ("siVuelve": "los dos", desde el 19/12/2026), queda para los dos.
// - Al final, frena si queda algún pid de ellos en el archivo.
//
// Uso (lo corre armar-v2.sh): node tools/argentina/en-pausa.ts ENTRADA.json SALIDA.json
import { readFileSync, writeFileSync } from "node:fs";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
	throw new Error("Uso: node en-pausa.ts ENTRADA.json SALIDA.json");
}
const L = JSON.parse(readFileSync(entrada, "utf8"));
const cfg = JSON.parse(readFileSync(new URL("../../data/argentina/retirados/en-pausa.json", import.meta.url), "utf8"));

const nombreDe = (p: any) => [p.firstName, p.lastName].filter(Boolean).join(" ");
const errores: string[] = [];
const porPid = new Map<number, any>(L.players.map((p: any) => [p.pid, p]));
const fuera = new Set<number>();
for (const j of cfg.jugadores) {
	const p = porPid.get(j.pid);
	if (!p) {
		errores.push(`pid ${j.pid} (${j.nombre}): no está en el archivo`);
		continue;
	}
	if (nombreDe(p) !== j.nombre || p.born?.year !== j.nacimiento) {
		errores.push(`pid ${j.pid}: es ${nombreDe(p)} (${p.born?.year}), no ${j.nombre} (${j.nacimiento})`);
		continue;
	}
	if (p.tid !== -3) {
		errores.push(`${j.nombre}: no está retirado (tid ${p.tid})`);
		continue;
	}
	fuera.add(j.pid);
}

L.players = L.players.filter((p: any) => !fuera.has(p.pid));

// Parientes que los nombraban
const parientes: string[] = [];
for (const p of L.players) {
	const antes = p.relatives ?? [];
	const quedan = antes.filter((r: any) => !fuera.has(r.pid));
	for (const r of antes.filter((r: any) => fuera.has(r.pid))) {
		parientes.push(`${nombreDe(p)} (${r.type} de ${r.name})`);
	}
	if (quedan.length !== antes.length) {
		p.relatives = quedan;
	}
}

// Números retirados
const numeros: string[] = [];
for (const t of L.teams) {
	for (const r of t.retiredJerseyNumbers ?? []) {
		if (r.pid === undefined || !fuera.has(r.pid)) {
			continue;
		}
		const c = cfg.numerosRetirados.find((x: any) => x.equipo === t.abbrev && x.numero === r.number && x.antes === r.pid);
		if (!c) {
			errores.push(`${t.abbrev} #${r.number}: retirado para el pid ${r.pid}, en pausa, y no está en "numerosRetirados"`);
			continue;
		}
		if (c.ahora != null) {
			const heredero = porPid.get(c.ahora);
			if (!heredero || fuera.has(c.ahora)) {
				errores.push(`${t.abbrev} #${r.number}: el pid ${c.ahora} no está en el archivo`);
				continue;
			}
			r.pid = c.ahora;
			if (c.seasonTeamInfo != null) {
				r.seasonTeamInfo = c.seasonTeamInfo;
			}
			numeros.push(`${t.abbrev} #${r.number}: de ${c.antes} a ${nombreDe(heredero)}`);
		} else {
			delete r.pid;
			r.text = c.texto;
			numeros.push(`${t.abbrev} #${r.number}: sigue retirado, "${c.texto}" sin el jugador`);
		}
	}
}

// Los que volvieron ("volvieron" en la lista; desde el 19/12/2026): con
// "siVuelve": "los dos", el número queda retirado también para el heredero,
// en otra fila (EST #11: Juan Sebastián, la fila de la base, y Juan Ramón)
for (const c of cfg.numerosRetirados) {
	if (c.siVuelve !== "los dos" || fuera.has(c.antes)) {
		continue;
	}
	const t = L.teams.find((x: any) => x.abbrev === c.equipo);
	const filas = t?.retiredJerseyNumbers ?? [];
	const base = filas.find((r: any) => r.number === c.numero && r.pid === c.antes);
	if (!base || !porPid.has(c.ahora)) {
		errores.push(`${c.equipo} #${c.numero}: falta la fila del pid ${c.antes} o el pid ${c.ahora}`);
		continue;
	}
	if (!filas.some((r: any) => r.number === c.numero && r.pid === c.ahora)) {
		filas.push({ number: c.numero, seasonRetired: base.seasonRetired, seasonTeamInfo: c.seasonTeamInfo ?? base.seasonTeamInfo, pid: c.ahora, text: "", score: 0 });
		numeros.push(`${c.equipo} #${c.numero}: retirado para ${nombreDe(porPid.get(c.antes))} y ${nombreDe(porPid.get(c.ahora))}`);
	}
}

// Ningún pid de ellos en el resto del archivo
const quedan: string[] = [];
const busca = (x: any, ruta: string) => {
	if (Array.isArray(x)) {
		for (const v of x) {
			busca(v, ruta);
		}
	} else if (x && typeof x === "object") {
		for (const [k, v] of Object.entries(x)) {
			if (k === "pid" && typeof v === "number" && fuera.has(v)) {
				quedan.push(`${ruta} (pid ${v})`);
			}
			busca(v, `${ruta}.${k}`);
		}
	}
};
for (const [k, v] of Object.entries(L)) {
	busca(v, k);
}
if (quedan.length > 0) {
	errores.push(`quedan pid de los que salen: ${quedan.slice(0, 10).join("; ")}${quedan.length > 10 ? ` y ${quedan.length - 10} más` : ""}`);
}
if (errores.length > 0) {
	throw new Error(`En pausa, ${errores.length} problemas:\n${errores.join("\n")}`);
}
writeFileSync(salida, JSON.stringify(L));
console.log(`En pausa: salen ${fuera.size} jugadores (retirados/en-pausa.json); parientes sacados: ${parientes.length}; números retirados: ${numeros.length}`);
for (const x of [...parientes, ...numeros]) {
	console.log(`  ${x}`);
}
