// Abre el visualizador del usuario con un archivo de liga y deja la página lista (sin imágenes de afuera)
const { chromium } = require("playwright");
async function abrir(archivo) {
	const browser = await chromium.launch();
	const page = await browser.newPage();
	await page.route("**/*", (r) => (r.request().resourceType() === "image" || !r.request().url().startsWith("https://icamcmusic-ship-it.github.io/") && !r.request().url().startsWith("data:") && !r.request().url().startsWith("blob:") ? r.abort() : r.continue()));
	page.on("pageerror", (e) => console.error("error de página:", String(e).slice(0, 200)));
	await page.goto("https://icamcmusic-ship-it.github.io/bbgm-league-explorer/", { waitUntil: "load" });
	await page.setInputFiles("#league-file", archivo);
	await page.waitForFunction(() => window.App && window.App.L && window.App.L.data && window.App.L.data.players, null, { timeout: 900000, polling: 2000 });
	return { browser, page };
}
module.exports = { abrir };
