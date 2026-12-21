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
