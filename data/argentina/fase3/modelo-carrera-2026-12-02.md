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
| FGA por partido | 98 % | 98 % | 98 % | 98 % | 80 % | 98 % |
| FG% | 4 % | 17 % | 3 % | 17 % | 1 % | 15 % |
| 3PA por partido | 86 % | 96 % | 85 % | 96 % | 54 % | 95 % |
| 3P% | 3 % | 8 % | 3 % | 8 % | 1 % | 8 % |
| FTA por partido | 28 % | 90 % | 28 % | 90 % | 23 % | 90 % |
| FT% | 2 % | 23 % | 2 % | 23 % | 2 % | 23 % |
| ORB por partido | 66 % | 80 % | 66 % | 80 % | 65 % | 80 % |
| DRB por partido | 81 % | 100 % | 81 % | 100 % | 81 % | 99 % |
| TOV por partido | 69 % | 82 % | 68 % | 82 % | 63 % | 82 % |
| STL por partido | 67 % | 79 % | 67 % | 79 % | 65 % | 79 % |
| BLK por partido | 41 % | 63 % | 40 % | 63 % | 40 % | 62 % |
| BA por partido | 81 % | 82 % | 80 % | 82 % | 68 % | 82 % |
| PF por partido | 25 % | 27 % | 25 % | 27 % | 25 % | 27 % |
| +/- por partido | 6 % | 36 % | 5 % | 35 % | 1 % | 35 % |
| Tiros At Rim (parte de FGA) | 20 % | 54 % | 20 % | 54 % | 13 % | 54 % |
| Low Post (parte) | 5 % | 17 % | 5 % | 16 % | 2 % | 16 % |
| Mid-Range (parte) | 3 % | 37 % | 3 % | 37 % | 1 % | 37 % |
| At Rim % | 3 % | 12 % | 2 % | 12 % | 0 % | 11 % |
| DD por partido | 36 % | 44 % | 25 % | 35 % | 8 % | 34 % |
| TD por partido | 5 % | 7 % | 3 % | 5 % | 0 % | 5 % |
| PER | 53 % | 67 % | 49 % | 66 % | 28 % | 62 % |
| EWA por partido | 73 % | 90 % | 66 % | 86 % | 24 % | 84 % |
| AST% | 79 % | 81 % | 27 % | 45 % | 14 % | 45 % |
| BLK% | 3 % | 30 % | 3 % | 30 % | 2 % | 29 % |
| DRB% | 12 % | 60 % | 12 % | 60 % | 12 % | 59 % |
| ORB% | 8 % | 29 % | 8 % | 28 % | 7 % | 28 % |
| STL% | 14 % | 29 % | 14 % | 29 % | 13 % | 29 % |
| TRB% | 14 % | 64 % | 14 % | 64 % | 13 % | 63 % |
| USG% | 69 % | 79 % | 69 % | 79 % | 29 % | 77 % |
| ORtg | 10 % | 25 % | 9 % | 25 % | 6 % | 23 % |
| DRtg | 7 % | 36 % | 7 % | 36 % | 4 % | 36 % |
| +/- cada 100 | 3 % | 26 % | 3 % | 26 % | 2 % | 27 % |
| On-Off | 5 % | 7 % | 5 % | 7 % | 4 % | 7 % |
| OWS por partido | 49 % | 69 % | 42 % | 66 % | 23 % | 65 % |
| DWS por partido | 45 % | 63 % | 44 % | 63 % | 39 % | 63 % |
| OBPM | 56 % | 69 % | 52 % | 66 % | 27 % | 64 % |
| DBPM | 31 % | 53 % | 22 % | 48 % | 16 % | 47 % |
| VORP por partido | 75 % | 89 % | 66 % | 84 % | 37 % | 83 % |
| Asistencias por partido | (dato) | (dato) | 64 % | 75 % | 53 % | 75 % |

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

**Lectura:**
- **Lo que depende de la producción** se deduce casi entero de los goles y
  los minutos: tiros intentados, triples intentados, rebotes defensivos,
  pérdidas, tapas recibidas, EWA, VORP y USG%.
- **Los ratings, es decir los arquetipos, pesan mucho en:**
  - tiros libres intentados: de 28 % a 90 %;
  - rebotes: el % de rebotes defensivos, de 12 % a 60 %;
  - de dónde tira: Mid-Range, de 3 % a 37 %;
  - las defensivas: DRtg, DBPM, BLK% y +/-.

  Por eso conviene que los retirados tengan sus rasgos: son los que le dan a
  cada uno una línea propia.
- **Los porcentajes de tiro, las faltas y el On-Off son casi puro azar
  también en el motor.** Generarlos con azar alrededor de lo normal para su
  puesto y sus ratings es lo coherente.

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
