# Anuarios 1967-1989, parte 3: goles y formaciones (04/12/2026)

Llegó del proyecto "Anuarios" del usuario el 04/12/2026:
`tablas-historicas/fuente/goles_formaciones_1967_1989.xlsx` (sha256
`05125f9f2f5c1b8e241b9a0cb3172d9416d6489ba921333f7d0c7930371ba473`). Pedido:
`tablas-historicas/pedido-anuarios-parte3-1967-1989.md`.

Hojas:
- **Goles:** 31.492 goles (jugada 27.359, penal 3.653, en contra 480), con
  minuto, página y cómo figura el autor en el anuario.
- **Formaciones:** 287.709 filas (255.400 titulares y 32.309 suplentes que
  entraron), con minuto de entrada y salida, expulsión y **Orden** (1 a 11
  los titulares, 12 y 13 los suplentes). Las columnas **Puesto y Esquema
  llegaron vacías**.
- **Controles** (331 filas) y **Resumen** (73): los controles del propio
  proyecto.
- No llegaron (eran opcionales en el pedido): fichas, Selección y 1931.

## Control propio

`python3 -I tools/argentina/anuarios-parte3-verificar.py PARTE3.xlsx PARTE2.xlsx`
(contra la parte 2, sin mirar las hojas de control del proyecto; después se
compararon a mano con ellas).

| Control | Resultado | Hoja Controles/Resumen del proyecto |
|---|---|---|
| Goles de cada partido = resultado en cancha | 10.445 partidos con goles; 22 no dan el resultado y 11 no tienen detalle | 32 casos, los mismos (Resumen) |
| Los dos clubes de cada partido con formación | faltan 2 partidos (Boca-Huracán IW 1971, Instituto-San Lorenzo 1987/88) | los mismos |
| 11 titulares por club, Orden 1 a 11 sin repetir | 12 formaciones con 9, 10, 12 o 13 titulares; el Orden, siempre bien | 12 casos |
| Cada suplente que entró con un titular que salió en el mismo minuto | todos cierran | — |
| El autor de cada gol jugó ese partido | todos; 124 goles sin autor (el anuario no lo da o es ambiguo, con su nota) | — |
| El gol, en sus minutos en cancha | 33 fuera (por ejemplo, el que salió a los 45 y figura con un gol a los 48) | — |
| PJ de la parte 2 (página del club) = formaciones | 262 jugadores no cierran, casi todos por 1 partido | 269 casos |
| Titular y Entró de la parte 2 = formaciones | 2 (Buglione y Doval, Huracán, Nacional 1971: Titular 0 en la parte 2) | 9 casos |
| Goles de cada jugador de la parte 2 = hoja Goles | 185 no cierran (los goles sin autor y los partidos que no dan) | 185 casos, los mismos |
| Goleadores de la parte 2 = hoja Goles | 117 no cierran (los mismos) | — |
| Expulsiones de la parte 2 = formaciones | 4.903 contra 4.503 (técnicos, suplentes y nombres ambiguos; el juego no las usa) | 91 sin ubicar |

Una duda que no está en el Resumen del proyecto: **San Telmo-All Boys,
Metropolitano 1976, fecha 7**, figura dos veces en la parte 2 (17/03, 2-0, y
25/07, 1-3; ¿suspendido y vuelto a jugar?). La hoja Goles no tiene el día:
sus seis goles suman 2-4 y los dos partidos 3-3. Un gol de All Boys a los 89',
sin autor, probablemente es de San Telmo. Es un gol: no cambia nada.

Conclusión: la planilla cierra con la parte 2 y con sus propios controles;
lo que no cierra es lo del anuario, ya anotado por el proyecto.

## Puestos: el Orden de la formación

Puesto y Esquema vinieron vacíos, pero el **Orden** sigue la numeración
clásica de las formaciones de la época (la final del 78: Fillol; Olguín,
Galván, Passarella, Tarantini; Ardiles, Gallego, Kempes; Bertoni, Luque,
Ortiz):

| Orden | Puesto en la época | Puesto del juego | Ejemplos (veces de titular en ese Orden) |
|---|---|---|---|
| 1 | arquero | C | Fillol 548 de 548, Gatti 698 de 698 |
| 2 | lateral derecho (4) | GF | Pernía 289 de 308, Clausen 224 de 253 |
| 3 | central (2) | FC | Perfumo 240 de 240 |
| 4 | central (6) | PF | Passarella 262 de 284, Trossero 393 de 416 |
| 5 | lateral izquierdo (3) | GF | Tarantini 193 de 285, Marzolini 158 de 182 |
| 6 | volante derecho (8) | SG | Giusti 315 de 366, Brindisi 292 de 435 |
| 7 | volante central (5) | G | Gallego 353 de 423, Batista 281 de 286 |
| 8 | volante creativo, enganche (10) | PG | Bochini 535 de 579, Alonso 356 de 417, Maradona 164 de 201, Babington 290 de 290 |
| 9 | puntero derecho (7) | SF | Houseman 223 de 271, Alzamendi 222 de 258 |
| 10 | centrodelantero (9) | F | Luque 208 de 250, Morete 257 de 292, Fischer 197 de 247 |
| 11 | puntero izquierdo (11) | SF | Mas 332 de 332, Bertoni 140 de 177 |

Lo confirman los goles por partido de titular, que suben con el Orden en las
tres épocas (1967-1975 / 1976-1983 / 1984-1989): arquero 0; defensores
0,02 a 0,05; volantes 6 y 7, 0,05 a 0,12; enganche (8) 0,15 a 0,21; punteros
0,19 a 0,24; centrodelantero 0,25 a 0,35. En los 80, con el 4-4-2, el 9
puede ser un volante por derecha (Burruchaga, 70 de 144 en el 9): el Orden
dice dónde se lo escribía, no siempre cómo jugaba.

- 5.898 jugadores en las formaciones: 5.404 fueron titulares alguna vez (su
  puesto sale de ahí) y 494 solo entraron desde el banco (sin puesto; los
  arqueros, por la columna Puesto de la parte 2, que marca 481).
- De los 2.335 con 20 titularidades o más, el 92 % de sus partidos los jugó
  en la línea que más usó; 237 tienen menos del 70 % en una línea
  (Olarticoechea, Larrosa, Francescoli: jugadores de varios puestos).

**Propuesta** (para el OVR por temporada de 1967-1989, como el de 1932-1966):
el puesto de cada temporada, el Orden que más usó ese año; el de la carrera,
el que más usó en total. Las líneas para comparar: arqueros (1), defensores
(2 a 5: en 1967-1989 los laterales defienden; en 1932-1966 los "halves" se
contaban como medios), medios (6 y 7) y atacantes (8 a 11, los que viven del
gol, como los insiders de antes: el enganche entra acá).
