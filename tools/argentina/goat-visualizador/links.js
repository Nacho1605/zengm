// Arma los links de las dos propuestas y los prueba en el visualizador con el archivo dado
const { abrir } = require("./abrir.js");
const BASE = "https://icamcmusic-ship-it.github.io/bbgm-league-explorer/";
const CUSTOMS = [
	"awards.BDO",
	"(awards.GoldenGlove + awards.CB + awards.FB + awards.MID + awards.DPOY)^0.6|(awards.STR + awards.WNG + awards.N10 + awards.PlaymakerAward + awards.GoldenBoot)^0.6",
	"(awards.TOTSA + awards.TOTSM + awards.TOTSD)^0.6",
	"pts|ast",
	"perPeak|vorpPeak",
];
// orden: peak, career, longevity, scoring, allround, defense, playoffs, rings, majors, honors, y los 5 propios
const OPC = {
	A: [0, 0, 20, 0, 0, 0, 5, 15, 0, 15, 15, 15, 5, 5, 5],
	B: [0, 0, 25, 0, 0, 0, 20, 5, 0, 15, 15, 5, 5, 5, 5],
};
const hashDe = (p) => "#/goat?" + new URLSearchParams({ p: p.join("."), c: CUSTOMS.join(";") }).toString();
(async () => {
	for (const [k, p] of Object.entries(OPC)) console.log(k, "suma", p.reduce((a, b) => a + b, 0), BASE + hashDe(p));
	const { browser, page } = await abrir(process.argv[2]);
	for (const [k, p] of Object.entries(OPC)) {
		await page.evaluate((h) => { location.hash = h; }, hashDe(p));
		await page.waitForSelector(".goat-list .goat-row", { timeout: 300000 });
		await page.waitForTimeout(3000);
		const r = await page.evaluate(() => ({
			filas: [...document.querySelectorAll(".goat-list .goat-row")].slice(0, 12).map((li) => li.innerText.replace(/\s+/g, " ").slice(0, 70)),
			sliders: [...document.querySelectorAll(".goat-sliders > *")].map((x) => x.innerText.replace(/\s+/g, " ").slice(0, 110)),
			total: (document.querySelector(".goat-sliders + *") || {}).innerText,
			hash: location.hash.slice(0, 80),
		}));
		console.log("\n== opción", k); console.log(r.sliders.join("\n")); console.log(r.total); console.log(r.filas.join("\n"));
	}
	await browser.close();
})();
