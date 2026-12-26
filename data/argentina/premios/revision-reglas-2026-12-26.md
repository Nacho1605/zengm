# Revisión de premios 1931-1998 con tus correcciones del 26/12/2026

Lo que pediste el 26/12: los debutantes de 1931 (Pacheco sí; Varallo y Guaita no), el MIP para "un jugador en ascenso" y no un regreso, mirando "las últimas temporadas", los MVP como estaban (Olimpia de Plata y Rey de América; 1998, Martín Palermo), los reconocimientos de 1998 y la regla nueva del SUB. Esta revisión **reemplaza** a la del 25/12 (`revision-medida-2026-12-25.md`): se volvió a partir de los premios de la v3.11.0 y se repitió hasta 0 cambios (135 cambios, después 1, después 0; una cuarta vuelta confirmó que la medida y los candidatos quedan iguales). No es una versión nueva: es la lista de premios (`premios/a-mano.json`) y el borrador armado con ella.

## Las reglas nuevas

- **MVP**: no cambia ninguno de 1931 a 1997 (comprobado: los 67 iguales a la v3.11.0). 1998: Martín Palermo (BOC). Las reglas de coherencia siguen: el MVP gana el premio de su puesto y va a su equipo ideal.
- **Debutantes (ROY y All-Rookie)**: primera temporada en la liga. En 1931, la primera de la liga: los de 21 años o menos, más lo que dijiste (Pacheco debutó en 1931; Varallo en 1928 y Guaita en 1929, en la Primera amateur: no son debutantes) y los que tienen un draft anterior a 1931 con un club de la liga (Díaz de Lecea, Bernabé Ferreyra, Cuello, Iribarren). Tus datos quedaron en `premios/fuente/debutantes-1931.json`. Los demás de 1931 siguen con la regla de la edad: si sabés de otro que ya jugaba en la Primera amateur, se suma ahí.
- **MIP**: el OVR del año tiene que ser el más alto de su carrera hasta ahí (si ya tuvo ese nivel, es un regreso) y al menos 2 puntos arriba del promedio de sus últimas temporadas (hasta 3). El que ya jugaba en Primera antes de 1931 necesita tres temporadas en la liga antes de poder ganarlo, porque sus años de antes no están: así queda afuera Seoane 1932 (vuelve Naón, como en la v3.11.0). La lectura de los partidos y las votaciones también miden la mejora contra esas temporadas, no solo contra la última. El MIP que además es MVP se queda si cumple (Di Stéfano 1947 era un jugador en ascenso).
- **SUB**: tu regla. Titular en menos de 2/5 de los partidos de su club, o la mitad o más de sus partidos desde el banco. El que llegó o se fue a mitad de año cuenta solo los partidos de su club mientras estuvo: los torneos del año en que jugó (Metropolitano y Nacional, Apertura y Clausura, y en 1936 las dos copas), de las planillas de los anuarios y de El Gráfico (`premios/estadia-1931-1998.json`). Con tu ejemplo: A, D y E califican; B y C no.
  - Agregué un filtro, porque en los años de un solo torneo no hay planilla por torneo y entraban estrellas que se fueron a mitad de año: Moreno 1944 (se fue a México), Di Stéfano 1949 (a Colombia) o Passarella 1978 (la Selección). No califica el titular habitual que se perdió partidos: el 60 % o más de los partidos de su club el año anterior y el siguiente, o sin año siguiente en la liga. Tampoco el que llegó de afuera de la liga a mitad de año: 23 años o más, sin año anterior y titular habitual el año siguiente. Si no lo querés, se saca.
  - En 1990-1991 y 1993-1997 las titularidades son estimadas por los partidos del año (El Gráfico no las publica): ahí la regla de los 2/5 es aproximada.
  - Antes de 1967 todos los que jugaban eran titulares, así que el SUB es el que jugó menos de 2/5 de los partidos. Por eso salen casi todos los de antes de 1967, que jugaban entre el 40 y el 60 %.
- **Reconocimientos de afuera, fijos** (`premios/reconocidos.json`): lo que decidiste con el Equipo Ideal de América (la lista del 21/12 y los que ya estaban en su equipo ideal, sin Sorín 1997, que sacaste), el Guante de Pumpido 1986 y de Chilavert 1995-1998 y el MID de Astrada 1997 ya no los cambia la revisión. Sin esto, la del 25/12 sacaba, por ejemplo, a Celso Ayala del TOTS-D 1996 y el Guante 1997 de Chilavert.
- **1998, reconocimientos** (`premios/fuente/reconocimientos-1998-2026-12-26.txt`): Bermúdez, Cagna y Gallardo, del Equipo Ideal de América, van a su equipo ideal. Chilavert ("Top 3 del continente") gana el Guante, y la medida lo pone también como DPOY. Astrada (nominado) sale MID por la medida y entra al TOTS-M.
  - **Serna**, del Equipo Ideal de América, no va. En 1997-98 figura como "Serna" y jugó 9 de los 38 partidos de Boca: llegó para el Clausura, y su año de América es sobre todo el Apertura 1998, que es de 1998-99.
- Lo demás, como el 25/12: la medida del 17/12 (fórmula del juego y lectura de los partidos, las dos), las reglas de coherencia, como mucho 2 del mismo club por equipo ideal y las votaciones con el mismo orden.

## 1998 (nuevo, completo)

- **MVP**: Martín Palermo (BOC)
- **FMVP**: Patricio Alejandro Camps (VEL)
- **DPOY**: José Luis Félix Chilavert (VEL)
- **Guante**: José Luis Félix Chilavert (VEL)
- **Golden Boot**: Roberto Carlos Sosa (GIM)
- **Playmaker**: Andrés Guglielminpietro (GIM)
- **ROY**: Bartelt (LAN)
- **SUB**: Federico Hernán Domínguez (VEL)
- **MIP**: Liber Ernesto Vespa (ARG)
- **STR**: Martín Palermo (BOC)
- **WNG**: Andrés Guglielminpietro (GIM)
- **N10**: Patricio Alejandro Camps (VEL)
- **MID**: Leonardo Astrada (RIV)
- **FB**: Hernán Díaz (RIV)
- **CB**: Mauricio Pellegrino (VEL)
- **TOTS-D**: Hernán Díaz (RIV), Mauricio Pellegrino (VEL), Jorge Bermúdez (BOC), Sebastián Ariel Méndez (VEL), Eduardo Berizzo (RIV)
- **TOTS-M**: Patricio Alejandro Camps (VEL), Leonardo Astrada (RIV), Diego Cagna (BOC), Marcelo Gallardo (RIV), Victor Manuel López (FCO)
- **TOTS-A**: Martín Palermo (BOC), Andrés Guglielminpietro (GIM), Roberto Carlos Sosa (GIM), Martín Andrés Posse (VEL), Christian Bassedas (VEL)
- **All-Rookie**: Bartelt (LAN), Solano (BOC), Jorge Bermúdez (BOC), Kmet (LAN), Martín Mauricio Astudillo (GJU)

## Cuántos cambiaron, por premio (1931-1997, contra la v3.11.0)

| Premio | Años que cambian |
|---|---|
| SUB | 38 |
| MIP | 19 |
| TOTS-A | 13 |
| ROY | 9 |
| TOTS-M | 9 |
| All-Rookie | 7 |
| MID | 6 |
| TOTS-D | 4 |
| DPOY | 3 |
| N10 | 3 |
| WNG | 1 |
| STR | 1 |
| Guante | 1 |
| Playmaker | 1 |
| CB | 1 |
| FB | 1 |
| **Total** | **117** |

## Cambios, por temporada (con el motivo)

### 1931

- **All-Rookie**: sale Antonio Sastre (IND); entra Antonio Alberino (BOC)
  - vuelta 1: sale Antonio Sastre, entra Antonio Alberino (BOC, SF, OVR 72, 34 de titular en 34 PJ) — entra el ROY
- **ROY**: Herminio Masantonio (HUR) → Antonio Alberino (BOC)
  - vuelta 1: Herminio Masantonio (HUR, F, OVR 74, 32 de titular en 32 PJ) → Alberto Fassora (RAC, PG, OVR 72, 26 de titular en 26 PJ) — le gana en las dos miradas: fórmula del juego +3.6 contra +2.2, lectura de los partidos +2.3 contra +1.5 (desvíos dentro de los candidatos; suma +2.2)
  - vuelta 1: Alberto Fassora (RAC, PG, OVR 72, 26 de titular en 26 PJ) → Antonio Alberino (BOC, SF, OVR 72, 34 de titular en 34 PJ) — Antonio Alberino es debutante y queda arriba del ROY (TOTS-A)
- **TOTS-A**: sale Herminio Masantonio (HUR); entra Alejandro Scopelli (EST)
  - vuelta 1: sale Herminio Masantonio, entra Alejandro Scopelli (EST, PG, OVR 77, 34 de titular en 34 PJ) — entra Alejandro Scopelli: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1932

- **All-Rookie**: sale Fermín Díaz de Lecea (IND); entra Francisco Carlos Sachs (TIG)
  - vuelta 1: sale Fermín Díaz de Lecea — no era debutante
  - vuelta 1: entra Francisco Carlos Sachs (TIG, PG, OVR 58, 30 de titular en 30 PJ) — faltaba uno

### 1933

- **MIP**: Luis Vicente Rojas (TRE) → Roberto Bugueyro (RAC)
  - vuelta 1: Luis Vicente Rojas (TRE, F, OVR 59, 34 de titular en 34 PJ) → Roberto Bugueyro (RAC, SF, OVR 70, 34 de titular en 34 PJ) — le gana en las dos miradas: fórmula del juego +2.0 contra +1.8, lectura de los partidos +1.7 contra +0.9 (desvíos dentro de los candidatos; suma +1.1)

### 1934

- **TOTS-A**: sale Delfín Benítez Cáceres (BOC); entra Antonio Sastre (IND)
  - vuelta 1: sale Delfín Benítez Cáceres, entra Antonio Sastre (IND, PG, OVR 83, 35 de titular en 35 PJ) — entra Antonio Sastre: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal
- **TOTS-M**: sale Antonio Sastre (IND); entra Cataldo Spitale (PLA)
  - vuelta 1: sale Antonio Sastre — jugó de PG ese año: no es de esta línea
  - vuelta 1: entra Cataldo Spitale (PLA, G, OVR 63, 36 de titular en 36 PJ) — faltaba uno

### 1935

- **SUB**: Francisco Provvidente (BOC) → Marcelino Dionisio Funes (IND)
  - vuelta 1: Francisco Provvidente (BOC, F, OVR 43, 6 de titular en 6 PJ) → Marcelino Dionisio Funes (IND, SF, OVR 48, 10 de titular en 10 PJ) — le gana en las dos miradas: fórmula del juego +1.9 contra -0.5, lectura de los partidos +2.3 contra +1.5 (desvíos dentro de los candidatos; suma +3.2)
- **TOTS-M**: sale Victorio Spinetto (VEL); entra Pedro Arico Suárez (BOC)
  - vuelta 1: sale Victorio Spinetto, entra Pedro Arico Suárez (BOC, GF, OVR 72, 29 de titular en 29 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +0.0 contra -0.2, lectura de los partidos +2.1 contra +1.1 (suma +1.1)

### 1936

- **SUB**: Genaro Canteli (SLO) → Raúl Humberto Natino (IND)
  - vuelta 1: Genaro Canteli (SLO, F, OVR 59, 15 de titular en 15 PJ) → Raúl Humberto Natino (IND, SF, OVR 50, 10 de titular en 10 PJ) — no era suplente: titular en 15 de los 34 partidos de su club (2/5 son 13.6) y 0 de sus 15 desde el banco (la regla del usuario, 26/12/2026)

### 1938

- **SUB**: Alberto Lorenzo (SLO) → Tomás Beristain (SLO)
  - vuelta 1: Alberto Lorenzo (SLO, F, OVR 60, 10 de titular en 10 PJ) → Tomás Beristain (SLO, SF, OVR 59, 9 de titular en 9 PJ) — le gana en las dos miradas: fórmula del juego +2.2 contra +0.9, lectura de los partidos +2.1 contra +1.6 (desvíos dentro de los candidatos; suma +1.8)

### 1939

- **MIP**: Rogelio Barros (CHA) → Francisco Sixto Fandiño (RAC)
  - vuelta 1: Rogelio Barros (CHA, PG, OVR 54, 31 de titular en 31 PJ) → Francisco Sixto Fandiño (RAC, PG, OVR 55, 24 de titular en 24 PJ) — le gana en las dos miradas: fórmula del juego +1.2 contra +0.8, lectura de los partidos +1.1 contra +0.1 (desvíos dentro de los candidatos; suma +1.4)
- **SUB**: Harry Hayes Jr. (ROS) → Américo Di Leo (BOC)
  - vuelta 1: Harry Hayes Jr. (ROS, F, OVR 47, 11 de titular en 11 PJ) → Américo Di Leo (BOC, PG, OVR 46, 13 de titular en 13 PJ) — le gana en las dos miradas: fórmula del juego +2.9 contra +2.3, lectura de los partidos +1.6 contra +1.0 (desvíos dentro de los candidatos; suma +1.3)
- **TOTS-A**: sale Vicente de la Mata (IND); entra Enrique García (RAC)
  - vuelta 1: sale Vicente de la Mata, entra Enrique García (RAC, SF, OVR 77, 34 de titular en 34 PJ) — entra Enrique García: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1940

- **DPOY**: Jorge Alberti (HUR) → Pedro Arico Suárez (BOC)
  - vuelta 1: Jorge Alberti (HUR, PF, OVR 75, 33 de titular en 33 PJ) → Pedro Arico Suárez (BOC, GF, OVR 71, 28 de titular en 28 PJ) — le gana en las dos miradas: fórmula del juego +1.1 contra +0.5, lectura de los partidos +2.8 contra +1.9 (desvíos dentro de los candidatos; suma +1.4)
- **ROY**: José Pedro Battagliero (ATL) → Juan Silvano Ferreyra (NOB)
  - vuelta 1: José Pedro Battagliero (ATL, GF, OVR 62, 33 de titular en 33 PJ) → Juan Silvano Ferreyra (NOB, SF, OVR 57, 13 de titular en 13 PJ) — le gana en las dos miradas: fórmula del juego +1.8 contra +1.0, lectura de los partidos +1.5 contra +0.9 (desvíos dentro de los candidatos; suma +1.4)
- **SUB**: Rodolfo Danza (FCO) → Juan Silvano Ferreyra (NOB)
  - vuelta 1: Rodolfo Danza (FCO, SF, OVR 55, 17 de titular en 17 PJ) → Juan Silvano Ferreyra (NOB, SF, OVR 57, 13 de titular en 13 PJ) — no era suplente: titular en 17 de los 34 partidos de su club (2/5 son 13.6) y 0 de sus 17 desde el banco (la regla del usuario, 26/12/2026)

### 1941

- **MIP**: Jorge Alcalde (BAN) → Julio Ezequiel Gagliardo (EST)
  - vuelta 1: Jorge Alcalde (BAN, F, OVR 71, 30 de titular en 30 PJ) → Julio Ezequiel Gagliardo (EST, SF, OVR 59, 23 de titular en 23 PJ) — le gana en las dos miradas: fórmula del juego +2.6 contra -2.4, lectura de los partidos +1.6 contra +0.5 (desvíos dentro de los candidatos; suma +6.0)
- **ROY**: José Belermino Canteli (NOB) → René Pontoni (NOB)
  - vuelta 1: José Belermino Canteli (NOB, PG, OVR 72, 30 de titular en 30 PJ) → René Pontoni (NOB, F, OVR 76, 30 de titular en 30 PJ) — René Pontoni es debutante y queda arriba del ROY (STR, TOTS-A)
- **SUB**: Juan Carlos Muñoz (RIV) → Martín Carlos Larretchart (RAC)
  - vuelta 1: Juan Carlos Muñoz (RIV, SF, OVR 56, 14 de titular en 14 PJ) → Martín Carlos Larretchart (RAC, SF, OVR 47, 8 de titular en 8 PJ) — no era suplente: titular en 14 de los 30 partidos de su club (2/5 son 12) y 0 de sus 14 desde el banco (la regla del usuario, 26/12/2026)
- **TOTS-A**: sale José Belermino Canteli (NOB); entra Manuel Pelegrina (EST)
  - vuelta 1: sale José Belermino Canteli, entra Manuel Pelegrina (EST, SF, OVR 74, 30 de titular en 30 PJ) — entra Manuel Pelegrina: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1942

- **ROY**: Francisco de la Mata (SLO) → José Eusebio Soriano (BAN)
  - vuelta 1: Francisco de la Mata (SLO, SF, OVR 62, 29 de titular en 29 PJ) → José Eusebio Soriano (BAN, C, OVR 64, 20 de titular en 20 PJ) — le gana en las dos miradas: fórmula del juego +1.4 contra -0.1, lectura de los partidos +1.8 contra +1.3 (desvíos dentro de los candidatos; suma +2.0)

### 1943

- **MIP**: Raúl Frutos (PLA) → Mario Boyé (BOC)
  - vuelta 1: Raúl Frutos (PLA, F, OVR 65, 30 de titular en 30 PJ) → Mario Boyé (BOC, SF, OVR 77, 24 de titular en 24 PJ) — no mejoró lo suficiente contra sus últimas temporadas: OVR 65, promedio de 1942: 64.0
- **SUB**: Mario Fernández (SLO) → Mario Rodolfo Sierro (CHA)
  - vuelta 1: Mario Fernández (SLO, PG, OVR 48, 12 de titular en 12 PJ) → Mario Rodolfo Sierro (CHA, SF, OVR 33, 10 de titular en 10 PJ) — no era suplente: titular en 12 de los 30 partidos de su club (2/5 son 12) y 0 de sus 12 desde el banco (la regla del usuario, 26/12/2026)

### 1944

- **SUB**: Osvaldo Bottini (VEL) → Eduardo Ricagni (PLA)
  - vuelta 1: Osvaldo Bottini (VEL, PG, OVR 46, 14 de titular en 14 PJ) → Eduardo Ricagni (PLA, PG, OVR 51, 8 de titular en 8 PJ) — no era suplente: titular en 14 de los 30 partidos de su club (2/5 son 12) y 0 de sus 14 desde el banco (la regla del usuario, 26/12/2026)

### 1945

- **SUB**: Federico Geronis (ROS) → Néstor Rossi (RIV)
  - vuelta 1: Federico Geronis (ROS, F, OVR 47, 14 de titular en 14 PJ) → Néstor Rossi (RIV, G, OVR 66, 9 de titular en 9 PJ) — no era suplente: titular en 14 de los 30 partidos de su club (2/5 son 12) y 0 de sus 14 desde el banco (la regla del usuario, 26/12/2026)

### 1946

- **SUB**: Alfredo Runzer (NOB) → Hugo Wigner Reyes (RAC)
  - vuelta 1: Alfredo Runzer (NOB, F, OVR 48, 12 de titular en 13 PJ) → Hugo Wigner Reyes (RAC, SF, OVR 60, 9 de titular en 9 PJ) — no era suplente: titular en 12 de los 30 partidos de su club (2/5 son 12) y 1 de sus 13 desde el banco (la regla del usuario, 26/12/2026)

### 1949

- **SUB**: Mario Papa (SLO) → Juan Carlos Carrera (ATL)
  - vuelta 1: Mario Papa (SLO, PG, OVR 62, 16 de titular en 16 PJ) → Juan Carlos Carrera (ATL, PG, OVR 53, 8 de titular en 8 PJ) — no era suplente: titular en 16 de los 34 partidos de su club (2/5 son 13.6) y 0 de sus 16 desde el banco (la regla del usuario, 26/12/2026)

### 1950

- **TOTS-A**: sale Llamil Simes (RAC); entra Ezra Sued (RAC)
  - vuelta 1: sale Llamil Simes, entra Ezra Sued (RAC, SF, OVR 74, 34 de titular en 34 PJ) — entra Ezra Sued: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1951

- **SUB**: Juan Manuel Romay (IND) → José Giarrizzo (SLO)
  - vuelta 1: Juan Manuel Romay (IND, PG, OVR 49, 13 de titular en 13 PJ) → José Giarrizzo (SLO, PG, OVR 30, 11 de titular en 11 PJ) — no era suplente: titular en 13 de los 32 partidos de su club (2/5 son 12.8) y 0 de sus 13 desde el banco (la regla del usuario, 26/12/2026)

### 1952

- **SUB**: Adalberto Rodríguez (BAN) → Juan Carlos Mendiburu (VEL)
  - vuelta 1: Adalberto Rodríguez (BAN, PG, OVR 56, 14 de titular en 14 PJ) → Juan Carlos Mendiburu (VEL, SF, OVR 55, 10 de titular en 10 PJ) — no era suplente: titular en 14 de los 30 partidos de su club (2/5 son 12) y 0 de sus 14 desde el banco (la regla del usuario, 26/12/2026)
- **TOTS-A**: sale Ernesto Grillo (IND); entra Carlos Lacasia (IND)
  - vuelta 1: sale Ernesto Grillo, entra Carlos Lacasia (IND, F, OVR 63, 25 de titular en 25 PJ) — entra Carlos Lacasia: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1953

- **SUB**: Urbano Reynoso (LAN) → Norberto Méndez (RAC)
  - vuelta 1: Urbano Reynoso (LAN, PG, OVR 50, 15 de titular en 15 PJ) → Norberto Méndez (RAC, PG, OVR 65, 11 de titular en 11 PJ) — no era suplente: titular en 15 de los 30 partidos de su club (2/5 son 12) y 0 de sus 15 desde el banco (la regla del usuario, 26/12/2026)

### 1954

- **SUB**: Gregorio Beraza (PLA) → Antonio Héctor Garabal (FCO)
  - vuelta 1: Gregorio Beraza (PLA, F, OVR 39, 14 de titular en 14 PJ) → Antonio Héctor Garabal (FCO, SF, OVR 54, 11 de titular en 11 PJ) — no era suplente: titular en 14 de los 30 partidos de su club (2/5 son 12) y 0 de sus 14 desde el banco (la regla del usuario, 26/12/2026)

### 1955

- **SUB**: Mario Alfredo Pavez (CHA) → Juan Carlos Navarro (BOC)
  - vuelta 1: Mario Alfredo Pavez (CHA, PG, OVR 41, 14 de titular en 14 PJ) → Juan Carlos Navarro (BOC, SF, OVR 52, 11 de titular en 11 PJ) — no era suplente: titular en 14 de los 30 partidos de su club (2/5 son 12) y 0 de sus 14 desde el banco (la regla del usuario, 26/12/2026)

### 1956

- **MIP**: Carmelo Simeone (VEL) → Vladislao Cap (RAC)
  - vuelta 1: Carmelo Simeone (VEL, GF, OVR 56, 20 de titular en 20 PJ) → Vladislao Cap (RAC, G, OVR 62, 28 de titular en 28 PJ) — le gana en las dos miradas: fórmula del juego +1.0 contra +0.1, lectura de los partidos +1.9 contra +1.2 (desvíos dentro de los candidatos; suma +1.6)
- **SUB**: Alfredo Rojas (LAN) → Horacio Darío Onzari (HUR)
  - vuelta 1: Alfredo Rojas (LAN, F, OVR 54, 13 de titular en 13 PJ) → Horacio Darío Onzari (HUR, PG, OVR 45, 11 de titular en 11 PJ) — no era suplente: titular en 13 de los 30 partidos de su club (2/5 son 12) y 0 de sus 13 desde el banco (la regla del usuario, 26/12/2026)

### 1957

- **DPOY**: Néstor Rossi (RIV) → Pedro Dellacha (RAC)
  - vuelta 1: Néstor Rossi (RIV, G, OVR 75, 19 de titular en 19 PJ) → Pedro Dellacha (RAC, FC, OVR 78, 21 de titular en 21 PJ) — el MVP es de un puesto defensivo: es también el DPOY
- **SUB**: Osvaldo Biaggio (BOC) → Pedro Mansilla (BOC)
  - vuelta 1: Osvaldo Biaggio (BOC, PG, OVR 46, 12 de titular en 12 PJ) → Pedro Mansilla (BOC, F, OVR 50, 10 de titular en 10 PJ) — no era suplente: titular en 12 de los 30 partidos de su club (2/5 son 12) y 0 de sus 12 desde el banco (la regla del usuario, 26/12/2026)

### 1958

- **SUB**: Pedro Mansilla (BOC) → Felipe Di Stefano (LAN)
  - vuelta 1: Pedro Mansilla (BOC, F, OVR 55, 16 de titular en 16 PJ) → Felipe Di Stefano (LAN, SF, OVR 36, 11 de titular en 11 PJ) — no era suplente: titular en 16 de los 30 partidos de su club (2/5 son 12) y 0 de sus 16 desde el banco (la regla del usuario, 26/12/2026)

### 1960

- **SUB**: José Yudica (BOC) → Raúl Decaria (IND)
  - vuelta 1: José Yudica (BOC, SF, OVR 60, 17 de titular en 17 PJ) → Raúl Decaria (IND, PF, OVR 43, 5 de titular en 5 PJ) — no era suplente: titular en 17 de los 30 partidos de su club (2/5 son 12) y 0 de sus 17 desde el banco (la regla del usuario, 26/12/2026)

### 1961

- **MIP**: Paulo Valentim (BOC) → Oscar Gómez Sánchez (GIM)
  - vuelta 1: Paulo Valentim (BOC, F, OVR 67, 30 de titular en 30 PJ) → Oscar Gómez Sánchez (GIM, SF, OVR 59, 27 de titular en 28 PJ) — le gana en las dos miradas: fórmula del juego +1.6 contra +0.7, lectura de los partidos +1.9 contra +1.3 (desvíos dentro de los candidatos; suma +1.4)

### 1962

- **MIP**: Alfredo Rojas (GIM) → César Luis Menotti (ROS)
  - vuelta 1: Alfredo Rojas (GIM, F, OVR 70, 27 de titular en 27 PJ) → César Luis Menotti (ROS, PG, OVR 68, 24 de titular en 24 PJ) — le gana en las dos miradas: fórmula del juego +0.8 contra -2.4, lectura de los partidos +1.7 contra +1.1 (desvíos dentro de los candidatos; suma +3.8)
- **SUB**: Adalberto Marchesi (HUR) → Luis Raúl Cardoso (ATL)
  - vuelta 1: Adalberto Marchesi (HUR, PG, OVR 60, 13 de titular en 13 PJ) → Luis Raúl Cardoso (ATL, GF, OVR 54, 8 de titular en 8 PJ) — no era suplente: titular en 13 de los 28 partidos de su club (2/5 son 11.2) y 0 de sus 13 desde el banco (la regla del usuario, 26/12/2026)
- **TOTS-A**: sale Alfredo Rojas (GIM); entra Martín Canseco (ARG)
  - vuelta 1: sale Alfredo Rojas, entra Martín Canseco (ARG, SF, OVR 63, 27 de titular en 27 PJ) — entra Martín Canseco: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1964

- **SUB**: César Luis Menotti (RAC) → Pedro Eugenio Callá (BOC)
  - vuelta 1: César Luis Menotti (RAC, PG, OVR 63, 18 de titular en 18 PJ) → Pedro Eugenio Callá (BOC, SF, OVR 57, 11 de titular en 11 PJ) — no era suplente: titular en 18 de los 30 partidos de su club (2/5 son 12) y 0 de sus 18 desde el banco (la regla del usuario, 26/12/2026)

### 1965

- **SUB**: Norberto Menéndez (BOC) → Alfio Basile (RAC)
  - vuelta 1: Norberto Menéndez (BOC, F, OVR 55, 14 de titular en 14 PJ) → Alfio Basile (RAC, PF, OVR 60, 13 de titular en 13 PJ) — no era suplente: titular en 14 de los 34 partidos de su club (2/5 son 13.6) y 0 de sus 14 desde el banco (la regla del usuario, 26/12/2026)

### 1966

- **ROY**: Osvaldo Sosa (ARG) → Alberto Ríos (VEL)
  - vuelta 1: Osvaldo Sosa (ARG, PG, OVR 61, 29 de titular en 29 PJ) → Alberto Ríos (VEL, SG, OVR 65, 38 de titular en 38 PJ) — Alberto Ríos es debutante y queda arriba del ROY (TOTS-M)

### 1967

- **MIP**: Ricardo Palma (ROS) → Aníbal Tarabini (IND)
  - vuelta 1: Ricardo Palma (ROS, SG, OVR 60, 34 de titular en 34 PJ) → Aníbal Tarabini (IND, SF, OVR 73, 35 de titular en 35 PJ) — le gana en las dos miradas: fórmula del juego +1.4 contra +0.3, lectura de los partidos +3.3 contra +1.6 (desvíos dentro de los candidatos; suma +2.9)

### 1968

- **SUB**: Amadeo Carrizo (RIV) → Carlos Bianchi (VEL)
  - vuelta 1: Amadeo Carrizo (RIV, C, OVR 69, 11 de titular en 12 PJ) → Carlos Bianchi (VEL, F, OVR 63, 15 de titular en 17 PJ) — le gana en las dos miradas: fórmula del juego +1.8 contra +0.0, lectura de los partidos +2.7 contra +2.1 (desvíos dentro de los candidatos; suma +2.4)

### 1969

- **SUB**: Carlos Bianchi (VEL) → Rubén Hugo Ayala (SLO)
  - vuelta 1: Carlos Bianchi (VEL, F, OVR 69, 20 de titular en 27 PJ) → Rubén Hugo Ayala (SLO, SF, OVR 62, 15 de titular en 17 PJ) — no era suplente: titular en 20 de los 39 partidos de su club (2/5 son 15.6) y 7 de sus 27 desde el banco (la regla del usuario, 26/12/2026)

### 1971

- **All-Rookie**: sale Santiago Santamaría (NOB); entra Osvaldo Potente (BOC)
  - vuelta 1: sale Santiago Santamaría, entra Osvaldo Potente (BOC, PG, OVR 65, 19 de titular en 20 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +1.7 contra +1.4, lectura de los partidos +2.2 contra +1.3 (suma +1.3)
- **ROY**: Santiago Santamaría (NOB) → Héctor Carlos Pelaez (FCO)
  - vuelta 1: Santiago Santamaría (NOB, SF, OVR 66, 26 de titular en 31 PJ) → Héctor Carlos Pelaez (FCO, GF, OVR 62, 47 de titular en 47 PJ) — le gana en las dos miradas: fórmula del juego +3.2 contra +1.4, lectura de los partidos +1.8 contra +1.3 (desvíos dentro de los candidatos; suma +2.3)
- **SUB**: Carlos Alberto Bulla (RIV) → Osvaldo Potente (BOC)
  - vuelta 1: Carlos Alberto Bulla (RIV, F, OVR 56, 12 de titular en 30 PJ) → Osvaldo Potente (BOC, PG, OVR 65, 19 de titular en 20 PJ) — era titular habitual y se perdió partidos: titular en 12 de 30, con el 70% de los partidos de su club el año anterior y el 79% el siguiente

### 1973

- **SUB**: Rubén Peracca (BOC) → Hugo Gottardi (RAC)
  - vuelta 1: Rubén Peracca (BOC, SG, OVR 62, 16 de titular en 33 PJ) → Hugo Gottardi (RAC, SF, OVR 56, 15 de titular en 19 PJ) — era titular habitual y se perdió partidos: titular en 16 de 33, con el 89% de los partidos de su club el año anterior y el 92% el siguiente

### 1975

- **MIP**: José Luis Saldaño (COL) → José Rubén Scalise (HUR)
  - vuelta 1: José Luis Saldaño (COL, SF, OVR 67, 31 de titular en 33 PJ) → José Rubén Scalise (HUR, SF, OVR 64, 32 de titular en 39 PJ) — le gana en las dos miradas: fórmula del juego +0.2 contra -2.3, lectura de los partidos +2.3 contra +1.3 (desvíos dentro de los candidatos; suma +3.4)

### 1976

- **MIP**: Sergio Fortunato (RAC) → Alberto Beltrán (GIM)
  - vuelta 1: Sergio Fortunato (RAC, F, OVR 57, 32 de titular en 35 PJ) → Alberto Beltrán (GIM, PG, OVR 68, 38 de titular en 40 PJ) — le gana en las dos miradas: fórmula del juego +1.7 contra +1.6, lectura de los partidos +2.6 contra +1.6 (desvíos dentro de los candidatos; suma +1.1)
- **TOTS-A**: sale Augusto Ricardo Sánchez (COL); entra José Luis Saldaño (COL)
  - vuelta 1: sale Augusto Ricardo Sánchez, entra José Luis Saldaño (COL, F, OVR 66, 25 de titular en 26 PJ) — entra José Luis Saldaño: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1977

- **MIP**: Roque Avallay (CHA) → Oscar Antonio Coullery (ROS)
  - vuelta 1: Roque Avallay (CHA, F, OVR 65, 58 de titular en 58 PJ) → Oscar Antonio Coullery (ROS, SG, OVR 56, 26 de titular en 32 PJ) — no es un jugador en ascenso: OVR 65, ya había tenido 69 (es un regreso)
- **SUB**: Jorge Oscar Santecchia (EST) → Héctor Oscar Artico (RIV)
  - vuelta 1: Jorge Oscar Santecchia (EST, SF, OVR 60, 25 de titular en 51 PJ) → Héctor Oscar Artico (RIV, PF, OVR 62, 21 de titular en 37 PJ) — era titular habitual y se perdió partidos: titular en 25 de 51, con el 80% de los partidos de su club el año anterior y el 89% el siguiente

### 1978

- **MIP**: José Luis Petti (PLA) → Sergio Fortunato (EST)
  - vuelta 1: José Luis Petti (PLA, F, OVR 57, 39 de titular en 45 PJ) → Sergio Fortunato (EST, SF, OVR 70, 50 de titular en 50 PJ) — le gana en las dos miradas: fórmula del juego +1.1 contra -0.8, lectura de los partidos +3.1 contra +0.5 (desvíos dentro de los candidatos; suma +4.5)

### 1979

- **MIP**: Héctor Chazarreta (ROS) → Carlos Ischia (VEL)
  - vuelta 1: Héctor Chazarreta (ROS, GF, OVR 64, 26 de titular en 30 PJ) → Carlos Ischia (VEL, PG, OVR 75, 26 de titular en 29 PJ) — le gana en las dos miradas: fórmula del juego +0.6 contra -0.8, lectura de los partidos +2.0 contra +1.2 (desvíos dentro de los candidatos; suma +2.2)
- **WNG**: Félix Orte (ROS) → Antonio Alzamendi (IND)
  - vuelta 1: Félix Orte (ROS, SF, OVR 75, 32 de titular en 32 PJ) → Antonio Alzamendi (IND, SF, OVR 76, 27 de titular en 27 PJ) — le gana en las dos miradas: fórmula del juego +3.5 contra +2.2, lectura de los partidos +2.4 contra +1.8 (desvíos dentro de los candidatos; suma +1.9)

### 1980

- **MIP**: Edgardo Luis Paruzzo (TIG) → Dante Sanabria (HUR)
  - vuelta 1: Edgardo Luis Paruzzo (TIG, SF, OVR 59, 35 de titular en 36 PJ) → Dante Sanabria (HUR, SF, OVR 73, 44 de titular en 44 PJ) — le gana en las dos miradas: fórmula del juego +1.9 contra -2.3, lectura de los partidos +3.1 contra +0.1 (desvíos dentro de los candidatos; suma +7.2)
- **ROY**: Pierino Lattuada (UNI) → Juan Alberto Acosta Silva (NOB)
  - vuelta 1: Pierino Lattuada (UNI, F, OVR 64, 37 de titular en 37 PJ) → Juan Alberto Acosta Silva (NOB, SG, OVR 63, 49 de titular en 49 PJ) — le gana en las dos miradas: fórmula del juego +2.3 contra +1.1, lectura de los partidos +2.0 contra +1.3 (desvíos dentro de los candidatos; suma +1.9)

### 1981

- **MIP**: José Luis Cuciuffo (TAL) → Víctor Ramos (NOB)
  - vuelta 1: José Luis Cuciuffo (TAL, PF, OVR 61, 42 de titular en 43 PJ) → Víctor Ramos (NOB, SF, OVR 69, 26 de titular en 30 PJ) — le gana en las dos miradas: fórmula del juego +1.8 contra -2.3, lectura de los partidos +2.3 contra +0.7 (desvíos dentro de los candidatos; suma +5.7)
- **STR**: Carlos Bianchi (VEL) → Miguel Ángel Brindisi (BOC)
  - vuelta 1: Carlos Bianchi (VEL, F, OVR 71, 33 de titular en 40 PJ) → Miguel Ángel Brindisi (BOC, F, OVR 79, 41 de titular en 43 PJ) — le gana en las dos miradas: fórmula del juego +1.9 contra +1.2, lectura de los partidos +2.2 contra +1.3 (desvíos dentro de los candidatos; suma +1.6)
- **TOTS-D**: sale Juan Domingo Rocchia (FCO); entra Oscar Garré (FCO)
  - vuelta 1: sale Juan Domingo Rocchia, entra Oscar Garré (FCO, GF, OVR 67, 46 de titular en 46 PJ) — entra Oscar Garré: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1982

- **TOTS-A**: sale Hugo Gottardi (EST); entra Rubén Galletti (EST)
  - vuelta 1: sale Hugo Gottardi, entra Rubén Galletti (EST, F, OVR 62, 17 de titular en 30 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.5 contra +1.0, lectura de los partidos +2.6 contra +1.9 (suma +2.2)

### 1983

- **MIP**: Oscar Agonil (FCO) → José Daniel Ponce (EST)
  - vuelta 1: Oscar Agonil (FCO, GF, OVR 66, 44 de titular en 45 PJ) → José Daniel Ponce (EST, SG, OVR 68, 30 de titular en 30 PJ) — le gana en las dos miradas: fórmula del juego +2.1 contra +1.4, lectura de los partidos +2.5 contra +1.6 (desvíos dentro de los candidatos; suma +1.7)

### 1984

- **MID**: Sergio Batista (ARG) → Enzo Francescoli (RIV)
  - vuelta 1: Sergio Batista (ARG, G, OVR 76, 42 de titular en 42 PJ) → Enzo Francescoli (RIV, SG, OVR 77, 39 de titular en 41 PJ) — le gana en las dos miradas: fórmula del juego +5.0 contra +0.6, lectura de los partidos +2.3 contra +1.8 (desvíos dentro de los candidatos; suma +5.0)
- **MIP**: Ángel Guillermo Hoyos (TAL) → Jorge Roberto Rinaldi (SLO)
  - vuelta 1: Ángel Guillermo Hoyos (TAL, PG, OVR 62, 28 de titular en 34 PJ) → Jorge Roberto Rinaldi (SLO, F, OVR 63, 24 de titular en 24 PJ) — no es un jugador en ascenso: OVR 62, ya había tenido 64 (es un regreso)
- **SUB**: Juan José López (ARG) → José Carlos Fantaguzzi (FCO)
  - vuelta 1: Juan José López (ARG, PG, OVR 59, 10 de titular en 26 PJ) → José Carlos Fantaguzzi (FCO, G, OVR 55, 11 de titular en 24 PJ) — era titular habitual y se perdió partidos: titular en 10 de 26, con el 75% de los partidos de su club el año anterior y el 83% el siguiente

### 1985

- **SUB**: Osvaldo Mattei (INS) → Juan José López (ARG)
  - vuelta 1: Osvaldo Mattei (INS, SF, OVR 36, 4 de titular en 10 PJ) → Juan José López (ARG, SG, OVR 55, 2 de titular en 5 PJ) — le gana en las dos miradas: fórmula del juego +3.2 contra +2.5, lectura de los partidos +3.0 contra +1.7 (desvíos dentro de los candidatos; suma +2.0)

### 1986

- **SUB**: Néstor Gorosito (RIV) → Norberto Alonso (RIV)
  - vuelta 1: Néstor Gorosito (RIV, G, OVR 54, 7 de titular en 32 PJ) → Norberto Alonso (RIV, PG, OVR 65, 11 de titular en 15 PJ) — era titular habitual y se perdió partidos: titular en 7 de 32, con el 70% de los partidos de su club el año anterior y el 84% el siguiente
- **TOTS-A**: sale Enzo Francescoli (RIV); entra José Raúl Iglesias (EST)
  - vuelta 1: sale Enzo Francescoli — jugó de PG ese año: no es de esta línea
  - vuelta 1: entra José Raúl Iglesias (EST, SF, OVR 69, 25 de titular en 28 PJ) — faltaba uno
- **TOTS-M**: sale Américo Gallego (RIV); entra Enzo Francescoli (RIV)
  - vuelta 1: sale Américo Gallego, entra Enzo Francescoli (RIV, PG, OVR 85, 32 de titular en 32 PJ) — entra Enzo Francescoli: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1988

- **ROY**: Jorge Da Silva (RIV) → Rubén Paz (RAC)
  - vuelta 1: Jorge Da Silva (RIV, F, OVR 72, 31 de titular en 32 PJ) → Rubén Paz (RAC, SF, OVR 82, 21 de titular en 22 PJ) — Rubén Paz es debutante y queda arriba del ROY (BDO, TOTS-A, WNG)

### 1989

- **N10**: Ricardo Bochini (IND) → Rubén Darío Insúa (IND)
- **SUB**: Patricio Mac Allister (EST) → Marcelo Omar Caviglia (CDE)
  - vuelta 1: Patricio Mac Allister (EST, SF, OVR 53, 10 de titular en 24 PJ) → Marcelo Omar Caviglia (CDE, SF, OVR 60, 14 de titular en 26 PJ) — llegó a mitad de año de afuera de la liga: titular en 10 de 24 y titular habitual el año siguiente (95% de los partidos)

### 1990

- **All-Rookie**: sale Leonardo Astrada (RIV), Mauricio Roberto Pochettino (NOB); entra Rubén Da Silva (RIV), Germán Burgos (FCO)
  - vuelta 1: sale Leonardo Astrada, entra Rubén Da Silva (RIV, F, OVR 72, 18 de titular en 22 PJ) — entra el ROY
  - vuelta 1: sale Mauricio Roberto Pochettino, entra Germán Burgos (FCO, C, OVR 60, 22 de titular en 22 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +1.3 contra +0.6, lectura de los partidos +1.8 contra +1.1 (suma +1.3)
- **MID**: Claudio Marangoni (BOC) → Ernesto Corti (RIV)
  - vuelta 1: Claudio Marangoni (BOC, G, OVR 69, 23 de titular en 27 PJ) → Ernesto Corti (RIV, G, OVR 70, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +3.2 contra +0.1, lectura de los partidos +2.7 contra +1.7 (desvíos dentro de los candidatos; suma +4.1)
- **ROY**: Félix Torres Rodríguez (MAN) → Rubén Da Silva (RIV)
  - vuelta 1: Félix Torres Rodríguez (MAN, F, OVR 69, 33 de titular en 35 PJ) → Rubén Da Silva (RIV, F, OVR 72, 18 de titular en 22 PJ) — Rubén Da Silva es debutante y queda arriba del ROY (TOTS-A)
- **TOTS-D**: sale Fernando Cáceres (ARG); entra Osvaldo Inre Coloccini (VEL)
  - vuelta 1: sale Fernando Cáceres, entra Osvaldo Inre Coloccini (VEL, PF, OVR 68, 35 de titular en 36 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.1 contra +0.3, lectura de los partidos +1.6 contra +0.9 (suma +2.4)
- **TOTS-M**: sale Héctor Chazarreta (TAL); entra Diego Simeone (VEL)
  - vuelta 1: sale Héctor Chazarreta, entra Diego Simeone (VEL, SG, OVR 63, 30 de titular en 32 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.0 contra -0.8, lectura de los partidos +1.6 contra +0.8 (suma +3.5)

### 1991

- **MID**: Claudio Borghi (UNI) → Darío Javier Franco (NOB)
  - vuelta 1: Claudio Borghi (HUR, SG, OVR 78, 20 de titular en 27 PJ) → Darío Javier Franco (NOB, SG, OVR 68, 37 de titular en 38 PJ) — le gana en las dos miradas: fórmula del juego +2.3 contra +0.5, lectura de los partidos +1.9 contra +1.3 (desvíos dentro de los candidatos; suma +2.3)
- **N10**: Rubén Paz (RAC) → Diego Latorre (BOC)
- **SUB**: Ricardo Bochini (IND) → Víctor Hugo Delgado (HUR)
  - vuelta 1: Ricardo Bochini (IND, PG, OVR 71, 13 de titular en 17 PJ) → Víctor Hugo Delgado (HUR, SG, OVR 63, 13 de titular en 17 PJ) — era titular habitual y se perdió partidos: titular en 13 de 17, con el 71% de los partidos de su club el año anterior y sin año siguiente en la liga (se fue o se retiró)
- **TOTS-M**: sale Claudio Borghi (UNI), Rubén Paz (RAC); entra Claudio Borghi (HUR), Darío Javier Franco (NOB)
  - vuelta 1: sale Rubén Paz, entra Darío Javier Franco (NOB, SG, OVR 68, 37 de titular en 38 PJ) — entra Darío Javier Franco: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1992

- **Guante**: Luis Islas (IND) → Carlos Navarro Montoya (BOC)
  - vuelta 1: Luis Islas (IND, C, OVR 74, 37 de titular en 37 PJ) → Carlos Navarro Montoya (BOC, C, OVR 74, 38 de titular en 38 PJ) — le gana en las dos miradas: fórmula del juego +1.7 contra +1.1, lectura de los partidos +1.7 contra +1.2 (desvíos dentro de los candidatos; suma +1.1)
- **MIP**: Claudio Úbeda (ROS) → Darío Scotto (PLA)
  - vuelta 1: Claudio Úbeda (ROS, GF, OVR 63, 38 de titular en 38 PJ) → Darío Scotto (PLA, F, OVR 70, 32 de titular en 32 PJ) — le gana en las dos miradas: fórmula del juego +1.3 contra +0.6, lectura de los partidos +1.7 contra -0.4 (desvíos dentro de los candidatos; suma +2.8)
- **TOTS-A**: sale Darío Scotto (PLA); entra Ariel Arnaldo Ortega (RIV)
  - vuelta 1: sale Darío Scotto, entra Ariel Arnaldo Ortega (RIV, SF, OVR 62, 6 de titular en 14 PJ) — entra Ariel Arnaldo Ortega: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal
- **TOTS-M**: sale Mariano Dalla Libera (PLA); entra Sergio Berti (RIV)
  - vuelta 1: sale Mariano Dalla Libera, entra Sergio Berti (RIV, PG, OVR 67, 25 de titular en 26 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +1.0 contra -0.2, lectura de los partidos +1.8 contra +1.3 (suma +1.8)

### 1993

- **All-Rookie**: sale Pablo Rotchen (IND); entra Marcelo Carracedo (EST)
  - vuelta 1: sale Pablo Rotchen, entra Marcelo Carracedo (EST, SG, OVR 64, 25 de titular en 28 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +2.3 contra -0.7, lectura de los partidos +2.5 contra +1.1 (suma +4.4)
- **MID**: Gustavo Zapata (RIV) → Walter Reinaldo Pico (VEL)
  - vuelta 1: Gustavo Zapata (RIV, SG, OVR 70, 35 de titular en 36 PJ) → Walter Reinaldo Pico (VEL, SG, OVR 67, 34 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +1.0 contra -0.4, lectura de los partidos +2.7 contra +2.0 (desvíos dentro de los candidatos; suma +2.1)
- **MIP**: Guillermo Barros Schelotto (GIM) → Claudio Martín París (EST)
  - vuelta 1: Guillermo Barros Schelotto (GIM, SF, OVR 65, 35 de titular en 36 PJ) → Claudio Martín París (EST, SG, OVR 63, 31 de titular en 33 PJ) — le gana en las dos miradas: fórmula del juego +2.2 contra -3.1, lectura de los partidos +1.4 contra +0.4 (desvíos dentro de los candidatos; suma +6.3)
- **N10**: Alberto Márcico (BOC) → Rubén Da Silva (RIV)
- **SUB**: Claudio Borghi (PLA) → Carlos Alberto Graff (PLA)
  - vuelta 1: Claudio Borghi (PLA, SG, OVR 69, 9 de titular en 12 PJ) → Carlos Alberto Graff (PLA, F, OVR 42, 14 de titular en 18 PJ) — no era suplente: titular en 9 de los 19 partidos de su club mientras estuvo (llegó o se fue en el año) (2/5 son 7.6) y 3 de sus 12 desde el banco (la regla del usuario, 26/12/2026)
- **TOTS-M**: sale José Basualdo (VEL), Gustavo Zapata (RIV); entra Rubén Da Silva (RIV), Walter Reinaldo Pico (VEL)
  - vuelta 1: sale Gustavo Zapata, entra Rubén Da Silva (RIV, PG, OVR 71, 32 de titular en 34 PJ) — entra Rubén Da Silva: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal
  - vuelta 1: sale José Basualdo, entra Walter Reinaldo Pico (VEL, SG, OVR 67, 34 de titular en 37 PJ) — entra Walter Reinaldo Pico: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1994

- **All-Rookie**: sale Néstor Gabriel Cedrés (ARG), Claudio Marcelo Mele (GYT); entra Néstor Gabriel Cedrés (RIV), Hernán Crespo (RIV)
  - vuelta 1: sale Claudio Marcelo Mele, entra Hernán Crespo (RIV, F, OVR 65, 21 de titular en 25 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +2.8 contra +1.3, lectura de los partidos +2.2 contra +0.6 (suma +3.1)
- **MID**: Fernando Galetto (LAN) → Diego Cagna (IND)
  - vuelta 1: Fernando Galetto (LAN, G, OVR 71, 31 de titular en 33 PJ) → Diego Cagna (IND, SG, OVR 67, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +2.1 contra +1.3, lectura de los partidos +2.5 contra +1.7 (desvíos dentro de los candidatos; suma +1.5)
- **Playmaker**: Jorge Cordon (FCO) → Claudio Alejandro Rivadero (BEL)
  - vuelta 1: Jorge Cordon (FCO, G, OVR 62, 33 de titular en 35 PJ) → Claudio Alejandro Rivadero (BEL, SG, OVR 61, 28 de titular en 31 PJ) — le gana en las dos miradas: fórmula del juego +6.6 contra +2.7, lectura de los partidos +5.6 contra +2.6 (desvíos dentro de los candidatos; suma +6.9)
- **SUB**: Carlos Alfaro Moreno (IND) → Ricardo Gareca (IND)
  - vuelta 1: Carlos Alfaro Moreno (IND, SF, OVR 64, 10 de titular en 14 PJ) → Ricardo Gareca (IND, F, OVR 57, 11 de titular en 15 PJ) — no era suplente: titular en 10 de los 19 partidos de su club mientras estuvo (llegó o se fue en el año) (2/5 son 7.6) y 4 de sus 14 desde el banco (la regla del usuario, 26/12/2026)
- **TOTS-A**: sale Guillermo Barros Schelotto (GIM); entra Hernán Crespo (RIV)
  - vuelta 1: sale Guillermo Barros Schelotto, entra Hernán Crespo (RIV, F, OVR 65, 21 de titular en 25 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +1.9 contra +0.5, lectura de los partidos +2.1 contra +1.1 (suma +2.5)
- **TOTS-M**: sale Omar Arnaldo Palma (ROS); entra Diego Cagna (IND)
  - vuelta 1: sale Omar Arnaldo Palma, entra Diego Cagna (IND, SG, OVR 67, 36 de titular en 37 PJ) — entra Diego Cagna: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1995

- **All-Rookie**: sale Gustavo Martín Chacoma (TAL); entra Gustavo Jorge Campagnuolo (CDE)
  - vuelta 1: sale Gustavo Martín Chacoma, entra Gustavo Jorge Campagnuolo (CDE, C, OVR 60, 15 de titular en 16 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +1.3 contra +0.0, lectura de los partidos +1.3 contra +0.8 (suma +1.8)
- **SUB**: Christian Bassedas (VEL) → Hernán Crespo (RIV)
  - vuelta 1: Christian Bassedas (VEL, SF, OVR 64, 17 de titular en 21 PJ) → Hernán Crespo (RIV, F, OVR 57, 14 de titular en 18 PJ) — no era suplente: titular en 17 de los 38 partidos de su club (2/5 son 15.2) y 4 de sus 21 desde el banco (la regla del usuario, 26/12/2026)
- **TOTS-D**: sale Néstor Fabbri (BOC); entra Guillermo Sanguinetti (GIM)
  - vuelta 1: sale Néstor Fabbri, entra Guillermo Sanguinetti (GIM, GF, OVR 67, 35 de titular en 36 PJ) — entra Guillermo Sanguinetti: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1996

- **CB**: Oscar Ruggeri (SLO) → Pedro Barrios (HUR)
  - vuelta 1: Oscar Ruggeri (SLO, PF, OVR 76, 26 de titular en 29 PJ) → Pedro Barrios (HUR, FC, OVR 70, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +2.2 contra +0.6, lectura de los partidos +1.4 contra +0.7 (desvíos dentro de los candidatos; suma +2.3)
- **FB**: Carlos Mac Allister (BOC) → Raúl Cardozo (VEL)
  - vuelta 2: Carlos Mac Allister (BOC, GF, OVR 67, 32 de titular en 34 PJ) → Raúl Cardozo (VEL, GF, OVR 69, 35 de titular en 36 PJ) — le gana en las dos miradas: fórmula del juego -0.1 contra -0.2, lectura de los partidos +3.0 contra +1.9 (desvíos dentro de los candidatos; suma +1.2)
- **SUB**: Enzo Francescoli (RIV) → Silvio René Carrario (RAC)
  - vuelta 1: Enzo Francescoli (RIV, F, OVR 77, 16 de titular en 20 PJ) → Silvio René Carrario (RAC, F, OVR 55, 9 de titular en 13 PJ) — no era suplente: titular en 16 de los 38 partidos de su club (2/5 son 15.2) y 4 de sus 20 desde el banco (la regla del usuario, 26/12/2026)
- **TOTS-D**: sale Oscar Ruggeri (SLO); entra Carlos Mac Allister (BOC)
  - vuelta 1: sale Oscar Ruggeri, entra Carlos Mac Allister (BOC, GF, OVR 67, 32 de titular en 34 PJ) — entra Carlos Mac Allister: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal
- **TOTS-M**: sale Jorge Burruchaga (IND); entra Rubén Oscar Capria (RAC)
  - vuelta 1: sale Jorge Burruchaga, entra Rubén Oscar Capria (RAC, PG, OVR 69, 36 de titular en 37 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +3.0 contra +0.9, lectura de los partidos +1.6 contra +1.0 (suma +2.7)

### 1997

- **DPOY**: José Luis Félix Chilavert (VEL) → Daniel Cravero (LAN)
  - vuelta 1: José Luis Félix Chilavert (VEL, C, OVR 75, 24 de titular en 24 PJ) → Daniel Cravero (LAN, G, OVR 69, 32 de titular en 34 PJ) — le gana en las dos miradas: fórmula del juego +1.3 contra +0.0, lectura de los partidos +1.7 contra +0.6 (desvíos dentro de los candidatos; suma +2.4)
- **MID**: Leonardo Astrada (RIV) → Daniel Cravero (LAN)
  - vuelta 1: Leonardo Astrada (RIV, G, OVR 71, 32 de titular en 34 PJ) → Daniel Cravero (LAN, G, OVR 69, 32 de titular en 34 PJ) — el DPOY gana el premio de su puesto
- **SUB**: Carlos Ramón Rosas (GJU) → Manteca Martínez (BOC)
  - vuelta 1: Carlos Ramón Rosas (GJU, SG, OVR 47, 14 de titular en 18 PJ) → Manteca Martínez (BOC, F, OVR 58, 13 de titular en 17 PJ) — no era suplente: titular en 14 de los 19 partidos de su club mientras estuvo (llegó o se fue en el año) (2/5 son 7.6) y 4 de sus 18 desde el banco (la regla del usuario, 26/12/2026)
- **TOTS-A**: sale Guillermo Barros Schelotto (GIM); entra Ariel Arnaldo Ortega (RIV)
  - vuelta 1: sale Guillermo Barros Schelotto, entra Ariel Arnaldo Ortega (RIV, SF, OVR 68, 12 de titular en 16 PJ) — entra Ariel Arnaldo Ortega: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

## Dudas (no cambian nada)

Ganadores a los que otro supera por 1,5 o más en la suma de las dos miradas sin ganarles en las dos (el MVP ya no entra: no cambia):

- 1931 TOTS-A: 3 de EST (los que tienen premio)
- 1931 DPOY: José Hipólito Fossa (SLO, PF, OVR 71, 34 de titular en 34 PJ); Emilio Carlos Méndez (ARG, GF, OVR 63, 34 de titular en 34 PJ) suma +1.6 (fórmula +2.6 contra -0.1, lectura +0.5 contra +1.6)
- 1931 ROY: Antonio Alberino (BOC, SF, OVR 75, 34 de titular en 34 PJ); Alberto Fassora (RAC, PG, OVR 72, 26 de titular en 26 PJ) suma +1.7 (fórmula +3.6 contra +1.8, lectura +2.3 contra +2.3)
- 1932 WNG: Carlos Peucelle (RIV, SF, OVR 75, 31 de titular en 32 PJ); Gabriel Magán (SLO, SF, OVR 75, 32 de titular en 32 PJ) suma +2.7 (fórmula +3.6 contra +1.3, lectura +2.3 contra +1.8)
- 1932 MIP: Arturo Naón (GIM, F, OVR 64, 18 de titular en 19 PJ); Vicente Ruscitti (VEL, GF, OVR 61, 34 de titular en 34 PJ) suma +2.4 (fórmula +1.8 contra -2.2, lectura +0.6 contra +2.2)
- 1933 ROY: Martim (BOC, G, OVR 64, 28 de titular en 28 PJ); Federico Tello (RIV, SF, OVR 60, 23 de titular en 23 PJ) suma +3.9 (fórmula +2.6 contra -1.4, lectura +2.0 contra +2.1)
- 1935 ROY: Domingos Da Guia (BOC, FC, OVR 74, 32 de titular en 32 PJ); Luis Alberto Mata (IND, F, OVR 66, 27 de titular en 27 PJ) suma +2.3 (fórmula +2.2 contra -0.6, lectura +2.2 contra +2.7)
- 1936 MIP: José Manuel Moreno (RIV, PG, OVR 83, 33 de titular en 33 PJ); Luis Vasini (RIV, FC, OVR 71, 33 de titular en 33 PJ) suma +1.8 (fórmula -0.1 contra -2.2, lectura +2.6 contra +2.9)
- 1937 DPOY: Esteban Malazzo (RIV, GF, OVR 71, 34 de titular en 34 PJ); Lorenzo Gilli (SLO, PF, OVR 67, 34 de titular en 34 PJ) suma +1.5 (fórmula +2.2 contra -0.7, lectura +0.9 contra +2.3)
- 1938 MIP: Florencio Caffaratti (VEL, PG, OVR 60, 29 de titular en 29 PJ); Sabino Coletta (IND, PF, OVR 73, 31 de titular en 31 PJ) suma +3.7 (fórmula +1.5 contra -2.3, lectura +1.9 contra +2.0)
- 1939 DPOY: Raúl Leguizamón (IND, G, OVR 72, 34 de titular en 34 PJ); Ángel Perucca (NOB, G, OVR 73, 34 de titular en 34 PJ) suma +3.4 (fórmula +2.7 contra -1.1, lectura +1.3 contra +1.7)
- 1939 Golden Glove: Fernando Bello (IND, C, OVR 72, 29 de titular en 29 PJ); Juan Estrada (BOC, C, OVR 68, 29 de titular en 29 PJ) suma +1.7 (fórmula +1.6 contra -0.6, lectura +1.0 contra +1.5)
- 1940 MIP: Jaime Sarlanga (BOC, F, OVR 74, 30 de titular en 30 PJ); Rodolfo Danza (FCO, SF, OVR 55, 17 de titular en 17 PJ) suma +2.4 (fórmula +2.0 contra -0.5, lectura +1.2 contra +1.2)
- 1942 MIP: Rinaldo Martino (SLO, PG, OVR 82, 30 de titular en 30 PJ); Carlos Sosa (BOC, GF, OVR 74, 27 de titular en 27 PJ) suma +3.8 (fórmula +1.1 contra -2.5, lectura +1.7 contra +1.6)
- 1943 MID: Carlos Sosa (BOC, GF, OVR 78, 29 de titular en 29 PJ); Ernesto Lazzatti (BOC, G, OVR 76, 30 de titular en 30 PJ) suma +1.7 (fórmula +1.4 contra -0.7, lectura +2.3 contra +2.8)
- 1944 MIP: Ricardo Infante (EST, F, OVR 61, 22 de titular en 22 PJ); Pío Sixto Corcuera (BOC, PG, OVR 71, 28 de titular en 28 PJ) suma +3.9 (fórmula +0.9 contra -2.8, lectura +2.1 contra +1.8)
- 1945 WNG: Félix Loustau (RIV, SF, OVR 79, 29 de titular en 29 PJ); Mario Boyé (BOC, SF, OVR 79, 27 de titular en 27 PJ) suma +3.6 (fórmula +3.8 contra +0.7, lectura +2.6 contra +2.1)
- 1946 DPOY: Oscar Basso (SLO, PF, OVR 71, 30 de titular en 30 PJ); Ricardo Vaghi (RIV, FC, OVR 72, 28 de titular en 28 PJ) suma +2.1 (fórmula +1.8 contra -0.5, lectura +1.7 contra +1.9)
- 1946 MID: Ángel Zubieta (SLO, GF, OVR 73, 30 de titular en 30 PJ); Néstor Rossi (RIV, G, OVR 72, 25 de titular en 25 PJ) suma +1.7 (fórmula +1.4 contra -0.7, lectura +1.7 contra +2.1)
- 1946 CB: Oscar Basso (SLO, PF, OVR 71, 30 de titular en 30 PJ); Ricardo Vaghi (RIV, FC, OVR 72, 28 de titular en 28 PJ) suma +1.7 (fórmula +1.8 contra -0.2, lectura +1.7 contra +1.9)
- 1947 DPOY: Néstor Rossi (RIV, G, OVR 75, 29 de titular en 29 PJ); Adolfo Silvestre Mammana (PLA, GF, OVR 58, 30 de titular en 30 PJ) suma +2.2 (fórmula +3.0 contra -1.3, lectura +0.3 contra +2.3)
- 1947 WNG: Félix Loustau (RIV, SF, OVR 81, 30 de titular en 30 PJ); Mario Boyé (BOC, SF, OVR 78, 26 de titular en 26 PJ) suma +1.9 (fórmula +3.6 contra +1.6, lectura +2.1 contra +2.3)
- 1949 N10: Norberto Méndez (RAC, PG, OVR 84, 31 de titular en 31 PJ); Llamil Simes (RAC, PG, OVR 80, 31 de titular en 31 PJ) suma +2.3 (fórmula +3.2 contra +1.2, lectura +3.3 contra +3.0)
- 1949 MIP: Juan José Pizzuti (BAN, PG, OVR 69, 34 de titular en 34 PJ); Santiago Vernazza (PLA, SF, OVR 74, 31 de titular en 31 PJ) suma +4.8 (fórmula +1.8 contra -2.8, lectura +2.6 contra +2.5)
- 1950 WNG: Ezra Sued (RAC, SF, OVR 74, 34 de titular en 34 PJ); Raúl Osvaldo Contini (NOB, SF, OVR 69, 34 de titular en 34 PJ) suma +1.9 (fórmula +2.7 contra +0.2, lectura +1.6 contra +2.2)
- 1950 N10: Norberto Méndez (RAC, PG, OVR 80, 25 de titular en 25 PJ); Llamil Simes (RAC, PG, OVR 77, 31 de titular en 31 PJ) suma +1.6 (fórmula +2.2 contra +0.6, lectura +2.5 contra +2.4)
- 1952 WNG: Félix Loustau (RIV, SF, OVR 78, 30 de titular en 30 PJ); Santiago Vernazza (RIV, SF, OVR 77, 30 de titular en 30 PJ) suma +2.6 (fórmula +3.1 contra +0.5, lectura +2.1 contra +2.0)
- 1953 DPOY: Amadeo Carrizo (RIV, C, OVR 79, 29 de titular en 29 PJ); Pedro Dellacha (RAC, FC, OVR 75, 30 de titular en 30 PJ) suma +1.8 (fórmula +2.4 contra +0.0, lectura +1.7 contra +2.3)
- 1954 DPOY: Julio Elías Musimessi (BOC, C, OVR 72, 25 de titular en 25 PJ); José Varacka (IND, G, OVR 68, 30 de titular en 30 PJ) suma +1.6 (fórmula +2.0 contra +0.0, lectura +1.8 contra +2.1)
- 1955 DPOY: Pedro Dellacha (RAC, FC, OVR 74, 25 de titular en 25 PJ); Juan Pío Barraza (IND, FC, OVR 69, 29 de titular en 29 PJ) suma +1.6 (fórmula +2.7 contra +0.7, lectura +1.6 contra +2.0)
- 1955 MIP: Francisco Loiácono (GIM, F, OVR 62, 28 de titular en 28 PJ); Luis Pentrelli (GIM, SF, OVR 64, 28 de titular en 28 PJ) suma +3.5 (fórmula +1.3 contra -2.9, lectura +1.2 contra +1.9)
- 1957 DPOY: Pedro Dellacha (RAC, FC, OVR 78, 21 de titular en 21 PJ); Rafael García Fierro (VEL, GF, OVR 66, 30 de titular en 30 PJ) suma +2.5 (fórmula +2.3 contra -0.6, lectura +1.0 contra +1.4)
- 1957 CB: Pedro Dellacha (RAC, FC, OVR 78, 21 de titular en 21 PJ); Juan Alberto Bendazzi (IND, PF, OVR 68, 30 de titular en 30 PJ) suma +1.8 (fórmula +1.5 contra -0.6, lectura +1.2 contra +1.4)
- 1963 MIP: Pedro Prospitti (EST, PG, OVR 67, 26 de titular en 26 PJ); Ermindo Onega (RIV, SF, OVR 78, 26 de titular en 26 PJ) suma +4.0 (fórmula +1.8 contra -2.3, lectura +1.8 contra +2.0)
- 1964 MIP: Juan Carlos Cárdenas (RAC, F, OVR 62, 24 de titular en 24 PJ); José Eduardo Curia (VEL, SF, OVR 68, 28 de titular en 28 PJ) suma +4.4 (fórmula +1.7 contra -2.2, lectura +2.3 contra +1.8)
- 1965 DPOY: Antonio Rattín (BOC, G, OVR 76, 33 de titular en 33 PJ); José Rafael Albrecht (SLO, PF, OVR 73, 32 de titular en 32 PJ) suma +1.8 (fórmula +3.1 contra -0.2, lectura +1.2 contra +2.7)
- 1967 N10: Daniel Willington (VEL, PG, OVR 69, 33 de titular en 33 PJ); Bernardo Acosta (LAN, PG, OVR 68, 36 de titular en 36 PJ) suma +2.7 (fórmula +3.9 contra +1.6, lectura +2.2 contra +1.8)
- 1967 SUB: Héctor Yazalde (IND, F, OVR 63, 10 de titular en 10 PJ); José Luis Luna (BOC, SF, OVR 63, 12 de titular en 12 PJ) suma +1.5 (fórmula +2.6 contra +1.0, lectura +1.4 contra +1.5)
- 1968 DPOY: José Rafael Albrecht (SLO, PF, OVR 75, 28 de titular en 28 PJ); Antonio Rattín (BOC, G, OVR 72, 36 de titular en 36 PJ) suma +2.6 (fórmula +3.8 contra +0.7, lectura +1.7 contra +2.2)
- 1968 MID: Roberto Telch (SLO, G, OVR 70, 31 de titular en 31 PJ); Antonio Rattín (BOC, G, OVR 72, 36 de titular en 36 PJ) suma +4.0 (fórmula +4.8 contra +0.8, lectura +1.7 contra +1.7)
- 1968 FB: Antonio Rosl (SLO, GF, OVR 69, 37 de titular en 37 PJ); Rubén Suñé (BOC, GF, OVR 68, 32 de titular en 32 PJ) suma +2.0 (fórmula +3.2 contra +0.6, lectura +1.4 contra +1.9)
- 1969 N10: Leonardo Recúpero (CHA, PG, OVR 68, 39 de titular en 39 PJ); Eduardo Flores (EST, PG, OVR 59, 19 de titular en 19 PJ) suma +1.5 (fórmula +3.1 contra +1.5, lectura +1.6 contra +1.7)
- 1969 CB: Julio Meléndez (BOC, FC, OVR 71, 35 de titular en 35 PJ); Andrés Arturo Bertolotti (QUI, FC, OVR 63, 38 de titular en 38 PJ) suma +2.0 (fórmula +4.1 contra +0.4, lectura +0.6 contra +2.2)
- 1969 MIP: Osvaldo José Lamelza (RAC, SF, OVR 62, 24 de titular en 26 PJ); Héctor Raúl Pignani (GIM, SF, OVR 59, 14 de titular en 15 PJ) suma +1.9 (fórmula +2.6 contra +1.0, lectura +2.5 contra +2.2)
- 1970 SUB: Antonio Cabrera (BOC, SG, OVR 51, 8 de titular en 16 PJ); Enrique Alberto Cavoli (NOB, SF, OVR 44, 7 de titular en 21 PJ) suma +2.8 (fórmula +2.3 contra -0.6, lectura +1.7 contra +1.8)
- 1971 CB: Miguel Ángel López (IND, FC, OVR 68, 36 de titular en 36 PJ); Ángel Hugo Bargas (CHA, PF, OVR 71, 46 de titular en 46 PJ) suma +1.9 (fórmula +2.5 contra +0.4, lectura +1.5 contra +1.7)
- 1972 DPOY: Ángel Hugo Bargas (CHA, PF, OVR 75, 37 de titular en 37 PJ) (Olimpia de Plata); Humberto Zuccarelli (COL, PF, OVR 67, 45 de titular en 45 PJ) suma +1.6 (fórmula +2.7 contra +1.0, lectura +1.1 contra +1.2)
- 1972 CB: Ángel Hugo Bargas (CHA, PF, OVR 75, 37 de titular en 37 PJ) (Olimpia de Plata); Humberto Zuccarelli (COL, PF, OVR 67, 45 de titular en 45 PJ) suma +3.3 (fórmula +4.4 contra +0.9, lectura +1.1 contra +1.3)
- 1973 N10: Carlos Babington (HUR, PG, OVR 78, 37 de titular en 37 PJ); Juan Antonio Gómez Voglino (ATL, PG, OVR 73, 49 de titular en 49 PJ) suma +2.9 (fórmula +4.1 contra +1.0, lectura +2.0 contra +2.2)
- 1974 DPOY: Miguel Ángel Raimondo (IND, G, OVR 78, 35 de titular en 35 PJ) (Olimpia de Plata); Andrés Orlando Rebottaro (NOB, GF, OVR 65, 43 de titular en 43 PJ) suma +2.0 (fórmula +3.4 contra +1.1, lectura +1.3 contra +1.6)
- 1974 MID: Miguel Ángel Raimondo (IND, G, OVR 78, 35 de titular en 35 PJ) (Olimpia de Plata); Gerónimo Saccardi (FCO, G, OVR 65, 41 de titular en 41 PJ) suma +1.9 (fórmula +3.8 contra +1.8, lectura +1.6 contra +1.7)
- 1974 ROY: Daniel Alberto Passarella (RIV, PF, OVR 72, 20 de titular en 22 PJ); Oscar Rogelio Quiroga (TAL, C, OVR 62, 25 de titular en 25 PJ) suma +2.0 (fórmula +2.9 contra +1.1, lectura +2.3 contra +2.1)
- 1975 MID: Juan José López (RIV, SG, OVR 70, 53 de titular en 53 PJ); Miguel Ángel Brindisi (HUR, SG, OVR 76, 48 de titular en 48 PJ) suma +4.4 (fórmula +4.0 contra -0.3, lectura +1.9 contra +1.9)
- 1975 SUB: Alejandro Sabella (RIV, PG, OVR 59, 13 de titular en 30 PJ); Eduardo Roberto Marasco (UNI, SF, OVR 57, 12 de titular en 31 PJ) suma +1.8 (fórmula +3.7 contra +2.0, lectura +2.4 contra +2.3)
- 1976 STR: José Luis Saldaño (COL, F, OVR 66, 25 de titular en 26 PJ); Daniel Astegiano (IND, F, OVR 65, 42 de titular en 42 PJ) suma +1.7 (fórmula +2.5 contra +1.0, lectura +1.7 contra +1.6)
- 1976 FB: Jorge Carrascosa (HUR, GF, OVR 69, 35 de titular en 35 PJ); Andrés Orlando Rebottaro (NOB, GF, OVR 66, 48 de titular en 48 PJ) suma +2.0 (fórmula +2.3 contra -0.4, lectura +1.2 contra +1.8)
- 1977 FB: José Jorge González (ROS, GF, OVR 66, 55 de titular en 55 PJ); Víctor Bottaniz (UNI, GF, OVR 66, 53 de titular en 53 PJ) suma +2.2 (fórmula +4.9 contra +1.7, lectura +0.7 contra +1.7)
- 1978 FB: Víctor Bottaniz (UNI, GF, OVR 67, 40 de titular en 40 PJ); Jorge Alberto García (ROS, GF, OVR 64, 51 de titular en 51 PJ) suma +1.6 (fórmula +3.5 contra +1.0, lectura +1.1 contra +2.0)
- 1978 SUB: Armando Mario Husillos (BOC, F, OVR 50, 11 de titular en 24 PJ); Ernesto Mastrángelo (BOC, SF, OVR 65, 21 de titular en 22 PJ) suma +2.1 (fórmula +3.3 contra +1.6, lectura +2.3 contra +1.9)
- 1979 DPOY: Daniel Alberto Passarella (RIV, PF, OVR 82, 28 de titular en 28 PJ); Ricardo Fertonani (COL, GF, OVR 64, 32 de titular en 32 PJ) suma +1.6 (fórmula +3.3 contra +0.1, lectura +1.0 contra +2.6)
- 1979 FB: Eduardo Saporiti (RIV, GF, OVR 68, 28 de titular en 28 PJ); Ricardo Fertonani (COL, GF, OVR 64, 32 de titular en 32 PJ) suma +1.9 (fórmula +3.1 contra +0.2, lectura +1.1 contra +2.0)
- 1979 MIP: Carlos Ischia (VEL, PG, OVR 75, 26 de titular en 29 PJ); Miguel Ángel Juárez (PLA, SF, OVR 62, 19 de titular en 19 PJ) suma +1.8 (fórmula +2.8 contra +0.6, lectura +1.6 contra +2.0)
- 1980 STR: Ramón Díaz (RIV, F, OVR 67, 25 de titular en 40 PJ); Humberto Rafael Bravo (TAL, F, OVR 65, 42 de titular en 47 PJ) suma +1.9 (fórmula +3.8 contra +1.4, lectura +1.6 contra +2.0)
- 1980 MID: Juan José López (RIV, SG, OVR 71, 38 de titular en 39 PJ); Jorge Ribolzi (BOC, G, OVR 64, 36 de titular en 36 PJ) suma +2.7 (fórmula +3.6 contra +0.0, lectura +0.9 contra +1.7)
- 1980 FB: Alberto Tarantini (RIV, GF, OVR 67, 36 de titular en 36 PJ); Hugo Ismael López (UNI, GF, OVR 65, 48 de titular en 48 PJ) suma +2.1 (fórmula +2.1 contra -0.6, lectura +1.2 contra +1.8)
- 1981 DPOY: Daniel Alberto Passarella (RIV, PF, OVR 80, 36 de titular en 36 PJ); Gerónimo Saccardi (FCO, G, OVR 69, 46 de titular en 46 PJ) suma +2.3 (fórmula +2.2 contra -0.0, lectura +2.2 contra +2.1)
- 1981 CB: Daniel Alberto Passarella (RIV, PF, OVR 80, 36 de titular en 36 PJ); Edgardo Bauza (ROS, PF, OVR 69, 41 de titular en 41 PJ) suma +1.7 (fórmula +4.0 contra +1.1, lectura +0.8 contra +2.0)
- 1982 DPOY: Hugo Orlando Gatti (BOC, C, OVR 78, 50 de titular en 50 PJ) (Olimpia de Plata); José Luis Brown (EST, FC, OVR 69, 48 de titular en 48 PJ) suma +3.8 (fórmula +3.0 contra +0.0, lectura +2.4 contra +1.5)
- 1983 WNG: Jorge Burruchaga (IND, SF, OVR 78, 46 de titular en 47 PJ); Víctor Ramos (NOB, SF, OVR 73, 46 de titular en 46 PJ) suma +2.2 (fórmula +4.8 contra +2.7, lectura +2.5 contra +2.4)
- 1983 MID: Claudio Marangoni (IND, G, OVR 69, 47 de titular en 47 PJ); Rubén Darío Insúa (SLO, G, OVR 67, 45 de titular en 45 PJ) suma +2.0 (fórmula +3.7 contra +1.5, lectura +1.6 contra +1.9)
- 1983 FB: Néstor Clausen (IND, GF, OVR 67, 30 de titular en 33 PJ); Oscar Agonil (FCO, GF, OVR 66, 44 de titular en 45 PJ) suma +2.8 (fórmula +2.4 contra -0.2, lectura +1.7 contra +1.5)
- 1984 WNG: José Antonio Castro (ARG, SF, OVR 71, 37 de titular en 39 PJ); Claudio Morresi (HUR, SF, OVR 68, 42 de titular en 42 PJ) suma +2.0 (fórmula +3.8 contra +1.7, lectura +1.5 contra +1.6)
- 1984 FB: Oscar Garré (FCO, GF, OVR 68, 31 de titular en 32 PJ); Lucio Román del Mul (CAR, GF, OVR 64, 42 de titular en 42 PJ) suma +1.7 (fórmula +3.0 contra +0.7, lectura +1.1 contra +1.8)
- 1985 DPOY: Sergio Batista (ARG, G, OVR 77, 6 de titular en 6 PJ); Fabián Basualdo (NOB, GF, OVR 66, 10 de titular en 10 PJ) suma +2.4 (fórmula +1.8 contra -1.6, lectura +1.4 contra +2.4)
- 1985 MID: Sergio Batista (ARG, G, OVR 77, 6 de titular en 6 PJ); Claudio Morresi (HUR, SG, OVR 70, 9 de titular en 9 PJ) suma +3.6 (fórmula +4.6 contra -0.3, lectura +1.2 contra +2.4)
- 1986 Golden Glove: Nery Pumpido (RIV, C, OVR 74, 27 de titular en 27 PJ); Norberto Scoponi (NOB, C, OVR 71, 36 de titular en 36 PJ) suma +2.1 (fórmula +1.3 contra -1.1, lectura +1.6 contra +1.9)
- 1987 SUB: José Percudani (IND, F, OVR 52, 9 de titular en 24 PJ); Juan José Rossi (NOB, PG, OVR 60, 8 de titular en 13 PJ) suma +2.8 (fórmula +3.0 contra +0.2, lectura +2.5 contra +2.5)
- 1988 WNG: Rubén Paz (RAC, SF, OVR 82, 21 de titular en 22 PJ); José Luis Rodríguez (CDE, SF, OVR 76, 34 de titular en 34 PJ) suma +1.7 (fórmula +2.2 contra +0.4, lectura +2.1 contra +2.2)
- 1989 DPOY: Juan Simón (BOC, FC, OVR 73, 35 de titular en 35 PJ); Luis Alberto Correa (CDE, G, OVR 64, 37 de titular en 37 PJ) suma +1.6 (fórmula +2.2 contra +0.1, lectura +1.4 contra +1.9)
- 1990 DPOY: Ángel Comizzo (RIV, C, OVR 72, 29 de titular en 29 PJ); Ernesto Corti (RIV, G, OVR 70, 36 de titular en 37 PJ) suma +1.6 (fórmula +1.7 contra +0.0, lectura +2.4 contra +2.6)
- 1990 N10: Ricardo Bochini (IND, PG, OVR 78, 23 de titular en 27 PJ); Roberto Depietri (GIM, PG, OVR 71, 33 de titular en 35 PJ) suma +2.4 (fórmula +2.5 contra +0.8, lectura +2.3 contra +1.7)
- 1991 DPOY: Oscar Ruggeri (VEL, PF, OVR 78, 28 de titular en 31 PJ); Fabián Gustavo Carrizo (SLO, G, OVR 69, 37 de titular en 38 PJ) suma +1.5 (fórmula +1.7 contra -0.1, lectura +1.3 contra +1.6)
- 1991 CB: Oscar Ruggeri (VEL, PF, OVR 78, 28 de titular en 31 PJ); Fernando Gamboa (NOB, FC, OVR 70, 36 de titular en 37 PJ) suma +1.6 (fórmula +0.9 contra +0.0, lectura +2.2 contra +1.5)
- 1992 DPOY: Oscar Ruggeri (VEL, PF, OVR 80, 34 de titular en 34 PJ); Ariel Gustavo Orellano (PLA, PF, OVR 66, 37 de titular en 37 PJ) suma +1.9 (fórmula +2.3 contra -0.4, lectura +1.1 contra +2.0)
- 1992 MID: José María Bianco (GIM, G, OVR 70, 35 de titular en 35 PJ); Raúl Cascini (PLA, G, OVR 67, 37 de titular en 37 PJ) suma +1.9 (fórmula +2.8 contra +0.9, lectura +1.6 contra +1.5)
- 1993 DPOY: Carlos Navarro Montoya (BOC, C, OVR 74, 38 de titular en 38 PJ); Roberto Ayala (FCO, FC, OVR 67, 35 de titular en 36 PJ) suma +2.0 (fórmula +3.0 contra +0.0, lectura +1.2 contra +2.2)
- 1994 WNG: Ariel Arnaldo Ortega (RIV, SF, OVR 70, 26 de titular en 29 PJ); Claudio Spontón (PLA, SF, OVR 66, 28 de titular en 31 PJ) suma +1.8 (fórmula +1.8 contra -0.9, lectura +0.6 contra +1.4)
- 1994 ROY: Javier Zanetti (BAN, SG, OVR 72, 36 de titular en 37 PJ); Hernán Crespo (RIV, F, OVR 67, 21 de titular en 25 PJ) suma +2.1 (fórmula +2.8 contra +0.9, lectura +2.3 contra +2.0)
- 1995 MID: Omar Arnaldo Palma (ROS, SG, OVR 71, 31 de titular en 33 PJ); Rodolfo Ramón García (LAN, SG, OVR 66, 33 de titular en 35 PJ) suma +2.4 (fórmula +4.5 contra +1.3, lectura +1.1 contra +1.9)
- 1996 STR: Turu Flores (VEL, F, OVR 75, 31 de titular en 33 PJ); Ariel López (LAN, F, OVR 69, 36 de titular en 37 PJ) suma +2.9 (fórmula +3.9 contra +0.8, lectura +2.1 contra +2.3)
- 1996 WNG: Ariel Arnaldo Ortega (RIV, SF, OVR 74, 19 de titular en 23 PJ); Claudio López (RAC, SF, OVR 71, 33 de titular en 35 PJ) suma +2.8 (fórmula +2.2 contra -0.2, lectura +1.2 contra +0.7)
- 1996 N10: Diego Maradona (BOC, PG, OVR 76, 20 de titular en 24 PJ); Rubén Oscar Capria (RAC, PG, OVR 71, 36 de titular en 37 PJ) suma +2.1 (fórmula +3.0 contra +0.7, lectura +1.3 contra +1.4)
- 1997 TOTS-A: 3 de RIV (los que tienen premio)
- 1997 Golden Glove: José Luis Félix Chilavert (VEL, C, OVR 75, 24 de titular en 24 PJ); Carlos Roa (LAN, C, OVR 72, 35 de titular en 35 PJ) suma +3.0 (fórmula +2.0 contra +0.2, lectura +1.9 contra +0.7)
- 1997 STR: Marcelo Salas (RIV, F, OVR 77, 22 de titular en 26 PJ); Enzo Francescoli (RIV, F, OVR 78, 28 de titular en 31 PJ) suma +2.2 (fórmula +2.0 contra +0.3, lectura +2.7 contra +2.2)
- 1997 WNG: Ariel Arnaldo Ortega (RIV, SF, OVR 69, 12 de titular en 16 PJ); Guillermo Barros Schelotto (GIM, SF, OVR 66, 31 de titular en 33 PJ) suma +1.9 (fórmula +1.8 contra -0.4, lectura +0.7 contra +1.0)
- 1997 FB: Hugo Ibarra (COL, GF, OVR 65, 33 de titular en 35 PJ); Rodolfo Gustavo Aquino (COL, GF, OVR 62, 33 de titular en 35 PJ) suma +2.4 (fórmula +3.7 contra +0.9, lectura +0.8 contra +1.2)
- 1997 MIP: Julio Cruz (RIV, F, OVR 71, 27 de titular en 31 PJ); Patricio Alejandro Camps (VEL, PG, OVR 69, 19 de titular en 23 PJ) suma +2.1 (fórmula +1.7 contra -0.8, lectura +2.0 contra +2.4)
- 1998 DPOY: José Luis Félix Chilavert (VEL, C, OVR 74, 35 de titular en 35 PJ); Juan José Serrizuela (LAN, GF, OVR 67, 33 de titular en 33 PJ) suma +1.8 (fórmula +2.8 contra +0.0, lectura +1.1 contra +2.0)
- 1998 STR: Martín Palermo (BOC, F, OVR 73, 31 de titular en 32 PJ); Roberto Carlos Sosa (GIM, F, OVR 73, 38 de titular en 38 PJ) suma +2.4 (fórmula +4.3 contra +2.6, lectura +2.5 contra +1.9)
- 1998 MID: Leonardo Astrada (RIV, G, OVR 70, 20 de titular en 21 PJ); Liber Ernesto Vespa (ARG, SG, OVR 64, 29 de titular en 33 PJ) suma +2.0 (fórmula +2.3 contra -0.1, lectura +1.5 contra +1.8)
- 1998 FB: Hernán Díaz (RIV, GF, OVR 68, 27 de titular en 27 PJ); Juan José Serrizuela (LAN, GF, OVR 67, 33 de titular en 33 PJ) suma +3.8 (fórmula +4.5 contra +0.1, lectura +1.2 contra +1.8)
- 1998 SUB: Federico Hernán Domínguez (VEL, GF, OVR 54, 8 de titular en 22 PJ); Germán Ezequiel Rivarola (ROS, GF, OVR 54, 12 de titular en 18 PJ) suma +3.4 (fórmula +4.0 contra -0.3, lectura +1.6 contra +2.5)
- 1998 MIP: Liber Ernesto Vespa (ARG, SG, OVR 64, 29 de titular en 33 PJ); Roberto Carlos Sosa (GIM, F, OVR 73, 38 de titular en 38 PJ) suma +3.8 (fórmula +2.1 contra -2.4, lectura +1.8 contra +2.5)
