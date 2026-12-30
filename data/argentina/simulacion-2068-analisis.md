# Análisis de la liga simulada del usuario (2027 → 2068) y correcciones

Archivo del usuario (29/12/2026): `BBGM_Argentina_2068_preseason.json.gz`
(sha256 del `.gz` `b6321a78e46e0838b423141ec3a2fd2035d5b078f35d7b61b62f35c61cba454d`,
del JSON `0958111050c57f38b301198f9d77bd560ef443a99b559933c027f84e0d6d3b82`;
215 MB; no se guarda en el repositorio). Pretemporada 2068, 41 temporadas
jugadas (2027-2067), God Mode, equipo del usuario tid 75 desde 2027. Se
analiza, no se importa. El usuario: "Otra simulación. Libertad creativa para
corregir cosas."

Herramientas: `tools/argentina/simulacion/sim-*.py` (las de la liga 2040,
ahora con la última temporada jugada de cada liga) y
`tools/argentina/premios-calibracion/`. Salidas completas en
`data/argentina/simulacion-2068/`.

**De qué versión salió: de la v3.11.7**, como la liga 2040:
- los 16.276 jugadores, todos;
- un prospecto con otro año de nacimiento (Denis Aguilera, 2037 → 2034: lo
  cambió el juego);
- los 1.439 con ratings de 2027, idénticos;
- los premios hasta 2026, idénticos;
- la historia, idéntica salvo `yearsWithTeam` (lo agrega el juego).

## 1. El nivel de la liga

Jugadores con partidos en cada temporada (`sim-nivel.py`; completo en
`simulacion-2068/nivel.txt`):

| Temporada | 1.º | 10.º | 30.º | 100.º | 200.º | Mediana | 11 mejores de cada equipo |
|---|---|---|---|---|---|---|---|
| 2026 | 79 | 71 | 68 | 65 | 61 | 52 | 61,5 |
| 2027 | 79 | 71 | 69 | 66 | 62 | 53 | 62,6 |
| 2033 | 80 | 73 | 66 | 59 | 54 | 44 | 56,3 |
| 2039 | 73 | 68 | 63 | 57 | 50 | 39 | 52,7 |
| 2045 | 87 | 67 | 62 | 56 | 49 | 37 | 51,4 |
| 2055 | 72 | 65 | 62 | 56 | 49 | 36 | 51,3 |
| 2067 | 78 | 66 | 62 | 56 | 48 | 36 | 51,0 |

- La liga se desinfla hasta 2043 y después queda quieta: el promedio de los
  11 mejores de cada equipo, 51 a 52, diez puntos debajo de 2026.
- Desde 2046 todos los de arriba son del draft generado. Los juveniles
  reales llegan a un pico medio de 44 (el mejor, Alcaraz, 72).
- Los mejores picos (`picos.txt`): Sergio Alonso 89 (generado, PG), Juan
  Benedetto, Santiago Cruz, Barros Schelotto, Clever Ferreira y Alberto
  Romero 80.
- **Relleno del juego:** 2.864 jugadores que crea el juego (pid 18425-21288,
  con nombres de clubes de básquet como College), unos 75 por año. Juegan el
  2,4 % de los minutos (3 a 4 % desde 2045). Aparecen porque las camadas de
  70 no reponen los unos 146 retiros de cada año.

**Corrección: suba del draft escalonada** (`cargar-plantel.ts`).
- Con la suba pareja de +12, la liga quedaba en 51,4.
- `sim-suba-exacta.py` suma a cada generado los puntos de rating que pide
  cada suba (como lo hace `cargar-plantel.ts`), en todas sus temporadas
  simuladas, y recalcula el OVR con la fórmula del juego. El OVR no es
  lineal: un punto de rating vale 2,1 de OVR entre 37 y 54 y 1,2 entre 54 y
  76, así que la suba del draft llega achicada a la mejor edad.
- Con la suba pareja, la que deja el promedio en su lugar (+22: 60,7) pone
  al mejor de cada año en 85 (la escala abierta llega a 81: "arriba de 81...
  solo casos excepcionales") y deja cortos al 200.º y a la mediana.
- **Escalonada** (`--escalonada`): más a los prospectos más flojos, 38 −
  0,75 × su OVR sin suba, entre +12 y +38. Los de 35 o más quedan con +12,
  como antes; uno de 20 recibe +23; uno de 0, +38.

| Desde 2045 (media por temporada) | 1.º | 10.º | 30.º | 100.º | 200.º | Mediana | 11 mejores |
|---|---|---|---|---|---|---|---|
| 2026 (la meta) | 79 | 71 | 68 | 65 | 61 | 52 | 61,5 |
| +12 (v3.11.7) | 79,9 | 66,9 | 62,4 | 56,0 | 48,7 | 36,1 | 51,4 |
| +22 pareja | 85,3 | 74,2 | 69,7 | 63,5 | 58,5 | 49,2 | 60,7 |
| **escalonada** | 83,1 | 74,1 | 69,8 | 64,1 | 59,7 | 52,3 | **61,7** |

- En la transición: 59,6 en 2033 y 61,6 en 2039 (con +12: 56,3 y 52,7).
- En el primer draft no hay juveniles de 70: los mejores inventados de la
  camada 2027 quedan como estaban (60, 58, 55, 50 y 45 → 46).
- Aproximación: no cambia quién juega ni cuántos minutos (reordena a los que
  jugaron). Probablemente también baje el relleno (con más nivel, los
  generados duran más), pero eso no se puede medir sin otra simulación.
- `SUBA_DRAFT=N` arma con la suba pareja de antes (`SUBA_DRAFT=12`, como la
  v3.11.7).
- Para que el recorte de la camada 2027 a 70 saque a los mismos inventados
  de siempre, `recortar-camadas.ts` y `paso-2027.ts` ordenan por el OVR de
  antes de la suba (con la escalonada, algunos quedan iguales).

## 2. Los premios del juego (2027-2067)

Puestos de los ganadores que dio el juego (`premios.txt`):

| Premio | Ganadores por puesto |
|---|---|
| MVP | PG 20, F 16, SF 4, G 1 |
| Botín de Oro | PG 25, F 11, SF 4, SG 1 |
| Playmaker | PG 40 |
| DPOY | GF 21, FC 9, PF 8, G 3 |
| SUB | PG 34, SF 5, F 2 |
| TOTS-D (5 por año) | GF 163, FC 27, PF 15 |
| TOTS-M | G 99, SG 64, PG 42 |
| TOTS-A | F 129, SF 76 |
| ROY | PG 15, F 13, FC 5, otros 7 |

- Alonso: 11 MVP y 12 Botines; Cacciabue, 9 MVP (2057-2066).
- La cuenta propia de la gala (`sim-gala.ts`, con las fórmulas de
  `premios.ts` y las estadísticas de la liga) da los mismos ganadores que el
  juego en 693 de 697 premios-año.
- **El PER no es el problema:** con el PER de hoy del juego (media 15, ver
  §5) las fórmulas quedan como se pensaron ("15 = promedio"); con `per/33`
  (la escala vieja) los puestos casi no cambian (`gala-per33.txt`). Lo que
  pesa es el factor de cada puesto.

**Corrección: factores por puesto** (`premios.ts`, `FACTORES`).
- `sim-calibrar-puestos.ts`, con las dos ligas simuladas (54 temporadas: 26
  de 2027-2039 y 28 de 2040-2067).
- La meta es el reparto por puesto de los premios del usuario de 1967-2026
  (el TOTS-D, 3 centrales y 2 laterales, su regla desde 1962).
- En los premios de uno, se cuentan los tres primeros de cada año: con uno
  solo, un jugador que gana muchos años decide el reparto de toda la liga.
- Los dos centrales llevan el mismo factor.
- El promedio de cada premio queda como antes, así el % de victorias pesa lo
  mismo.
- El arquero sigue afuera del DPOY: en la historia del usuario uno de cada
  cuatro DPOY es arquero, pero en las simulaciones, con el arquero adentro,
  ganaba entre 15 % y 62 % según la época.

| Premio | Meta (usuario 1967-2026) | v3.11.7 | Nuevos factores |
|---|---|---|---|
| MVP (3 primeros) | C 12, centrales 10, G 9, SG 7, PG 20, SF 12, F 28 | PG 25, SF 27, F 45, G 3 | C 12, centrales 10, G 8, SG 6, PG 22, SF 12, F 27 |
| ROY (3 primeros) | GF 12, PG 12, SF 25, F 23 | centrales 34, PG 17, F 29, SF 6 | GF 12, PG 12, SF 25, F 22, centrales 12 |
| All-Rookie | C 12, centrales 20, GF 13, SF 14, F 19 | C 3, centrales 32, GF 3, SF 8, F 27 | C 12, centrales 20, GF 13, SF 14, F 20 |
| DPOY (3 primeros) | centrales 73, GF 13, G 13 | centrales 60, GF 35, G 5 | centrales 73, GF 14, G 14 |
| SUB (3 primeros) | PG 12, SF 26, F 31, medio 21 | PG 81 | PG 13, SF 27, F 29, medio 21 |
| MID (3 primeros) | G 51, SG 49 | G 69, SG 31 | G 53, SG 47 |
| TOTS-D | centrales 60, GF 40 | centrales 26, GF 74 | centrales 60, GF 40 |
| TOTS-M | G 29, SG 23, PG 48 | G 48, SG 31, PG 21 | G 29, SG 23, PG 47 |
| TOTS-A | SF 48, F 52 | SF 40, F 60 | SF 50, F 50 |

- Los factores nuevos, en `premios.ts` y en `premios.md`; el MVP: centrales
  1,05, mediocentros 0,99, nueves 0,95, arqueros y pivotes 0,92, laterales
  0,78, extremos 0,77, enganches 0,71.
- Por época cambia algo (el motor saca más de los enganches y de los
  laterales generados que de los reales): TOTS-D de 2027-2039 con 22 % de
  laterales y desde 2040 con 56 %. Detalle en `calibracion-final.txt`.
- Ganadores del MVP, año por año, con los dos repartos:
  `calibracion-lista-mvp.txt` (16 de 54 cambian). Por ejemplo: Beltrán
  (arquero) habría ganado el de 2027 en las dos ligas; en la liga 2040,
  Paredes el de 2028; en la liga 2068, Benedetto (pivote) cinco entre 2043 y
  2048 en lugar de Jainikoski, Centurión y Alonso.
- Cambian con la misma regla el "Player of the Year" de cada zona y las
  fórmulas guardadas en cada temporada de la historia (las que mira el
  visualizador; los ganadores de la historia no cambian).
- No cambian: CB (los dos centrales, 1 y 1), Botín, Playmaker, Guante y los
  de un solo puesto. `PREMIOS_FACTORES=v3.11.7` arma con los de antes.
- **Con la versión nueva hay que rehacer `premios-para-importar.json`** (para
  una liga ya empezada; la del borrador está lista).

## 3. Las Estrellas

Las elige el juego por 2,5 × EWA + WS, sin mirar puestos: de 9 a 18
enganches y de 1 a 11 arqueros por año (`salon-estrellas.txt`). No se puede
cambiar desde el archivo.

## 4. El Salón de la Fama del juego

- Entraron 54, el primero en 2040 (unos 2 por temporada desde entonces),
  entre ellos Paredes, Almada, Retegui, Campaz, Barros Schelotto, Clever
  Ferreira y Flores. Nueve tienen un mejor OVR de 60 o menos.
- La cuenta del juego (`madeHof`): umbral 120 × factor de largo de temporada
  × `hofFactor`. Con 32 partidos el factor es 0,534 (√(90/48) × 32/82), así
  que con el 0,46 del archivo el umbral es 29,5 (`sim-salon-umbral.py`, que
  da los mismos 54).
- Con el PER viejo de la historia (media 6,8) entraría uno solo: el EWA
  salía negativo.
- Nuestro Salón propio tiene 136 en 68 temporadas: el ritmo es parecido.
  **Sin cambios** en `hofFactor`.

## 5. El PER y el EWA

- En la historia (1931-2026) el PER medio daba 6,82 y el EWA sumado de cada
  temporada era negativo (−481 en 2026). En las temporadas simuladas, el
  juego da 15 de media y +840 por temporada (`per.txt`).
- El juego de hoy normaliza el PER con los minutos de todos
  (`advStats.basketball.ts`); `avanzadas.ts` lo hacía con "5 en cancha" (×
  partidos × 5 × 90').
- **Corrección** (`conversion/avanzadas.ts`): la cuenta de hoy del juego.
  PER × 2,2 en toda la historia (media 15) y EWA positivo. Lo usan el
  puesto oficial de los retirados (se adapta solo: ningún puesto cambió) y
  el valor de cada jugador que calcula el juego en 2027. `PER_VIEJO=si` arma
  como antes.

## 6. El GOAT

- Con la fórmula de la v3.11.7, la liga simulada da Alonso 454, Cacciabue
  446, Cruz 366 y Labruna 299,3: el LMVP (liguilla, que en la historia no
  existe) y los totales sin tope (más/menos, más/menos de playoffs) los
  disparan.
- **Corrección: GOAT `v3.11.8`** (`cargar-plantel.ts`): sin LMVP y con topes
  en los máximos de la historia (más/menos 4.200, Labruna 4.163; de
  playoffs 570, Labruna 560; VORP de playoffs 8,5, Labruna 8). Los premios
  no tienen tope: dominar sigue contando.
- La historia no cambia: 12.261 jugadores, 0 con otro puntaje (comprobado en
  el borrador, con `goat-ranking.py`).
- Liga simulada con la `v3.11.8` (`goat-v3.11.8-final.txt`): Alonso 413,9,
  Cacciabue 384,4, Cruz 315,3, Labruna 299,3, Bochini 244,2, Benedetto 242,8.
- `GOAT=v3.11.7` arma con la anterior. El GOAT del visualizador
  (`goat-visualizador/propios-5.json`) no tiene LMVP ni ZPOY: queda igual.

## 7. Otros

- **Retiros** (`retiros.txt`): edad mediana 34; 87 de campo con 40 o más y
  25 con 42 o más; Paredes juega hasta los 46, Di María hasta los 45 y Nacho
  Fernández hasta los 43.
  - **Corrección: retiro obligatorio a los 42** (`forceRetireAge`,
    `cargar-plantel.ts`; `RETIRO=0` arma sin él). **El usuario, 30/12: sin
    él** ("Armá la v3.11.8 pero sin el retiro obligatorio a los 42"): la
    v3.11.8 sale sin tope, como siempre, y `RETIRO=42` arma con él. Afecta en 2027 a Sosa
    (42) e Insaurralde (43), que se retiran al terminar la temporada; Marco
    Ruben y Muslera, al terminar 2028.
- **Empates:** 3,8 % (739 de 19.680).
- **Lesiones:** unas 160 por temporada, 2 partidos de mediana: de 0,4 a 0,7
  jugadores afuera por equipo y por fecha (`empates-lesiones.txt`). En el
  fútbol real son más. Sin cambios (ver propuestas).
- **Diferencia del campeón por partido:** 8,3 a 12,1 puntos del motor
  (2026: 4,6; 1931-1966: 10,2).

## 8. Comprobación (borrador v.3.11.7.1, sin versión nueva)

Armado en la carpeta de trabajo con las correcciones (`armar-v2.sh`, 1
minuto). Lo que se verificó y cómo:
- **Validación** con el esquema oficial (`validar.ts`): 0 errores.
- **Auditoría** (`auditar.ts`): 61 controles, 3 con alertas, las mismas de
  la v3.11.5 y del borrador v.3.11.6.1 (el draft de Desábato, 4 edades y 15
  nombres repetidos).
- **Rearmado de la v3.11.7** con las correcciones apagadas (`SUBA_DRAFT=12
  RETIRO=0 PREMIOS_FACTORES=v3.11.7 GOAT=v3.11.7 PER_VIEJO=si`): la misma
  huella que la v3.11.7 (`5e8633a3…`). Las correcciones no tocan nada más.
- **Comparación campo por campo** con la v3.11.7:
  - los mismos 16.276 jugadores con los mismos pid;
  - cambian solo los ratings de 3.365 prospectos generados (OVR medio 29,8 →
    42,5; el más alto, 69 en las dos) y el PER y el EWA de las filas de
    estadísticas;
  - en la configuración, las fórmulas de los premios, `forceRetireAge` (0 →
    42) y la fórmula del GOAT; en cada temporada, las fórmulas guardadas de
    los premios;
  - 0 jugadores con otro puesto, 0 con otros premios.
- PER medio de la historia: 6,82 → 15,0 en las tres épocas; EWA sumado:
  −7.649 → +11.899 (1931-1966), −11.558 → +19.126 (1967-1998), −481 → +511
  (1999-2026).
- Huella del borrador: `bd93d2630a99b319e7762739ce11d9b64f6d086d7b17a141c2d74b9ad2ce4472`.

## 9. Propuestas que no apliqué (decide el usuario)

1. **Lesiones:** el archivo tiene `injuryRate` 3 × 10⁻⁵ (el del juego, 1,25 ×
   10⁻⁴, cuatro veces más). Con el del juego habría unos 2 a 3 lesionados
   por equipo en cada fecha (cuenta proporcional, sin simular), más cerca
   del fútbol.
2. **Camadas más grandes** (por ejemplo, 140 en lugar de 70) para que el
   juego no tenga que crear relleno de básquet. El archivo crecería unos 6
   MB (3.500 prospectos más, de 1,7 KB cada uno).
3. **Botín de Oro:** en el motor, los enganches hacen tantos goles como los
   nueves (25 Botines de 41). Se arregla con la forma de los ratings
   (menos definición al enganche), no con la fórmula.
4. **Juveniles reales:** su pico medio es 44 (el del draft generado, de 55
   a 60). Con la suba escalonada, los inventados de su camada los pasan más
   todavía. Si querés, reviso sus OVR (son valores tuyos).
5. **Arquero en el DPOY**, como en tu historia (uno de cada cuatro): hoy no
   entra (tiene el Guante).
