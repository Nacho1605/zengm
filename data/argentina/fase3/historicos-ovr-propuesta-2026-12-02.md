# Propuesta: OVR de los históricos por temporada, acorde a su año (02/12/2026)

**Pedido del usuario (02/12):** "Arma una propuesta para corregir." Los
grandes pueden pasar el 81 ("de hecho, los grandes jugadores deberían
hacerlo. No es serio que grandes... como Maradona, Moreno o Erico, queden por
debajo de Mateo Retegui"), pero "el análisis de OVR debe ser por temporada y
acorde a su año": Erico 1938 (43 goles en 30) no es Erico 1945 (20 en 30), y
en 1945 descollaban Pontoni, Moreno, Labruna, Pedernera, Martino, Salomón,
Sosa y Pescia.

**Nada de esto está en el archivo de liga.** Es una propuesta para corregir.
La lista de los 674 queda como está (el usuario: "por ahora no hagamos nada con
esa lista").

Cuadros completos: `historicos-ovr-temporada-cuadros.md`, que arma
`tools/argentina/historicos-ovr-temporada.py`. La jerarquía propuesta está en
`data/argentina/historicos/jerarquia.json`.

## Respuesta del usuario (02/12): aceptada

"Me gusta muchísimo más."

1. Jerarquía: "por ahora, cero correcciones".
2. 1945: está bien como queda.
3. "Sanfilippo es justo, Zárate no tanto": Zárate con jerarquía −4 (1957:
   83 → 79).
4. "Carrizo y Fillol son los dos mejores arqueros de la historia de la liga":
   Carrizo 81 queda, sin tope de arqueros para ellos dos.
   - Fillol (los arqueros de 1967-1989 vienen marcados en la planilla, sin
     esperar la parte 3): sus números dan 73 en 1979 y 1988, a la par de
     Gatti, Roma, Andrada o Biasutto (75).
   - Con jerarquía +8 llega a 81, como Carrizo.
5. Defensores y medios: está bien, "aunque posiblemente no tenga
   conocimientos sobre todos".
6. El techo: está bien.
7. Alturas: "para la mayoría no podré conseguirlas".

## Qué fallaba en la prueba

La prueba (`historicos-progresion-prueba.md`) medía cada temporada contra los
jugadores de 2026, sin mirar a los de su año. Por eso:

- los grandes quedaban apretados: Erico 76, Moreno 75, Labruna 73 y Maradona 74;
- los arqueros quedaban planos (Carrizo 63);
- no se veía quién era el mejor de cada año.

## La propuesta, en tres pasos

### 1. Cada temporada contra su año

Cada jugador se compara con los de su línea que jugaron 15 partidos o más esa
temporada. Las líneas son cuatro:

- **arqueros**;
- **defensores**: los dos backs;
- **medios**: los tres medios;
- **atacantes**: los cinco de adelante, juntos, porque todos viven del gol.

El valor de cada temporada sale de lo que tiene la planilla:

- partidos y titularidades;
- goles, en la escala de su época (1938: 4,90 por partido; 1959: 3,23; 2026: 2,18);
- fuerza del club (puntos por partido en la tabla) y si salió campeón;
- edad.

Resultado: el lugar de cada uno en su línea ese año. Por ejemplo, Erico fue
el 1.º de 92 atacantes en 1937 y el 2.º de 70 en 1945.

### 2. A la escala de hoy, sin tope

El que se despega de los de su año tanto como un jugador de hoy de los suyos
recibe el mismo OVR que ese jugador de hoy. La medida es el promedio y el
desvío de los titulares de 2026 de esa línea.

No hay tope: el que se despegó de su año como nadie pasa el 81 solo. Así
quedan Sanfilippo 1959 (85) y Zárate 1957 (83).

### 3. Jerarquía: lo que los números no ven

En 2026 pasa lo mismo. El mismo cálculo sobre los de hoy da esto:

| Jugador | OVR | Por sus números | Jerarquía |
|---|---|---|---|
| Leandro Paredes | 80 | 70 | +10 |
| Gonzalo Montiel | 76 | 66 | +10 |
| Thiago Almada | 75 | 69 | +6 |
| Ángel Di María | 78 | 76 | +2 |
| Ángel Correa | 74 | 73 | +1 |

Para los históricos propongo una jerarquía por jugador, que se suma a todas
sus temporadas. La corregís vos. Los que no la tienen quedan con 0.

- **Defensores, medios y arqueros:** los números solo dicen "titular fijo en
  un buen equipo". Su lugar depende casi entero de la jerarquía.
- **Atacantes:** pesa más el gol, pero también hay juego que no se ve (Moreno,
  Pedernera).

## Lo que da

| Jugador | Línea | Jerarquía | Mejor año | Otros años |
|---|---|---|---|---|
| Arsenio Erico | atacante | +6 | **85** (1937: 47 goles) | 1938: 83 · 1939: 84 · 1945: 76 |
| José Manuel Moreno | atacante | +7 | **84** (1937, campeón) | 1936: 80 · 1941: 81 · 1947: 79 |
| Ángel Labruna | atacante | +6 | **84** (1944) | 1945: 83 · 1953: 82 · 1957: 83 |
| José Sanfilippo | atacante | 0 | **85** (1959, campeón) | 1958: 79 · 1960: 80 |
| Roberto Zárate | atacante | 0 | **83** (1957, campeón) | — |
| Alfredo Di Stéfano | atacante | +6 | **81** (1947, campeón) | 1948: 69 |
| Adolfo Pedernera | atacante | +7 | **81** (1942) | 1937: 75 · 1945: 75 |
| Rinaldo Martino | atacante | +5 | **81** (1942) | 1945: 74 · 1946: 78 |
| René Pontoni | atacante | +5 | **76** (1946, campeón) | 1945: 67 · 1947: 72 |
| Amadeo Carrizo | arquero | +4 | **81** (1960) | 1953: 77 · 1956: 77 · 1963: 79 |
| José Salomón | defensor | +8 | **76** (1940) | 1945: 70 |
| Carlos Sosa | medio | +6 | **74** (1943, 1944 y 1946) | 1945: 65 |
| Natalio Pescia | medio | +6 | **73** (1944) | 1945: 68 · 1954: 72 |

Comparación con hoy:

- Erico, Moreno y Labruna quedan 4 o 5 puntos arriba de Paredes (80) y 9 o 10
  arriba de Retegui (75).
- Erico en 1945 (76) sigue siendo un gran año, pero 7 puntos debajo de Labruna
  (83) y 9 debajo de su propio 1937.

**1945 queda así:**

| Jugador | Club | PJ | Goles | Lugar en su línea | Propuesta |
|---|---|---|---|---|---|
| Ángel Labruna | River (campeón) | 29 | 25 | 1.º de 70 | 83 |
| Arsenio Erico | Independiente | 30 | 20 | 2.º de 70 | 76 |
| Adolfo Pedernera | River (campeón) | 29 | 11 | 7.º de 70 | 75 |
| Rinaldo Martino | San Lorenzo | 30 | 19 | 5.º de 70 | 74 |
| José Salomón | Racing | 30 | — | 13.º de 32 | 70 |
| Natalio Pescia | Boca | 24 | 3 | 12.º de 50 | 68 |
| René Pontoni | San Lorenzo | 27 | 15 | 22.º de 70 | 67 |
| Carlos Sosa | Boca | 20 | — | 18.º de 50 | 65 |

Moreno no juega en 1945 en la planilla: 6 partidos en 1944, ninguno en 1945 y
13 en 1946.

## Maradona (provisorio)

En 1967-1989 la planilla no tiene puestos (llegan con la parte 3), así que
todavía no hay base para él. Por ahora, sus goles contra los goleadores de
cada año, con el Metropolitano y el Nacional sumados:

| Año | PJ | Goles | Lugar entre los goleadores | El que le sigue |
|---|---|---|---|---|
| 1978 | 35 | 25 | 3.º | (lo supera Outes, 35 en 54) |
| 1979 | 26 | 26 | 1.º | Fortunato, 20 en 24 |
| 1980 | 45 | 43 | 1.º | Sanabria, 27 en 44 |
| 1981 (Boca, campeón) | 40 | 28 | 1.º | Chaparro, 25 en 46 |

En tu liga de 2023 Maradona tenía 86; en la escala abierta eso es unos 87.

Propuesta provisoria:

- **1980: 88**, el techo de la historia (43 goles en 45 partidos, 16 más que
  el segundo, con un Argentinos de mitad de tabla y 19 años);
- 1979: 86 · 1981: 86 · 1978: 80.

Cuando llegue la parte 3, se calcula su base como la de los demás.

**El juego lo permite.** Probé la forma de los ratings con distintas alturas:

- jugadores de campo: llega a 90 sin pasar el tope de 95 en ningún rating;
- arqueros: hasta unos 87.

## Dudas para vos

1. **La jerarquía.** ¿Te cierra la idea? Es lo mismo que les das hoy a
   Paredes y Montiel. Corregí los valores jugador por jugador, y decime quiénes
   más la merecen.
2. **1945.** Por los números, Erico fue el segundo mejor atacante del año:
   - Pontoni hizo 15 goles en 27 partidos (22.º); su gran año es 1946, con
     San Lorenzo campeón (76);
   - Pedernera hizo 11 en 29 y Martino, 19 en 30;
   - Moreno no juega ese año en la planilla. ¿Estuvo afuera?

   Si querés que esas figuras queden arriba de Erico en 1945, hay que darles
   más jerarquía a ellas o menos a Erico.
3. **Sanfilippo y Zárate.** Solo por sus números quedan al nivel de los más
   grandes:
   - Sanfilippo 1959 (85): 31 goles en un año de pocos goles, 10 más que el
     segundo;
   - Zárate 1957 (83): 22 goles en 28 partidos con River campeón.

   ¿Es justo o los bajamos?
4. **Arqueros.** Carrizo llega a 81 (1960). Para los retirados rige el tope de
   70 "salvo que se aclare", y hoy el mejor arquero tiene 71. ¿Qué tope les
   ponemos a los arqueros históricos?
5. **Defensores y medios.** Los números no los distinguen. Salomón, sin
   jerarquía, sería 68 en su mejor año. Para ubicarlos bien hay dos caminos:
   - me decís quiénes fueron los grandes de cada época, como hiciste con
     Salomón, Sosa y Pescia;
   - le pedís al proyecto Anuarios las convocatorias a la Selección por año.
6. **El techo.** Con esto la historia llega a 85-88, unos 5 a 8 puntos arriba
   de Paredes. ¿Te parece bien?
7. **Los puestos 4 y 6.** En este cálculo los tres medios van juntos, así que
   esa duda no cambia estos valores. Importa recién al cargarlos en el archivo
   (como laterales).

## Lo que falta para cargarlos

- **Altura de cada jugador.** La planilla no la trae, y el OVR del juego
  depende de ella.
- **Puestos de 1967-1989** (parte 3).
- **Temporadas con pocos partidos.** Hoy dan valores muy bajos (Labruna 1959,
  12 partidos sin goles: 45). Hay que suavizarlas, como en la progresión de
  los retirados (a las temporadas de al lado del mejor año, la mitad).
