// Abre el link del GOAT Lab (21/12) en el visualizador con un archivo y lee los sliders y los primeros 20
const { abrir } = require("./abrir.cjs");
const fs = require("fs");
const BASE = "https://icamcmusic-ship-it.github.io/bbgm-league-explorer/";
const propios = JSON.parse(fs.readFileSync(process.argv[2], "utf8")).slice(0, 6);
const P = process.argv[3].split(".").map(Number);
const hash = "#/goat?" + new URLSearchParams({ p: P.join("."), c: propios.map((x) => x.terms.join("|")).join(";") }).toString();
(async () => {
	console.log("suma", P.reduce((a, b) => a + b, 0)); console.log(BASE + hash);
	for (const f of process.argv.slice(4)) {
		const { browser, page } = await abrir(f);
		await page.evaluate((h) => { location.hash = h; }, hash);
		await page.waitForSelector(".goat-list .goat-row", { timeout: 300000 });
		await page.waitForTimeout(3000);
		const r = await page.evaluate(() => ({
			filas: [...document.querySelectorAll(".goat-list .goat-row")].slice(0, 20).map((li) => li.innerText.replace(/\s+/g, " ").slice(0, 70)),
			sliders: [...document.querySelectorAll(".goat-sliders > *")].map((x) => x.innerText.replace(/\s+/g, " ").slice(0, 90)).filter((t) => !/ 0% /.test(t)),
		}));
		console.log("\n==", f.split("/").pop()); console.log(r.sliders.join("\n")); console.log(r.filas.join("\n"));
		await browser.close();
	}
})();
