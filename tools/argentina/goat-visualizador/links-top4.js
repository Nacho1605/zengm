const { abrir } = require("./abrir.js");
const BASE = "https://icamcmusic-ship-it.github.io/bbgm-league-explorer/";
const CUSTOMS = [
	"awards.BDO",
	"(awards.GoldenGlove + awards.CB + awards.FB + awards.MID + awards.DPOY)^0.6|(awards.STR + awards.WNG + awards.N10 + awards.PlaymakerAward + awards.GoldenBoot)^0.6",
	"gs",
	"pts|ast",
	"perPeak|vorpPeak",
	"champ * (2 + min(max(vorp, 0), 40) / 20)",
];
// peak, career, longevity, scoring, allround, defense, playoffs, rings, majors, honors, y los 6 propios
const P = [0, 0, 10, 0, 0, 0, 0, 30, 0, 0, 10, 10, 5, 15, 5, 15];
const hash = "#/goat?" + new URLSearchParams({ p: P.join("."), c: CUSTOMS.join(";") }).toString();
(async () => {
	console.log("suma", P.reduce((a, b) => a + b, 0)); console.log(BASE + hash);
	for (const f of process.argv.slice(2)) {
		const { browser, page } = await abrir(f);
		await page.evaluate((h) => { location.hash = h; }, hash);
		await page.waitForSelector(".goat-list .goat-row", { timeout: 300000 });
		await page.waitForTimeout(3000);
		const r = await page.evaluate(() => ({
			filas: [...document.querySelectorAll(".goat-list .goat-row")].slice(0, 12).map((li) => li.innerText.replace(/\s+/g, " ").slice(0, 70)),
			sliders: [...document.querySelectorAll(".goat-sliders > *")].map((x) => x.innerText.replace(/\s+/g, " ").slice(0, 60)).filter((t) => !/ 0% /.test(t)),
		}));
		console.log("\n==", f.split("/").pop()); console.log(r.sliders.join("\n")); console.log(r.filas.join("\n"));
		await browser.close();
	}
})();
