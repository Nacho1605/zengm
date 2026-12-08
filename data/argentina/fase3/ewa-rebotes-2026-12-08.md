# EWA negativo y rebotes bajos (08/12/2026, diagnóstico; sin cambios)

El usuario (08/12): "me parece una locura que haya tantos jugadores con EWA
negativo. ¿La particularidad? Son casi todos en su totalidad defensores,
laterales y mediocampistas." Y: "considero que los valores de rebotes son
sumamente bajos para la gran mayoría de jugadores, particularmente aquellos
que no son arqueros."

## EWA

El EWA lo calcula el juego con el PER (fórmula de básquet: puntos, rebotes,
asistencias, robos y tapones; por debajo de 11 es negativo). En las 37.007
temporadas de las ligas que simuló el usuario con el motor
(`conversion/motor-temporadas.json.gz`, temporadas con 20 titularidades o
más), el EWA es negativo en:

| C | FC | PF | GF | G | SG | PG | SF | F |
|---|---|---|---|---|---|---|---|---|
| 69 % | 97 % | 99 % | 98 % | 93 % | 93 % | 61 % | 84 % | 88 % |

Los históricos copian eso (cada temporada sale de un "gemelo" del motor). Es
la vara del motor y desde 2026 el juego lo va a seguir calculando así en cada
temporada simulada. El EWA no entra en el GOAT nuevo; en el archivo solo lo
usa `puesto-oficial.ts`.

## Rebotes

Rebotes por partido de los titulares (temporadas con 20 titularidades o más):

| Puesto | Motor | Históricos | Motor, por 90' | Históricos, por 90' | Minutos: motor | Minutos: históricos |
|---|---|---|---|---|---|---|
| C | 7,00 | 5,56 | 6,84 | 6,30 | 56,3 | 49,1 |
| FC | 4,76 | 2,87 | 4,68 | 3,85 | 55,9 | 41,6 |
| PF | 4,21 | 2,42 | 4,14 | 3,39 | 55,9 | 39,6 |
| GF | 2,43 | 1,54 | 2,36 | 2,03 | 56,7 | 42,1 |
| G | 2,76 | 1,94 | 2,63 | 2,13 | 57,6 | 50,4 |
| SG | 2,48 | 1,78 | 2,38 | 2,01 | 57,3 | 49,4 |
| PG | 1,73 | 1,44 | 1,65 | 1,55 | 57,5 | 52,0 |
| SF | 1,62 | 1,38 | 1,57 | 1,51 | 56,8 | 50,6 |
| F | 2,38 | 1,54 | 2,33 | 1,67 | 56,0 | 51,9 |

Dos causas:
1. **Minutos** (la principal): los titulares históricos juegan menos minutos
   por partido que un titular del motor; los defensores, de 36 a 45 (un
   titular del motor juega 56-57). `carrera.ts` estima los minutos (los
   anuarios no los traen) con una regresión que mira los goles: en el motor,
   el que hace pocos goles suele ser suplente, y el defensor titular queda
   con minutos de suplente. Con los titulares de 90 % de titularidades o
   más: FC 38-45 por década (motor 56,4), PF 36-45, GF 40-45, C 49 (56,6).
2. **Altura**: la de los históricos es la de hoy de su puesto, −5 cm hasta
   1966 y −3 después (decisión del 02/12); por 90' rebotan un 10-20 % menos.

Arreglar los minutos subiría los rebotes de los defensores un 35-45 %, y
también robos, tapones y faltas; el EWA de los defensores quedaría igual o
más negativo (más minutos con PER bajo) y el GOAT habría que revisarlo.
Pendiente de la decisión del usuario.

## Aparte

Jorge Luis Fernández (arquero, VEL, 1964): en 1984 la planilla le da 8 goles
en 3 partidos (41 puntos por partido en el archivo, la única temporada de
arquero de más de 15). Parecen goles recibidos. Pendiente del usuario.
