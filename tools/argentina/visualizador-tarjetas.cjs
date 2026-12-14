// Revisión de las tarjetas de premios del visualizador del usuario (bbgm-league-explorer;
// el usuario, 14/12/2026: "Revisá las tarjetas del visualizador con la nueva versión").
// Abre la página real en Chromium sin pantalla, carga el archivo (.json o .json.gz) y, con las
// funciones del propio visualizador (AwardScore.race y AwardScore.robbed, como
// js/views/cardgame-programs.js), lista las tarjetas "Photo finish" y "Robbed", todas las
// carreras y los casos fuertes de la lista "Most robbed" de la página de premios. No toca el archivo.
//
//   node tools/argentina/visualizador-tarjetas.cjs ARCHIVO.json.gz SALIDA.json
//
// (red: icamcmusic-ship-it.github.io; Playwright ya instalado en la sesión)
const { chromium } = require('playwright');
const fs = require('fs');
const [archivo, salida] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const errores = [];
  page.on('pageerror', (e) => errores.push(String(e)));
  await page.goto('https://icamcmusic-ship-it.github.io/bbgm-league-explorer/', { waitUntil: 'load', timeout: 120000 });
  await page.waitForSelector('#league-file', { state: 'attached', timeout: 120000 });
  await page.setInputFiles('#league-file', archivo);
  const t0 = Date.now();
  await page.waitForFunction(() => window.App && App.currentData && App.currentData() && App.currentData().players, null, { timeout: 900000, polling: 2000 });
  console.log('cargado en', Math.round((Date.now() - t0) / 1000), 's');
  const res = await page.evaluate(async () => {
    const data = App.currentData();
    const L = LeagueModel.index(data);
    const AS = AwardScore, AK = AwardKit;
    const defs = AK.customDefs(L).map((d) => ({ key: d.key, name: d.name, kind: d.kind, role: d.role, ok: !!(d.formula && AS.check(d.formula).ok) }));
    const own = AK.customDefs(L).filter((d) => d.kind === 'player' && d.role === 'custom' && d.formula && AS.check(d.formula).ok).map((d) => d.key);
    const shorts = ['MVP', 'DPOY'].concat(own);
    const from = window.Cards && Cards.poolFrom ? Cards.poolFrom(L) : -Infinity;
    const nombre = (pid) => { const p = L.player(pid); return p ? p.name : String(pid); };
    const aws = (data.awards || []).filter((a) => a.season >= from);
    const carreras = [], tarjetas = [];
    for (const short of shorts) {
      for (const a of aws) {
        let r = null;
        try { r = AS.race(L, a.season, short); } catch (e) { r = null; }
        if (!r || !r.winner || !r.runnerUp) continue;
        carreras.push({ season: r.season, short, winner: nombre(r.winner.pid), runnerUp: nombre(r.runnerUp.pid), w: r.winner.score, ru: r.runnerUp.score, rel: r.relMargin, matched: r.matched });
        if (!(r.relMargin >= 0) || r.relMargin > 0.03) continue;
        tarjetas.push({ tipo: 'Photo finish', season: r.season, short, jugador: nombre(r.winner.pid), texto: 'by ' + (r.relMargin * 100).toFixed(1) + '% over ' + nombre(r.runnerUp.pid) });
        let rob = [];
        try { rob = AS.robbed(L, r.season, short) || []; } catch (e) { rob = []; }
        const top = rob.find((x) => x && x.strong);
        if (top) tarjetas.push({ tipo: 'Robbed', season: r.season, short, jugador: nombre(top.pid), texto: top.rank + '.º: ' + top.text });
      }
    }
    const robados = [];
    for (const short of shorts) for (const a of aws) {
      let rob = [];
      try { rob = AS.robbed(L, a.season, short) || []; } catch (e) { rob = []; }
      for (const c of rob) if (c.strong) robados.push({ season: a.season, short, jugador: nombre(c.pid), puesto: c.rank, relGap: c.relGap, texto: c.text, ganador: nombre(c.winner.pid) });
    }
    return { from, shorts, defs, carreras, tarjetas, robados, temporadas: aws.length };
  });
  res.errores = errores;
  fs.writeFileSync(salida, JSON.stringify(res, null, 1));
  console.log('premios con tarjetas:', res.shorts.join(', '), '| desde', res.from, '| carreras', res.carreras.length, '| tarjetas', res.tarjetas.length, '| errores de la página', errores.length);
  await browser.close();
})();
