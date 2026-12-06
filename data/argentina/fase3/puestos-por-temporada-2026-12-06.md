# Puesto de cada histórico en cada temporada (06/12/2026, v3.5.8)

Archivo del proyecto "Anuarios" del usuario, en respuesta al pedido
`../tablas-historicas/pedido-puestos-por-temporada-2026-12-06.md`:
`../tablas-historicas/fuente/puestos_1932_1989.xlsx` (41.341 filas, una por
fila de las hojas "Jugadores", con hojas "Controles" y "Notas"). El usuario:
"Libertad creativa para corregir los errores".

## Qué trae

- Las crónicas casi nunca dicen el puesto (nota de la planilla): el puesto sale
  del **lugar que ocupó en cada formación publicada**, partido por partido
  ("Titular 20: 8 como 4 de 5 en la línea 3 (2-3-5); ..."), con el esquema en
  que el anuario escribe la formación: 2-3-5 hasta 1961, 4-2-4 en 1962-1966,
  4-3-3 desde 1967 (algunas 4-3-1-2 y 4-4-2 en 1982-1984) y, desde 1985/86,
  formaciones sin líneas (solo el orden del 1 al 11).
- "Puesto" y "Otro puesto" de la planilla son su propia lectura de esos
  lugares; en los lugares que el orden no alcanza a decir (los dos volantes y
  los dos delanteros del medio de la 4-2-4, del 6.º al 11.º sin líneas) los deja
  vacíos ("mejor vacío que adivinado", como se pidió). Sin pie hábil.

## Cómo se pasa al archivo

`tools/argentina/puestos-temporada.py PLANILLA SALIDA` (con `python3 -I`)
escribe `../historicos/puestos-por-temporada.json`: para cada histórico de las
tandas, el puesto de cada temporada (todos sus clubes y torneos sumados), el
segundo puesto si ocupó un cuarto o más de los partidos, y el de la carrera
(el que más jugó). Los lugares, con las equivalencias de la planilla y la
numeración clásica que se usa desde el 04/12 (en el medio de 3 de la 4-3-3,
8-5-10: el primero volante, el del centro volante central y el tercero
enganche). Los lugares dudosos: el puesto que el jugador ocupó en sus otras
temporadas (si es uno de los posibles) y, si no, la numeración clásica; los
delanteros del medio de la 4-2-4 sin otra pista, centrodelantero con 0,35
goles por partido o más y enganche con menos. Arqueros: siempre arqueros.

Controles (salida del script):

- 41.341 filas; cruzan con las tandas todas las de los campeonatos, menos 179:
  las leyendas de la base que siguieron después de 1990 (Bochini, Maradona,
  Kempes, Ruggeri... sin carrera de los anuarios todavía) y 5 filas de
  jugadores con 0 partidos en la planilla de jugadores. Las otras 816 que no
  cruzan son de torneos que no son campeonatos (Promocional, Reclasificatorio,
  Liguillas), que la tanda no carga.
- 32.152 temporadas de 9.690 históricos: 28.382 por el lugar en las
  formaciones, 1.546 por su puesto de otras temporadas, 792 por la numeración
  clásica, 114 por los goles y 1.318 sin formaciones (solo entró desde el
  banco o no figura: el puesto de su carrera).
- Contra el "Puesto" de la planilla, cuando lo da: igual en 26.768, distinto
  en 1.763 (1.130 son el tercer volante de la 4-3-3, que la planilla llama
  "Volante" y acá es enganche, como desde el 04/12).

Cuánto cambia contra el puesto único de la tanda:

| Años | Temporadas | En otro puesto | Con segundo puesto |
|---|---|---|---|
| 1932-1961 | 12.893 | 1.455 (11 %) | 1.242 |
| 1962-1966 | 1.996 | 977 (49 %) | 288 |
| 1967-1984 | 14.586 | 2.785 (19 %) | 2.830 |
| 1985-1989 | 2.677 | 476 (18 %) | 456 |

En 1962-1966 cambia la mitad: la tanda leía esas formaciones con la
numeración de la 2-3-5, y el anuario ya las escribía en 4-2-4 (el error que
mostraban los premios de 1955-1966). El puesto de la carrera cambia en 596.

## En el archivo (`historicos.ts`)

- Cada fila de ratings lleva el puesto de su temporada, y la forma de los
  ratings lo sigue; el segundo puesto va como posición secundaria (forma 5:
  20 %). Lo mismo las estadísticas que dependen del puesto (la base de puntos
  por partido, las asistencias estimadas de 1967-1989 y las demás columnas).
  El OVR de cada temporada no cambia (lo mueven solo los premios, como antes).
- El puesto de la carrera (el de las páginas y el de la fila del retiro) es
  el que más jugó; las leyendas de la base conservan el suyo.
- Lo que decidió el usuario (`historicos/puestos.json`) manda: Seoane PG,
  Sastre SG y Villa G en todas sus temporadas (el archivo pone a Villa de
  zaguero hasta 1938 y de centrohalf después). Lo que él mismo contó
  ("temporadas"): Pedernera, de puntero hasta 1941 y de centrodelantero con
  el enganche como segundo puesto en 1942-1946 y 1948 (el falso nueve; sus
  premios STR de 1942 y 1943 dicen centrodelantero), con F de carrera (por
  partidos sería puntero); Di Stéfano, de centrodelantero en River y Huracán,
  con PG de carrera.
- **Un premio de un puesto manda sobre el puesto de ese año** (N10, WNG, STR,
  CB, FB, MID): si el archivo lo pone en otro, esa temporada pasa al puesto del
  premio y el otro queda de segundo. Son 5: Sastre 1934 (N10, SG → PG), Di
  Stéfano 1947 (N10, F → PG), Menotti 1963 (MID, PG → SG), Veira 1964 (N10,
  F → PG) y Ángel Clemente Rojas 1965 (N10, SG → PG). Los premios de puesto
  que no coincidían en 1955-1966 quedan todos en su puesto: Menotti y Rojas
  por el premio; Oscar Pablo Rossi (STR 1959), Orlando (CB 1962 y 1964),
  Onega (WNG 1963), Cubilla (WNG 1966), Prospitti (N10 1963) y Sarnari (N10
  1966), ya por el archivo. En 1932-1966 no queda ningún premio de un puesto
  fuera de su puesto (antes, avisos del armado).
- Los premios a mano miden a cada premiado contra los de su puesto o su línea
  de ese año (`premios-valores.ts`).
