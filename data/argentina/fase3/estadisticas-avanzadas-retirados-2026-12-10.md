# Revisión de las estadísticas avanzadas de los retirados (10/12/2026)

Pedido del usuario: "haría una revisión de las estadísticas avanzadas de la
totalidad de los retirados". Sobre el borrador `v.3.6.5.11`: las 33.655 filas
de temporada regular de 1931-1989 de los 9.963 retirados (las 12 carreras
modernas de la planilla de libres y las 30 leyendas sin filas quedan aparte).
Comparación: las 37.007 temporadas de las 4 ligas que simuló el usuario en el
juego (`conversion/motor-temporadas.json.gz`), donde las avanzadas las
calculó el juego. Scripts: `tools/argentina/conversion/avanzadas-diagnostico/`
(leen un borrador del scratchpad: cambiar la ruta `S`). **No se cambió nada.**

## Cómo se hicieron

Las avanzadas (PER, EWA, WS, BPM, VORP, ORtg, DRtg, USG%, AST%, +/-,
On/Off) no las calcula el juego para las temporadas guardadas: muestra lo que
trae el archivo. Las de los retirados salen de `conversion/carrera.ts`
(desde la v3.0): cada columna por separado, con una regresión del motor
(goles convertidos, asistencias, minutos, titularidades, OVR y ratings) más
el desvío de un "gemelo" del motor. Después, a los números de caja se les
hicieron retoques (rebotes y tapones de los históricos, robos +10 %,
asistencias con los pases de gol reales, goles efectivos), y de las
avanzadas solo se acompañaron REB%, STL% y BLK%. `puesto-oficial.ts` además
sube el EWA de las temporadas del puesto de carrera, a propósito.

## Lo que encontré

### 1. El +/- está roto (el problema más grande)

El +/- es de suma cero: en el motor da 0,0 por partido en promedio. En el
archivo da **−9,5 por partido**, y la suma de cada temporada es de −20.000 a
−52.000 (debería ser 0): casi todos los jugadores "pierden" mientras están
en la cancha. Sale de una regresión que mira el OVR contra la liga del motor,
y los históricos tienen el OVR más bajo que ella (titulares: 48 contra 59).
El total de carrera lo encabezan arqueros y carreras largas (Fillol +7.196,
Bochini +6.903, Carrizo +6.173); el peor, Alberto Lije, −2.765. El +/- por
100 da −33 de promedio (motor: −0,7).

### 2. Las avanzadas no salen de los números de caja

En el motor, el PER, el BPM, el USG% y el AST% salen casi exactos de los
números de caja (cuánto explican: 96 % a 100 %; las WS, el 81 %). En el
archivo, los mismos números de caja explican mucho menos:

| Estadística | Motor | Archivo |
|---|---|---|
| PER | 100 % | 62 % |
| BPM | 96 % | 54 % |
| VORP por partido | 87 % | 36 % |
| WS por partido | 81 % | 6 % |
| ORtg | 88 % | 10 % |
| REB%, STL%, BLK% | 99 %-100 % | 98 %-99 % (bien) |

Y cosas que en el juego no pasan nunca:

- **1.066 temporadas con el VORP de un signo y el BPM del otro** (en el
  juego, VORP = (BPM + 2) × minutos: tienen que ir juntos).
- **1.415 con el EWA de un signo y el PER del otro** (en el juego, el EWA es
  el PER menos el nivel de reemplazo del puesto, por los minutos). Parte es a
  propósito (`puesto-oficial.ts`).

### 3. Delanteros inflados y defensores hundidos, más que en el juego

Titulares de 20 partidos o más, mismo OVR (58-60), motor contra archivo:

| Puesto | PER | BPM | WS cada 43 PJ | VORP cada 43 PJ | ORtg | +/- por PJ |
|---|---|---|---|---|---|---|
| Arquero (C) | 9,8 / 8,6 | 3,1 / 2,7 | 2,86 / 2,63 | 1,68 / 1,66 | 122 / 110 | 1,8 / 3,3 |
| Central (FC) | 7,1 / 3,9 | 0,6 / −2,4 | 1,52 / 0,46 | 0,87 / 0,03 | 104 / 82 | 1,0 / −1,2 |
| Central (PF) | 6,6 / 4,0 | 0,2 / −2,0 | 1,39 / 0,57 | 0,75 / 0,15 | 104 / 83 | 0,6 / −0,4 |
| Lateral (GF) | 5,5 / 2,7 | −1,4 / −4,3 | 0,85 / −0,11 | 0,25 / −0,68 | 99 / 80 | −0,8 / −2,7 |
| Pivote (G) | 6,4 / 4,8 | −0,2 / −2,4 | 1,17 / 0,34 | 0,67 / −0,11 | 101 / 92 | 0,6 / −2,1 |
| Mediocentro (SG) | 6,9 / 6,1 | −0,2 / −1,2 | 0,94 / 0,39 | 0,67 / 0,36 | 100 / 92 | −0,6 / −2,6 |
| Mediapunta (PG) | 10,3 / 11,3 | 4,3 / 5,4 | 2,42 / 1,88 | 2,19 / 2,67 | 112 / 106 | 0,4 / −3,5 |
| Extremo (SF) | 8,1 / 9,1 | 1,3 / 3,0 | 1,32 / 1,27 | 1,16 / 1,79 | 104 / 101 | 0,6 / −3,4 |
| Delantero (F) | 8,4 / 12,7 | 0,7 / 6,0 | 1,18 / 1,56 | 0,90 / 2,72 | 103 / 104 | 0,4 / −4,8 |

El juego ya favorece a los que hacen goles; el archivo lo exagera: el
delantero tiene el triple de VORP que en el motor y el lateral queda en
negativo. Ejemplos de carrera:

- Perfumo: WS 13,4 (229.º), VORP 5,3 (744.º), EWA −7,6, PER 5,9.
- Passarella: WS 25,5 (56.º), VORP 16,5 (183.º).

Mientras tanto, en el PER de carrera (5.000 minutos o más) la punta es de
goleadores de los años 30: Bernabé Ferreyra 28,9, Evaristo Barrera 27,7,
Maradona 26,5.

### 4. ORtg y DRtg corridos

En el archivo, el ORtg medio es 90 (motor 103) y el DRtg 108 (motor 104):
todos atacan peor y defienden peor que el promedio de su propia liga, lo que
no puede ser.

### 5. Lo que está bien

- REB%, STL% y BLK% cuadran con los números de caja.
- Los líderes de carrera tienen sentido para el gol:
  - WS: Labruna 91, Bochini 82, Alonso 74.
  - VORP: Labruna 103, Sanfilippo 75, Alonso 72.
  - EWA: Labruna 93, Erico 81, Sanfilippo 71.

## Propuesta (decide el usuario)

**Calcularlas como el juego**: con las fórmulas del propio juego
(`src/worker/util/advStats.basketball.ts`: PER, EWA, ORtg, DRtg, OWS, DWS,
BPM, VORP), a partir de los números de caja que ya tiene cada fila. Para
eso, cada temporada se arma como la arma el juego: el club con todos sus
jugadores de ese año (están todos, de los anuarios) y los rivales con los
goles en contra reales de la tabla. El +/- saldría de la diferencia de gol
real de su club ese año, repartida por sus minutos (suma 0 en cada
temporada).

Qué cambiaría:

- **Defensores y laterales** suben al nivel que les da el juego con su OVR.
- **Delanteros** bajan, pero siguen arriba.
- El **+/-** premia al que jugó en clubes que ganaban.
- **EWA y VORP** quedan atados al PER y al BPM.

Qué hay que volver a mirar después:

- **El GOAT**: usa VORP, PER, BPM, ORtg, DRtg y +/-. El podio Labruna,
  Bochini se controla y, si se mueve, se retoca la fórmula.
- **Las Estrellas que completan las 36**: usan 2,5 × EWA + WS.
- **El puesto oficial**: usa el EWA.

Herramienta nueva (`conversion/avanzadas.ts` o parecida), un paso más del
armado, después de los históricos y los playoffs.

Alternativa más chica, si no se quiere tocar tanto: solo el +/- (de la
diferencia de gol real) y centrar ORtg y DRtg en el promedio de cada
temporada. Deja el resto como está.
