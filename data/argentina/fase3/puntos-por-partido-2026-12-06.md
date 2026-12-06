# Puntos por partido de los retirados: muestras chicas y base variable (v3.5.14, 06/12/2026)

El usuario, 06/12 (tal cual en `pedido-usuario-2026-12-06-goat-y-puntos.md`,
con capturas en `capturas/`): "Sobre la randomización de la que hemos
hablado, adjunto imagen de la carrera de Amadeo Carrizo: como verás, en solo
una de sus veintitrés temporadas Carrizo no tiene 2.7 PPG. También adjunto
una imagen que muestra cómo hay jugadores que ante la rigidez de la norma '1
gol = ~50 puntos' quedan con estadísticas por partido totalmente irrisorias a
lo largo de su carrera. Esto es algo que debe corregirse urgentemente; no es
normal."

## 1. Goles "efectivos" (`conversion/goles-efectivos.ts`)

Un gol en un partido valía ~54 puntos: el que jugó 1 partido e hizo 2 goles
quedaba con 110 por partido. En pocos partidos, hacer 0, 1 o 2 goles dice
poco de lo que era el jugador; en 30, dice mucho. Antes de pasar los goles a
puntos, se los acerca a lo normal, más cuanto menos partidos haya (promedio
"bayesiano"):

- **Lo normal:** goles por partido de su puesto en su década (por partido de
  titular; el que entraba desde el banco cuenta 0,12) y según el largo de su
  carrera (los de pocos partidos hacían menos goles que los de siempre: de 1
  a 3 partidos, el 43 % de lo normal en los delanteros; de más de 100, el
  110 %).
- **La carrera:** entre su promedio y lo normal; con Kc partidos (entre 17 y
  40 según el puesto, salen de los mismos datos), 3/4 lo suyo; con 300, todo
  lo suyo.
- **Cada temporada:** entre lo del año y lo de su carrera, con 10 partidos
  (con 1 partido, 1/10 lo del año; con 10, 3/4; con 34, todo).

Todo es cuenta, sin azar. Las carreras largas no cambian (Bernabé Ferreyra
43,4 por partido, Erico 37,9, Sanfilippo 32,8). En total, los 60.628 goles
reales de las planillas pasan como 61.248 "efectivos" (+1 %: los que jugaron
poco sin goles reciben algo de lo normal). Los partidos, las titularidades y
las asistencias no cambian. Vale para los históricos (`historicos.ts`) y
para los retirados de la planilla de libres (`libres.ts`).

## 2. Base de puntos variable (`conversion/puntos-base.ts`)

Hasta la v3.5.13 cada partido sumaba la base fija de su puesto (2,7 el
arquero): Carrizo, 2,7 en 22 de 23 temporadas. En el motor no es así (las
37.007 temporadas de las 4 ligas simuladas del usuario: arqueros de 25
partidos o más, de 0,7 a 4,2 por partido). Ahora la base de cada temporada
depende de:

- su OVR de ese año (+20 % por cada desvío de su puesto);
- ser titular (el que entra desde el banco hace un 36 % menos por partido);
- lo propio del jugador (estable en su carrera) y lo de cada año (azar);
- el azar de los partidos (puntos de a 2, como canastas al azar).

Con semilla fija por jugador y temporada: armar dos veces da lo mismo. El
titular típico queda en la base de su puesto, como antes. Carrizo, ahora:
0,7 · 4,0 · 4,8 · 2,8 · 3,2 · 1,6 · 3,1 · 2,6 · 4,5 · 4,1 · 2,1 · 2,7 · 3,9 ·
4,6 · 4,3 · 2,0 · 2,6 · 3,8 · 2,8 · 2,6 · 4,6 · 2,6 · 2,6.

## Antes y después (todos los retirados, temporadas por partidos jugados)

| Partidos | Temporadas | Puntos por partido, máximo (antes → ahora) | El 1 % más alto (antes → ahora) | Tiros de campo por partido, máximo: convertidos; intentados |
|---|---|---|---|---|
| 1 | 3.630 | 162 → 42 | 56 → 23 | 80 → 19; 81 → 33 |
| 2-3 | 2.301 | 90 → 47 | 38 → 26 | 43 → 21; 65 → 40 |
| 4-9 | 6.905 | 110 → 60 | 36 → 26 | 53 → 28; 53 → 40 |
| 10-24 | 9.852 | 59 → 58 | 32 → 30 | sin cambios grandes |
| 25 o más | 10.427 | 71 → 69 | 35 → 35 | sin cambios grandes |

Lo más alto que queda en menos de 10 partidos es real: Nicolás Daponte 1948
(7 goles en 7 partidos, en el año de la huelga: 60 por partido), Roberto
D'Alessandro 1939 (60), Provvidente 1935 (54). `control-carrera.ts`: 0
temporadas que no cuadran; las de 10 partidos o más por encima del récord del
motor de su puesto bajan (puntos 777 → 745, tiros de campo 666 → 610,
pérdidas 38 → 28).
