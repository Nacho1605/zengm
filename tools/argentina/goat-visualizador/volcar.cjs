// Vuelca, para cada carrera, el valor de cada slider del visualizador (los 10 de fábrica y los propios a probar)
const { abrir } = require("./abrir.cjs");
const fs = require("fs");
(async () => {
	const [archivo, propiosArchivo, salida] = process.argv.slice(2);
	const propios = JSON.parse(fs.readFileSync(propiosArchivo, "utf8"));
	const { browser, page } = await abrir(archivo);
	const r = await page.evaluate((propios) => {
		const GF = window.GoatFormula, L = window.App.L;
		const rows = GF.rows(L);
		const ctx = GF.makeContext(L, rows);
		const nG = GF.GROUPS.length;
		const customs = propios.map((p) => GF.customOf(p.terms.map((e) => ({ expr: e, lower: false }))));
		const comps = [];
		for (let i = 0; i < nG + customs.length; i++) {
			const pc = new Array(nG + customs.length).fill(0); pc[i] = 100;
			const b = GF.build(ctx, pc, customs);
			comps.push({ id: i < nG ? GF.GROUPS[i].id : "c" + (i - nG), text: b.text, f: GF.parse(b.text) });
		}
		const p0 = L.data.players[0];
		const out = rows.map((row) => {
			const p = row.p;
			const rr = p.ratings && p.ratings.length ? p.ratings[p.ratings.length - 1] : {};
			return { pid: p.pid, n: (p.firstName || p.name || "") + (p.lastName ? " " + p.lastName : ""), pos: rr.pos || p.pos || "", fs: p.firstSeason, ls: p.lastSeason, st: p.status, el: row.eligible, gp: row.reg.tot.gp || 0, gs: row.reg.tot.gs || 0,
				v: comps.map((c) => { const x = c.f.run((n) => GF.varsOf(row, n)); return Number.isFinite(x) ? +x.toFixed(5) : 0; }) };
		});
		return { keys: Object.keys(p0).slice(0, 60), custom: ctx.custom, comps: comps.map((c) => ({ id: c.id, text: c.text })), cut: GF.cutoffs(L), rows: out };
	}, propios);
	fs.writeFileSync(salida, JSON.stringify(r));
	console.log("filas", r.rows.length, "| claves del jugador:", r.keys.join(","));
	console.log("premios propios:", JSON.stringify(r.custom));
	for (const c of r.comps) console.log(c.id, ":", c.text.slice(0, 400));
	await browser.close();
})();
