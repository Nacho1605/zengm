# Escala de conversión de goles a puntos (v2.35, 02/12/2026)

El usuario dio libertad creativa ("Te doy total libertad creativa", 02/12) para
elegir entre las opciones de `propuesta-2026-12-01.md`. Claude eligió la **C**,
la que venía recomendando. Datos: las cuatro ligas simuladas por el usuario
(`informe-ligas-2026-12-02.md`), los partidos de 1932-1966, los planteles 2026
(`futbol-2026.json`) y la tabla de goleadores de Primera
(`goleadores-historicos.json`, los 98 de 100 goles o más).

**Cambios después (lo de abajo es la v2.35, para la historia):**
- v3.2: techo de carrera +2 % (pedido del usuario): cada gol 59,82 (antes 58,64).
- v3.3.3: cada gol un 7 % menos, 55,63, con la base por puesto igual (pedido
  del usuario del 03/12: "solicito que se rebajen los totales en un 7%...
  quedan promedios bastante irreales como Arsenio Erico, 67 puntos por partido
  en 1938"). Erico 17.466 → 16.245 puntos (1938: 67,7 → 62,9 por partido),
  Labruna 19.164 → 17.935; arqueros y defensores sin goles, igual. Los
  partidos siguen ×43/34 con tope de 43 (el usuario, 03/12: "mantenemos los
  partidos y titulares multiplicados por 1,26").

Archivos:
- `escala.json`: los números; lo escribe `tools/argentina/conversion/calibrar.py`
  (con las ligas simuladas, que no están en el repositorio; `--desde-escala`
  recalcula los puntos por gol con lo que ya guarda `escala.json`).
- `tools/argentina/conversion/escala.ts`: aplica la escala al armar.
- `tools/argentina/conversion/control-escala.ts`: control de los partidos.

## Partidos (cara a cara 1932-1966 y finales)

- **Franjas:** el total de goles da una franja del total de puntos y la
  diferencia de goles, una franja de la diferencia de puntos, con las mismas
  proporciones de partidos que el fútbol de 1932-1966. Adentro de la franja,
  un sorteo con semilla fija entre los partidos reales del motor.
- **Época:** una sola tabla para todos los años, así que se ve.
- **Partidos dados por ganados:** ganan por la mínima, con los goles de la
  cancha. Los no jugados no suman puntos.
- **Control** (los 9.157 partidos con resultado):
  - ningún ganador cambia; los 2.235 empates siguen empatados;
  - diferencia media de puntos según la de goles: 1 gol, 5,4; 2, 13,2;
    3, 20,8; 4, 28,0; 5 o más, 38,6;
  - puntos por partido (los dos equipos): años 30, 226,9; 40, 226,1;
    50, 221,3; 60, 215,6.

## Jugadores (hoy, los 10 retirados con carrera; después, las leyendas)

- **Partidos:** una temporada de 34 partidos de fútbol son las 43 del motor:
  ×1,2647, con 43 como máximo. Titularidades, igual.
- **Puntos: cada gol vale 58,643, más una base por partido del motor
  según el puesto.**
  - El valor del gol sale de la tabla de goleadores. Labruna queda un 10 %
    arriba del techo de una carrera entera del motor (15.727), así que es casi
    imposible de superar, y cada goleador queda en proporción a sus goles.
  - La base hace que el jugador típico de cada puesto en 2026 tenga los
    puntos por partido del típico del motor; nunca es negativa.
  - Los goles del ascenso valen menos (la tabla de goleadores es solo de
    Primera): la mitad los de segunda, la cuarta parte los de tercera.
- **Asistencias:** como en el motor, por puesto. La mediana y el 5 % mejor de
  2026 caen en los del motor, y nunca menos que el 10 % más flojo del motor.
- **Minutos:** un titular de 90' tiene los minutos de un titular del motor
  (unos 57 por partido), en proporción a sus minutos por partido.
- **Rebotes, robos, tapas y lo demás:** vacíos (el fútbol no los mide).

| Puesto | Base de puntos por partido | Mediana de puntos del motor | Valor de una asistencia | Mediana de asistencias del motor |
|---|---|---|---|---|
| Arquero | 2,698 | 2,7 | 22,39 | 0,65 |
| Central #2 | 1,316 | 2,8 | 7,481 | 0,65 |
| Central #6 | 1,148 | 2,5 | 9,883 | 0,6 |
| Lateral | 1,524 | 2,6 | 13,489 | 0,63 |
| Pivote | 2,977 | 3,0 | 29,404 | 0,74 |
| Mediocentro | 2,655 | 3,9 | 33,834 | 0,7 |
| Mediapunta | 2,495 | 6,3 | 60,096 | 2,7 |
| Extremo | 0,971 | 5,2 | 44,945 | 1,05 |
| Delantero | 0,0 | 5,7 | 15,844 | 0,63 |

## Los retirados en el motor (v2.35)

| Jugador | Puesto | PJ | Puntos | Por partido | Asistencias |
|---|---|---|---|---|---|
| Luis Miguel Rodríguez | Mediapunta | 667 | 10.183 | 15,3 | 4.932 |
| Mauro Boselli | Delantero | 301 | 6.100 | 20,3 | 361 |
| Lautaro Acosta | Extremo | 549 | 4.053 | 7,4 | 1.900 |
| Gustavo Bou | Delantero | 243 | 3.284 | 13,5 | 367 |
| Cristian Lema | Central | 443 | 2.400 | 5,4 | 371 |
| Mariano Andujar | Arquero | 481 | 1.297 | 2,7 | — |
| Luciano Aued | Mediocentro | 321 | 1.030 | 3,2 | 840 |
| Rafael Pérez | Central | 158 | 443 | 2,8 | 103 |
| Sergio Romero | Arquero | 96 | 258 | 2,7 | — |
| Carlos Sánchez | Pivote | 65 | 194 | 3,0 | 48 |

Solo lo jugado en clubes del archivo (lo de afuera es hiato). Arqueros sin
asistencias en sus capturas.

## Las leyendas con esta escala (no están en el archivo)

Como delanteros (base 0), con los partidos ×1,2647.

| Puesto | Jugador | Goles | PJ | Puntos | PJ en el motor | Por partido |
|---|---|---|---|---|---|---|
| 1 | Ángel Labruna | 295 | 515 | 17.300 | 651 | 26,6 |
| 2 | Arsenio Erico | 293 | 325 | 17.182 | 411 | 41,8 |
| 3 | Herminio Masantonio | 253 | 358 | 14.837 | 453 | 32,8 |
| 6 | Bernabé Ferreyra | 235 | 234 | 13.781 | 296 | 46,6 |
| 9 | Martín Palermo | 227 | 329 | 13.312 | 416 | 32,0 |
| 16 | Carlos Bianchi | 206 | 324 | 12.080 | 410 | 29,5 |
| 22 | Juan José Pizzuti | 182 | 349 | 10.673 | 441 | 24,2 |
| 23 | José Sand | 175 | 374 | 10.263 | 473 | 21,7 |
| 33 | Diego Maradona | 151 | 241 | 8.855 | 305 | 29,0 |
| 44 | Evaristo Barrera | 136 | 142 | 7.975 | 180 | 44,3 |
| 69 | Marco Ruben | 115 | — | 6.744 | — | — |
| 77 | Isidro Lángara | 110 | 121 | 6.451 | 153 | 42,2 |
| 84 | Mariano Pavone | 104 | 334 | 6.099 | 422 | 14,5 |

En el motor: la mejor carrera de las cuatro ligas, 11.641 en 14 temporadas
(21,1 por partido); el techo proyectado, 15.727; el récord de una temporada,
35,1 por partido.

## Pendiente

- **Las leyendas en el archivo:** hacen falta sus goles y partidos por
  temporada (los anuarios), el año de nacimiento y el puesto.
- **Totales de cada temporada histórica de los clubes** (puntos a favor y en
  contra), si el usuario los quiere ver.
