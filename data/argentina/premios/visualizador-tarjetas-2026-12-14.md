# Tarjetas de premios del visualizador (14/12/2026)

Pedido del usuario: "Revisá las tarjetas del visualizador con la nueva versión". Revisión con el visualizador real (https://icamcmusic-ship-it.github.io/bbgm-league-explorer/), abierto en un navegador sin pantalla con el archivo, y sus propias funciones (`AwardScore.race` y `AwardScore.robbed`, las que usa `cardgame-programs.js`): `tools/argentina/visualizador-tarjetas.cjs`.

Archivos: la v3.7.3.3 y el borrador v.3.7.3.3.1 (la v3.7.3.3 con el DPOY 1947 otra vez de Rossi). Las tarjetas son las mismas en los dos (22); el DPOY 1947 no da tarjeta en ninguno.

## Qué mira el visualizador

- Tarjetas de premios para: MVP, DPOY, CB, FB, GoldenBoot, GoldenGlove, MID, N10, STR, WNG, SUB (el Playmaker no: su fórmula usa `astp`, que el visualizador no conoce; los equipos ideales y el FMVP tampoco dan carreras).
- Una carrera por premio y temporada con ganador y lugares 2 a 5 guardados (1931-1989): 566. Puntaje = la fórmula guardada en cada temporada (desde la v3.7.3.3, la del puesto principal; antes, −1000 para todos).
- "Photo finish": el ganador saca entre 0 y 3 % más que el 2.º. "Robbed": solo en esas carreras, el mejor caso fuerte entre los lugares 2 a 5.

## Resultado

- Carreras: el ganador saca más de 3 % al 2.º en 366, entre 0 y 3 % en 13, y el 2.º saca más que el ganador en 187 (premios a mano: el ganador no sale de la fórmula; el visualizador no arma tarjeta).
- Tarjetas: 22 (13 "Photo finish" y 9 "Robbed"). Con la fórmula −1000 eran unas 500 llegadas de 0,0 %.

| Tipo | Año | Premio | Jugador | Texto |
|---|---|---|---|---|
| Photo finish | 1948 | MVP | Norberto Méndez | by 0.2% over Llamil Simes |
| Robbed | 1948 | MVP | Llamil Simes | 2.º: Led the winner in PPG, RPG, PER, TS% and BPM; lost by 0.2% |
| Photo finish | 1951 | DPOY | Higinio Florentino García | by 0.8% over Ernesto Gutiérrez |
| Photo finish | 1970 | DPOY | Rubén José Suñe | by 1.1% over Roberto Domingo Rogel |
| Robbed | 1970 | DPOY | Raúl Alberto Poncio | 5.º: Led the winner in DWS, STL+BLK, BPG, DRPG, DBPM and DRtg; played 1 more game; lost by -77.0% |
| Photo finish | 1989 | DPOY | Juan Simón | by 2.5% over Guillermo Daniel Ríos |
| Robbed | 1989 | DPOY | Sergio Zanetti | 4.º: Led the winner in DWS, SPG, DBPM and DRtg; played 3 more games; lost by -29.1% |
| Photo finish | 1934 | GoldenBoot | Evaristo Barrera | by 2.0% over Agustín Cosso |
| Robbed | 1934 | GoldenBoot | Agustín Cosso | 2.º: Led the winner in APG, TS%, WS, WS/48 and BPM; played 2 more games; lost by 2.0% |
| Photo finish | 1949 | GoldenBoot | Juan José Pizzuti | by 1.1% over Llamil Simes |
| Robbed | 1949 | GoldenBoot | Llamil Simes | 2.º: Led the winner in PPG, RPG, APG, PER, WS, WS/48 and BPM; team win% .250 higher; lost by 1.1% |
| Photo finish | 1961 | GoldenBoot | José Sanfilippo | by 2.0% over Luis Artime |
| Photo finish | 1962 | GoldenBoot | Luis Artime | by 0.4% over José Sanfilippo |
| Robbed | 1962 | GoldenBoot | José Sanfilippo | 2.º: Led the winner in PER, TS%, WS, WS/48 and BPM; played 1 more game; lost by 0.4% |
| Photo finish | 1977 | GoldenBoot | Roque Avallay | by 2.9% over Norberto Outes |
| Robbed | 1977 | GoldenBoot | Norberto Outes | 2.º: Led the winner in PPG, APG, PER and TS%; team win% .207 higher; lost by 2.9% |
| Photo finish | 1953 | GoldenGlove | Amadeo Carrizo | by 2.1% over Julio Elías Musimessi |
| Robbed | 1953 | GoldenGlove | Julio Elías Musimessi | 2.º: Led the winner in DWS, DRPG, DBPM and DRtg; lost by 2.1% |
| Photo finish | 1975 | GoldenGlove | Ubaldo Fillol | by 0.1% over Hugo Orlando Gatti |
| Robbed | 1975 | GoldenGlove | Hugo Orlando Gatti | 2.º: Led the winner in DWS, BPG, DRPG, DBPM and DRtg; lost by <0.1% |
| Photo finish | 1977 | GoldenGlove | Ubaldo Fillol | by 1.6% over Héctor Miguel Zelada |
| Photo finish | 1988 | SUB | Abel Eduardo Balbo | by 2.4% over Marcelo Fabián Espina |

Dos tarjetas "Robbed" dicen "lost by" con un número negativo (Poncio, DPOY 1970, −77,0 %; Zanetti, DPOY 1989, −29,1 %): el visualizador supone que el ganador siempre encabeza la fórmula ("BBGM gives the award to the leader in its formula score") y, cuando una mención saca más, escribe la diferencia en negativo. Lo mismo en la lista "Most robbed" de la página de premios: 549 casos fuertes, 498 con el "robado" por encima del ganador (el más grande, −450 %: Brindisi sobre Juan José López, MID 1975). Es la diferencia entre la historia elegida a mano y una sola fórmula por premio (el visualizador no sabe de puestos).

## Prueba: sin fórmula en las temporadas 1931-1989 (no aplicada)

Sin la fórmula en las temporadas guardadas, el visualizador deja de puntuar los premios propios (los de puesto, el Botín, el Guante, el SUB), pero el MVP y el DPOY pasan a medirse con las fórmulas de básquet del juego: 13 tarjetas y 169 casos fuertes de "robado", 156 negativos. No mejora: queda como está.

## DPOY 1947

Con Rossi (borrador v.3.7.3.3.1) el 2.º es Vaghi, que con la fórmula (la del central, para todos) saca 23 % más: no hay tarjeta. Con Vaghi (v3.7.3.3), le sacaba 70 % al 2.º (José Ramos).
