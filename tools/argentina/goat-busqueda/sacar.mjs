// Saca la fórmula de una variante como la pone el armado (BDO -> MVP)
import fs from "node:fs";
const s = fs.readFileSync("/home/user/zengm/tools/argentina/cargar-plantel.ts", "utf8");
const nivel = s.match(/const NIVEL =\s*"([^"]+)"/)[1];
const v = process.argv[2];
const i = s.indexOf(`"${v}": [`); const j = s.indexOf("].join", i);
const partes = [...s.slice(i, j).matchAll(/^\s*(?:"([^"]+)"|`([^`]+)`),?\s*$/gm)].map((m) => (m[1] ?? m[2]).replaceAll("${NIVEL}", nivel));
console.log(partes.join(" + ").replaceAll("awards.BDO", "awards.MVP"));
