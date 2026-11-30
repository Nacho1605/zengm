# Jugadores a 4 puntos o más del modelo (v2.32.2 → v2.32.3, 30/11/2026)

Pedido del usuario: "Acepto todos los cambios [de los montones] y solicito
que hagas los cambios necesarios para los jugadores que consideres que tengan
4 puntos de diferencia con lo que indican los modelos."

## Cómo se hizo

1. **El modelo.** El modelo general (`revision-modelo.py`) se corrió sobre la
   v2.32.2, con los 870 jugadores de los planteles. Su error típico es de 2,5
   puntos en los de campo y 3,7 en los arqueros. Hubo 97 jugadores a 4 puntos
   o más de lo que espera.
2. **Los pares.** Cada uno se miró con:
   - los 8 de su puesto con números más parecidos;
   - los de minutos parecidos (`pares-minutos.mjs`);
   - en la escalera, los de su puesto en el valor nuevo y uno arriba y uno
     abajo.
3. **Los que casi no jugaron.** Además se miró:
   - las convocatorias (las veces que fue al banco);
   - el valor de mercado y la edad;
   - si llegó a mitad de año.
4. **El reparto de los 97.**
   - Arqueros: 21.
   - Valores tuyos: 30 (uno es un arquero, Mele).
   - Juveniles de 20 o menos: 10.
   - El resto: 36.

## Qué se hizo con cada grupo

- **Arqueros (21): sin cambios.**
  - El modelo los mide mal, por lo visto el 29/11:
    - suma minutos del año, pero los de media temporada se valoran por
      partido;
    - el Sofascore de un arquero depende mucho de su defensa.
  - Te gustó cómo se están evaluando. Siguen tu lista del Apertura.
- **Valores tuyos (30): no los toqué.** Son:
  - los de las listas de la escalera y los que cambiaste en el juego;
  - las decisiones anotadas y el top 5.
  - Ya se habían mirado el 29/11 y no hay números nuevos. Barrionuevo,
    Baroni y B. Sánchez ya tuvieron propuestas que denegaste.
  - Va una sola propuesta: Céliz (abajo), porque se mira junto con el resto
    de Riestra.
- **Juveniles (10): sin cambios.**
  - El modelo general les descuenta lo mismo a todos los de 20 o menos.
  - El método les descuenta por edad: 12 puntos a los 17, 8 a los 18 y 4 a
    los 20.
  - Por eso los de 17 y 18 (Aguirre, Policella, Rafaelli, Tello, L. Pereyra)
    quedan abajo del modelo, y los de 20 (L. Gutiérrez, J. Villalba,
    D. Domínguez, Minerva) arriba.
  - Con el método de hoy quedan a 3 puntos o menos de su valor.
  - Jainikoski es valor tuyo (propuestas del 25 y el 27/11, sin cambios). Se
    sumó a la marca de valores tuyos de las herramientas
    (`revision-datos.py`).
- **El resto (36): 21 cambios y 15 sin cambios.** A esos 21 se suman:
  - Smarra y G. Flores, de Riestra, que habían quedado para "cuando se mire
    Riestra";
  - Cena (a 3,6), por coherencia con los de su mismo perfil.
  - Total: **24 cambios**.

### Los que no jugaron

- La mayoría de los adultos de campo que no jugaron están entre 30 y 36,
  según las convocatorias y el valor de mercado.
- 11 estaban muy por debajo, de 21 a 29. Cuatro son de Riestra, el primer
  equipo que se cargó, y dos de Gimnasia: esos valores venían de la escala
  vieja. Los otros cinco son de TIG (2), PLA, INR y RAC.
- Pasan al grupo, cada uno al lado de un jugador con su mismo perfil.
- Del 20 al 28 quedan solo arqueros (9) y dos juveniles de 19 que no
  jugaron (O. Giménez, SAR, y Salinardi, SLO), como dice la escala.

## Cambios (24)

### Centrales

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| RIE | Eric Tovo | 29 → 32 | 9 convocatorias y un partido de titular (61'). Arriba de Patritti (GEM, 31; 11') y Baños (ERC, 31; 5'). Modelo 37. |
| RIE | Yeison Murillo | 22 → 30 | 0', 11 convocatorias. Como Bernabéu (CCO, 30; 8 convocatorias, 6'). Modelo 32. |
| TIG | Tomás Fernández | 22 → 29 | 0', sin convocatorias, 30 mil €. Un punto debajo de Marchese (TIG, 30): misma edad, llegaron juntos, 3 convocatorias. Modelo 31. |
| PLA | Gonzalo Goñi | 27 → 31 | 0', sin convocatorias, 300 mil €. Como Ciccioli (ROS, 31; sin convocatorias, 400 mil €) y Patritti (GEM, 31). Modelo 36, que lo sube por el valor. |
| INR | Santiago Cena | 27 → 29 | 0', 3 convocatorias, 10 mil €. Debajo de Bernabéu (CCO, 30). Estaba a 3,6 del modelo; va por coherencia. Modelo 31. |
| SLO | Daniel Herrera | 31 → 35 | 0', 4 convocatorias, 900 mil €. Como Romero (LAN, 35; 80') y J. Godoy (SAR, 35; 600 mil €). Debajo de Glavinovich (NOB, 38; 0', 900 mil €). Modelo 37. |
| UNI | Tomas Fagioli | 41 → 44 | Subió al primer equipo en julio: 4 partidos, los 4 de titular (360'). Como A. Córdoba (SLO, 44; 7 de titular en el año, 630') y Lorenzon (SLO, 44; 377'). Modelo 45. |
| GIM | Gonzalo Errecalde | 41 → 43 | 5 partidos, 4 de titular (230'), 1 asistencia. Como A. Bravo (INS, 43; 196'). Estaba igual que Komar (ROS, 41), que no jugó. Modelo 45. |
| PLA | Santiago Quirós | 49 → 44 | 5 partidos (298'). Como Lorenzon (SLO, 44; 377') y N. Paz (BAN, 44; 409'), que jugaron más. Modelo 44. |

### Laterales

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| GIM | Fabricio Corbalán | 26 → 31 | 0', sin convocatorias, 70 mil €. Como Brandán (ATU, 31), con los mismos números. Modelo 34. |
| TAL | Tomás Olmos | 34 → 36 | 165' en 3 partidos con ERC en la primera mitad; en TAL no fue convocado. Como J. Gómez (CCO, 36; 113' en 6 partidos), debajo de N. Arias (SLO, 37). Modelo 39. |
| LAN | Nicolás Morgantini | 49 → 45 | 256' en 7 partidos (5 desde el banco); Lanús sumó menos con él. Como Cortéz (GEM, 45; 366'), debajo de de la Fuente (INS, 48; 334', 2 goles). Modelo 45. |

### Mediocampistas

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| TIG | Simón Rivero | 29 → 31 | 0', sin convocatorias, 300 mil €. Como Ciccioli (ROS, 31), debajo de J. Ramírez (BOC, 32). Modelo 35, que lo sube por el valor. |
| NOB | Lucas Gómez | 39 → 42 | 18 partidos entre ARG y NOB (14 desde el banco, 463'). Como Rattalino (SLO, 42; 418' en 12) y Dalmasso (PLA, 42; 234' en 12). Estaba debajo de Esponda (NOB, 41; 200'). Modelo 44. |

### Ofensivos

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| RIE | Mauro Smarra | 37 → 41 | 414' en 9 partidos (5 de titular). Como Riep (INR, 41; 262'), J. J. Pérez (GIM, 41; 222') y B. Sánchez (RIE, 41, tuyo). Debajo de Guzmán (ALD, 43; 527'). Modelo 41. |
| RIE | Thiago Lauro | 21 → 32 | Llegó en julio: 14 convocatorias, 2 partidos (63'). Como Villarreal (GIM, 32): misma edad, 51'. Modelo 31. |
| RIE | Gonzalo Bravo | 21 → 29 | 0', sin convocatorias, 10 mil €. Un punto debajo de Mamut (GIM, 30) y Chávez (ALD, 30), que tampoco jugaron. Modelo 29. |
| GIM | Leandro Mamut | 23 → 30 | 0', sin convocatorias, 50 mil €. Como Chávez (ALD, 30; 0', 50 mil €). Modelo 32. |
| RAC | Leandro Córdoba | 28 → 30 | Llegó en septiembre (1 convocatoria). Como Arteaga (BAN, 30; llegó en agosto, 0'). Modelo 33. |
| NOB | Mateo García | 38 → 42 | Llegó a fines de julio: 5 partidos desde el banco (103'), 1 M€. Como Merlo (GIM, 42; 230'), arriba de Sanseviero (INS, 41; llegó en agosto, 34'). Modelo 44. |
| INR | Luis Díaz | 38 → 41 | Llegó en agosto: 6 partidos desde el banco (64'), 1 gol y 1 asistencia. Como Sanseviero (INS, 41) y Altamira (DYJ, 41; 161'). Modelo 48, que lo sube por esos 2 goles y asistencias en 64': muestra chica. |
| PLA | Manuel Tucker | 42 → 38 | 171' en 6 partidos (5 desde el banco). Debajo de M. Fernández (TIG, 39; 181' en 13, 1 gol), arriba de R. Márquez (IND, 37; 115'). Modelo 36. |
| SLO | Ezequiel Cerutti | 49 → 47 | 432' en 7 partidos, sin goles ni asistencias. Como J. P. Álvarez (SLO, 47; 302') y Crego (INR, 47; 450', 1 gol). Modelo 45. |

### Delanteros

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| RIE | Gonzalo Flores | 37 → 40 | 394' en 10 partidos (6 de titular). Como Laprida (CCO, 40; 413' en 11) y Ferreira (ERC, 40; 620'). Modelo 40. |

## Propuesta sobre un valor tuyo (sin aplicar)

| Eq. | Jugador | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| RIE | Milton Céliz | 50 | 52 | Capitán: 1506', 16 de titular y 2 goles. Tu comentario dice que "sostuvo el rigor en el medio". Está debajo de Gino (ALD, 51), que tiene 1135' y 2 goles, e igual que Talpone (ERC, 50; 1133'). Con 52 quedaría debajo de Ham (ATU, 53) y Goitía (RIE, 54; 2006'). Modelo 54. Lo subiste vos de 49 a 50 en la escalera (24/11): por eso va aparte. |

## Mirados y sin cambios (15)

- **Muestra chica o valor de mercado:**
  - Lavezzi (BAR, 37): 2 asistencias en 81'. Como R. Márquez (IND, 37).
  - Ciccioli (ROS, 31), J. Ramírez (BOC, 32) y Melano (BEL, 33): no
    jugaron y están dentro del grupo. El modelo los mueve por el valor o
    por el equipo.
  - Di Biasi (GIM, 35): como Palavecino (BAN, 35).
  - Almada (RIE, 34): como Lo Celso (ERC, 34), con los mismos minutos.
  - B. Márquez (SAR, 39): está entre los delanteros con pocos minutos (38 a
    43).
  - Palacios (BOC, 49): sus pares de minutos están en 46.
  - Alarcón (BOC, 50): sus pares están en 51, y el modelo de defensores lo
    pone a −2,7.
  - N. López (PLA, 43) y Ruben (ROS, 44): sus pares están en 43.
- **Ya revisados el 29/11, sin nada nuevo:**
  - Candia (BAR, 49): 1 gol en 1427'.
  - G. Verón (ARG, 63): 7 goles y asistencias en 1171'.
  - Seoane (GIM, 60): Gimnasia sumó más con él.
  - Rak (BAR, 63): ajustado el 25/11.

## Cómo quedó

**Contra el modelo**

- El modelo, reajustado sobre la v2.32.3, explica algo más: el error típico
  de los de campo baja de 2,5 a 2,3.
- **A 4 o más quedan 80** (eran 97):
  - arqueros, valores tuyos y juveniles del método, sin tocar;
  - **20 del resto:**
    - los 13 de la lista de arriba que siguen a 4 o más (Alarcón y Melano
      bajaron de 4);
    - 4 que subí y para los que el modelo pide más, por el valor o por una
      muestra chica: L. Díaz, Goñi, Tovo y Rivero;
    - 3 que quedaron justo en 4,0 porque el modelo se reajustó: Villarreal
      (GIM, 32), D. Martínez (IND, 39) y Gariglio (RIE, 47). Sus pares los
      dejan donde están.
- **Riestra** sigue siendo el equipo más abajo del modelo (−1,25), pero
  repartido:
  - cada titular está de 1 a 3 puntos debajo, dentro del error del modelo;
  - fuera de los valores tuyos (Céliz y B. Sánchez), ninguno llega a 4.

**Cantidad de jugadores por valor**

- Cambia sobre todo abajo:
  - del 21 al 27 quedan 5, todos arqueros (eran 13);
  - 29: 7 → 8; 30: 10 → 13; 31: 9 → 11; 32: 7 → 9.
- Arriba de 40 casi no cambia: 49 baja de 25 a 22.
- El máximo sigue en 31.
- Cambian algunos pares usados el 30/11 para los montones y para CCO y GEM:
  - D. Herrera pasó a 35 y Tovo a 32.
  - Brandán y De Irastorza (31) siguen con laterales en 31: Corbalán, con
    los mismos números que Brandán, Ciccioli y Minniti.
  - Patritti (GEM, 31) queda con los centrales Baños (ERC) y Goñi, en 31.
  - Bernabéu (CCO, 30) queda con Murillo (30).

## Decisión del usuario (30/11/2026, v2.32.4)

"Acepto TODOS los cambios": los 24 de la v2.32.3 y la propuesta de Céliz
(RIE), que pasa de 50 a 52.
