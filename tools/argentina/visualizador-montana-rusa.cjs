// (14/12/2026) Cuenta las "Roller-coaster" con las funciones del propio visualizador del usuario
// (bbgm-league-explorer: CareerShapes de js/views/development.js), en un navegador sin pantalla.
//   node tools/argentina/visualizador-montana-rusa.cjs ARCHIVO.json.gz
// (red: icamcmusic-ship-it.github.io; Playwright ya instalado en la sesión)
const { chromium } = require('playwright');
const [archivo] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('https://icamcmusic-ship-it.github.io/bbgm-league-explorer/', { waitUntil: 'load', timeout: 120000 });
  await page.waitForSelector('#league-file', { state: 'attached', timeout: 120000 });
  await page.setInputFiles('#league-file', archivo);
  await page.waitForFunction(() => window.App && App.currentData && App.currentData() && App.currentData().players, null, { timeout: 900000, polling: 2000 });
  const res = await page.evaluate(() => {
    const data = App.currentData();
    const CS = window.CareerShapes;
    const out = []; let curvas = 0;
    for (const p of data.players) {
      if (!p.ratings || !p.ratings.length || !p.born || typeof p.born.year !== 'number') continue;
      if (p.firstSeason === null || p.firstSeason === undefined) continue;
      const cut = (p.tid === -3 || p.diedYear) && p.lastSeason ? p.lastSeason : Infinity;
      const pts = []; let last = null;
      for (const r of p.ratings) {
        if (r.season > cut) break;
        if (last && last.season === r.season) { pts[pts.length - 1] = { age: r.season - p.born.year, ovr: r.ovr, pot: r.pot, season: r.season }; continue; }
        pts.push({ age: r.season - p.born.year, ovr: r.ovr, pot: r.pot, season: r.season }); last = r;
      }
      if (!pts.length) continue;
      curvas++;
      const cv = CS.summarize(p, pts, null);
      const f = CS.shapesOf(cv).find((x) => x.id === 'coaster');
      if (f) out.push(p.name + ': ' + f.why[0]);
    }
    return { curvas, coaster: out };
  });
  console.log('curvas leídas:', res.curvas, '| Roller-coaster:', res.coaster.length);
  for (const x of res.coaster) console.log('  ' + x);
  await browser.close();
})();
