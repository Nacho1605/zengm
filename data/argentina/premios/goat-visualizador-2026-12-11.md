# Sliders del GOAT para el visualizador del usuario (11/12/2026)

Pedido del usuario (11/12): "Sobre el GOAT Ranking del visualizador de
carreras: me gustaría que me ayudes a armar unos sliders que se adapten a la
realidad efectiva de la liga."

Visualizador: https://icamcmusic-ship-it.github.io/bbgm-league-explorer/
(su GOAT Lab: `js/views/goat.js` y `js/awardkit.js`). Cada slider es un
porcentaje; adentro, cada estadística se divide por un número redondo cerca
de la mejor de la liga, así que el mejor en un slider saca cerca de 1.

## Los sliders de fábrica en esta liga

- **Peak**: usa el EWA, que `puesto-oficial.ts` retoca (para que el juego
  muestre bien el puesto). Lo reemplaza "Pico" (PER y VORP de la mejor
  temporada).
- **Career value**: EWA y WS (el motor dispara las WS con 11 en cancha). Fuera.
- **Scoring**: cuenta triples y tiros libres, que en fútbol son de relleno.
  Lo reemplaza "Goles y pases" (puntos y asistencias de la carrera).
- **All-around** y **Defense**: rebotes y tapones; quedan arriba los
  arqueros (76 de los 100 primeros de Defense). Fuera.
- **MVPs & major awards**: un ROY o un MIP vale lo mismo que todos los demás
  premios juntos (Oroz queda 1.º). Lo reemplazan "Balón de Oro", "Premios de
  puesto" y "Equipos ideales".
- Quedan: **Longevity**, **Championships** (títulos y FMVP), **All-Star** y
  **Playoffs** (poco: antes de 1967 las finales son casi todas inventadas).

## Los cinco sliders propios

1. Balón de Oro: `awards.BDO`.
2. Premios de puesto, mitad defensa y mitad ataque, con rendimiento
   decreciente: `(awards.GoldenGlove + awards.CB + awards.FB + awards.MID +
   awards.DPOY)^0.6` y `(awards.STR + awards.WNG + awards.N10 +
   awards.PlaymakerAward + awards.GoldenBoot)^0.6`.
3. Equipos ideales: `(awards.TOTSA + awards.TOTSM + awards.TOTSD)^0.6`.
4. Goles y pases: `pts` y `ast`.
5. Pico: `perPeak` y `vorpPeak`.

## Las dos opciones (borrador v.3.6.8.8)

**A** (recomendada): Longevity 20, Playoffs 5, Championships 15, All-Star
15, Balón de Oro 15, Premios de puesto 15, Equipos ideales 5, Goles y pases
5, Pico 5.
https://icamcmusic-ship-it.github.io/bbgm-league-explorer/#/goat?p=0.0.20.0.0.0.5.15.0.15.15.15.5.5.5&c=awards.BDO%3B%28awards.GoldenGlove+%2B+awards.CB+%2B+awards.FB+%2B+awards.MID+%2B+awards.DPOY%29%5E0.6%7C%28awards.STR+%2B+awards.WNG+%2B+awards.N10+%2B+awards.PlaymakerAward+%2B+awards.GoldenBoot%29%5E0.6%3B%28awards.TOTSA+%2B+awards.TOTSM+%2B+awards.TOTSD%29%5E0.6%3Bpts%7Cast%3BperPeak%7CvorpPeak

Top 10: Labruna, Bochini, Sanfilippo, Erico, Maradona, Moreno, Carrizo,
Oscar Más, Alonso, Sastre. 8 de los 10 del usuario (Pedernera 15.º, Fillol
16.º). Top 100: 34 defensores (C, FC, PF, GF y G; con "Balanced", 16).

**B**: Longevity 25, Playoffs 20, Championships 5, All-Star 15, Balón de Oro
15, Premios de puesto 5, Equipos ideales 5, Goles y pases 5, Pico 5.
https://icamcmusic-ship-it.github.io/bbgm-league-explorer/#/goat?p=0.0.25.0.0.0.20.5.0.15.15.5.5.5.5&c=awards.BDO%3B%28awards.GoldenGlove+%2B+awards.CB+%2B+awards.FB+%2B+awards.MID+%2B+awards.DPOY%29%5E0.6%7C%28awards.STR+%2B+awards.WNG+%2B+awards.N10+%2B+awards.PlaymakerAward+%2B+awards.GoldenBoot%29%5E0.6%3B%28awards.TOTSA+%2B+awards.TOTSM+%2B+awards.TOTSD%29%5E0.6%3Bpts%7Cast%3BperPeak%7CvorpPeak

Top 10: Labruna, Bochini, Alonso, Sanfilippo, Más, Erico, Moreno, Maradona,
Carrizo, Fillol. 9 de los 10 (Pedernera 17.º), pero se apoya en los
playoffs. Top 100: 34 defensores.

Pedernera no entra en el top 10 con ninguna combinación probada (1 Balón de
Oro y pocos premios de puesto en el archivo).

## Opción C: el top 4 del usuario (11/12, segundo pedido)

El usuario: "¿Se puede armar alguna opción que mantenga el Top 4 Labruna,
Bochini/Moreno, Erico?". De las combinaciones en múltiplos de 5 con a lo sumo
6 sliders propios, 192 lo cumplen; esta es la de más margen entre el 3.º, el
4.º y el 5.º, y con 9 de los 10 del usuario.

**C**: Longevity 10, Championships 30, Balón de Oro 10, Premios de puesto 10,
Titularidades 5 (`gs`), Goles y pases 15, Pico 5, Títulos como protagonista
15 (`champ * (2 + min(max(vorp, 0), 40) / 20)`: cada título pesa más si ese
año fue figura).
https://icamcmusic-ship-it.github.io/bbgm-league-explorer/#/goat?p=0.0.10.0.0.0.0.30.0.0.10.10.5.15.5.15&c=awards.BDO%3B%28awards.GoldenGlove+%2B+awards.CB+%2B+awards.FB+%2B+awards.MID+%2B+awards.DPOY%29%5E0.6%7C%28awards.STR+%2B+awards.WNG+%2B+awards.N10+%2B+awards.PlaymakerAward+%2B+awards.GoldenBoot%29%5E0.6%3Bgs%3Bpts%7Cast%3BperPeak%7CvorpPeak%3Bchamp+*+%282+%2B+min%28max%28vorp%2C+0%29%2C+40%29+%2F+20%29

Top 12 (borrador v.3.6.8.8; la v3.6.8 da lo mismo, Moreno 0,513): Labruna
0,834, Bochini 0,567, Moreno 0,512, Erico 0,501, Sanfilippo 0,484, Alonso
0,476, Loustau 0,461, Carrizo 0,455, Maradona 0,411, Pedernera 0,405,
Bernabé Ferreyra 0,396, Norberto Méndez 0,391. 9 de los 10 (Fillol 25.º).
Top 100: 26 defensores.

Márgenes chicos: Moreno le saca 0,011 a Erico y Erico 0,017 a Sanfilippo
(1 a 2 % de la escala). Con otro archivo (más premios o títulos cargados) el
4.º y el 5.º se pueden dar vuelta. Se apoya en los títulos (Championships y
Títulos como protagonista, 45 % entre los dos).

Alternativa con más defensores (36 en el top 100), no recomendada: Longevity
20, Championships 30, Balón de Oro 10, Premios de puesto 10, Equipos ideales
5, Goles y pases 10, Pico 5, Títulos como protagonista 10; mismo top 10, pero
Erico le saca solo 0,005 a Sanfilippo.

Comprobado con `links-top4.js`: abre el link en el visualizador con cada
archivo y lee los sliders y la lista.

## Cómo se buscó y se comprobó

- `tools/argentina/goat-visualizador/`: `abrir.js` carga el archivo en el
  visualizador (Chromium de la sesión, sin imágenes de afuera); `volcar.js`
  saca lo que suma cada slider por jugador con la cuenta del visualizador;
  `buscar-topes.py` prueba todas las combinaciones en múltiplos de 5 dentro
  de topes (2.038); `links.js` abre los dos links y lee los sliders y la lista.
- "Balanced" sobre el borrador v.3.6.8.8 da lo mismo que la captura del
  usuario (Labruna 0,623 contra 0,626; la diferencia es del borrador).
- Condiciones: Labruna 1.º, Bochini delante de Erico, la mayor cantidad de
  los 10 del usuario (Labruna, Erico, Moreno, Maradona, Pedernera, Bochini,
  Alonso, Carrizo, Sanfilippo, Fillol; 08/12) y la menor suma de sus puestos.
