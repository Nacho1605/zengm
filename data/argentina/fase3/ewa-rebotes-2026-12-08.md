# EWA negativo y rebotes bajos (08/12/2026, diagnóstico; la propuesta, aplicada el mismo día)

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

## Aparte (resuelto el 08/12)

Jorge Luis Fernández (arquero, VEL, 1964): en 1984 la planilla le daba 8
goles en 3 partidos. El usuario: "Es un error de los autores de los
anuarios que se trasladó a la planilla... puso a Jorge Luis Fernández (3
partidos, 0 goles) en lugar de a Eduardo Daniel Hernández (24 partidos, 8
goles)". Corregido en `CORRECCIONES_JA` (`historicos-ovr-temporada.py`).

## Asistencias, robos y tapones (08/12, para la propuesta)

Por partido, titulares (90 % de titularidades, 20+ partidos), motor →
históricos:

| Puesto | Asistencias | Robos | Tapones | Rebotes | Minutos |
|---|---|---|---|---|---|
| C | 0,92 → 0,89 | 0,75 → 0,91 | 2,01 → 1,53 | 7,08 → 5,73 | 56,6 → 50,1 |
| FC | 0,89 → 0,14 | 0,67 → 0,53 | 1,10 → 0,49 | 4,82 → 3,01 | 56,4 → 43,0 |
| PF | 0,97 → 0,24 | 0,68 → 0,52 | 0,94 → 0,44 | 4,27 → 2,51 | 56,4 → 40,8 |
| GF | 1,28 → 0,49 | 0,72 → 0,56 | 0,29 → 0,20 | 2,48 → 1,60 | 57,4 → 43,2 |
| G | 1,92 → 0,63 | 0,73 → 0,65 | 0,35 → 0,24 | 2,80 → 2,00 | 58,1 → 51,4 |
| SG | 1,93 → 1,73 | 0,50 → 0,48 | 0,31 → 0,22 | 2,51 → 1,87 | 57,9 → 50,7 |
| PG | 5,22 → 2,11 | 0,33 → 0,34 | 0,25 → 0,20 | 1,74 → 1,49 | 57,9 → 53,0 |
| SF | 2,90 → 3,32 | 0,41 → 0,35 | 0,25 → 0,23 | 1,64 → 1,43 | 57,3 → 51,6 |
| F | 1,21 → 2,30 | 0,28 → 0,30 | 0,50 → 0,19 | 2,42 → 1,59 | 56,6 → 53,0 |

Las asistencias de los históricos siguen los pases de gol reales (más a
delanteros y extremos; el motor se las da al mediapunta, como a un base de
básquet): en un equipo de once suman un 27 % menos que en el motor. Los
robos por minuto son como los del motor; los tapones y rebotes por minuto,
más bajos (la altura estimada). Propuesta al usuario: minutos de titular
como en el motor; rebotes y tapones por minuto como en el motor en cada
puesto, con el rasgo aéreo pesando más; asistencias +15 % y robos +10 %.

## Estrellas (08/12)

El juego (`src/worker/core/allStar/create.ts`, básquet) elige por zona
(Metropolitano y Federal), 18 por zona (`allStarNum`), al 70 % de la
temporada, por 2,5 × EWA + WS de la temporada, sin mirar el puesto. No se
puede cambiar desde el archivo; sí la cantidad, el tipo (por zona, los
mejores o capitanes que eligen) o apagarlo. Con el EWA de las ligas del
usuario, el 5 % de arriba (aproximado, solo EWA): mediapuntas 43 %,
extremos 17 %, arqueros 16 %, delanteros 10 %, pivotes 5 %, mediocentros
4 %, centrales 3 %, laterales 2 %. Los concursos de volcadas y de triples
ya están apagados.

## Aplicado (08/12)

El usuario: "Corregir el punto tres". Detalle en TRASPASO (bitácora del
08/12) y en `conversion/carrera.ts`. Con el borrador v3.6.2.8, titulares
(90 % de titularidades, 20 partidos o más), motor → históricos:

| Puesto | Minutos | Rebotes | Tapones | Robos | Asistencias |
|---|---|---|---|---|---|
| C | 56,6 → 56,6 | 7,08 → 7,08 | 2,01 → 2,01 | 0,75 → 1,15 | 0,92 → 0,99 |
| FC | 56,4 → 56,3 | 4,82 → 4,84 | 1,10 → 1,10 | 0,67 → 0,79 | 0,89 → 0,14 |
| PF | 56,4 → 56,2 | 4,27 → 4,26 | 0,94 → 0,94 | 0,68 → 0,82 | 0,97 → 0,27 |
| GF | 57,4 → 57,3 | 2,48 → 2,48 | 0,29 → 0,29 | 0,72 → 0,87 | 1,28 → 0,56 |
| G | 58,1 → 57,9 | 2,80 → 2,79 | 0,35 → 0,34 | 0,73 → 0,83 | 1,92 → 0,73 |
| SG | 57,9 → 57,4 | 2,51 → 2,49 | 0,31 → 0,31 | 0,50 → 0,59 | 1,93 → 1,96 |
| PG | 57,9 → 57,7 | 1,74 → 1,75 | 0,25 → 0,24 | 0,33 → 0,40 | 5,22 → 2,41 |
| SF | 57,3 → 57,1 | 1,64 → 1,64 | 0,25 → 0,25 | 0,41 → 0,43 | 2,90 → 3,81 |
| F | 56,6 → 56,4 | 2,42 → 2,43 | 0,50 → 0,50 | 0,28 → 0,35 | 1,21 → 2,65 |

Los robos quedan arriba del motor: ya iban un poco arriba por minuto y se
sumó el 10 %. Las asistencias siguen los pases de gol reales (a los
delanteros y extremos más que el motor; al mediapunta, menos).
