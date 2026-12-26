// Camadas de draft futuras (2056-2076, pedido del usuario del 30/11/2026), en
// dos pasos de armar-v2.sh:
//
//   node tools/argentina/camadas-futuras.ts agregar ENTRADA.json PROSPECTOS.json SALIDA.json
//   node tools/argentina/camadas-futuras.ts pid ENTRADA.json SALIDA.json
//
// "agregar" (antes de cargar-plantel.ts): suma los prospectos de
// data/argentina/prospectos-2056-2076.json, hechos con el mismo generador que
// los de 2026-2055 (src/worker/core/player/generarDrafts.tool.test.ts, con la
// v2.0 como meta de nivel: 70 por camada). Van como prospectos generados, así
// cargar-plantel.ts les aplica lo mismo que a los de 2026-2055: altura con la
// regla de tres, nivel base y forma vigente, escala nueva, la suba del draft
// (+12) y el techo. Van sin pid: así los jugadores que crea cargar-plantel.ts
// conservan los suyos (el pid nuevo sale del más alto del archivo).
//
// "pid" (al final): les da pid a los que no tienen (el juego descarta al
// importar a los jugadores sin pid), después de todos los demás.

import { readFileSync, writeFileSync } from "node:fs";

const [modo, ...args] = process.argv.slice(2);

if (modo === "agregar") {
	const [entrada, prospectos, salida] = args;
	if (!entrada || !prospectos || !salida) {
		throw new Error("Uso: camadas-futuras.ts agregar ENTRADA.json PROSPECTOS.json SALIDA.json");
	}
	const league = JSON.parse(readFileSync(entrada, "utf8"));
	const nuevos = JSON.parse(readFileSync(prospectos, "utf8"));
	const anios = new Set(nuevos.map((p: any) => p.draft.year));
	const yaEstan = league.players.filter((p: any) => p.tid === -2 && anios.has(p.draft.year));
	if (yaEstan.length > 0) {
		throw new Error(`Ya hay ${yaEstan.length} prospectos de esos años en el archivo`);
	}
	for (const p of nuevos) {
		if (p.tid !== -2 || "pid" in p) {
			throw new Error(`${p.firstName} ${p.lastName}: tiene que ser prospecto y sin pid`);
		}
		league.players.push(p);
	}
	const orden = [...anios].sort();
	console.log(`Camadas ${orden[0]}-${orden.at(-1)}: ${nuevos.length} prospectos agregados`);
	writeFileSync(salida, JSON.stringify(league));
} else if (modo === "pid") {
	const [entrada, salida] = args;
	if (!entrada || !salida) {
		throw new Error("Uso: camadas-futuras.ts pid ENTRADA.json SALIDA.json");
	}
	const league = JSON.parse(readFileSync(entrada, "utf8"));
	let pid =
		Math.max(
			...league.players.map((p: any) => p.pid).filter((x: unknown) => typeof x === "number"),
		) + 1;
	let n = 0;
	let saltados = 0;
	for (const p of league.players) {
		// Huecos de los históricos que se juntaron (historicos.ts, desde el
		// 10/12/2026): así el pid de los demás no cambia
		// (los de "pid al final" saltean el suyo en la segunda vuelta: desde el
		// 26/12/2026, los de 1998 de la tanda 6 que se juntaron con otro)
		if (p._saltarPid && !p._pidAlFinal) {
			pid += p._saltarPid;
			saltados += p._saltarPid;
			delete p._saltarPid;
		}
		if (typeof p.pid !== "number" && !p._pidAlFinal) {
			p.pid = pid;
			pid += 1;
			n += 1;
		}
	}
	// Los de los planteles con "pidAlFinal" (desde el 24/12/2026: GOD y MAD),
	// después de todos; y después de ellos (están más abajo en el archivo), los
	// nuevos de El Gráfico desde el 25/12/2026 (historicos.ts, 1998)
	let alFinal = 0;
	for (const p of league.players) {
		if (p._pidAlFinal) {
			if (p._saltarPid) {
				pid += p._saltarPid;
				saltados += p._saltarPid;
				delete p._saltarPid;
			}
			p.pid = pid;
			pid += 1;
			alFinal += 1;
			delete p._pidAlFinal;
		}
	}
	if (alFinal) console.log(`pid al final: ${alFinal} jugadores de los planteles con "pidAlFinal"`);
	console.log(`pid asignado a ${n} prospectos de las camadas futuras (y a los históricos); ${saltados} pid salteados (huecos de los que se juntaron)`);
	// Parientes entre históricos (desde la v3.5.18): historicos.ts los vincula
	// antes de que tengan pid; acá se completa, por el nombre y el nacimiento
	// ("_nac", que se borra)
	for (const p of league.players) {
		for (const r of p.relatives ?? []) {
			if (typeof r.pid !== "number") {
				const ps = r._id
					? league.players.filter((x: any) => x._idPariente === r._id)
					: league.players.filter(
							(x: any) => x.tid === -3 && [x.firstName, x.lastName].filter(Boolean).join(" ") === r.name && (r._nac === undefined || x.born.year === r._nac),
						);
				if (ps.length !== 1) {
					throw new Error(`Pariente de ${p.firstName} ${p.lastName}: ${r.name} (${r._nac}): ${ps.length} retirados con ese nombre`);
				}
				r.pid = ps[0].pid;
				delete r._nac;
				delete r._id;
				console.log(`Pariente con pid: ${p.firstName} ${p.lastName} → ${r.name} (pid ${r.pid})`);
			}
		}
	}
	for (const p of league.players) {
		delete p._idPariente;
	}
	writeFileSync(salida, JSON.stringify(league));
} else {
	throw new Error("Modo: agregar o pid");
}
