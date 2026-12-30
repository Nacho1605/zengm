# Fórmulas de los premios, desde cero (30/12/2026 (4))

El usuario: "Quiero que corrijas las fórmulas de los Awards que tenemos en el archivo desde cero".
Lo que salió de acá está en `tools/argentina/premios.ts` (`armarPremiosNuevos`; la gala de antes,
`PREMIOS_FORMULAS=v3.11.9`). Informe: `data/argentina/premios/formulas-desde-cero-2026-12-30.md`.

Los datos grandes (las filas de las dos ligas simuladas del usuario y de la historia) no van al
repositorio: se rehacen con `extraer.mjs` en una carpeta de trabajo, `CARPETA=...` para todos.

1. `node extraer.mjs LIGA.json SALIDA.json DESDE HASTA`: filas jugador-temporada (temporada regular,
   clubes sumados) con todo lo que leen las fórmulas del juego, el OVR y los premios. Se usaron
   `sim2040.json` (la liga 2027 → 2040), `sim2068.json` (la 2027 → 2068) y `hist.json` (la v3.11.9,
   1931-2026).
2. `python3 control.py`: la cuenta (`gala.py`) con la gala de la v3.11.7 da los ganadores que dio el
   juego (232 de 232 y 736 de 736). Necesita `gala-v3117.json` (`PREMIOS` de premios.ts con
   `PREMIOS_FACTORES=v3.11.7`).
3. `python3 modelo.py 0`: el nivel de cada puesto en la escala del OVR (los pesos, con su signo,
   de las temporadas de los titulares de las dos ligas; `modelo.json`). `a1.py`, `ajuste.py` y
   `ajuste2.py`: las pruebas de antes (correlaciones, sin signo, con la historia).
4. `metas.json`: cómo reparte el usuario cada premio por puesto (1967-2026).
5. `python3 calib2.py 20 10 1450`: la ventaja de cada puesto en cada premio, para que se reparta como
   `metas.json` (con `calib.py`) → `k-T20-U1450.json` (equipo 20, juveniles y suplente 10, 1450').
6. `python3 construir.py k-T20-U1450.json`: la gala en el formato del juego (`gala-nueva.json`, 32
   partidos; `gala-nueva-43.json`) y sus números (`gala-nueva-param.json`, que copia premios.ts).
7. `python3 medir.py GALA32.json [GALA43.json]`: en las ligas simuladas, el lugar del ganador por OVR
   y el reparto por puesto; en la historia, el lugar de los ganadores del usuario.
8. `node comprobar-juego.mjs`: cada fórmula de premios.ts con el lector de fórmulas y las variables
   del juego (364 de 364 se leen).
9. `python3 votos-mvp-puestos.py ARCHIVO.json ORDEN.json SALIDA.json`: la ventaja de cada puesto en
   las votaciones del MVP y del ZPOY (`K_VOTO_MVP` en premios-lugares.ts), con el orden de cada
   temporada que escribe `ORDEN_SALIDA=ORDEN.json node tools/argentina/premios-lugares.ts ...`.
