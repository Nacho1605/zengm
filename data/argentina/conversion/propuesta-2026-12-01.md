# Conversión de goles a puntos: propuesta (01/12/2026)

Fase 3. Pedido del usuario: convertir goles a puntos del motor. Su
metodología, en cuatro pasos:
- simular ligas de 20 temporadas o más con box scores;
- analizar a los jugadores por puesto y los totales de carrera;
- sacar cuánto vale un gol, una asistencia, un minuto;
- un margen de azar ("un 1 a 0 puede significar un 88-73, 79-77, 86-81").

## Lo que ya decidió el usuario

- **La diferencia entre épocas se ve.** En 1932-1940 se hacían 1,98 goles por
  equipo y por partido; en 1956-1966, 1,45. La conversión es una sola para
  todos los años, no una por temporada.
- **La tabla de goleadores históricos es el parámetro de lo difícil**
  (`goleadores-historicos.json`):
  - Labruna y Erico, casi imposibles de superar, manteniendo la distancia de
    la lista;
  - Palermo, el único del siglo XXI en el top 22;
  - el segundo del siglo XXI aparece recién en el puesto 23.
- **Revisar también** PPG, APG, SPG, etc.

## Lo que mide el motor (liga 2041 del usuario: `escala-motor-liga-2041.md`)

- **Equipos:** unos 111 puntos por partido, estable desde 2029 (105 en 2026).
  Empates: 3,4 %; en el fútbol de 1932-1966, 24,4 %.
- **Por puesto:** en el motor anotan todos.
  - Puntos por partido: arquero 2,5, central 3,0, lateral 3,1, pivote 3,8,
    mediocentro 4,4, extremo 5,5, delantero 6,2, mediapunta 6,4.
  - Minutos por partido: 38 a 42, no 90.
- **Récords de una temporada:**
  - 26,7 puntos por partido (Dómina, 2034);
  - 11,4 asistencias por partido (Aranda);
  - 2,0 robos por partido;
  - 4,7 tapas por partido (un arquero).
- **Carreras (14 temporadas, unos 590 partidos):**
  - el mejor, Cantizano, 11.468 puntos (19,2 por partido);
  - el 10.º, 8.179; el 22.º, 6.897 (60 % del primero);
  - la forma se parece a la de los goleadores (el 22.º, 62 % de Labruna).
  - Los mejores seguían en actividad: una carrera entera daría unos 16.000.

## Correcciones a la metodología

1. **Para los partidos alcanzan pocas temporadas, pero para las carreras
   hacen falta largas.** Con una liga de 20 temporadas o más se mide el techo
   de una carrera entera (el número clave para Labruna). Los box scores, solo
   de algunas temporadas (Settings, "Save Old Box Scores"), para que el
   archivo no pase de unos cientos de MB.
2. **"Cuánto vale un gol" no sirve como promedio:** un central sin goles igual
   suma unos 3 puntos por partido. Por temporada, equivalencias por ranking
   dentro del puesto: el delantero que hizo más goles que el 90 % de los
   delanteros recibe los puntos del 90 % de los delanteros del motor.
   Asistencias y minutos, igual.
3. **Partidos:** una franja por resultado, sorteada entre resultados reales
   del motor.
   - El empate queda empate.
   - La diferencia de goles da la franja de diferencia: 1 gol, 1 a 9 puntos;
     2, 9 a 18; 3, 18 a 25; 4, 25 a 33; 5 o más, 33 o más.
   - El total de goles da la franja de total: 0 goles, 154 a 192 puntos; 3
     goles, 215 a 224; 7 o más, 247 o más.
   - Se sortea una vez, con semilla fija, y se guarda.
4. **Robos, tapas, rebotes:** el fútbol no los mide. En las carreras
   históricas quedan vacíos (decisión del 30/11: "las columnas que faltan se
   ven vacías"), no se inventan.

## La tensión: totales o promedios

Con los partidos tal cual (decisión del 30/11), no se pueden cumplir las dos
cosas a la vez:
- **Que Labruna y Erico sean casi imposibles de superar en el total.** Tienen
  que quedar arriba del techo de una carrera del motor (unos 16.000). Con
  515 partidos, Labruna necesita unos 34 puntos por partido. Erico (325
  partidos, casi los mismos goles) necesita 54, y Bernabé Ferreyra 60. El
  récord de una temporada del motor es 26,7.
- **Que los promedios sean creíbles.** Con promedios de récord del motor,
  Labruna queda en unos 6.000 a 7.000 puntos, y los mejores del motor lo
  pasan en 8 a 10 temporadas.

| | Goles | PJ | A: totales primero | C: partidos en la escala del motor (×1,26) |
|---|---|---|---|---|
| Labruna | 295 | 515 | 17.600 (34 por partido) | 17.600 en 649 PJ (27 por partido) |
| Erico | 293 | 325 | 17.500 (54) | 17.500 en 410 PJ (43) |
| Bernabé Ferreyra | 235 | 234 | 14.000 (60) | 14.000 en 295 PJ (48) |
| Palermo | 227 | 329 | 13.500 (41) | 13.500 en 415 PJ (33) |
| Pizzuti (22.º) | 182 | 349 | 10.900 (31) | 10.900 en 440 PJ (25) |

- **A:** respeta la tabla y la distancia (proporcional a los goles), pero los
  promedios de las leyendas quedan muy por encima de los récords del motor.
- **B (promedios creíbles):** las leyendas quedan con totales que el motor
  supera; no respeta el pedido.
- **C:** como A, pero los partidos se llevan a la escala del motor (43 por
  temporada contra 30 a 36 de entonces). Los promedios bajan un 20 %.
  Cambia la decisión del 30/11 ("partidos tal cual").
- En cualquier caso, Erico promedia 1,58 veces lo de Labruna: es la
  distancia real de la tabla (0,90 goles por partido contra 0,57).

Los números son estimados: el techo de 16.000 sale de una liga de 14
temporadas armada con la v2.30. Se recalculan con las ligas nuevas del
usuario.

## Con las cuatro ligas nuevas (02/12/2026)

Ver `informe-ligas-2026-12-02.md`: cuatro corridas de la v2.34.12, 50
temporadas en total y 7.752 partidos de temporada regular con box score.
- **Lo mismo que en la de la v2.30:**
  - unos 111 puntos por equipo (105 en 2026, 111-112 desde 2029);
  - las mismas franjas de partido, con diferencias de un punto;
  - los mismos promedios por puesto.
- **Techo de una carrera entera:** unos 15.700 puntos (Leonel Flores en la
  liga 2040, proyectado a los 36 años con la curva de edad de los
  goleadores).
- **Récord de una temporada:** 35,1 por partido (Flores, la misma liga); el
  resto, 26 o menos.
- **Mejor promedio de una carrera:** 21,1 por partido (Flores).
- **Con Labruna un 10 % arriba del techo:** 17.300 puntos, 58,6 por gol de
  carrera.
  - Opción A, partidos tal cual: Labruna 33,6 por partido, Erico 52,9.
  - Opción C, partidos ×1,26: Labruna 26,6, Erico 41,8. Labruna queda
    arriba de cualquier promedio de carrera del motor y abajo del récord de
    una temporada.
- **La época se ve** con una sola conversión: la mediana de un partido de
  los años 30 da 229 puntos; la de los 60, 211.
- **El cara a cara mezcla goles y puntos** (Boca-River en la liga 2040:
  107-104 de goles más 3.047-2.946 de puntos). Hay que convertirlo.

