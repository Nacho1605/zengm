# Búsqueda de la fórmula del GOAT (21/12/2026)

Herramientas con las que se buscó la fórmula `v3.9.1` (`cargar-plantel.ts`) y
los porcentajes del visualizador. Informe: `data/argentina/premios/goat-2026-12-21.md`.

Necesitan `scipy` (no está en la máquina): `python3 -m pip install --target CARPETA scipy`
y cambiar la línea `sys.path.insert(...)` de cada una a esa CARPETA.

1. `python3 matriz.py ARCHIVO.json rasgos.json M.pkl`: cada parte posible de la
   fórmula (rasgos.json: nombre, expresión, peso en la v3.6.6) para cada
   jugador, con la cuenta del juego (`goat-ranking.py`).
2. `python3 margen.py '{"pkl": "M.pkl", "usar": [...], "min": {...}, "max": {...}}'`:
   los pesos que dan el orden del usuario con el mayor margen (Labruna = 300).
3. `python3 redondo.py '{"pkl": "M.pkl", "w": {...}, "paso": {...}}'`: pesos
   redondos cerca de los del paso 2, sin perder el orden.
4. `node sacar.mjs v3.9.1 > F.txt`: la fórmula de una variante tal como la pone
   el armado (BDO → MVP); `python3 tools/argentina/goat-ranking.py ARCHIVO.json F.txt 40`.
5. Visualizador: `node ../goat-visualizador/volcar.cjs ARCHIVO.json ../goat-visualizador/propios-3.json V.json`
   (lo que suma cada deslizador con la cuenta del visualizador),
   `python3 visualizador-porcentajes.py '{"usar": ["c0","c1","c2","c3","c4","c5"]}'`
   (lee volcado-390-g.json de la carpeta en la que corre: cambiar el nombre) y
   `node ../goat-visualizador/links-2026-12-21.cjs ../goat-visualizador/propios-3.json PORCENTAJES ARCHIVO.json`
   (abre el link en la página y lee la lista).

Los `.js` de `goat-visualizador/` (11/12) ya no corren desde la carpeta del
proyecto (el proyecto es "module"): usar los `.cjs`.

## 26/12/2026: la fórmula `v3.11.2`, menos apretada

Informe: `data/argentina/premios/goat-2026-12-26.md`.

1. `python3 matriz.py ARCHIVO.json rasgos2.json M.pkl` (rasgos2.json: los de
   rasgos.json y 20 más: premios por temporada jugada, premios con
   rendimiento decreciente, playoffs desde 15 partidos...).
2. `python3 lp4.py '{"pkl": "M.pkl", "usar": [...], "orden": [los 12 en orden], "intra": 0.25, "frac": 0.95, "vieja": {pesos de la anterior}, "min": {...}, "salida": "W.json"}'`:
   primero el mayor margen entre los escalones del usuario (dentro de un
   escalón, como Bochini y Moreno o el bloque del 7 al 12, con `intra` del
   margen); después, con el 95 % de ese margen, los pesos más parecidos a la
   fórmula anterior.
3. `python3 redondo2.py '{"pkl": "M.pkl", "w": "W.json", "orden": [...], "cifras": 3, "salida": "W3.json"}'`
   (cada peso redondeado para arriba o para abajo, con el mayor margen) y
   `python3 simplificar.py '{"pkl": "M.pkl", "w": "W3.json", "orden": [...], "piso": 2.8, "salida": "W2.json"}'`
   (números más cortos mientras el margen no baje del piso).
4. Visualizador: `volcar.cjs` con `../goat-visualizador/propios-4.json` y
   `visualizador-porcentajes.py '{"volcado": "V.json", "usar": ["c0","c1","c2","c3","c4","c5"]}'`.

## 29/12/2026: la fórmula `v3.11.7`, con las estadísticas nuevas

Informe: `data/argentina/premios/goat-2026-12-29.md`. Con las asistencias,
rebotes, tapones, robos y DWS del 29/12 el orden de la v3.11.2 se rompía
(Maradona arriba de Erico; Loustau y Méndez entre los 12).

1. `python3 matriz.py ARCHIVO.json rasgos2.json M.pkl` (como el 26/12).
2. `python3 lp6.py '{"pkl": "M.pkl", "usar": [...], "grupos": [["Ángel Labruna"], ["Ricardo Bochini", "José Manuel Moreno"], ["Arsenio Erico"], ["Diego Maradona"], ["José Sanfilippo"], [los seis del bloque]], "frac": 0.95, "vieja": {pesos de la anterior, los de wr-s del 26/12}, "min": {"mvp": 1, "fmvp": 1, "allstar": 0.5, "menores": 0.5, "titprot": 0.2}, "salida": "W.json"}'`:
   como `lp4.py`, pero por escalones, con el orden libre dentro de cada uno
   (Bochini y Moreno; el bloque del 7 al 12), que es lo que pide el usuario.
   `usar`: las 22 partes candidatas del 26/12 (mvp, mvpRate, fmvp, gboot,
   gglove, playm, champfmvp, puestoD, idealRate, allstar, menores, titprot,
   gs, pm, pmPO, vorpPO, gloveRate, puestoDRate, playm06, glove06, ast,
   gboot06; quedan con peso las 18 de la v3.11.2). Con las 64 de
   `rasgos2.json` el margen apenas sube (2,5 puntos contra 2,4).
   `python3 pares-justos.py CONFIG.json`: los pares que limitan el margen.
3. `python3 redondo6.py '{"pkl": "M.pkl", "w": "W.json", "grupos": [...], "cifras": 3, "piso": 2.15, "salida": "WR.json"}'`:
   Labruna en 300, cada peso a 3 cifras (arriba o abajo, el mayor margen) y
   después a menos cifras mientras el margen no baje del piso.
4. `node sacar.mjs v3.11.7 > F.txt` y `python3 tools/argentina/goat-ranking.py ARCHIVO.json F.txt 24`.
5. Visualizador: `node ../goat-visualizador/volcar.cjs ARCHIVO.json ../goat-visualizador/propios-5.json V.json`,
   `python3 visualizador-porcentajes.py '{"volcado": "V.json", "usar": ["c0","c1","c2","c3","c4","c5"]}'`
   y `python3 porcentajes6.py V.json "[29,15,3,24,5,24]" 6` (enteros con el
   mayor margen alrededor del LP); los links, con
   `node ../goat-visualizador/links-2026-12-21.cjs ../goat-visualizador/propios-5.json PORCENTAJES ARCHIVO.json.gz`
   (y `propios-5-entera.json` con `0.0.0.0.0.0.0.0.0.0.100` para la fórmula entera).
