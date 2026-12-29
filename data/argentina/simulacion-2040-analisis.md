# Análisis de la liga simulada del usuario (2027 → 2040)

Archivo del usuario (29/12/2026): `BBGM_Argentina_2040_preseason.json.gz`
(sha256 del `.gz` `a5e94b6663b496be564eb1f3bd24602584103af85f4c3dff05bbc9bb43bd57ee`,
del JSON `8d4b5b8b9ce02907280ccd2ee6c75896f626317f7f16c667d22b8894d5de4830`;
140 MB, 22,9 MB comprimido; no se guarda en el repositorio). Pretemporada
2040, 13 temporadas jugadas (2027-2039). El usuario jugó con Independiente
Rivadavia (God Mode). Se analiza, no se importa. Herramientas:
`tools/argentina/simulacion/sim-*.py`; salidas completas en
`data/argentina/simulacion-2040/`.

**De qué versión salió: de la v3.11.7.**
- Los 16.276 jugadores, con el mismo pid, nombre y nacimiento.
- Los 1.439 con ratings de 2027, idénticos.
- Los premios hasta 2026, idénticos (contra la v3.11.6 serían 321 distintos).
- La fórmula del GOAT es la de la v3.11.7.
- La historia hasta 2026 quedó intacta: el juego solo agrega `yearsWithTeam`
  a las filas de temporada.

## 1. El nivel de la liga

Jugadores con partidos en cada temporada (`sim-nivel.py`):

| Temporada | 1.º | 10.º | 100.º | Mediana | 11 mejores de cada equipo (promedio) | De los 100 mejores: de hoy / juveniles reales / draft generado |
|---|---|---|---|---|---|---|
| 2026 | 79 | 71 | 65 | 52 | 61,5 | 100 / 0 / 0 |
| 2027 | 79 | 71 | 66 | 53 | 62,6 | 100 / 0 / 0 |
| 2030 | 83 | 73 | 61 | 48 | 59,2 | 94 / 0 / 6 |
| 2033 | 93 | 74 | 59 | 44 | 56,4 | 65 / 7 / 28 |
| 2036 | 88 | 71 | 58 | 41 | 54,8 | 41 / 10 / 49 |
| 2039 | 81 | 69 | 56 | 39 | 53,3 | 19 / 6 / 75 |

- La liga se sigue desinflando, más despacio que en las simulaciones de
  noviembre. El promedio de los 11 mejores de cada equipo baja de 62,6 a 53,3
  en 13 años, unos 0,7 por año al final. Para 2041, con el draft a +12, se
  estimaba 54 (26/11); esta simulación va camino a 52.
- Los del draft generado juegan más minutos que los de hoy desde 2035; en 2039
  son 75 de los 100 mejores y juegan el 77 % de los minutos.
- Draft generado (`sim-picos.py`): los 10 primeros elegidos de cada camada
  llegan a un pico medio de 53 a 63. El mejor de cada camada llega a 67-81
  (Aued 81, Vicente López 78, Roncaglia 76).
- Con más suba al draft generado (`sim-suba.py`): cada generado sube en cada
  temporada y se reordena a los que jugaron cada año, sin simular. Así, el
  promedio de los 11 mejores en 2039 quedaría:
  - con +18, en unos 58;
  - con +20, en unos 60;
  - con +22, en unos 62, como en 2026.

  En noviembre, las simulaciones dieron un efecto un poco mayor que esta
  cuenta.
- Los jóvenes de los planteles:
  - Leonel Flores llega a 93 en 2033, el mejor de la simulación por lejos (el
    2.º, Aranda, llega a 83);
  - después, Ovando 82, Barros Schelotto 78, Andrada y Rafaelli 74.
  - Los 44 juveniles reales de las reservas: pico medio 48; el mejor, Marcos
    Ortiz, 70.
- Relleno (`sim-relleno.py`): cuando no le alcanzaron los libres, el juego
  creó 905 jugadores. Son agentes libres de básquet, de OVR 25 a 39, con un
  club inventado como College ("Tucumán Deans"). Jugaron el 0,45 % de los
  minutos (el 1,5 % en 2039).

## 2. Los premios del juego (2027-2039)

Lista completa: `simulacion-2040/premios-2027-2039.txt` (`sim-premios.py`).

| Año | Campeón | MVP | FMVP | DPOY | Botín | Guante |
|---|---|---|---|---|---|---|
| 2027 | INR | Nacho Fernández (GIM, 37 años, 69) | Garro (INR) | Montiel (RIV) | Retegui | Beltrán |
| 2028 | BOC | Almada (RIV) | Paredes (BOC) | Studer (INR) | Retegui | Beltrán |
| 2029 | BOC | Retegui (ATU) | Aranda (BOC) | Palacios (ATU) | Retegui | Beltrán |
| 2030 | RIV | José Manuel López (BEL) | Correa (RIV) | Palacios | J. M. López | Beltrán |
| 2031 | BOC | Flores (BOC) | Flores | Di Lollo (el CB, Palacios) | Flores | Beltrán |
| 2032 | RIV | Flores | Correa | Di Lollo | Flores | Beltrán |
| 2033 | BOC | Flores | Flores | Ovando (UNI) | Flores | Beltrán |
| 2034 | BOC | Flores | Flores | Palacios (EST) | Flores | Beltrán |
| 2035 | BOC | Flores | Flores | Aaron Cabezas (SAR, 60; el CB, Palacios) | Flores | Ayrton Martínez (IND) |
| 2036 | EST | Flores | Facundo Salinas (EST) | Pier Comba (SLO, 57; el CB, Palacios) | Flores | Ayrton Martínez |
| 2037 | CCO | Flores | Gonzalo Torrico (CCO) | Comba | Flores | Valladares (INR) |
| 2038 | ARG | Flores | Oscar Rodríguez (ARG) | Comba | Flores | Farabello (TIG) |
| 2039 | BOC | Flores | Flores | Gastón Arce (GEM) | Flores | Soñora (RAC) |

- Flores: 9 MVP seguidos (2031-2039), 9 Botines, 9 premios de extremo, 5 FMVP
  y 8 LMVP.
- DPOY: solo centrales y laterales (13 de 13), nunca un arquero ni un 5.
  - En 3 años el DPOY no es el CB (2031, 2035 y 2036), contra la regla de la
    historia ("el DPOY es el mejor de su puesto").
  - Varios ganadores tienen OVR bajo: Comba con 57-59, tres años.
- SUB: casi siempre enganches veteranos de OVR bajo:
  - Nacho Fernández, con 44 años y 38 de OVR (2034);
  - Franco Vázquez, 42 años y 44;
  - Hernán López Muñoz, 37 años y 31 (2037);
  - Lencioni, 38 años y 35 (2039).
- Playmaker: siempre un PG, varios veteranos de OVR bajo (Molinas 51 y 47,
  Esteban Fernández 42).
- ROY de 2027 vacío: no hay novatos, porque el primer draft es al final
  de 2027.
- El LMVP ("Liguilla MVP": el mejor de todos los playoffs) se da todos los
  años; en la historia no hay.

## 3. Las Estrellas

Las de 2027-2039 las elige el juego por 2,5 × EWA + WS de la temporada
(`src/worker/core/allStar/create.ts`), sin mirar puestos
(`sim-salon-estrellas.py`):
- 2027: 14 arqueros y 13 enganches entre los 36;
- 2028-2029: 8 arqueros;
- desde 2030: de 1 a 7 arqueros, de 11 a 17 enganches y de 0 a 3 defensores.

En la historia (1931-1998) las elegimos por OVR y por línea, con 4 arqueros.
Desde el archivo no se puede cambiar (solo apagar el partido).

## 4. El Salón de la Fama del juego

- Entraron 4:
  - Ángel Correa (2037);
  - Thiago Almada (2038);
  - Jáminton Campaz y Lautaro Agustín Godoy (2039).
- No entran Di María (se retiró en 2032, a los 44), Paredes (2038, a los 44),
  Montiel (2035) ni Nacho Fernández (2034, a los 44).
  - El archivo tiene de ellos solo 2026, y con el inicio en 1931 el juego no
    suma los años anteriores (avisado el 29/12).
  - Remedio: God Mode, "Hall of Fame: Yes".

## 5. El GOAT

Con la fórmula `v3.11.7`, después de 13 temporadas (`goat-ranking.py`,
`sim-goat-partes.py`):

| # | Jugador | Puntos |
|---|---|---|
| 1 | Leonel Flores (simulación) | 718,1 |
| 2 | Ángel Labruna | 299,3 |
| 3 | Tomás Aranda (simulación) | 287,9 |
| 4 | Milton Delgado (simulación) | 263,5 |
| 5 | Santiago Beltrán (simulación) | 257,2 |
| 6 | Lautaro Di Lollo (simulación) | 244,7 |
| 7 | Ricardo Bochini | 244,2 |
| 8 | Leandro Paredes (simulación) | 238,8 |
| 9 | José Manuel Moreno | 213,0 |
| 10 | Arsenio Erico | 210,8 |

Por qué:
1. **El LMVP se suma al FMVP.** La fórmula del juego dice
   `7.85*(awards.FMVP + awards.LMVP)`, pero en la historia no hay LMVP: es un
   error mío. Los links del visualizador ya no lo tienen. A Flores le da 87
   puntos de más (8 LMVP).
2. **El +/- de los playoffs:**
   - El motor separa mucho más a los equipos que nuestra historia desde 1967
     (`sim-masmenos.py`). La diferencia por partido del campeón: en el motor,
     13,9; en la historia, 6,6 (1967-1989), 5,3 (1990-1998) y 4,6 (2026).
   - Desde 2027 juegan los playoffs 16 equipos (4 rondas).
   - Los de Boca juntan +965 a +1.234 en los playoffs; el máximo de la
     historia es el de Labruna, +560. El término de las finales les da de 145
     a 200 puntos (a Labruna, 92).
3. **El juego repite ganadores** (9 MVP de Flores, 8 Guantes seguidos de
   Beltrán) y los premios por temporada jugada lo multiplican.

Propuesta (`sim-goat-topes.py`): sin el LMVP, y con topes en el máximo de la
historia para el +/- de la carrera (4.200), el de los playoffs (570) y el VORP
de los playoffs (8,5). **En la historia no cambia ningún puntaje** (0
jugadores). En la simulada:
- Flores 520,3 y Labruna 299,3;
- Beltrán 256,6, Bochini 244,2 y Paredes 224,0;
- después, Moreno, Erico, Maradona, Sanfilippo y Carrizo;
- Correa 202,8, Aranda 194,8, Andrada, Delgado, Di Lollo, Palacios y Almada
  (179-191) quedan arriba del bloque (164).

Lista completa: `simulacion-2040/goat-variante.txt`. En el visualizador, los
mismos topes van en los deslizadores "+/- de la carrera" y "Finales".

## 6. Estadísticas por puesto: la historia contra el motor

Titulares (60 % de los partidos o más). Detalle en
`simulacion-2040/puestos.txt` (`sim-puestos.py`).

**El PER y el EWA (`sim-per.py`, `sim-avanzadas-escala.py`):**
- El juego oficial cambió su cuenta del PER: ahora da 15 de promedio por
  minuto, con los 11 en cancha.
- Las cuatro ligas del 02/12 (v2.34.12) daban 6,8, como nuestra historia:
  `avanzadas.ts` copia esa cuenta, `league.gp * 5 * gameLength`.
- El EWA sale del PER y pasó de negativo a positivo. En 2027-2039 suma +842
  por temporada; en la historia, de −200 a −500.
- Todo lo demás del motor es igual que el 02/12: AST%, STL%, DRB%, ORtg, BPM,
  VORP y WS por minuto, iguales en las dos ligas.
- Consecuencias:
  - en las fichas, la historia muestra un PER de 5 a 10 y los de la
    simulación, de 11 a 22;
  - las tarjetas de premios del visualizador usan el PER;
  - el valor que el juego les da a los jugadores en 2027 usa el PER de 2026.
    Con 6,8, el que jugó mucho en 2026 pierde hasta unos 2 puntos de valor, y
    el juego ordena con ese valor los equipos de la máquina.

**Donde la historia se aparta del motor, a propósito (la lógica del fútbol):**

| Por partido | Historia 1990-98 | 2026 | Motor 2027-39 |
|---|---|---|---|
| Rebote ofensivo del arquero | 0,11 | 2,19 | 2,06 |
| Rebote defensivo del arquero | 7,04 | 5,02 | 4,70 |
| Robos de los laterales | 1,67 | 0,59 | 0,71 |
| Robos del 5 | 1,69 | 0,54 | 0,70 |
| Asistencias del enganche (PG) | 2,62 | 3,05 | 5,14 |
| Asistencias del 9 | 1,63 | 1,63 | 1,21 |
| Puntos del 9 | 9,86 | 11,27 | 10,28 |

- Los récords de robos y rebotes van a quedar en la historia. Los de
  asistencias van a pasar a los enganches de la simulación: el líder del año
  da 10,4 por partido, contra 6,4 a 8,6 en la historia.
- Puntos, tapones y DWS: la época moderna de la historia (1990-1998 y 2026)
  coincide con el motor.

## 7. Otros

- **Empates:** 3,4 % (215 de 6.240), como en las simulaciones anteriores.
- **Lesiones:** unas 165 por temporada. Duran 2 partidos de mediana (3,4 de
  media); hay medio jugador lesionado por equipo y por fecha. Las más comunes:
  isquiotibiales, tobillo y gemelo.
- **Retiros:**
  - edad mediana de retiro, 34;
  - los de 40 o más son los veteranos de hoy (Di María, Paredes y Nacho
    Fernández juegan hasta los 44);
  - en 2039 ya no juega ninguno de 40;
  - el juego tiene un ajuste para esto, "Force Retire Age" (`forceRetireAge`,
    hoy apagado).
- **Campeones:**
  - INR en 2027 (el equipo del usuario);
  - Boca 7 veces: 2028, 2029, 2031, 2033-2035 y 2039;
  - River en 2030 y 2032;
  - Estudiantes en 2036, Central Córdoba en 2037 y Argentinos en 2038.

## 8. Propuestas (decide el usuario)

1. **GOAT:** sin el LMVP y con topes en el máximo de la historia. La historia
   no cambia.
2. **PER y EWA de la historia** (1931-2026) con la cuenta de hoy del juego
   (`avanzadas.ts`: 11 en cancha en lugar de 5).
3. **Draft generado:** de +12 a +18 o +20.
4. **Estadísticas de la historia:**
   - acercarlas al motor: asistencias de los enganches, robos, rebotes y
     rebote ofensivo del arquero;
   - o dejarlas con la lógica del fútbol.
5. **Premios del juego:** recalibrarlos con esta liga (`premios-calibracion/`).
   - El SUB y el Playmaker van a veteranos de OVR bajo.
   - El DPOY a veces no es el CB.
6. **Edad de retiro obligatoria** ("Force Retire Age"), por ejemplo 42.
7. **Estrellas:** no se pueden cambiar desde el archivo.
