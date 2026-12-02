# La carrera de un jugador: qué columnas se pueden completar (02/12/2026)

Pedido del usuario, con las capturas de la carrera de Luis Miguel Rodríguez
(Per Game, Shot Locations and Feats, Advanced, Game Highs): "Analiza las
variantes y revisa para cuáles podemos inventar un modelo que genere datos.
Para la mayoría, no me importa si son datos inventados, siempre y cuando sean
coherentes […] Todos los datos deberían quedar completos."

**Cómo se hizo:**
- **El código del juego:** qué guarda el archivo en cada fila de temporada de
  un jugador y qué calcula el juego al mostrarla
  (`src/worker/core/player/stats.basketball.ts`,
  `src/common/processPlayerStats.basketball.ts`).
- **Las cuatro ligas simuladas por el usuario** (v2.34.12, 2026-2040), solo
  leídas:
  - 37.007 temporadas de jugador, de 10 partidos o más y en un solo club;
  - `tools/argentina/fase3/columnas-motor.py` las extrae;
  - `tools/argentina/fase3/columnas-analisis.py` mide cuánto de cada columna
    se deduce de los datos que vamos a tener.
- **No se simuló nada.**

## 1. Las columnas, según de dónde salen

**A. Datos reales, cuando los hay** (hoy cargados):
- G (partidos);
- GS (titularidades);
- MP (minutos);
- PTS (los goles, convertidos);
- AST (las asistencias, convertidas).

**B. Las calcula el juego solo, a partir de otras** (no se cargan):
- porcentajes: FG%, 2P, 2PA, 2P%, eFG%, 3P%, FT%, TS%, 3PAr, FTr, TOV%;
- sumas: TRB, WS, WS/48, BPM;
- los promedios por partido, las filas TOT y los totales de carrera.

Hoy salen en 0,0 o vacías porque faltan los datos de C (en las capturas: 2P%
0.0, TS% 0.0, 3PAr .000).

**C. Se guardan en la fila y hoy están vacías: hay que generarlas.**
- **Tiros:** FG, FGA, 3P, 3PA, FT, FTA.
- **Tiros por zona:** At Rim, Low Post y Mid-Range, convertidos e intentados.
- **Rebotes y defensa:** ORB, DRB, TOV, STL, BLK, BA, PF, +/-.
- **Hazañas:** DD, TD, QD, 5x5 (cantidad de partidos).
- **Avanzadas:** PER, EWA, ORB%, DRB%, TRB%, AST%, STL%, BLK%, USG%, ORtg,
  DRtg, OWS, DWS, OBPM, DBPM, VORP, +/- cada 100 y On-Off.
- **Récords de un partido (Game Highs):** minutos, tiros, rebotes,
  asistencias, robos, tapas, pérdidas, faltas, puntos, +/- y Game Score.
  - Cada récord se guarda con el partido en que se hizo.
  - El valor se ve, pero el link lleva al registro de partidos del club en
    esa temporada, que va a estar vacío (no hay planillas de esos partidos).

## 2. Cuánto de cada columna se deduce

Dentro de cada puesto, la parte de la variación de cada columna que explica
una regresión con cada juego de datos (100 % = se deduce entera; 0 % = es puro
azar del motor).

- **Con todo:** minutos, goles y asistencias por partido, y titularidades.
- **Sin asistencias:** los antiguos.
- **Solo partidos:** partidos, minutos y titularidades (defensores y
  arqueros).
- **"+ ratings":** lo mismo, más el OVR y los 15 ratings, que salen del puesto,
  el OVR y los rasgos (arquetipos y defectos).

| Columna | Con todo | + ratings | Sin asistencias | + ratings | Solo partidos | + ratings |
|---|---|---|---|---|---|---|
| FGA por partido | 98 % | 98 % | 98 % | 98 % | 80 % | 90 % |
| FG% | 4 % | 16 % | 3 % | 15 % | 1 % | 12 % |
| 3PA por partido | 86 % | 91 % | 85 % | 91 % | 54 % | 82 % |
| 3P% | 3 % | 5 % | 3 % | 5 % | 1 % | 4 % |
| FTA por partido | 28 % | 28 % | 28 % | 28 % | 23 % | 26 % |
| FT% | 2 % | 6 % | 2 % | 6 % | 2 % | 6 % |
| ORB por partido | 66 % | 75 % | 66 % | 75 % | 65 % | 75 % |
| DRB por partido | 81 % | 89 % | 81 % | 89 % | 81 % | 89 % |
| TOV por partido | 69 % | 82 % | 68 % | 82 % | 63 % | 80 % |
| STL por partido | 67 % | 79 % | 67 % | 79 % | 65 % | 79 % |
| BLK por partido | 41 % | 60 % | 40 % | 60 % | 40 % | 59 % |
| BA por partido | 81 % | 82 % | 80 % | 82 % | 68 % | 79 % |
| PF por partido | 25 % | 27 % | 25 % | 27 % | 25 % | 27 % |
| +/- por partido | 6 % | 34 % | 5 % | 34 % | 1 % | 34 % |
| Tiros At Rim (parte de FGA) | 20 % | 57 % | 20 % | 57 % | 13 % | 57 % |
| Low Post (parte) | 5 % | 24 % | 5 % | 24 % | 2 % | 24 % |
| Mid-Range (parte) | 3 % | 55 % | 3 % | 55 % | 1 % | 55 % |
| At Rim % | 3 % | 11 % | 2 % | 10 % | 0 % | 9 % |
| DD por partido | 36 % | 41 % | 25 % | 33 % | 8 % | 27 % |
| TD por partido | 5 % | 6 % | 3 % | 4 % | 0 % | 4 % |
| PER | 53 % | 65 % | 49 % | 63 % | 28 % | 54 % |
| EWA por partido | 73 % | 86 % | 66 % | 82 % | 24 % | 68 % |
| AST% | 79 % | 80 % | 27 % | 45 % | 14 % | 41 % |
| BLK% | 3 % | 28 % | 3 % | 28 % | 2 % | 28 % |
| DRB% | 12 % | 38 % | 12 % | 38 % | 12 % | 38 % |
| ORB% | 8 % | 24 % | 8 % | 24 % | 7 % | 24 % |
| STL% | 14 % | 29 % | 14 % | 29 % | 13 % | 29 % |
| TRB% | 14 % | 44 % | 14 % | 44 % | 13 % | 44 % |
| USG% | 69 % | 78 % | 69 % | 78 % | 29 % | 64 % |
| ORtg | 10 % | 24 % | 9 % | 24 % | 6 % | 22 % |
| DRtg | 7 % | 36 % | 7 % | 35 % | 4 % | 36 % |
| +/- cada 100 | 3 % | 25 % | 3 % | 25 % | 2 % | 26 % |
| On-Off | 5 % | 7 % | 5 % | 7 % | 4 % | 7 % |
| OWS por partido | 49 % | 67 % | 42 % | 64 % | 23 % | 58 % |
| DWS por partido | 45 % | 63 % | 44 % | 63 % | 39 % | 63 % |
| OBPM | 56 % | 67 % | 52 % | 65 % | 27 % | 55 % |
| DBPM | 31 % | 53 % | 22 % | 47 % | 16 % | 45 % |
| VORP por partido | 75 % | 87 % | 66 % | 82 % | 37 % | 72 % |
| Asistencias por partido | (dato) | (dato) | 64 % | 75 % | 53 % | 72 % |

**Récord de un partido sobre el promedio de la temporada** (mediana en el
motor, y entre el 10 % y el 90 % de las temporadas):

| Estadística | Mediana | 10 %-90 % |
|---|---|---|
| Puntos | 3,05 veces | 2,13-6,00 |
| Asistencias | 4,1 | 2,4-8,5 |
| Rebotes defensivos | 3,4 | 2,3-6,8 |
| Rebotes ofensivos | 5,7 | 3,2-12,9 |
| Robos | 6,5 | 3,7-14,3 |
| Tapas | 7,2 | 3,5-17,2 |
| Minutos | 1,35 | 1,19-2,56 |

Las faltas y los tiros libres son tan raros en el motor (con 11 en cancha)
que su récord suele ser 1 en toda la temporada.

**Corrección (02/12, más tarde):** la primera versión de esta tabla tenía un
error. Cuatro ratings (fg, tp, ft y drb) se llaman igual que estadísticas y la
extracción guardó las estadísticas encima. Las columnas "+ ratings" estaban
infladas en tiros libres (decía 90 %), rebotes (100 % y 60 %) y triples. Esta
es la tabla rehecha; la lectura de abajo, también.

**Lectura:**
- **Lo que depende de la producción** se deduce casi entero de los goles y
  los minutos: tiros intentados, triples intentados, rebotes defensivos,
  pérdidas, tapas recibidas, EWA, VORP y USG%.
- **Los ratings, es decir los arquetipos, pesan mucho en:**
  - de dónde tira: Mid-Range, de 3 % a 55 %; At Rim, de 20 % a 57 %;
  - rebotes: el % de rebotes totales, de 14 % a 44 %;
  - las defensivas: DRtg (de 7 % a 36 %), DBPM, BLK% y +/-.

  Por eso conviene que los retirados tengan sus rasgos: son los que le dan a
  cada uno una línea propia.
- **Los porcentajes de tiro, los tiros libres, las faltas y el On-Off son
  casi puro azar también en el motor.** Generarlos con azar alrededor de lo
  normal para su puesto y sus ratings es lo coherente.

## 3. Dos problemas de la v2.35 que aparecen en las capturas

1. **Asistencias de más en los mediapuntas.**
   - Rodríguez tiene 18,4 asistencias por partido en 2014, y 18,9 en Colón en
     2019 y en 2021. El récord de las 37.007 temporadas del motor es 13,3.
   - En 2025 (Colón, 10 partidos) da 10,9 asistencias y 2,5 puntos por
     partido.
   - **Causa:** la conversión estira en línea recta desde la mediana hasta el
     5 % mejor. Un mediapunta de fútbol con muchas asistencias por partido
     queda muy por encima del techo del motor.
   - **Arreglo:** convertirlas por ranking, de modo que la mejor temporada de
     asistencias del fútbol quede cerca del récord del motor y no lo pase.
   - En los puntos no se hace a propósito: con la opción C, Labruna queda
     arriba del techo de una carrera. Las mejores temporadas de goleadores
     también pasan el récord de una temporada del motor (35,1), por ejemplo
     Boselli con 36,8 en 2010.
2. **Minutos iguales todos los años.**
   - Si la carrera no trae minutos, cada temporada lleva el promedio del
     puesto: Rodríguez tiene 37,4 en todas.
   - El modelo los daría según el rol (titular o suplente), los goles y la
     edad.

## 4. El modelo propuesto: los "gemelos del motor"

Para cada temporada de un retirado o de una leyenda:

1. **Datos de entrada:**
   - puesto y edad;
   - OVR de esa temporada (la progresión) y sus ratings, que salen del OVR,
     la forma y los rasgos;
   - PJ y lo que haya de titularidades, minutos, goles y asistencias;
   - el club y su temporada (la tabla).
2. **Primero se completan los datos reales que falten**, con las relaciones
   del motor:
   - minutos, según las titularidades;
   - asistencias, según el puesto, los goles y los ratings: pase, cerebro y
     centrador suman.
3. **Los gemelos:** las 25 temporadas del motor más parecidas, del mismo
   puesto, en puntos, asistencias, minutos y titularidades por partido, y en
   los ratings.
4. **Se copia su perfil por minuto:** tiros, triples, libres, rebotes,
   robos, tapas, pérdidas, faltas, zonas, hazañas, récords y avanzadas.
   - El promedio de los gemelos, más azar con semilla fija en lo que es azar
     también en el motor (los porcentajes).
   - Armar dos veces da lo mismo.
5. **Se cuadra:**
   - 2 × FG + 3P + FT = PTS exactos;
   - las zonas suman los tiros intentados;
   - los récords quedan arriba del promedio y debajo de los del motor;
   - las hazañas son posibles con los promedios.
6. **Las avanzadas** salen de los gemelos, ajustadas a su producción. Con la
   temporada del club (de las tablas históricas) se ajustan las que dependen
   del equipo: +/-, On-Off, DRtg y DWS.

**Con qué datos se cuenta, según el jugador:**
- **Modernos** (capturas de Transfermarkt): PJ, titularidades, minutos,
  goles y asistencias. Es el mejor caso.
- **1967-1989** (anuarios, si traen jugadores):
  - PJ, titularidades y goles;
  - los minutos, de las formaciones;
  - sin asistencias: las da el modelo.
- **Antiguos** (1932-1966: Labruna, Erico):
  - PJ y goles, si los anuarios los traen;
  - sin asistencias;
  - si en esos años no había cambios (que lo diga el anuario), cada partido
    es de titular y completo.
- **Defensores y arqueros con solo PJ:** todo sale del puesto, los ratings
  (sus rasgos) y la temporada del club.
  - Los goles recibidos y las vallas invictas de los arqueros, si los hay,
    van a DRtg, DWS y +/-.

## 5. Decisiones del usuario

1. ¿Se generan todas las columnas de C, también las avanzadas y los récords?
   Propuesta: sí ("todos los datos deberían quedar completos").
2. Los récords de un partido llevan a un registro de partidos vacío. ¿Se
   acepta, o se dejan vacíos?
3. Arreglar en la v3.0 las asistencias y los minutos de los 10 retirados de
   la planilla con el modelo nuevo.

**Respuesta del usuario (02/12):** "Al final decidí no poner los Game Highs
(revisé una liga con jugadores reales pregenerada y no los pone para
determinados jugadores). El resto, total libertad creativa."

## 6. Lo que se hizo en la v3.0

- **`tools/argentina/conversion/carrera.ts`**, desde `libres.ts`, para cada
  temporada de los 10 retirados con carrera.
  - Todas las columnas de C, menos los récords de un partido.
  - Lo típico: una regresión por puesto con lo que se sabe. Lo propio: el
    desvío de un gemelo, una de las 25 temporadas más parecidas, elegida con
    semilla fija.
- **Base del motor:** `data/argentina/conversion/motor-temporadas.json.gz`.
  - Las 37.007 temporadas de las 4 ligas, sin los récords.
  - La escribe `tools/argentina/conversion/pool-motor.py` desde la salida de
    `fase3/columnas-motor.py`.
- **Asistencias por ranking dentro del puesto**, contra los planteles de
  2026 (`conversion/carrera.json`).
  - Por encima del mejor de 2026 se acercan al récord del motor de a poco,
    sin llegar: las muestras son chicas, 30 a 90 por puesto.
  - Rodríguez: el máximo pasa de 18,9 a 10,7 por partido (récord del motor
    13,3).
- **Minutos y titularidades que no trae la carrera:** del modelo.
  - Rodríguez ya no tiene 37,4 en todas las temporadas: entre 22,7 y 57,9.
  - El techo es el de un titular de 90' (`minutosTitular` de `escala.json`),
    igual que cuando se saben.
- **Puntos, partidos, temporadas y clubes:** como en la v2.35.
- **Control:** `tools/argentina/conversion/control-carrera.ts`.
  - Cada temporada tiene todas las columnas y cuadra: 2 × FG + 3P + FT =
    PTS, zonas, convertidos ≤ intentados, nada negativo.
  - Por partido, contra el récord del motor de su puesto: solo los puntos
    (a propósito, opción C) y con ellos los tiros de campo pasan el récord.
