# Cuatro ligas simuladas por el usuario (02/12/2026): escala del motor y salud de la liga

Archivos del usuario (no se guardan en el repositorio; se leen, no se importan),
cuatro corridas independientes de la **v2.34.12** (traen el cara a cara de
1932-1966, Javier Báez y Lautaro Acosta retirado), exportadas en la
pretemporada:
- `BBGM_Argentina_2037_preseason.json.gz`: sha256 `255b3043beed18721af912821d99591098b59da36747824fce0059e2438c3176`
- `BBGM_Argentina_2038_preseason.json.gz`: sha256 `fefe06501983995a893804e110d0fb9ed30e542e11c373820a8fe5d746b8f584`
- `BBGM_Argentina_2039_preseason.json.gz`: sha256 `799bcea5867ee6e90f030693d8fc2df0a1a91e67ebbdc7ba497147bc843d79a9`
- `BBGM_Argentina_2040_preseason.json.gz`: sha256 `24651033730ffca892c7fbe00fae339bf7d5fb48b5b3575fa71a43a1c69409a4`

Cada una guardó los box scores de sus últimas 3 temporadas ("Save Old Box
Scores": 2 temporadas pasadas). Para comparar, la liga "v230-2041": la segunda
simulación del usuario, armada con la v2.30, con todos los box scores.

Herramientas: `tools/argentina/conversion/resumen-simulacion.py` (resumen chico
de cada liga) e `informe-simulaciones.py` (este informe);
`tools/argentina/simulacion/sim-escala.mjs` (salud de la liga).

| Liga | Temporadas jugadas | Partidos con box score | Filas de jugador |
|---|---|---|---|
| 2037 | 11 (2026-2036) | 1983 | 10016 |
| 2038 | 12 (2026-2037) | 1983 | 10831 |
| 2039 | 13 (2026-2038) | 1983 | 11847 |
| 2040 | 14 (2026-2039) | 1983 | 12642 |
| v230-2041 | 14 (2026-2039) | 9254 | 12569 |

## 1. Puntos por equipo y por partido, por temporada

| Temporada | 2037 | 2038 | 2039 | 2040 | v230-2041 |
|---|---|---|---|---|---|
| 2026 | 105,7 | 106,6 | 105,1 | 105,2 | 105,6 |
| 2027 | 108,2 | 107,8 | 107,5 | 106,5 | 108,5 |
| 2028 | 109,1 | 109,5 | 109,3 | 109,5 | 109,7 |
| 2029 | 109,9 | 111,3 | 110,4 | 110,1 | 111,0 |
| 2030 | 110,9 | 112,0 | 111,4 | 111,8 | 112,4 |
| 2031 | 111,3 | 112,4 | 111,5 | 111,8 | 112,1 |
| 2032 | 112,4 | 113,5 | 112,0 | 111,5 | 112,6 |
| 2033 | 112,4 | 112,2 | 112,4 | 111,6 | 112,3 |
| 2034 | 111,8 | 112,8 | 111,8 | 111,5 | 112,1 |
| 2035 | 112,3 | 112,5 | 111,7 | 111,9 | 112,1 |
| 2036 | 111,6 | 112,4 | 111,8 | 111,8 | 111,6 |
| 2037 |  | 111,2 | 110,8 | 110,7 | 110,7 |
| 2038 |  |  | 110,6 | 110,8 | 110,7 |
| 2039 |  |  |  | 109,3 | 110,8 |

## 2. Partidos: el motor (7752 de temporada regular, ligas nuevas) contra el fútbol de 1932-1966 (9157)

- Motor: 111,3 puntos por equipo (desvío 12,1); el local gana el 60,3 %, empata el 3,7 %.
- Fútbol: 1,7 goles por equipo; el local gana el 50,4 %, empata el 24,4 %.

| Diferencia de goles | Partidos del fútbol | Diferencia de puntos (franja del motor) |
|---|---|---|
| 1 | 42,1 % | 1 a 9 |
| 2 | 29,5 % | 9 a 18 |
| 3 | 16,0 % | 18 a 25 |
| 4 | 7,4 % | 25 a 32 |
| 5 o más | 5,0 % | 32 a 68 |

| Goles en el partido | Partidos del fútbol | Puntos en el partido (franja del motor) |
|---|---|---|
| 0 | 5,0 % | 151 a 193 |
| 1 | 10,3 % | 193 a 205 |
| 2 | 20,2 % | 205 a 216 |
| 3 | 18,9 % | 216 a 224 |
| 4 | 17,7 % | 224 a 233 |
| 5 | 11,9 % | 233 a 241 |
| 6 | 7,7 % | 241 a 248 |
| 7 | 4,4 % | 248 a 255 |
| 8 o más | 3,9 % | 255 a 295 |

Por década (con una sola conversión para todos los años, la época se ve):

| Década | Goles por partido | Puntos por partido con la franja del motor (mediana) |
|---|---|---|
| 1930 | 3,9 | 229 |
| 1940 | 3,8 | 229 |
| 1950 | 3,3 | 220 |
| 1960 | 2,7 | 211 |

## 3. Por puesto, por partido (temporadas de 10 partidos o más, ligas nuevas)

| Puesto | Temporadas | PPG | APG | RPG | SPG | BPG | MPG | PPG: mediana / 90 % / 99 % / máximo |
|---|---|---|---|---|---|---|---|---|
| Arquero | 2575 | 2,5 | 0,6 | 4,8 | 0,5 | 1,3 | 40,2 | 2,7 / 3,9 / 4,7 / 7,7 |
| Central #2 | 4143 | 2,9 | 0,6 | 3,4 | 0,4 | 0,7 | 41,3 | 2,8 / 4,9 / 8,8 / 15,8 |
| Central #6 | 2969 | 2,6 | 0,6 | 2,7 | 0,4 | 0,6 | 38,5 | 2,5 / 4,6 / 7,6 / 13,0 |
| Lateral | 5874 | 3,0 | 0,7 | 1,5 | 0,4 | 0,2 | 38,2 | 2,6 / 5,8 / 10,4 / 17,0 |
| Pivote | 3892 | 3,6 | 1,1 | 1,8 | 0,4 | 0,2 | 40,4 | 3,0 / 7,1 / 13,2 / 20,1 |
| Mediocentro | 3881 | 4,5 | 1,0 | 1,5 | 0,3 | 0,2 | 37,7 | 3,9 / 8,8 / 14,9 / 25,9 |
| Mediapunta | 4534 | 6,6 | 3,3 | 1,2 | 0,2 | 0,2 | 42,0 | 6,3 / 12,5 / 19,4 / 25,1 |
| Extremo | 5519 | 5,7 | 1,6 | 1,1 | 0,2 | 0,2 | 39,4 | 5,2 / 10,9 / 17,5 / 35,1 |
| Delantero | 5562 | 6,2 | 0,7 | 1,5 | 0,2 | 0,3 | 38,1 | 5,7 / 12,3 / 17,3 / 22,1 |

## 4. Récords de una temporada (20 partidos o más, ligas nuevas)

- **Puntos por partido:** Leonel Flores (Extremo, 2037, liga 2040) 35,1; Leonel Flores (Extremo, 2038, liga 2040) 32,2; Leonel Flores (Extremo, 2036, liga 2040) 32,0; Leonel Flores (Extremo, 2039, liga 2040) 28,8; Tobías Andrada (Mediocentro, 2034, liga 2038) 25,9
- **Asistencias por partido:** Lautaro Agustín Godoy (Mediapunta, 2034, liga 2039) 13,3; Lautaro Agustín Godoy (Mediapunta, 2030, liga 2039) 11,9; Lautaro Agustín Godoy (Mediapunta, 2037, liga 2039) 11,7; Lautaro Agustín Godoy (Mediapunta, 2032, liga 2039) 11,7; Thiago Almada (Mediapunta, 2030, liga 2040) 11,3
- **Rebotes por partido:** Ayrton Martínez (Arquero, 2032, liga 2038) 11,9; Santiago Beltrán (Arquero, 2029, liga 2039) 11,7; Ayrton Martínez (Arquero, 2033, liga 2038) 11,6; Pepe Bíttolo (Arquero, 2035, liga 2037) 11,5; Santiago Beltrán (Arquero, 2027, liga 2039) 11,4
- **Robos por partido:** Tadeo Camacho (Lateral, 2038, liga 2040) 2,3; Milton Delgado (Pivote, 2034, liga 2039) 2,3; Ignacio Ovando (Central #2, 2037, liga 2040) 2,2; Milton Delgado (Pivote, 2033, liga 2039) 2,1; Tadeo Camacho (Lateral, 2037, liga 2040) 2,1
- **Tapas por partido:** Santiago Beltrán (Arquero, 2027, liga 2039) 4,7; Ayrton Martínez (Arquero, 2031, liga 2040) 4,3; Santiago Beltrán (Arquero, 2029, liga 2039) 4,3; Tomás Palacios (Central #6, 2027, liga 2038) 4,3; Álvaro Montero (Arquero, 2027, liga 2037) 4,2
- **Puntos en una temporada:** Leonel Flores (2037, liga 2040) 1.510 en 43; Leonel Flores (2038, liga 2040) 1.384 en 43; Leonel Flores (2036, liga 2040) 1.248 en 39; Tobías Andrada (2034, liga 2038) 1.112 en 43; Julián Fernández (2035, liga 2037) 1.081 en 43

## 5. Carreras: lo jugado en cada simulación

| Liga | Temporadas | 1.º | 10.º | 22.º | El 1.º |
|---|---|---|---|---|---|
| 2037 | 11 | 8.792 | 6.359 | 5.312 | Julián Fernández (Extremo, 22 años en 2026, 471 PJ, 18,7 por partido) |
| 2038 | 12 | 9.209 | 6.328 | 5.600 | Tobías Andrada (Mediocentro, 19 años en 2026, 509 PJ, 18,1 por partido) |
| 2039 | 13 | 9.940 | 7.628 | 6.357 | Lautaro Agustín Godoy (Mediapunta, 23 años en 2026, 535 PJ, 18,6 por partido) |
| 2040 | 14 | 11.641 | 7.782 | 6.606 | Leonel Flores (Extremo, 19 años en 2026, 552 PJ, 21,1 por partido) |
| v230-2041 | 14 | 11.468 | 8.179 | 6.897 | Giovanni Cantizano (Extremo, 19 años en 2026, 596 PJ, 19,2 por partido) |

### Edad: cuánto mantiene un goleador (promedio por partido contra su mejor temporada)

| Edad | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 | 37 | 38 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| % de su mejor año | 22,3 | 31,9 | 41,0 | 49,7 | 60,8 | 70,3 | 78,7 | 81,2 | 83,3 | 84,5 | 83,4 | 82,0 | 81,7 | 78,5 | 75,2 | 71,7 | 70,0 | 63,1 | 63,2 | 66,5 |
| Temporadas | 56 | 119 | 174 | 223 | 257 | 270 | 297 | 318 | 323 | 318 | 307 | 296 | 267 | 241 | 218 | 191 | 146 | 110 | 69 | 45 |

### Proyección de una carrera entera (los 3 mejores de cada liga nueva, hasta los 36 años)

| Liga | Jugador | Edad en la última temporada | Hasta ahora | Proyectado a los 36 |
|---|---|---|---|---|
| 2040 | Leonel Flores | 32 | 11.641 | 15.727 |
| 2037 | Leonel Flores | 29 | 8.604 | 14.416 |
| 2038 | Tobías Andrada | 30 | 9.209 | 14.038 |
| 2040 | Facundo Guch | 32 | 10.529 | 13.182 |
| 2040 | Tomás Aranda | 32 | 9.955 | 13.177 |
| 2039 | Ian Subiabre | 31 | 9.012 | 12.600 |
| 2037 | Julián Fernández | 32 | 8.792 | 12.533 |
| 2038 | Agustín Módica | 34 | 9.178 | 10.775 |
| 2039 | Lautaro Agustín Godoy | 35 | 9.940 | 10.702 |
| 2037 | Facundo Gulli | 31 | 7.743 | 10.686 |
| 2038 | Alex Luna | 33 | 8.581 | 10.411 |
| 2039 | Alex Luna | 34 | 9.350 | 9.350 |

## 6. La tabla de goleadores en la escala del motor

Techo estimado de una carrera entera en el motor: **15.727** (la mejor proyección de arriba). Labruna, un 10 % arriba (casi imposible de superar); cada uno, en proporción a sus goles.

| Puesto | Jugador | Goles | PJ | Puntos | A: por partido (PJ tal cual) | C: por partido (PJ ×1,3) |
|---|---|---|---|---|---|---|
| 1 | Ángel Labruna | 295 | 515 | 17.300 | 33,6 | 26,6 |
| 2 | Arsenio Erico | 293 | 325 | 17.183 | 52,9 | 41,8 |
| 3 | Herminio Masantonio | 253 | 358 | 14.837 | 41,4 | 32,8 |
| 4 | Manuel Seoane | 249 | 299 | 14.602 | 48,8 | 38,6 |
| 5 | Alberto Ohaco | 244 | 278 | 14.309 | 51,5 | 40,7 |
| 6 | Bernabé Ferreyra | 235 | 234 | 13.781 | 58,9 | 46,6 |
| 7 | Manuel Pelegrina | 231 | 490 | 13.547 | 27,6 | 21,9 |
| 8 | Roberto Cherro | 230 | 340 | 13.488 | 39,7 | 31,4 |
| 9 | Martín Palermo | 227 | 329 | 13.312 | 40,5 | 32,0 |
| 10 | José Sanfilippo | 226 | 330 | 13.254 | 40,2 | 31,8 |
| 11 | Ricardo Infante | 217 | 439 | 12.726 | 29,0 | 22,9 |
| 12 | Oscar Más | 215 | 429 | 12.609 | 29,4 | 23,2 |
| 14 | Francisco Varallo | 210 | 273 | 12.315 | 45,1 | 35,7 |
| 15 | Domingo Tarasconi | 209 | 284 | 12.257 | 43,2 | 34,1 |
| 16 | Carlos Bianchi | 206 | 324 | 12.081 | 37,3 | 29,5 |
| 17 | Miguel Brindisi | 194 | 441 | 11.377 | 25,8 | 20,4 |
| 18 | Delfín Benítez Cáceres | 193 | 312 | 11.318 | 36,3 | 28,7 |
| 19 | José Manuel Moreno | 187 | 359 | 10.966 | 30,5 | 24,2 |
| 20 | Hugo Gottardi | 186 | 450 | 10.908 | 24,2 | 19,2 |
| 21 | Roque Avallay | 184 | 522 | 10.791 | 20,7 | 16,3 |
| 22 | Juan José Pizzuti | 182 | 349 | 10.673 | 30,6 | 24,2 |

Con esa escala, un gol de carrera vale **58,6** puntos. Récord de una temporada del motor: 35,1 por partido.


## 7. Salud de la liga (OVR de los que jugaron cada temporada)

```
== liga 2037
2026 | 974 | 1.º 81 10.º 71 30.º 69 100.º 66 200.º 61 mediana 52 | top100: reales 100, del draft generado 0, edad media 29.3
2030 | 901 | 1.º 86 10.º 75 30.º 70 100.º 63 200.º 58 mediana 48 | top100: reales 92, del draft generado 8, edad media 26.7
2034 | 882 | 1.º 90 10.º 72 30.º 67 100.º 61 200.º 56 mediana 44 | top100: reales 62, del draft generado 38, edad media 27.9
2036 | 877 | 1.º 85 10.º 70 30.º 66 100.º 59 200.º 54 mediana 42 | top100: reales 50, del draft generado 50, edad media 28.7
== liga 2038
2026 | 962 | 1.º 81 10.º 71 30.º 69 100.º 66 200.º 61 mediana 52 | top100: reales 100, del draft generado 0, edad media 29.3
2030 | 900 | 1.º 83 10.º 74 30.º 69 100.º 63 200.º 58 mediana 48 | top100: reales 92, del draft generado 8, edad media 26.8
2034 | 890 | 1.º 84 10.º 75 30.º 69 100.º 61 200.º 55 mediana 43 | top100: reales 55, del draft generado 45, edad media 27.4
2036 | 885 | 1.º 82 10.º 75 30.º 69 100.º 59 200.º 54 mediana 42 | top100: reales 35, del draft generado 65, edad media 27.8
2037 | 864 | 1.º 82 10.º 74 30.º 68 100.º 58 200.º 52 mediana 42 | top100: reales 30, del draft generado 70, edad media 28.2
== liga 2039
2026 | 979 | 1.º 81 10.º 71 30.º 69 100.º 66 200.º 61 mediana 52 | top100: reales 100, del draft generado 0, edad media 29.3
2030 | 918 | 1.º 84 10.º 75 30.º 70 100.º 63 200.º 58 mediana 49 | top100: reales 90, del draft generado 10, edad media 26.7
2034 | 892 | 1.º 85 10.º 77 30.º 68 100.º 61 200.º 56 mediana 44 | top100: reales 61, del draft generado 39, edad media 27.4
2036 | 896 | 1.º 84 10.º 75 30.º 68 100.º 60 200.º 54 mediana 42 | top100: reales 47, del draft generado 53, edad media 27.9
2037 | 907 | 1.º 85 10.º 73 30.º 67 100.º 59 200.º 54 mediana 41 | top100: reales 35, del draft generado 65, edad media 28.1
2038 | 893 | 1.º 85 10.º 73 30.º 67 100.º 59 200.º 53 mediana 41 | top100: reales 31, del draft generado 69, edad media 28.1
== liga 2040
2026 | 971 | 1.º 81 10.º 71 30.º 69 100.º 66 200.º 61 mediana 52 | top100: reales 100, del draft generado 0, edad media 29.3
2030 | 894 | 1.º 86 10.º 75 30.º 69 100.º 62 200.º 57 mediana 48 | top100: reales 90, del draft generado 10, edad media 26.4
2034 | 880 | 1.º 90 10.º 76 30.º 68 100.º 60 200.º 55 mediana 44 | top100: reales 61, del draft generado 39, edad media 27.9
2036 | 908 | 1.º 93 10.º 76 30.º 67 100.º 60 200.º 55 mediana 42 | top100: reales 47, del draft generado 53, edad media 28.2
2037 | 880 | 1.º 93 10.º 75 30.º 66 100.º 59 200.º 53 mediana 41 | top100: reales 39, del draft generado 61, edad media 28.5
2038 | 882 | 1.º 91 10.º 74 30.º 66 100.º 58 200.º 53 mediana 41 | top100: reales 29, del draft generado 71, edad media 28.4
2039 | 871 | 1.º 87 10.º 73 30.º 65 100.º 58 200.º 51 mediana 41 | top100: reales 23, del draft generado 77, edad media 28.4
```

- **El draft generado ya alcanza:** desde 2034, la mitad de los 100 mejores
  salen del draft generado; en 2039, el 77 %. En la simulación de la v2.27.6
  (`simulacion-2042-analisis.md`) la mediana caía de 50 a 27; ahora, de 52 a
  41. El puesto 100, de 66 a 58.
- **Arriba, los juveniles reales de hoy:** Leonel Flores llega a 90 y 93
  (ligas 2037 y 2040). Tobías Andrada, Ignacio Ovando, Tomás Aranda, Milton
  Delgado y Di Lollo llegan a 84-88. Ninguno del draft generado está entre
  los mejores de cada liga.
- **Flores** tiene en la liga 2040 el récord de una temporada (35,1 puntos
  por partido, 1.510 puntos) y la mejor carrera (11.641 en 14 temporadas).

## 8. El cara a cara mezcla goles y puntos

En la liga 2040, Boca-River suma en el cara a cara 107-104 de 1932-1966 (son
goles) y 3.047-2.946 de 2026-2039 (puntos). El juego suma todo junto: los
goles históricos hay que convertirlos con las franjas del punto 2.
