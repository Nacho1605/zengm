// Extrae filas jugador-temporada (temporada regular, clubes sumados) con todo lo
// que pueden usar las fórmulas de premios, el OVR y los premios del juego.
// Uso: node extraer.mjs LIGA.json SALIDA.json DESDE HASTA
import { readFileSync, writeFileSync } from "node:fs";
const [entrada, salida, desde, hasta] = process.argv.slice(2);
const D = Number(desde), H = Number(hasta);
const L = JSON.parse(readFileSync(entrada, "utf8"));
const ts = new Map();
for (const t of L.teams) for (const s of t.seasons ?? []) ts.set(`${t.tid}|${s.season}`, { cid: s.cid ?? t.cid, did: s.did ?? t.did, won: s.won, lost: s.lost, tied: s.tied ?? 0, playoffRoundsWon: s.playoffRoundsWon, abbrev: s.abbrev ?? t.abbrev });
const ab = new Map(L.teams.map((t) => [t.tid, t.abbrev]));
const SUMA = ["gp", "gs", "min", "pts", "ast", "tov", "stl", "blk", "drb", "orb", "fg", "fga", "ft", "fta", "tp", "tpa", "pf", "pm", "ba", "ewa", "vorp", "dws", "ows"];
const POND = ["per", "obpm", "dbpm", "astp", "blkp", "drbp", "orbp", "stlp", "trbp", "usgp", "drtg", "ortg", "pm100", "onOff100"];
const out = [];
for (const p of L.players) {
	const primera = Math.min(...(p.stats ?? []).filter((s) => s.gp > 0).map((s) => s.season), 9999);
	const rat = new Map((p.ratings ?? []).map((r) => [r.season, r]));
	const porT = new Map();
	for (const s of p.stats ?? []) {
		if (s.playoffs || s.season < D || s.season > H || !(s.gp > 0)) continue;
		(porT.get(s.season) ?? porT.set(s.season, []).get(s.season)).push(s);
	}
	for (const [season, rows] of porT) {
		const r = rat.get(season);
		const f = { pid: p.pid, n: `${p.firstName} ${p.lastName}`.trim(), season, born: p.born?.year, draft: p.draft?.year ?? null, ronda: p.draft?.round ?? null, primera, pos: r?.pos ?? p.pos, ovr: r?.ovr ?? null };
		for (const k of SUMA) f[k] = rows.reduce((a, x) => a + (x[k] ?? 0), 0);
		for (const k of POND) f[k] = f.min > 0 ? rows.reduce((a, x) => a + (x[k] ?? 0) * (x.min ?? 0), 0) / f.min : 0;
		// club de más partidos (como premios-lugares.ts) y el último (como el juego, para winp)
		const mas = [...rows].sort((a, b) => b.gp - a.gp)[0];
		const ult = rows.at(-1);
		f.tid = mas.tid; f.ab = ab.get(mas.tid); f.tidUlt = ult.tid;
		const t = ts.get(`${ult.tid}|${season}`);
		f.cid = ts.get(`${mas.tid}|${season}`)?.cid ?? null;
		if (t) { const g = t.won + t.lost + t.tied; f.winp = g ? (t.won + 0.5 * t.tied) / g : 0.5; f.teamGp = g; f.rondas = t.playoffRoundsWon; }
		f.clubes = rows.length;
		f.premios = (p.awards ?? []).filter((a) => a.season === season).map((a) => [a.shortName ?? a.type, a.rank ?? 1, a.group?.cid ?? null]);
		out.push(f);
	}
}
writeFileSync(salida, JSON.stringify(out));
console.log(`${out.length} filas ${D}-${H}`);
