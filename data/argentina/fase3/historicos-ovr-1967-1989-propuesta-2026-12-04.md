# OVR por temporada de los de campo 1967-1989 (propuesta del 04/12/2026)

Pedido del usuario del 04/12 ("Avanza.", a la pregunta: "¿Sigo con el OVR
por temporada de los de 1967-1989 (Maradona, Bochini, Kempes…) usando estos
puestos?"). Sin cargar en el archivo: es una propuesta.

Cuadros completos: `historicos-ovr-1967-1989-cuadros.md` (lo arma
`tools/argentina/historicos-ovr-temporada.py` con `--anuarios` y
`--formaciones`). Jerarquía propuesta: `historicos/jerarquia.json` (las
entradas con "estado").

## Cómo se calcula

Igual que 1932-1966 (aceptado el 02/12):

- cada temporada contra los de su línea ese año que jugaron 15 partidos o
  más, llevada a la escala de hoy, sin tope;
- más la jerarquía de cada jugador (lo que los números no ven).

Dos diferencias:

1. **El puesto sale de la parte 3.** En cada temporada, el lugar que más
   ocupó en las formaciones de los campeonatos (el Orden: 2 y 5 laterales, 3
   y 4 centrales, 6, 7 y 8 medios, 9, 10 y 11 delanteros). Si un año no fue
   titular nunca, el de su carrera. Las líneas:
   - defensores: centrales y laterales (en 1932-1966 los laterales no
     existían: eran los medios de los costados);
   - medios: el 6 y el 7;
   - atacantes: el 8 (enganche), los punteros y el centrodelantero.
2. **La edad no cuenta** (todos como si tuvieran 27). El modelo sale de los
   de 2026, y en 2026 a los de 19 o 20 años les bajamos el OVR a propósito
   (lo que el juego los hace crecer). En una temporada ya jugada eso no
   corresponde. Con la edad, Maradona 1980 (43 goles en 45 partidos, 19
   años) daba 71 de base, segundo de su línea; sin la edad, 78 y primero.

   En 1932-1966 (la tanda 1, ya cargada) la edad sí cuenta, con nacimientos
   estimados (debut a los 20). Si se sacara también ahí, cambiarían valores
   que ya aceptaste: Pontoni 1941 de 67 a 75, Martino 1942 de 81 a 84, Moreno
   1937 de 84 a 86, Carrizo 1960 de 81 a 77 y Fillol 1988 de 81 a 77 (sus
   arqueros de 1967-1989 también la usan). Por ahora queda como está; queda
   anotado como duda para más adelante.

## Lo que da (por los números, sin jerarquía)

Las temporadas que más se despegaron de su año:

| Año | Jugador | Club | PJ | Goles | Base |
|---|---|---|---|---|---|
| 1986 | Enzo Francescoli | River (campeón) | 32 | 25 | 80 |
| 1974 | Mario Kempes | Rosario Central | 34 | 29 | 79 |
| 1980 | Diego Maradona | Argentinos | 45 | 43 | 78 |
| 1981 | Diego Maradona | Boca (campeón) | 40 | 28 | 78 |
| 1986 | Claudio Morresi | River (campeón) | 34 | 16 | 77 |
| 1969 | Oscar Mas | River | 43 | 24 | 77 |
| 1975 | Norberto Alonso | River (campeón) | 40 | 28 | 76 |

Los mejores defensores no pasan de 72 (Passarella 1979, Ruggeri 1986) y los
mejores medios, de 71 (J. J. López 1979, Bianco 1989): como en 1932-1966,
los números de los defensores y los medios solo dicen "titular fijo en un
buen equipo".

## Jerarquía propuesta (a corregir por vos)

| Jugador | Jer. | Mejor año | Otros años |
|---|---|---|---|
| Diego Maradona | +10 | **88** (1980 y 1981) | 1978: 82 · 1979: 84 |
| Enzo Francescoli | +2 | **82** (1986) | 1984: 69 |
| Mario Kempes | +2 | **81** (1974) | 1975: 71 |
| Ubaldo Fillol (ya estaba) | +8 | **81** (1979 y 1988) | 1975 y 1976: 78 |
| Daniel Passarella | +8 | **80** (1979) | 1976: 78 · 1977 y 1980: 77 |
| Ricardo Bochini | +9 | **79** (1974) | 1987 y 1989: 78 · 1986: 77 |
| Norberto Alonso | +3 | **79** (1975) | 1978: 76 · 1972 y 1980: 74 |
| Oscar Ruggeri | +4 | **76** (1986) | 1981 y 1982: 70 |
| Roberto Perfumo | +6 | **75** (1975) | 1969 y 1976: 73 |
| Miguel Brindisi | +3 | **74** (1981) | 1975: 70 |
| Juan Ramón Verón | +3 | **72** (1967) | 1975: 71 |
| Jorge Burruchaga | +2 | **72** (1982 y 1983) | 1984: 64 |
| Fernando Redondo | +3 | **69** (1989) | — |

Por qué, en pocas palabras:

- **Maradona +10:** lo mismo que Paredes y Montiel hoy. Su 1980 queda en 88,
  el techo de la historia que te propuse el 02/12 (entonces, provisorio:
  1980 88, 1979 y 1981 86, 1978 80).
- **Bochini +9:** el caso más claro de juego que no se ve. Sus goles (nunca
  más de 15) lo dejan 10.º de su línea en su mejor año. Moreno y Pedernera
  tienen +7.
- **Passarella +8 y Perfumo +6:** defensores, como Salomón (+8).
- **Kempes y Francescoli +2:** sus números ya los ponen arriba de todo; lo
  grande de sus carreras fue afuera (como Di Stéfano, +6, pero él tenía una
  sola temporada grande acá).
- Los demás de la base (Gatti, Chilavert, Batista, Pastoriza, Alzamendi,
  Héctor Scotta, Yazalde...) quedan con 0: sus números los ubican. Gatti
  llega a 75 (1987), debajo de Carrizo y Fillol (81).

Con tu liga de 2023 el orden de estas leyendas era Maradona 86, Passarella
74, Bochini 73, Alonso 71, Kempes y Francescoli 70. Con la propuesta, sus
mejores años: Maradona 88, Francescoli 82, Kempes 81, Passarella 80, Bochini
y Alonso 79. Kempes y Francescoli suben por una sola temporada enorme cada
uno; en el resto de su carrera quedan debajo de Passarella y Bochini.

## Qué se verificó

- La tanda 1 (los 14 ya cargados) da exactamente los mismos OVR con el
  script nuevo (`historicos-tanda.py`, comparado con la salida de antes del
  cambio): la jerarquía nueva y el cálculo de 1967-1989 no tocan 1932-1966.
- Los puestos: el 92 % de los partidos de los titulares habituales caen en
  la línea que más ocuparon (`anuarios-1967-1989-parte3.md`).
- 1985 (el torneo corto) no tiene defensores ni medios con 15 partidos: ese
  año no hay "mejor" en esas líneas.

## Lo que sigue

Si te cierra, la tanda 2: las leyendas de la base que jugaron en 1967-1989
(34), con su carrera de los anuarios y estos OVR por temporada, como la
tanda 1. `historicos-tanda.py` hoy calcula los de 1967-1989 contra los de
1966 (sin puestos): hay que pasarlo a este cálculo (y rehacer con él las
temporadas de 1967 en adelante de los de campo de la tanda 1: Sanfilippo y
Zárate; los arqueros, como Carrizo y Fillol, ya se calculan aparte).
