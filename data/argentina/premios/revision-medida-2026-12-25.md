# Revisión de premios 1931-1998 con la medida del 17/12 (25/12/2026)

El usuario: "Rehacelos con la medida del 17/12", "amplialo hasta 1998 con la lectura de El Gráfico" y "Los premios individuales están SIEMPRE abiertos a modificaciones... me hacen MUCHO ruido los galardones del SUB". No toca el archivo armado: es la lista de premios (`premios/a-mano.json`) que sale de aplicar las cinco vueltas, contra la de la v3.11.0. La sexta dio 0 cambios.

## Cómo se decidió

- **Dos miradas**, en desvíos dentro de los candidatos de cada premio y año: la fórmula del juego (`premios-formula.ts`, los números de los partidos como los cuenta el juego) y la lectura de los partidos (`premios-revision2.py`: partidos, titularidades, goles, el club, la lista mundial; desde 1990, también el promedio de puntajes y los rankings de El Gráfico).
- **Un cambio necesita las dos**: el otro le gana al ganador en la fórmula, en la lectura por medio desvío o más, y en la suma por 1 desvío o más. Si solo gana en una, queda como duda (al final), sin cambiar nada.
- **Contra los de su puesto**: en el MVP, el DPOY, el ROY, el SUB, el MIP y los equipos ideales, la fórmula se mide contra los de su mismo puesto (la del juego pesa los goles; sin esto, ningún defensor le gana a un goleador).
- **SUB**: la regla del juego (titular en menos de la mitad de sus partidos; `processAwards.ts`), en los años con titularidades reales: 1970-1989, 1992 (las fichas de cada fecha) y 1998 (las hojas "Sem."). En 1967-1969 los anuarios casi no registran entradas desde el banco (0, 1 y 0 suplentes por esa regla) y en 1990-1991 y 1993-1997 las titularidades son estimadas y no distinguen al suplente: ahí, como antes de 1967, "el que no fue titular habitual" (entre un sexto y el 60 % de los partidos de su club). Y nunca el titular que se perdió partidos: el que tuvo el 60 % o más el año anterior y el siguiente (o no tuvo siguiente: se fue o se retiró). Así salen Labruna 1947, Minella 1937, Ricagni 1953, Bochini 1991, Francescoli 1996 o Compagnucci 1998.
- **Equipos ideales**: el que el juego cuenta como suplente (la misma regla) no entra, en los años con titularidades reales (Márcico 1981, 9 de titular en 40; Ramón Díaz 1979, 7 en 16; Sanfilippo 1972, 12 en 27). Sin esto entraban y salían de una vuelta a la otra.
- **Las reglas de coherencia de siempre** (el MVP defensor es el DPOY, cada premiado en su equipo ideal, el FMVP del campeón, el ROY sin otro debutante arriba, como mucho 2 del mismo club por equipo...).
- **Vueltas**: cada premio mueve el OVR del año (`premios-valores.ts`) y el OVR mueve los números: se aplicó, se armó y se volvió a medir hasta 0 cambios (138, 26, 4, 4 y 2 cambios; la sexta, 0).
- **Votaciones** (lugares 2 a 5): el mismo orden de cada temporada, la medida (`premios/medida-1931-1998.json`, que lee `premios-lugares.ts`).
- 1998 es nuevo (la propuesta completa de la revisión anterior): no se cuenta abajo.

## Cuántos cambiaron, por premio (1931-1997, contra la v3.11.0)

| Premio | Años que cambian |
|---|---|
| SUB | 25 |
| TOTS-A | 16 |
| MIP | 16 |
| TOTS-M | 12 |
| All-Rookie | 9 |
| ROY | 9 |
| MVP | 8 |
| MID | 6 |
| DPOY | 4 |
| TOTS-D | 4 |
| N10 | 4 |
| WNG | 2 |
| STR | 2 |
| FMVP | 2 |
| CB | 2 |
| Golden Glove | 2 |
| Playmaker Award | 1 |
| FB | 1 |
| **Total** | **125** |

## Cambios, por temporada (con el motivo de cada vuelta)

### 1931

- **All-Rookie**: sale Herminio Masantonio (HUR), Oscar José Sciarra (FCO), Félix Pacheco (SLO), Antonio Sastre (IND); entra Francisco Varallo (BOC), Antonio Alberino (BOC), Vicente del Giudice (RAC), Enrique Guaita (EST)
  - vuelta 1: sale Félix Pacheco — no era debutante
  - vuelta 1: entra Francisco Varallo (BOC, F, OVR 74, 24 de titular en 24 PJ) — entra el ROY
  - vuelta 1: sale Antonio Sastre, entra Antonio Alberino (BOC, SF, OVR 72, 34 de titular en 34 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +1.6 contra +0.0, lectura de los partidos +1.9 contra +1.0 (suma +2.5)
  - vuelta 1: sale Herminio Masantonio, entra Vicente del Giudice (RAC, PG, OVR 72, 32 de titular en 32 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +1.8 contra +1.3, lectura de los partidos +1.8 contra +1.1 (suma +1.2)
  - vuelta 1: sale Oscar José Sciarra, entra Enrique Guaita (EST, SF, OVR 73, 34 de titular en 34 PJ) — Enrique Guaita queda arriba de Oscar José Sciarra en el orden del año (por sus premios o su equipo ideal)
- **ROY**: Herminio Masantonio (HUR) → Francisco Varallo (BOC)
  - vuelta 1: Herminio Masantonio (HUR, F, OVR 74, 32 de titular en 32 PJ) → Alberto Fassora (RAC, PG, OVR 72, 26 de titular en 26 PJ) — le gana en las dos miradas: fórmula del juego +3.1 contra +1.3, lectura de los partidos +1.9 contra +1.1 (desvíos dentro de los candidatos; suma +2.6)
  - vuelta 1: Alberto Fassora (RAC, PG, OVR 72, 26 de titular en 26 PJ) → Francisco Varallo (BOC, F, OVR 74, 24 de titular en 24 PJ) — Francisco Varallo es debutante y queda arriba del ROY (TOTS-A)
- **TOTS-A**: sale Herminio Masantonio (HUR); entra Alejandro Scopelli (EST)
  - vuelta 1: sale Herminio Masantonio, entra Alejandro Scopelli (EST, PG, OVR 77, 34 de titular en 34 PJ) — entra Alejandro Scopelli: tiene premio y va a su equipo ideal

### 1932

- **MIP**: Arturo Naón (GIM) → Manuel Seoane (IND)
  - vuelta 1: Arturo Naón (GIM, F, OVR 64, 18 de titular en 19 PJ) → Manuel Seoane (IND, PG, OVR 72, 28 de titular en 28 PJ) — le gana en las dos miradas: fórmula del juego +2.5 contra -3.0, lectura de los partidos +2.7 contra +2.2 (desvíos dentro de los candidatos; suma +6.0)

### 1933

- **MVP**: Francisco Varallo (BOC) → Diego García (SLO)
  - vuelta 1: Francisco Varallo (BOC, F, OVR 79, 34 de titular en 34 PJ) → Diego García (SLO, PG, OVR 77, 32 de titular en 32 PJ) — le gana en las dos miradas: fórmula del juego +3.4 contra +2.8, lectura de los partidos +3.0 contra +2.4 (desvíos dentro de los candidatos; suma +1.2)

### 1934

- **SUB**: José Antonio Lamas (RIV) → Arturo Naón (GIM)
  - vuelta 1: José Antonio Lamas (RIV, PG, OVR 48, 15 de titular en 15 PJ) → Arturo Naón (GIM, F, OVR 65, 23 de titular en 23 PJ) — le gana en las dos miradas: fórmula del juego +3.0 contra +1.1, lectura de los partidos +2.0 contra +1.3 (desvíos dentro de los candidatos; suma +2.6)
- **TOTS-A**: sale Delfín Benítez Cáceres (BOC); entra Antonio Sastre (IND)
  - vuelta 1: sale Delfín Benítez Cáceres, entra Antonio Sastre (IND, PG, OVR 83, 35 de titular en 35 PJ) — entra Antonio Sastre: tiene premio y va a su equipo ideal
- **TOTS-M**: sale Antonio Sastre (IND); entra Cataldo Spitale (PLA)
  - vuelta 1: sale Antonio Sastre — jugó de PG ese año: no es de esta línea
  - vuelta 1: entra Cataldo Spitale (PLA, G, OVR 63, 36 de titular en 36 PJ) — faltaba uno

### 1935

- **SUB**: Francisco Provvidente (BOC) → Marcelino Dionisio Funes (IND)
  - vuelta 1: Francisco Provvidente (BOC, F, OVR 43, 6 de titular en 6 PJ) → Marcelino Dionisio Funes (IND, SF, OVR 48, 10 de titular en 10 PJ) — le gana en las dos miradas: fórmula del juego +0.8 contra -0.4, lectura de los partidos +2.7 contra +2.1 (desvíos dentro de los candidatos; suma +1.9)
- **TOTS-M**: sale Victorio Spinetto (VEL); entra Pedro Arico Suárez (BOC)
  - vuelta 1: sale Victorio Spinetto, entra Pedro Arico Suárez (BOC, GF, OVR 72, 29 de titular en 29 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +0.0 contra -0.2, lectura de los partidos +2.1 contra +1.1 (suma +1.1)

### 1936

- **SUB**: Genaro Canteli (SLO) → Arturo Arrieta (SLO)
  - vuelta 1: Genaro Canteli (SLO, F, OVR 59, 15 de titular en 15 PJ) → Arturo Arrieta (SLO, SF, OVR 64, 18 de titular en 18 PJ) — le gana en las dos miradas: fórmula del juego +2.2 contra +0.7, lectura de los partidos +2.3 contra +1.4 (desvíos dentro de los candidatos; suma +2.4)

### 1937

- **SUB**: Francisco Provvidente (BOC) → Alfredo Valentín Gaspari (BOC)
  - vuelta 1: Francisco Provvidente (BOC, F, OVR 42, 8 de titular en 8 PJ) → José María Minella (RIV, G, OVR 73, 17 de titular en 17 PJ) — le gana en las dos miradas: fórmula del juego +1.9 contra +0.3, lectura de los partidos +2.3 contra +1.7 (desvíos dentro de los candidatos; suma +2.2)
  - vuelta 2: José María Minella (RIV, G, OVR 73, 17 de titular en 17 PJ) → Alfredo Valentín Gaspari (BOC, SF, OVR 54, 17 de titular en 17 PJ) — no era de rotación (titular habitual: más del 60 % de los partidos de su club, o el 60 % el año anterior y el siguiente)

### 1938

- **SUB**: Alberto Lorenzo (SLO) → Miguel Pascual Careri (BOC)
  - vuelta 1: Alberto Lorenzo (SLO, F, OVR 60, 10 de titular en 10 PJ) → Evaristo Barrera (RAC, F, OVR 62, 18 de titular en 18 PJ) — le gana en las dos miradas: fórmula del juego +2.4 contra +0.8, lectura de los partidos +1.9 contra +1.2 (desvíos dentro de los candidatos; suma +2.4)
  - vuelta 2: Evaristo Barrera (RAC, F, OVR 62, 18 de titular en 18 PJ) → Miguel Pascual Careri (BOC, SF, OVR 49, 17 de titular en 17 PJ) — no era de rotación (titular habitual: más del 60 % de los partidos de su club, o el 60 % el año anterior y el siguiente)

### 1939

- **MIP**: Rogelio Barros (CHA) → José Salomón (RAC)
  - vuelta 1: Rogelio Barros (CHA, PG, OVR 54, 31 de titular en 31 PJ) → José Salomón (RAC, FC, OVR 75, 33 de titular en 33 PJ) — le gana en las dos miradas: fórmula del juego +0.9 contra +0.8, lectura de los partidos +2.1 contra +1.0 (desvíos dentro de los candidatos; suma +1.3)
- **SUB**: Harry Hayes Jr. (ROS) → Plácido Guillermo Rodríguez (HUR)
  - vuelta 1: Harry Hayes Jr. (ROS, F, OVR 47, 11 de titular en 11 PJ) → Plácido Guillermo Rodríguez (HUR, SF, OVR 63, 20 de titular en 20 PJ) — le gana en las dos miradas: fórmula del juego +3.2 contra +2.0, lectura de los partidos +2.3 contra +1.0 (desvíos dentro de los candidatos; suma +2.5)
- **TOTS-A**: sale Vicente de la Mata (IND); entra Enrique García (RAC)
  - vuelta 1: sale Vicente de la Mata, entra Enrique García (RAC, SF, OVR 77, 34 de titular en 34 PJ) — entra Enrique García: tiene premio y va a su equipo ideal

### 1940

- **DPOY**: Jorge Alberti (HUR) → Pedro Arico Suárez (BOC)
  - vuelta 1: Jorge Alberti (HUR, PF, OVR 75, 33 de titular en 33 PJ) → Pedro Arico Suárez (BOC, GF, OVR 71, 28 de titular en 28 PJ) — le gana en las dos miradas: fórmula del juego +1.1 contra +0.5, lectura de los partidos +2.8 contra +1.9 (desvíos dentro de los candidatos; suma +1.4)
- **ROY**: José Pedro Battagliero (ATL) → Juan Silvano Ferreyra (NOB)
  - vuelta 1: José Pedro Battagliero (ATL, GF, OVR 62, 33 de titular en 33 PJ) → Juan Silvano Ferreyra (NOB, SF, OVR 57, 13 de titular en 13 PJ) — le gana en las dos miradas: fórmula del juego +1.8 contra +1.0, lectura de los partidos +1.5 contra +0.9 (desvíos dentro de los candidatos; suma +1.4)

### 1941

- **MIP**: Jorge Alcalde (BAN) → Julio Ezequiel Gagliardo (EST)
  - vuelta 1: Jorge Alcalde (BAN, F, OVR 71, 30 de titular en 30 PJ) → Julio Ezequiel Gagliardo (EST, SF, OVR 59, 23 de titular en 23 PJ) — le gana en las dos miradas: fórmula del juego +2.6 contra -3.1, lectura de los partidos +2.3 contra +1.5 (desvíos dentro de los candidatos; suma +6.5)
- **ROY**: José Belermino Canteli (NOB) → René Pontoni (NOB)
  - vuelta 1: José Belermino Canteli (NOB, PG, OVR 72, 30 de titular en 30 PJ) → René Pontoni (NOB, F, OVR 76, 30 de titular en 30 PJ) — René Pontoni es debutante y queda arriba del ROY (STR, TOTS-A)
- **TOTS-A**: sale José Belermino Canteli (NOB); entra Manuel Pelegrina (EST)
  - vuelta 1: sale José Belermino Canteli, entra Manuel Pelegrina (EST, SF, OVR 74, 30 de titular en 30 PJ) — entra Manuel Pelegrina: tiene premio y va a su equipo ideal

### 1942

- **ROY**: Francisco de la Mata (SLO) → José Eusebio Soriano (BAN)
  - vuelta 1: Francisco de la Mata (SLO, SF, OVR 62, 29 de titular en 29 PJ) → José Eusebio Soriano (BAN, C, OVR 64, 20 de titular en 20 PJ) — le gana en las dos miradas: fórmula del juego +1.4 contra -0.1, lectura de los partidos +1.8 contra +1.3 (desvíos dentro de los candidatos; suma +2.0)

### 1945

- **SUB**: Federico Geronis (ROS) → Tomás Pedaci (IND)
  - vuelta 1: Federico Geronis (ROS, F, OVR 47, 14 de titular en 14 PJ) → Tomás Pedaci (IND, PG, OVR 53, 16 de titular en 16 PJ) — le gana en las dos miradas: fórmula del juego +3.6 contra +1.3, lectura de los partidos +1.7 contra +0.3 (desvíos dentro de los candidatos; suma +3.7)

### 1950

- **TOTS-A**: sale Llamil Simes (RAC); entra Ezra Sued (RAC)
  - vuelta 1: sale Llamil Simes, entra Ezra Sued (RAC, SF, OVR 74, 34 de titular en 34 PJ) — entra Ezra Sued: tiene premio y va a su equipo ideal

### 1952

- **TOTS-A**: sale Ernesto Grillo (IND); entra Carlos Lacasia (IND)
  - vuelta 1: sale Ernesto Grillo, entra Carlos Lacasia (IND, F, OVR 63, 25 de titular en 25 PJ) — entra Carlos Lacasia: tiene premio y va a su equipo ideal

### 1953

- **SUB**: Urbano Reynoso (LAN) → Perfecto Rodríguez (CHA)
  - vuelta 1: Urbano Reynoso (LAN, PG, OVR 50, 15 de titular en 15 PJ) → Eduardo Ricagni (HUR, PG, OVR 71, 12 de titular en 12 PJ) — le gana en las dos miradas: fórmula del juego +3.1 contra +1.7, lectura de los partidos +2.1 contra +1.1 (desvíos dentro de los candidatos; suma +2.3)
  - vuelta 2: Eduardo Ricagni (HUR, PG, OVR 71, 12 de titular en 12 PJ) → Perfecto Rodríguez (CHA, SF, OVR 54, 17 de titular en 17 PJ) — no era de rotación (titular habitual: más del 60 % de los partidos de su club, o el 60 % el año anterior y el siguiente)

### 1954

- **SUB**: Gregorio Beraza (PLA) → Federico Edwards (BOC)
  - vuelta 1: Gregorio Beraza (PLA, F, OVR 39, 14 de titular en 14 PJ) → Federico Edwards (BOC, PF, OVR 62, 13 de titular en 13 PJ) — le gana en las dos miradas: fórmula del juego +2.9 contra +2.2, lectura de los partidos +2.6 contra +1.5 (desvíos dentro de los candidatos; suma +1.8)

### 1956

- **All-Rookie**: sale Alfredo Rojas (LAN); entra Antonio Rattín (BOC)
  - vuelta 2: sale Alfredo Rojas, entra Antonio Rattín (BOC, G, OVR 63, 14 de titular en 14 PJ) — Antonio Rattín queda arriba de Alfredo Rojas en el orden del año (por sus premios o su equipo ideal)
- **SUB**: Alfredo Rojas (LAN) → Antonio Rattín (BOC)
  - vuelta 1: Alfredo Rojas (LAN, F, OVR 54, 13 de titular en 13 PJ) → Urbano Reynoso (LAN, PG, OVR 57, 17 de titular en 17 PJ) — le gana en las dos miradas: fórmula del juego +3.3 contra +2.3, lectura de los partidos +2.4 contra +1.7 (desvíos dentro de los candidatos; suma +1.7)
  - vuelta 2: Urbano Reynoso (LAN, PG, OVR 57, 17 de titular en 17 PJ) → Antonio Rattín (BOC, G, OVR 63, 14 de titular en 14 PJ) — no era de rotación (titular habitual: más del 60 % de los partidos de su club, o el 60 % el año anterior y el siguiente)

### 1957

- **MVP**: Pedro Dellacha (RAC) → Roberto Zárate (RIV)
  - vuelta 1: Pedro Dellacha (RAC, FC, OVR 78, 21 de titular en 21 PJ) → Roberto Zárate (RIV, SF, OVR 77, 28 de titular en 28 PJ) — le gana en las dos miradas: fórmula del juego +3.9 contra -0.5, lectura de los partidos +2.9 contra +1.5 (desvíos dentro de los candidatos; suma +5.8)
- **SUB**: Osvaldo Biaggio (BOC) → Miguel Ángel Ruiz (SLO)
  - vuelta 1: Osvaldo Biaggio (BOC, PG, OVR 46, 12 de titular en 12 PJ) → Miguel Ángel Ruiz (SLO, F, OVR 58, 18 de titular en 18 PJ) — Miguel Ángel Ruiz está en el All-Rookie, es de rotación y tiene más medida en el SUB que Osvaldo Biaggio

### 1960

- **MIP**: Urbano Reynoso (GIM) → Oreste Osmar Corbatta (RAC)
  - vuelta 1: Urbano Reynoso (GIM, PG, OVR 63, 29 de titular en 29 PJ) → Oreste Osmar Corbatta (RAC, SF, OVR 76, 18 de titular en 18 PJ) — le gana en las dos miradas: fórmula del juego +2.3 contra +0.9, lectura de los partidos +2.1 contra +1.2 (desvíos dentro de los candidatos; suma +2.3)
- **SUB**: José Yudica (BOC) → Mario Rodríguez Varela (CHA)
  - vuelta 2: José Yudica (BOC, SF, OVR 60, 17 de titular en 17 PJ) → Mario Rodríguez Varela (CHA, PG, OVR 53, 16 de titular en 16 PJ) — no era de rotación (titular habitual: más del 60 % de los partidos de su club, o el 60 % el año anterior y el siguiente)

### 1961

- **SUB**: Aírton Diogo (ARG) → Carlos Luis Borges (RAC)
  - vuelta 1: Aírton Diogo (ARG, PG, OVR 36, 11 de titular en 11 PJ) → Carlos Luis Borges (RAC, SF, OVR 53, 13 de titular en 13 PJ) — le gana en las dos miradas: fórmula del juego +4.0 contra +2.5, lectura de los partidos +2.8 contra +0.8 (desvíos dentro de los candidatos; suma +3.5)

### 1962

- **MIP**: Alfredo Rojas (GIM) → Martín Canseco (ARG)
  - vuelta 1: Alfredo Rojas (GIM, F, OVR 70, 27 de titular en 27 PJ) → Martín Canseco (ARG, SF, OVR 63, 27 de titular en 27 PJ) — le gana en las dos miradas: fórmula del juego +3.2 contra -2.9, lectura de los partidos +1.7 contra +1.1 (desvíos dentro de los candidatos; suma +6.7)
- **TOTS-A**: sale Alfredo Rojas (GIM); entra Martín Canseco (ARG)
  - vuelta 1: sale Alfredo Rojas, entra Martín Canseco (ARG, SF, OVR 63, 27 de titular en 27 PJ) — entra Martín Canseco: tiene premio y va a su equipo ideal

### 1963

- **MVP**: Amadeo Carrizo (RIV) → Ermindo Onega (RIV)
  - vuelta 1: Amadeo Carrizo (RIV, C, OVR 80, 25 de titular en 25 PJ) → Ermindo Onega (RIV, SF, OVR 78, 26 de titular en 26 PJ) — le gana en las dos miradas: fórmula del juego +3.2 contra +0.3, lectura de los partidos +2.9 contra +2.2 (desvíos dentro de los candidatos; suma +3.6)

### 1966

- **ROY**: Osvaldo Sosa (ARG) → Alberto Ríos (VEL)
  - vuelta 1: Osvaldo Sosa (ARG, PG, OVR 61, 29 de titular en 29 PJ) → Alberto Ríos (VEL, SG, OVR 65, 38 de titular en 38 PJ) — Alberto Ríos es debutante y queda arriba del ROY (TOTS-M)

### 1967

- **MIP**: Ricardo Palma (ROS) → Juan Ramón Verón (EST)
  - vuelta 1: Ricardo Palma (ROS, SG, OVR 60, 34 de titular en 34 PJ) → Juan Ramón Verón (EST, SF, OVR 76, 28 de titular en 28 PJ) — le gana en las dos miradas: fórmula del juego +1.6 contra +0.5, lectura de los partidos +2.7 contra +2.1 (desvíos dentro de los candidatos; suma +1.8)

### 1968

- **SUB**: Amadeo Carrizo (RIV) → Omar Wehbe (VEL)
  - vuelta 2: Amadeo Carrizo (RIV, C, OVR 69, 11 de titular en 12 PJ) → Jorge Chaves (RIV, GF, OVR 35, 0 de titular en 9 PJ) — no era suplente (titular en la mitad de sus partidos o más, la regla del juego)
  - vuelta 5: Jorge Chaves (RIV, GF, OVR 35, 0 de titular en 9 PJ) → Omar Wehbe (VEL, F, OVR 64, 12 de titular en 13 PJ) — no está entre los candidatos de las dos miradas (el de más medida: fórmula del juego +4.2, lectura de los partidos +2.5)

### 1969

- **SUB**: Carlos Bianchi (VEL) → Rubén Hugo Ayala (SLO)
  - vuelta 5: Carlos Bianchi (VEL, F, OVR 69, 20 de titular en 27 PJ) → Rubén Hugo Ayala (SLO, SF, OVR 62, 15 de titular en 17 PJ) — no era de rotación (titular habitual: más del 60 % de los partidos de su club, o el 60 % el año anterior y el siguiente)

### 1970

- **SUB**: Antonio Cabrera (BOC) → Enrique Alberto Cavoli (NOB)
  - vuelta 2: Antonio Cabrera (BOC, SG, OVR 51, 8 de titular en 16 PJ) → Enrique Alberto Cavoli (NOB, SF, OVR 44, 7 de titular en 21 PJ) — no era suplente (titular en la mitad de sus partidos o más, la regla del juego)

### 1971

- **All-Rookie**: sale Santiago Santamaría (NOB); entra Osvaldo Potente (BOC)
  - vuelta 1: sale Santiago Santamaría, entra Osvaldo Potente (BOC, PG, OVR 65, 19 de titular en 20 PJ) — entra el ROY
- **ROY**: Santiago Santamaría (NOB) → Osvaldo Potente (BOC)
  - vuelta 1: Santiago Santamaría (NOB, SF, OVR 66, 26 de titular en 31 PJ) → Osvaldo Potente (BOC, PG, OVR 65, 19 de titular en 20 PJ) — le gana en las dos miradas: fórmula del juego +1.7 contra +1.4, lectura de los partidos +2.2 contra +1.3 (desvíos dentro de los candidatos; suma +1.3)

### 1972

- **TOTS-A**: sale Ernesto Mastrángelo (RIV); entra Miguel Ángel Benito (VEL)
  - vuelta 1: sale Ernesto Mastrángelo, entra José Sanfilippo (SLO, SF, OVR 59, 12 de titular en 27 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +3.8 contra +0.7, lectura de los partidos +2.6 contra +1.6 (suma +4.0)
  - vuelta 4: sale José Sanfilippo — fue suplente: titular en 12 de sus 27 partidos
  - vuelta 4: entra Miguel Ángel Benito (VEL, SF, OVR 69, 36 de titular en 38 PJ) — faltaba uno

### 1974

- **MIP**: Oscar Fornari (VEL) → Rafael Domingo Moreno (ARG)
  - vuelta 3: Oscar Fornari (VEL, SF, OVR 66, 33 de titular en 33 PJ) → Rafael Domingo Moreno (ARG, SF, OVR 70, 33 de titular en 33 PJ) — le gana en las dos miradas: fórmula del juego +1.3 contra +1.0, lectura de los partidos +2.3 contra +1.6 (desvíos dentro de los candidatos; suma +1.1)
- **TOTS-A**: sale Carlos María García Cambón (BOC); entra Rafael Domingo Moreno (ARG)
  - vuelta 1: sale Carlos María García Cambón, entra Alfredo Letanú (BOC, SF, OVR 58, 14 de titular en 33 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +4.4 contra +2.5, lectura de los partidos +2.8 contra +1.5 (suma +3.2)
  - vuelta 2: sale Alfredo Letanú, entra Néstor Scotta (RAC, SF, OVR 67, 30 de titular en 32 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.4 contra +0.6, lectura de los partidos +1.6 contra +0.8 (suma +2.6)
  - vuelta 3: sale Néstor Scotta, entra Alfredo Letanú (BOC, SF, OVR 58, 14 de titular en 33 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +3.9 contra +2.6, lectura de los partidos +2.7 contra +1.7 (suma +2.3)
  - vuelta 4: sale Alfredo Letanú — fue suplente: titular en 14 de sus 33 partidos
  - vuelta 4: entra Rafael Domingo Moreno (ARG, SF, OVR 70, 33 de titular en 33 PJ) — faltaba uno

### 1976

- **TOTS-A**: sale Augusto Ricardo Sánchez (COL); entra José Luis Saldaño (COL)
  - vuelta 1: sale Augusto Ricardo Sánchez, entra José Luis Saldaño (COL, F, OVR 66, 25 de titular en 26 PJ) — entra José Luis Saldaño: tiene premio y va a su equipo ideal
- **TOTS-M**: sale Carlos Alberto Leone (HUR); entra Osvaldo César Ardiles (HUR)
  - vuelta 2: sale Carlos Alberto Leone, entra Rubén Alberto Ríos (HUR, SG, OVR 56, 9 de titular en 27 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.0 contra +1.0, lectura de los partidos +2.5 contra +2.0 (suma +1.5)
  - vuelta 3: sale Rubén Alberto Ríos, entra Osvaldo César Ardiles (HUR, SG, OVR 72, 41 de titular en 41 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.7 contra -0.4, lectura de los partidos +2.0 contra +1.0 (suma +4.0)

### 1978

- **MIP**: José Luis Petti (PLA) → Fernando Husef Alí (UNI)
  - vuelta 1: José Luis Petti (PLA, F, OVR 57, 39 de titular en 45 PJ) → Fernando Husef Alí (UNI, SF, OVR 68, 44 de titular en 51 PJ) — le gana en las dos miradas: fórmula del juego +1.7 contra +0.8, lectura de los partidos +2.8 contra +0.4 (desvíos dentro de los candidatos; suma +3.4)

### 1979

- **MIP**: Héctor Chazarreta (ROS) → Antonio Alzamendi (IND)
  - vuelta 1: Héctor Chazarreta (ROS, GF, OVR 64, 26 de titular en 30 PJ) → Antonio Alzamendi (IND, SF, OVR 76, 27 de titular en 27 PJ) — le gana en las dos miradas: fórmula del juego +2.0 contra -0.5, lectura de los partidos +2.5 contra +1.5 (desvíos dentro de los candidatos; suma +3.4)
- **TOTS-A**: sale Félix Orte (ROS); entra Julio Héctor Apariente (FCO)
  - vuelta 1: sale Félix Orte, entra Ramón Díaz (RIV, SF, OVR 62, 7 de titular en 16 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +3.9 contra +2.2, lectura de los partidos +3.5 contra +1.7 (suma +3.5)
  - vuelta 4: sale Ramón Díaz — fue suplente: titular en 7 de sus 16 partidos
  - vuelta 4: entra Julio Héctor Apariente (FCO, SF, OVR 67, 32 de titular en 32 PJ) — faltaba uno
- **WNG**: Félix Orte (ROS) → Antonio Alzamendi (IND)
  - vuelta 1: Félix Orte (ROS, SF, OVR 75, 32 de titular en 32 PJ) → Antonio Alzamendi (IND, SF, OVR 76, 27 de titular en 27 PJ) — le gana en las dos miradas: fórmula del juego +3.5 contra +2.2, lectura de los partidos +2.4 contra +1.8 (desvíos dentro de los candidatos; suma +1.9)

### 1980

- **MIP**: Edgardo Luis Paruzzo (TIG) → Dante Sanabria (HUR)
  - vuelta 1: Edgardo Luis Paruzzo (TIG, SF, OVR 59, 35 de titular en 36 PJ) → Dante Sanabria (HUR, SF, OVR 73, 44 de titular en 44 PJ) — le gana en las dos miradas: fórmula del juego +2.4 contra -3.3, lectura de los partidos +2.6 contra +1.6 (desvíos dentro de los candidatos; suma +6.8)
- **ROY**: Pierino Lattuada (UNI) → Juan Alberto Acosta Silva (NOB)
  - vuelta 1: Pierino Lattuada (UNI, F, OVR 64, 37 de titular en 37 PJ) → Juan Alberto Acosta Silva (NOB, SG, OVR 63, 49 de titular en 49 PJ) — le gana en las dos miradas: fórmula del juego +2.3 contra +1.1, lectura de los partidos +2.0 contra +1.3 (desvíos dentro de los candidatos; suma +1.9)

### 1981

- **MIP**: José Luis Cuciuffo (TAL) → Luis Amuchástegui (CAR)
  - vuelta 1: José Luis Cuciuffo (TAL, PF, OVR 61, 42 de titular en 43 PJ) → Luis Amuchástegui (CAR, SF, OVR 63, 11 de titular en 11 PJ) — le gana en las dos miradas: fórmula del juego +3.4 contra -3.5, lectura de los partidos +3.2 contra +1.6 (desvíos dentro de los candidatos; suma +8.6)
- **STR**: Carlos Bianchi (VEL) → Miguel Ángel Brindisi (BOC)
  - vuelta 1: Carlos Bianchi (VEL, F, OVR 71, 33 de titular en 40 PJ) → Miguel Ángel Brindisi (BOC, F, OVR 79, 41 de titular en 43 PJ) — le gana en las dos miradas: fórmula del juego +1.9 contra +1.2, lectura de los partidos +2.2 contra +1.3 (desvíos dentro de los candidatos; suma +1.6)
- **TOTS-D**: sale Juan Domingo Rocchia (FCO); entra Oscar Garré (FCO)
  - vuelta 1: sale Juan Domingo Rocchia, entra Oscar Garré (FCO, GF, OVR 67, 46 de titular en 46 PJ) — entra Oscar Garré: tiene premio y va a su equipo ideal
- **TOTS-M**: sale Adolfino Cañete (FCO); entra Ricardo Giusti (IND)
  - vuelta 1: sale Adolfino Cañete, entra Jorge Alberto Brandoni (FCO, G, OVR 51, 3 de titular en 28 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.6 contra +1.1, lectura de los partidos +2.1 contra +1.4 (suma +2.2)
  - vuelta 2: sale Jorge Alberto Brandoni, entra Ricardo Giusti (IND, SG, OVR 68, 27 de titular en 32 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +1.9 contra -0.7, lectura de los partidos +1.3 contra +0.4 (suma +3.6)

### 1982

- **TOTS-A**: sale Hugo Gottardi (EST); entra José Omar Reinaldi (TAL)
  - vuelta 1: sale Hugo Gottardi, entra Rubén Alcides Molina (CAR, F, OVR 52, 15 de titular en 34 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +4.3 contra +1.0, lectura de los partidos +2.8 contra +1.9 (suma +4.2)
  - vuelta 2: sale Rubén Alcides Molina, entra José Omar Reinaldi (TAL, SF, OVR 67, 44 de titular en 44 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +3.5 contra +0.1, lectura de los partidos +1.7 contra +0.9 (suma +4.2)

### 1983

- **MVP**: Ricardo Bochini (IND) → Víctor Ramos (NOB)
  - vuelta 1: Ricardo Bochini (IND, PG, OVR 79, 46 de titular en 46 PJ) → Víctor Ramos (NOB, SF, OVR 73, 46 de titular en 46 PJ) — le gana en las dos miradas: fórmula del juego +4.8 contra +1.8, lectura de los partidos +2.4 contra +1.7 (desvíos dentro de los candidatos; suma +3.6)
- **SUB**: Darío Campagna (ROS) → Wálter Perazzo (SLO)
  - vuelta 1: Darío Campagna (ROS, PG, OVR 50, 13 de titular en 31 PJ) → Wálter Perazzo (SLO, F, OVR 56, 8 de titular en 17 PJ) — le gana en las dos miradas: fórmula del juego +3.5 contra +2.2, lectura de los partidos +2.5 contra +1.8 (desvíos dentro de los candidatos; suma +2.0)
- **WNG**: Jorge Burruchaga (IND) → Víctor Ramos (NOB)
  - vuelta 1: Jorge Burruchaga (IND, SF, OVR 78, 46 de titular en 47 PJ) → Víctor Ramos (NOB, SF, OVR 73, 46 de titular en 46 PJ) — el MVP gana el premio de su puesto

### 1984

- **MID**: Sergio Batista (ARG) → Enzo Francescoli (RIV)
  - vuelta 1: Sergio Batista (ARG, G, OVR 76, 42 de titular en 42 PJ) → Enzo Francescoli (RIV, SG, OVR 77, 39 de titular en 41 PJ) — le gana en las dos miradas: fórmula del juego +5.0 contra +0.6, lectura de los partidos +2.3 contra +1.8 (desvíos dentro de los candidatos; suma +5.0)

### 1985

- **MIP**: Humberto Daniel Gutiérrez (SMT) → Victor Hugo Ferreyra (CAR)
  - vuelta 1: Humberto Daniel Gutiérrez (SMT, F, OVR 45, 6 de titular en 6 PJ) → Victor Hugo Ferreyra (CAR, SF, OVR 51, 4 de titular en 4 PJ) — le gana en las dos miradas: fórmula del juego +2.5 contra +2.2, lectura de los partidos +2.9 contra +1.7 (desvíos dentro de los candidatos; suma +1.5)
- **SUB**: Osvaldo Mattei (INS) → Juan José López (ARG)
  - vuelta 1: Osvaldo Mattei (INS, SF, OVR 36, 4 de titular en 10 PJ) → Juan José López (ARG, SG, OVR 55, 2 de titular en 5 PJ) — le gana en las dos miradas: fórmula del juego +2.5 contra +2.4, lectura de los partidos +2.8 contra +1.2 (desvíos dentro de los candidatos; suma +1.8)

### 1986

- **TOTS-A**: sale Enzo Francescoli (RIV); entra José Raúl Iglesias (EST)
  - vuelta 1: sale Enzo Francescoli — jugó de PG ese año: no es de esta línea
  - vuelta 1: entra José Raúl Iglesias (EST, SF, OVR 69, 25 de titular en 28 PJ) — faltaba uno
- **TOTS-D**: sale José Luis Cuciuffo (VEL); entra Victor Hugo Marchesini (FCO)
  - vuelta 1: sale José Luis Cuciuffo, entra Victor Hugo Marchesini (FCO, PF, OVR 68, 33 de titular en 33 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +1.8 contra +0.5, lectura de los partidos +1.1 contra +0.6 (suma +1.9)
- **TOTS-M**: sale Américo Gallego (RIV), Sergio Batista (ARG); entra Enzo Francescoli (RIV), Carlos Tapia (BOC)
  - vuelta 1: sale Américo Gallego, entra Enzo Francescoli (RIV, PG, OVR 85, 32 de titular en 32 PJ) — entra Enzo Francescoli: tiene premio y va a su equipo ideal
  - vuelta 1: sale Sergio Batista, entra Carlos Tapia (BOC, PG, OVR 69, 33 de titular en 33 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.0 contra -0.7, lectura de los partidos +1.5 contra +0.4 (suma +3.8)

### 1988

- **All-Rookie**: sale Raúl José Espindola (ARG); entra Abel Eduardo Balbo (NOB)
  - vuelta 1: sale Raúl José Espindola, entra Abel Eduardo Balbo (NOB, F, OVR 60, 6 de titular en 23 PJ) — Abel Eduardo Balbo queda arriba de Raúl José Espindola en el orden del año (por sus premios o su equipo ideal)
- **MVP**: Rubén Paz (RAC) → Roque Alfaro (NOB)
  - vuelta 1: Rubén Paz (RAC, SF, OVR 82, 21 de titular en 22 PJ) → Roque Alfaro (NOB, PG, OVR 76, 33 de titular en 38 PJ) — le gana en las dos miradas: fórmula del juego +2.8 contra +0.4, lectura de los partidos +3.1 contra +2.4 (desvíos dentro de los candidatos; suma +3.2)
- **ROY**: Jorge Da Silva (RIV) → Rubén Paz (RAC)
  - vuelta 1: Jorge Da Silva (RIV, F, OVR 72, 31 de titular en 32 PJ) → Rubén Paz (RAC, SF, OVR 82, 21 de titular en 22 PJ) — Rubén Paz es debutante y queda arriba del ROY (TOTS-A, WNG)

### 1989

- **N10**: Ricardo Bochini (IND) → Rubén Darío Insúa (IND)
- **SUB**: Patricio Mac Allister (EST) → Mario Bevilacqua (RIV)
  - vuelta 1: Patricio Mac Allister (EST, SF, OVR 53, 10 de titular en 24 PJ) → Mario Bevilacqua (RIV, F, OVR 69, 1 de titular en 12 PJ) — le gana en las dos miradas: fórmula del juego +0.3 contra +0.1, lectura de los partidos +3.1 contra +1.4 (desvíos dentro de los candidatos; suma +1.9)

### 1990

- **All-Rookie**: sale Leonardo Astrada (RIV), Mauricio Roberto Pochettino (NOB); entra Rubén Da Silva (RIV), Germán Burgos (FCO)
  - vuelta 1: sale Leonardo Astrada, entra Rubén Da Silva (RIV, F, OVR 72, 18 de titular en 22 PJ) — entra el ROY
  - vuelta 1: sale Mauricio Roberto Pochettino, entra Germán Burgos (FCO, C, OVR 60, 22 de titular en 22 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +1.3 contra +0.6, lectura de los partidos +1.8 contra +1.1 (suma +1.3)
- **MVP**: Ricardo Bochini (IND) → Ernesto Corti (RIV)
  - vuelta 1: Ricardo Bochini (IND, PG, OVR 78, 23 de titular en 27 PJ) → Ernesto Corti (RIV, G, OVR 70, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +2.5 contra +0.8, lectura de los partidos +2.6 contra +1.4 (desvíos dentro de los candidatos; suma +2.9)
- **DPOY**: Ángel Comizzo (RIV) → Ernesto Corti (RIV)
  - vuelta 1: Ángel Comizzo (RIV, C, OVR 72, 29 de titular en 29 PJ) → Ernesto Corti (RIV, G, OVR 70, 36 de titular en 37 PJ) — el MVP es de un puesto defensivo: es también el DPOY
- **FMVP**: Ángel Comizzo (RIV) → Ernesto Corti (RIV)
  - vuelta 1: Ángel Comizzo (RIV, C, OVR 72, 29 de titular en 29 PJ) → Ernesto Corti (RIV, G, OVR 70, 36 de titular en 37 PJ) — el MVP es del campeón
- **MID**: Claudio Marangoni (BOC) → Ernesto Corti (RIV)
  - vuelta 1: Claudio Marangoni (BOC, G, OVR 69, 23 de titular en 27 PJ) → Ernesto Corti (RIV, G, OVR 70, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +3.2 contra +0.1, lectura de los partidos +2.7 contra +1.7 (desvíos dentro de los candidatos; suma +4.1)
- **N10**: Ricardo Bochini (IND) → Roberto Depietri (GIM)
- **ROY**: Félix Torres Rodríguez (MAN) → Rubén Da Silva (RIV)
  - vuelta 1: Félix Torres Rodríguez (MAN, F, OVR 69, 33 de titular en 35 PJ) → Rubén Da Silva (RIV, F, OVR 72, 18 de titular en 22 PJ) — Rubén Da Silva es debutante y queda arriba del ROY (TOTS-A)
- **TOTS-M**: sale Héctor Chazarreta (TAL); entra Diego Simeone (VEL)
  - vuelta 1: sale Héctor Chazarreta, entra Diego Simeone (VEL, SG, OVR 63, 30 de titular en 32 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.0 contra -0.8, lectura de los partidos +1.6 contra +0.8 (suma +3.5)

### 1991

- **MVP**: Oscar Ruggeri (VEL) → Carlos Navarro Montoya (BOC)
  - vuelta 1: Oscar Ruggeri (VEL, PF, OVR 78, 28 de titular en 31 PJ) → Carlos Navarro Montoya (BOC, C, OVR 74, 38 de titular en 38 PJ) — le gana en las dos miradas: fórmula del juego +1.4 contra +0.1, lectura de los partidos +2.7 contra +1.7 (desvíos dentro de los candidatos; suma +2.3)
- **CB**: Oscar Ruggeri (VEL) → Fernando Gamboa (NOB)
  - vuelta 1: Oscar Ruggeri (VEL, PF, OVR 78, 28 de titular en 31 PJ) → Fernando Gamboa (NOB, FC, OVR 70, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +1.0 contra -0.0, lectura de los partidos +2.2 contra +1.5 (desvíos dentro de los candidatos; suma +1.8)
- **DPOY**: Oscar Ruggeri (VEL) → Carlos Navarro Montoya (BOC)
  - vuelta 1: Oscar Ruggeri (VEL, PF, OVR 78, 28 de titular en 31 PJ) → Fernando Gamboa (NOB, FC, OVR 70, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +0.7 contra -0.1, lectura de los partidos +2.3 contra +1.6 (desvíos dentro de los candidatos; suma +1.6)
  - vuelta 1: Fernando Gamboa (NOB, FC, OVR 70, 36 de titular en 37 PJ) → Carlos Navarro Montoya (BOC, C, OVR 74, 38 de titular en 38 PJ) — el MVP es de un puesto defensivo: es también el DPOY
- **MID**: Claudio Borghi (UNI) → Darío Javier Franco (NOB)
  - vuelta 1: Claudio Borghi (HUR, SG, OVR 78, 20 de titular en 27 PJ) → Darío Javier Franco (NOB, SG, OVR 68, 37 de titular en 38 PJ) — le gana en las dos miradas: fórmula del juego +2.3 contra +0.5, lectura de los partidos +1.9 contra +1.3 (desvíos dentro de los candidatos; suma +2.3)
- **N10**: Rubén Paz (RAC) → Diego Latorre (BOC)
- **SUB**: Ricardo Bochini (IND) → Claudio García (RAC)
  - vuelta 2: Ricardo Bochini (IND, PG, OVR 71, 13 de titular en 17 PJ) → Claudio García (RAC, F, OVR 65, 14 de titular en 18 PJ) — no era de rotación (titular habitual: más del 60 % de los partidos de su club, o el 60 % el año anterior y el siguiente)
- **TOTS-M**: sale Claudio Borghi (UNI), Rubén Paz (RAC); entra Claudio Borghi (HUR), Darío Javier Franco (NOB)
  - vuelta 1: sale Rubén Paz, entra Darío Javier Franco (NOB, SG, OVR 68, 37 de titular en 38 PJ) — entra Darío Javier Franco: tiene premio y va a su equipo ideal

### 1992

- **All-Rookie**: sale Roberto Cabañas (BOC); entra Osvaldo Javier Sodero (BEL)
  - vuelta 1: sale Roberto Cabañas, entra Gustavo López (IND, SG, OVR 61, 8 de titular en 18 PJ) — Gustavo López queda arriba de Roberto Cabañas en el orden del año (por sus premios o su equipo ideal)
  - vuelta 2: sale Gustavo López, entra Osvaldo Javier Sodero (BEL, C, OVR 65, 38 de titular en 38 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +1.8 contra +0.3, lectura de los partidos +1.7 contra +0.7 (suma +2.6)
- **Golden Glove**: Luis Islas (IND) → Carlos Navarro Montoya (BOC)
  - vuelta 1: Luis Islas (IND, C, OVR 74, 37 de titular en 37 PJ) → Carlos Navarro Montoya (BOC, C, OVR 74, 38 de titular en 38 PJ) — le gana en las dos miradas: fórmula del juego +1.7 contra +1.1, lectura de los partidos +1.7 contra +1.2 (desvíos dentro de los candidatos; suma +1.1)
- **MIP**: Claudio Úbeda (ROS) → Carlos Julio Bustos (CDE)
  - vuelta 1: Claudio Úbeda (ROS, GF, OVR 63, 38 de titular en 38 PJ) → Carlos Julio Bustos (CDE, FC, OVR 67, 34 de titular en 34 PJ) — le gana en las dos miradas: fórmula del juego +2.3 contra +0.8, lectura de los partidos +1.3 contra +0.6 (desvíos dentro de los candidatos; suma +2.3)
- **TOTS-A**: sale Alberto Acosta (SLO); entra Ariel Arnaldo Ortega (RIV)
  - vuelta 1: sale Alberto Acosta, entra Ariel Arnaldo Ortega (RIV, SF, OVR 62, 6 de titular en 14 PJ) — entra Ariel Arnaldo Ortega: tiene premio y va a su equipo ideal
- **TOTS-M**: sale Mariano Dalla Libera (PLA); entra Sergio Berti (RIV)
  - vuelta 1: sale Mariano Dalla Libera, entra Sergio Berti (RIV, PG, OVR 67, 25 de titular en 26 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +1.0 contra -0.2, lectura de los partidos +1.8 contra +1.3 (suma +1.8)

### 1993

- **All-Rookie**: sale Pablo Rotchen (IND); entra Marcelo Carracedo (EST)
  - vuelta 1: sale Pablo Rotchen, entra Marcelo Carracedo (EST, SG, OVR 64, 25 de titular en 28 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +2.3 contra -0.7, lectura de los partidos +2.5 contra +1.1 (suma +4.4)
- **MID**: Gustavo Zapata (RIV) → Walter Reinaldo Pico (VEL)
  - vuelta 1: Gustavo Zapata (RIV, SG, OVR 70, 35 de titular en 36 PJ) → Walter Reinaldo Pico (VEL, SG, OVR 67, 34 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +1.0 contra -0.4, lectura de los partidos +2.7 contra +2.0 (desvíos dentro de los candidatos; suma +2.1)
- **MIP**: Guillermo Barros Schelotto (GIM) → Rubén Oscar Capria (EST)
  - vuelta 1: Guillermo Barros Schelotto (GIM, SF, OVR 65, 35 de titular en 36 PJ) → Rubén Oscar Capria (EST, PG, OVR 65, 32 de titular en 34 PJ) — le gana en las dos miradas: fórmula del juego +2.0 contra -3.2, lectura de los partidos +1.8 contra +1.1 (desvíos dentro de los candidatos; suma +6.0)
- **N10**: Alberto Márcico (BOC) → Rubén Da Silva (RIV)
- **SUB**: Claudio Borghi (PLA) → José Luis Villarreal (BOC)
  - vuelta 2: Claudio Borghi (PLA, SG, OVR 69, 9 de titular en 12 PJ) → José Luis Villarreal (BOC, SG, OVR 59, 13 de titular en 17 PJ) — le gana en las dos miradas: fórmula del juego +2.7 contra +0.6, lectura de los partidos +3.4 contra -0.0 (desvíos dentro de los candidatos; suma +5.5)
- **TOTS-M**: sale Alberto Márcico (BOC), Gustavo Zapata (RIV); entra Rubén Da Silva (RIV), Walter Reinaldo Pico (VEL)
  - vuelta 1: sale Alberto Márcico, entra Rubén Da Silva (RIV, PG, OVR 71, 32 de titular en 34 PJ) — entra Rubén Da Silva: tiene premio y va a su equipo ideal
  - vuelta 1: sale Gustavo Zapata, entra Walter Reinaldo Pico (VEL, SG, OVR 67, 34 de titular en 37 PJ) — entra Walter Reinaldo Pico: tiene premio y va a su equipo ideal

### 1994

- **All-Rookie**: sale Néstor Gabriel Cedrés (ARG), Claudio Marcelo Mele (GYT); entra Néstor Gabriel Cedrés (RIV), Hernán Crespo (RIV)
  - vuelta 1: sale Claudio Marcelo Mele, entra Hernán Crespo (RIV, F, OVR 65, 21 de titular en 25 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +2.8 contra +1.3, lectura de los partidos +2.2 contra +0.6 (suma +3.1)
- **MID**: Fernando Galetto (LAN) → Diego Cagna (IND)
  - vuelta 1: Fernando Galetto (LAN, G, OVR 71, 31 de titular en 33 PJ) → Diego Cagna (IND, SG, OVR 67, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +2.1 contra +1.3, lectura de los partidos +2.5 contra +1.7 (desvíos dentro de los candidatos; suma +1.5)
- **MIP**: Guido Alvarenga (MAN) → Marcelo Fabián Espina (PLA)
  - vuelta 1: Guido Alvarenga (MAN, PG, OVR 65, 32 de titular en 34 PJ) → Marcelo Fabián Espina (PLA, SG, OVR 64, 35 de titular en 36 PJ) — le gana en las dos miradas: fórmula del juego +1.5 contra +1.3, lectura de los partidos +2.9 contra +1.6 (desvíos dentro de los candidatos; suma +1.4)
- **Playmaker Award**: Jorge Cordon (FCO) → Claudio Alejandro Rivadero (BEL)
  - vuelta 1: Jorge Cordon (FCO, G, OVR 62, 33 de titular en 35 PJ) → Claudio Alejandro Rivadero (BEL, SG, OVR 61, 28 de titular en 31 PJ) — le gana en las dos miradas: fórmula del juego +6.6 contra +2.7, lectura de los partidos +5.6 contra +2.6 (desvíos dentro de los candidatos; suma +6.9)
- **SUB**: Carlos Alfaro Moreno (IND) → Paulo Silas (SLO)
  - vuelta 2: Carlos Alfaro Moreno (IND, SF, OVR 64, 10 de titular en 14 PJ) → Paulo Silas (SLO, PG, OVR 74, 6 de titular en 8 PJ) — le gana en las dos miradas: fórmula del juego +1.3 contra +0.8, lectura de los partidos +3.1 contra +2.3 (desvíos dentro de los candidatos; suma +1.4)
- **TOTS-A**: sale Guillermo Barros Schelotto (GIM); entra Hernán Crespo (RIV)
  - vuelta 1: sale Guillermo Barros Schelotto, entra Hernán Crespo (RIV, F, OVR 65, 21 de titular en 25 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +1.9 contra +0.5, lectura de los partidos +2.1 contra +1.1 (suma +2.5)
- **TOTS-M**: sale Omar Arnaldo Palma (ROS); entra Diego Cagna (IND)
  - vuelta 1: sale Omar Arnaldo Palma, entra Diego Cagna (IND, SG, OVR 67, 36 de titular en 37 PJ) — entra Diego Cagna: tiene premio y va a su equipo ideal

### 1995

- **All-Rookie**: sale Gustavo Martín Chacoma (TAL); entra Javier Gustavo Mazzoni (IND)
  - vuelta 1: sale Gustavo Martín Chacoma, entra Gustavo Jorge Campagnuolo (CDE, C, OVR 60, 15 de titular en 16 PJ) — le gana en las dos miradas al más bajo: fórmula del juego +1.3 contra +0.0, lectura de los partidos +1.3 contra +0.8 (suma +1.8)
  - vuelta 2: sale Gustavo Jorge Campagnuolo, entra Javier Gustavo Mazzoni (IND, F, OVR 53, 14 de titular en 19 PJ) — Javier Gustavo Mazzoni queda arriba de Gustavo Jorge Campagnuolo en el orden del año (por sus premios o su equipo ideal)
- **SUB**: Christian Bassedas (VEL) → Javier Gustavo Mazzoni (IND)
  - vuelta 2: Christian Bassedas (VEL, SF, OVR 64, 17 de titular en 21 PJ) → Javier Gustavo Mazzoni (IND, F, OVR 53, 14 de titular en 19 PJ) — no era de rotación (titular habitual: más del 60 % de los partidos de su club, o el 60 % el año anterior y el siguiente)
- **TOTS-D**: sale Néstor Fabbri (BOC); entra Guillermo Sanguinetti (GIM)
  - vuelta 1: sale Néstor Fabbri, entra Guillermo Sanguinetti (GIM, GF, OVR 67, 35 de titular en 36 PJ) — entra Guillermo Sanguinetti: tiene premio y va a su equipo ideal

### 1996

- **CB**: Oscar Ruggeri (SLO) → Pedro Barrios (HUR)
  - vuelta 1: Oscar Ruggeri (SLO, PF, OVR 76, 26 de titular en 29 PJ) → Pedro Barrios (HUR, FC, OVR 70, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +2.2 contra +0.6, lectura de los partidos +1.4 contra +0.7 (desvíos dentro de los candidatos; suma +2.3)
- **FB**: Carlos Mac Allister (BOC) → Raúl Cardozo (VEL)
  - vuelta 2: Carlos Mac Allister (BOC, GF, OVR 67, 32 de titular en 34 PJ) → Raúl Cardozo (VEL, GF, OVR 69, 35 de titular en 36 PJ) — le gana en las dos miradas: fórmula del juego -0.1 contra -0.2, lectura de los partidos +3.0 contra +1.9 (desvíos dentro de los candidatos; suma +1.2)
- **SUB**: Enzo Francescoli (RIV) → Fabián Leonardo Alegre (BAN)
  - vuelta 2: Enzo Francescoli (RIV, F, OVR 77, 16 de titular en 20 PJ) → Fabián Leonardo Alegre (BAN, SG, OVR 52, 17 de titular en 21 PJ) — está en un equipo ideal
- **TOTS-D**: sale Celso Ayala (RIV); entra Carlos Mac Allister (BOC)
  - vuelta 1: sale Celso Ayala, entra Carlos Mac Allister (BOC, GF, OVR 67, 32 de titular en 34 PJ) — entra Carlos Mac Allister: tiene premio y va a su equipo ideal
- **TOTS-M**: sale Jorge Burruchaga (IND), Roberto Acuña (IND); entra Rubén Oscar Capria (RAC), Marcelo Hugo Herrera (VEL)
  - vuelta 1: sale Roberto Acuña, entra Rubén Oscar Capria (RAC, PG, OVR 69, 36 de titular en 37 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +3.0 contra +0.4, lectura de los partidos +1.6 contra +0.9 (suma +3.2)
  - vuelta 1: sale Jorge Burruchaga, entra Marcelo Hugo Herrera (VEL, SG, OVR 65, 30 de titular en 32 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.0 contra +0.9, lectura de los partidos +2.3 contra +1.0 (suma +2.4)

### 1997

- **MVP**: Marcelo Salas (RIV) → Enzo Francescoli (RIV)
  - vuelta 1: Marcelo Salas (RIV, F, OVR 77, 22 de titular en 26 PJ) → Enzo Francescoli (RIV, F, OVR 78, 28 de titular en 31 PJ) — le gana en las dos miradas: fórmula del juego +1.9 contra +0.3, lectura de los partidos +3.0 contra +2.5 (desvíos dentro de los candidatos; suma +2.2)
- **DPOY**: José Luis Félix Chilavert (VEL) → Daniel Cravero (LAN)
  - vuelta 1: José Luis Félix Chilavert (VEL, C, OVR 75, 24 de titular en 24 PJ) → Daniel Cravero (LAN, G, OVR 69, 32 de titular en 34 PJ) — le gana en las dos miradas: fórmula del juego +1.3 contra +0.0, lectura de los partidos +1.7 contra +0.6 (desvíos dentro de los candidatos; suma +2.4)
- **FMVP**: Marcelo Salas (RIV) → Enzo Francescoli (RIV)
  - vuelta 1: Marcelo Salas (RIV, F, OVR 77, 22 de titular en 26 PJ) → Enzo Francescoli (RIV, F, OVR 78, 28 de titular en 31 PJ) — el MVP es del campeón
- **Golden Glove**: José Luis Félix Chilavert (VEL) → Carlos Roa (LAN)
  - vuelta 1: José Luis Félix Chilavert (VEL, C, OVR 75, 24 de titular en 24 PJ) → Carlos Roa (LAN, C, OVR 72, 35 de titular en 35 PJ) — le gana en las dos miradas: fórmula del juego +2.1 contra +0.2, lectura de los partidos +1.9 contra +0.7 (desvíos dentro de los candidatos; suma +3.1)
- **MID**: Leonardo Astrada (RIV) → Daniel Cravero (LAN)
  - vuelta 1: Leonardo Astrada (RIV, G, OVR 71, 32 de titular en 34 PJ) → Daniel Cravero (LAN, G, OVR 69, 32 de titular en 34 PJ) — el DPOY gana el premio de su puesto
- **MIP**: Julio Cruz (BAN) → Gustavo Lionel Siviero (LAN)
  - vuelta 1: Julio Cruz (RIV, F, OVR 71, 27 de titular en 31 PJ) → Gustavo Lionel Siviero (LAN, PF, OVR 67, 36 de titular en 37 PJ) — le gana en las dos miradas: fórmula del juego +0.4 contra -0.1, lectura de los partidos +2.4 contra +1.8 (desvíos dentro de los candidatos; suma +1.2)
- **STR**: Marcelo Salas (RIV) → Enzo Francescoli (RIV)
  - vuelta 1: Marcelo Salas (RIV, F, OVR 77, 22 de titular en 26 PJ) → Enzo Francescoli (RIV, F, OVR 78, 28 de titular en 31 PJ) — el MVP gana el premio de su puesto
- **SUB**: Carlos Ramón Rosas (GJU) → Manteca Martínez (BOC)
  - vuelta 2: Carlos Ramón Rosas (GJU, SG, OVR 47, 14 de titular en 18 PJ) → Manteca Martínez (BOC, F, OVR 58, 13 de titular en 17 PJ) — le gana en las dos miradas: fórmula del juego +3.9 contra +2.1, lectura de los partidos +3.8 contra +0.9 (desvíos dentro de los candidatos; suma +4.7)
- **TOTS-A**: sale Marcelo Salas (RIV); entra Ariel Arnaldo Ortega (RIV)
  - vuelta 1: sale Marcelo Salas, entra Ariel Arnaldo Ortega (RIV, SF, OVR 68, 12 de titular en 16 PJ) — entra Ariel Arnaldo Ortega: tiene premio y va a su equipo ideal
- **TOTS-M**: sale Marcelo Gallardo (RIV); entra Roberto Monserrat (RIV)
  - vuelta 1: sale Marcelo Gallardo, entra Roberto Monserrat (RIV, SG, OVR 67, 31 de titular en 34 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.4 contra -0.2, lectura de los partidos +2.4 contra +1.3 (suma +3.7)

## Dudas (no cambian nada)

Ganadores a los que otro supera por 1,5 o más en la suma de las dos miradas sin ganarles en las dos, y los MVP del Olimpia de Plata que la medida cambiaría:

- 1931 TOTS-A: 3 de EST (los que tienen premio)
- 1931 DPOY: José Hipólito Fossa (SLO, PF, OVR 71, 34 de titular en 34 PJ); Emilio Carlos Méndez (ARG, GF, OVR 63, 34 de titular en 34 PJ) suma +1.6 (fórmula +2.6 contra -0.1, lectura +0.5 contra +1.6)
- 1931 WNG: Enrique Guaita (EST, SF, OVR 74, 34 de titular en 34 PJ); Antonio Alberino (BOC, SF, OVR 74, 34 de titular en 34 PJ) suma +1.5 (fórmula +2.6 contra +1.2, lectura +2.0 contra +1.8)
- 1932 WNG: Carlos Peucelle (RIV, SF, OVR 75, 31 de titular en 32 PJ); Gabriel Magán (SLO, SF, OVR 75, 32 de titular en 32 PJ) suma +2.7 (fórmula +3.6 contra +1.3, lectura +2.3 contra +1.8)
- 1933 ROY: Martim (BOC, G, OVR 64, 28 de titular en 28 PJ); Federico Tello (RIV, SF, OVR 60, 23 de titular en 23 PJ) suma +3.9 (fórmula +2.6 contra -1.4, lectura +2.0 contra +2.1)
- 1935 ROY: Domingos Da Guia (BOC, FC, OVR 74, 32 de titular en 32 PJ); Luis Alberto Mata (IND, F, OVR 66, 27 de titular en 27 PJ) suma +2.3 (fórmula +2.2 contra -0.6, lectura +2.2 contra +2.7)
- 1935 SUB: Marcelino Dionisio Funes (IND, SF, OVR 48, 10 de titular en 10 PJ); Arsenio Erico (IND, F, OVR 71, 18 de titular en 18 PJ) suma +1.8 (fórmula +3.1 contra +0.7, lectura +2.2 contra +2.7)
- 1936 MIP: José Manuel Moreno (RIV, PG, OVR 83, 33 de titular en 33 PJ); Evaristo Barrera (RAC, F, OVR 72, 30 de titular en 30 PJ) suma +4.5 (fórmula +1.6 contra -4.3, lectura +2.3 contra +3.7)
- 1937 DPOY: Esteban Malazzo (RIV, GF, OVR 71, 34 de titular en 34 PJ); Lorenzo Gilli (SLO, PF, OVR 67, 34 de titular en 34 PJ) suma +1.5 (fórmula +2.2 contra -0.7, lectura +0.9 contra +2.3)
- 1938 MIP: Florencio Caffaratti (VEL, PG, OVR 60, 29 de titular en 29 PJ); Vicente de la Mata (IND, PG, OVR 78, 28 de titular en 28 PJ) suma +5.2 (fórmula +2.1 contra -3.8, lectura +2.3 contra +2.9)
- 1939 DPOY: Raúl Leguizamón (IND, G, OVR 72, 34 de titular en 34 PJ); Ángel Perucca (NOB, G, OVR 73, 34 de titular en 34 PJ) suma +3.4 (fórmula +2.7 contra -1.1, lectura +1.3 contra +1.7)
- 1939 Golden Glove: Fernando Bello (IND, C, OVR 72, 29 de titular en 29 PJ); Juan Estrada (BOC, C, OVR 68, 29 de titular en 29 PJ) suma +1.7 (fórmula +1.6 contra -0.6, lectura +1.0 contra +1.5)
- 1940 MIP: Jaime Sarlanga (BOC, F, OVR 74, 30 de titular en 30 PJ); Rodolfo Danza (FCO, SF, OVR 55, 17 de titular en 17 PJ) suma +2.1 (fórmula +2.5 contra +0.5, lectura +2.0 contra +1.9)
- 1942 MVP: Adolfo Pedernera (RIV, F, OVR 83, 24 de titular en 24 PJ); Rinaldo Martino (SLO, PG, OVR 82, 30 de titular en 30 PJ) suma +1.7 (fórmula +3.9 contra +1.7, lectura +2.7 contra +3.2)
- 1942 MIP: Rinaldo Martino (SLO, PG, OVR 82, 30 de titular en 30 PJ); Roberto Martino (ATL, SF, OVR 63, 21 de titular en 21 PJ) suma +5.4 (fórmula +1.7 contra -3.2, lectura +3.0 contra +2.5)
- 1943 MID: Carlos Sosa (BOC, GF, OVR 78, 29 de titular en 29 PJ); Ernesto Lazzatti (BOC, G, OVR 76, 30 de titular en 30 PJ) suma +1.7 (fórmula +1.4 contra -0.7, lectura +2.3 contra +2.8)
- 1943 MIP: Raúl Frutos (PLA, F, OVR 65, 30 de titular en 30 PJ); Mario Boyé (BOC, SF, OVR 77, 24 de titular en 24 PJ) suma +4.4 (fórmula +1.6 contra -3.3, lectura +2.0 contra +2.5)
- 1944 MIP: Ricardo Infante (EST, F, OVR 61, 22 de titular en 22 PJ); Mariano Sánchez (BOC, SF, OVR 68, 27 de titular en 27 PJ) suma +4.2 (fórmula +1.4 contra -3.5, lectura +1.6 contra +2.3)
- 1945 WNG: Félix Loustau (RIV, SF, OVR 79, 29 de titular en 29 PJ); Mario Boyé (BOC, SF, OVR 79, 27 de titular en 27 PJ) suma +3.6 (fórmula +3.8 contra +0.7, lectura +2.6 contra +2.1)
- 1946 MVP: René Pontoni (SLO, F, OVR 81, 28 de titular en 29 PJ); Mario Boyé (BOC, SF, OVR 80, 29 de titular en 29 PJ) suma +1.9 (fórmula +4.0 contra +2.0, lectura +2.9 contra +2.9)
- 1946 DPOY: Oscar Basso (SLO, PF, OVR 71, 30 de titular en 30 PJ); Ricardo Vaghi (RIV, FC, OVR 72, 28 de titular en 28 PJ) suma +2.1 (fórmula +1.8 contra -0.5, lectura +1.7 contra +1.9)
- 1946 MID: Ángel Zubieta (SLO, GF, OVR 73, 30 de titular en 30 PJ); Néstor Rossi (RIV, G, OVR 72, 25 de titular en 25 PJ) suma +1.7 (fórmula +1.4 contra -0.7, lectura +1.7 contra +2.1)
- 1946 CB: Oscar Basso (SLO, PF, OVR 71, 30 de titular en 30 PJ); Ricardo Vaghi (RIV, FC, OVR 72, 28 de titular en 28 PJ) suma +1.7 (fórmula +1.8 contra -0.2, lectura +1.7 contra +1.9)
- 1947 DPOY: Néstor Rossi (RIV, G, OVR 75, 29 de titular en 29 PJ); Adolfo Silvestre Mammana (PLA, GF, OVR 58, 30 de titular en 30 PJ) suma +2.2 (fórmula +3.0 contra -1.3, lectura +0.3 contra +2.3)
- 1947 WNG: Félix Loustau (RIV, SF, OVR 81, 30 de titular en 30 PJ); Mario Boyé (BOC, SF, OVR 78, 26 de titular en 26 PJ) suma +1.9 (fórmula +3.6 contra +1.6, lectura +2.1 contra +2.3)
- 1949 MVP: Norberto Méndez (RAC, PG, OVR 84, 31 de titular en 31 PJ); Llamil Simes (RAC, PG, OVR 80, 31 de titular en 31 PJ) suma +2.3 (fórmula +3.2 contra +1.2, lectura +3.6 contra +3.3)
- 1949 N10: Norberto Méndez (RAC, PG, OVR 84, 31 de titular en 31 PJ); Llamil Simes (RAC, PG, OVR 80, 31 de titular en 31 PJ) suma +2.3 (fórmula +3.2 contra +1.2, lectura +3.3 contra +3.0)
- 1949 MIP: Juan José Pizzuti (BAN, PG, OVR 69, 34 de titular en 34 PJ); Santiago Vernazza (PLA, SF, OVR 74, 31 de titular en 31 PJ) suma +4.9 (fórmula +2.2 contra -3.3, lectura +2.6 contra +3.2)
- 1950 MVP: Norberto Méndez (RAC, PG, OVR 80, 25 de titular en 25 PJ); Llamil Simes (RAC, PG, OVR 77, 31 de titular en 31 PJ) suma +1.6 (fórmula +2.2 contra +0.7, lectura +2.8 contra +2.7)
- 1950 WNG: Ezra Sued (RAC, SF, OVR 74, 34 de titular en 34 PJ); Raúl Osvaldo Contini (NOB, SF, OVR 69, 34 de titular en 34 PJ) suma +1.9 (fórmula +2.7 contra +0.2, lectura +1.6 contra +2.2)
- 1950 N10: Norberto Méndez (RAC, PG, OVR 80, 25 de titular en 25 PJ); Llamil Simes (RAC, PG, OVR 77, 31 de titular en 31 PJ) suma +1.6 (fórmula +2.2 contra +0.6, lectura +2.5 contra +2.4)
- 1951 MVP: Walter Gómez (RIV, F, OVR 77, 26 de titular en 26 PJ); Santiago Vernazza (RIV, SF, OVR 76, 30 de titular en 30 PJ) suma +3.1 (fórmula +3.9 contra +1.1, lectura +2.4 contra +2.1)
- 1952 MVP: Félix Loustau (RIV, SF, OVR 78, 30 de titular en 30 PJ); Eduardo Ricagni (HUR, PG, OVR 76, 29 de titular en 29 PJ) suma +2.8 (fórmula +3.4 contra +0.5, lectura +2.1 contra +2.1)
- 1952 WNG: Félix Loustau (RIV, SF, OVR 78, 30 de titular en 30 PJ); Santiago Vernazza (RIV, SF, OVR 77, 30 de titular en 30 PJ) suma +2.6 (fórmula +3.1 contra +0.5, lectura +2.1 contra +2.0)
- 1953 DPOY: Amadeo Carrizo (RIV, C, OVR 79, 29 de titular en 29 PJ); Pedro Dellacha (RAC, FC, OVR 75, 30 de titular en 30 PJ) suma +1.8 (fórmula +2.4 contra +0.0, lectura +1.7 contra +2.3)
- 1954 DPOY: Julio Elías Musimessi (BOC, C, OVR 72, 25 de titular en 25 PJ); José Varacka (IND, G, OVR 68, 30 de titular en 30 PJ) suma +1.6 (fórmula +2.0 contra +0.0, lectura +1.8 contra +2.1)
- 1955 DPOY: Pedro Dellacha (RAC, FC, OVR 74, 25 de titular en 25 PJ); Juan Pío Barraza (IND, FC, OVR 69, 29 de titular en 29 PJ) suma +1.6 (fórmula +2.7 contra +0.7, lectura +1.6 contra +2.0)
- 1955 MIP: Francisco Loiácono (GIM, F, OVR 62, 28 de titular en 28 PJ); Nelson Martínez (FCO, PG, OVR 44, 19 de titular en 19 PJ) suma +3.7 (fórmula +2.7 contra -2.7, lectura +0.9 contra +2.6)
- 1957 DPOY: Néstor Rossi (RIV, G, OVR 75, 19 de titular en 19 PJ); Rafael García Fierro (VEL, GF, OVR 66, 30 de titular en 30 PJ) suma +2.8 (fórmula +2.3 contra -1.8, lectura +1.0 contra +2.3)
- 1957 CB: Pedro Dellacha (RAC, FC, OVR 76, 21 de titular en 21 PJ); Juan Alberto Bendazzi (IND, PF, OVR 68, 30 de titular en 30 PJ) suma +1.8 (fórmula +1.5 contra -0.5, lectura +1.2 contra +1.3)
- 1963 MIP: Pedro Prospitti (EST, PG, OVR 67, 26 de titular en 26 PJ); Néstor Aldo Sanguinetti (CHA, PF, OVR 51, 16 de titular en 16 PJ) suma +4.6 (fórmula +2.9 contra -2.7, lectura +0.6 contra +1.6)
- 1964 MIP: Juan Carlos Cárdenas (RAC, F, OVR 62, 24 de titular en 24 PJ); José Rafael Albrecht (SLO, PF, OVR 71, 21 de titular en 21 PJ) suma +5.3 (fórmula +3.2 contra -2.8, lectura +1.8 contra +2.4)
- 1965 DPOY: Antonio Rattín (BOC, G, OVR 76, 33 de titular en 33 PJ); José Rafael Albrecht (SLO, PF, OVR 73, 32 de titular en 32 PJ) suma +1.8 (fórmula +3.1 contra -0.2, lectura +1.2 contra +2.7)
- 1966 MVP: Roberto Perfumo (RAC, FC, OVR 81, 32 de titular en 32 PJ); Jaime Martinoli (RAC, SF, OVR 73, 36 de titular en 36 PJ) suma +4.2 (fórmula +3.4 contra -0.7, lectura +3.1 contra +3.0)
- 1966 SUB: Juan Carlos Lallana (RIV, F, OVR 66, 15 de titular en 15 PJ); Ángel Clemente Rojas (BOC, SG, OVR 64, 20 de titular en 20 PJ) suma +2.2 (fórmula +2.6 contra +0.4, lectura +1.9 contra +1.8)
- 1967 N10: Daniel Willington (VEL, PG, OVR 69, 33 de titular en 33 PJ); Bernardo Acosta (LAN, PG, OVR 68, 36 de titular en 36 PJ) suma +2.7 (fórmula +3.9 contra +1.6, lectura +2.2 contra +1.8)
- 1968 DPOY: José Rafael Albrecht (SLO, PF, OVR 75, 28 de titular en 28 PJ); Antonio Rattín (BOC, G, OVR 72, 36 de titular en 36 PJ) suma +2.6 (fórmula +3.8 contra +0.7, lectura +1.7 contra +2.2)
- 1968 MID: Roberto Telch (SLO, G, OVR 70, 31 de titular en 31 PJ); Antonio Rattín (BOC, G, OVR 72, 36 de titular en 36 PJ) suma +4.0 (fórmula +4.8 contra +0.8, lectura +1.7 contra +1.7)
- 1968 FB: Antonio Rosl (SLO, GF, OVR 69, 37 de titular en 37 PJ); Rubén Suñé (BOC, GF, OVR 68, 32 de titular en 32 PJ) suma +2.0 (fórmula +3.2 contra +0.6, lectura +1.4 contra +1.9)
- 1969 N10: Leonardo Recúpero (CHA, PG, OVR 68, 39 de titular en 39 PJ); Eduardo Flores (EST, PG, OVR 59, 19 de titular en 19 PJ) suma +1.5 (fórmula +3.1 contra +1.5, lectura +1.6 contra +1.7)
- 1969 CB: Julio Meléndez (BOC, FC, OVR 71, 35 de titular en 35 PJ); Andrés Arturo Bertolotti (QUI, FC, OVR 63, 38 de titular en 38 PJ) suma +2.0 (fórmula +4.1 contra +0.4, lectura +0.6 contra +2.2)
- 1969 MIP: Osvaldo José Lamelza (RAC, SF, OVR 62, 24 de titular en 26 PJ); Héctor Raúl Pignani (GIM, SF, OVR 59, 14 de titular en 15 PJ) suma +1.9 (fórmula +2.8 contra +1.3, lectura +2.9 contra +2.5)
- 1970 MVP: Héctor Yazalde (IND, F, OVR 75, 35 de titular en 35 PJ) (Olimpia de Plata); Daniel Onega (RIV, PG, OVR 75, 30 de titular en 30 PJ) suma +2.0 (fórmula +3.6 contra +2.0, lectura +2.4 contra +2.1)
- 1971 CB: Miguel Ángel López (IND, FC, OVR 68, 36 de titular en 36 PJ); Ángel Hugo Bargas (CHA, PF, OVR 71, 46 de titular en 46 PJ) suma +1.9 (fórmula +2.5 contra +0.4, lectura +1.5 contra +1.7)
- 1972 MVP: Ángel Hugo Bargas (CHA, PF, OVR 75, 37 de titular en 37 PJ) (Olimpia de Plata); Miguel Ángel Brindisi (HUR, SG, OVR 76, 42 de titular en 42 PJ) suma +5.1 (fórmula +4.4 contra +0.7, lectura +2.7 contra +1.3)
- 1972 DPOY: Ángel Hugo Bargas (CHA, PF, OVR 75, 37 de titular en 37 PJ) (Olimpia de Plata); Humberto Zuccarelli (COL, PF, OVR 67, 45 de titular en 45 PJ) suma +1.6 (fórmula +2.7 contra +1.0, lectura +1.1 contra +1.2)
- 1972 CB: Ángel Hugo Bargas (CHA, PF, OVR 75, 37 de titular en 37 PJ) (Olimpia de Plata); Humberto Zuccarelli (COL, PF, OVR 67, 45 de titular en 45 PJ) suma +3.3 (fórmula +4.4 contra +0.9, lectura +1.1 contra +1.3)
- 1973 N10: Carlos Babington (HUR, PG, OVR 78, 37 de titular en 37 PJ); Juan Antonio Gómez Voglino (ATL, PG, OVR 73, 49 de titular en 49 PJ) suma +2.9 (fórmula +4.1 contra +1.0, lectura +2.0 contra +2.2)
- 1974 MVP: Miguel Ángel Raimondo (IND, G, OVR 78, 35 de titular en 35 PJ) (Olimpia de Plata); Mario Alberto Kempes (ROS, SF, OVR 77, 34 de titular en 34 PJ) suma +3.8 (fórmula +4.1 contra +1.5, lectura +2.8 contra +1.6)
- 1974 DPOY: Miguel Ángel Raimondo (IND, G, OVR 78, 35 de titular en 35 PJ) (Olimpia de Plata); Andrés Orlando Rebottaro (NOB, GF, OVR 65, 43 de titular en 43 PJ) suma +2.0 (fórmula +3.4 contra +1.1, lectura +1.3 contra +1.6)
- 1974 MID: Miguel Ángel Raimondo (IND, G, OVR 78, 35 de titular en 35 PJ) (Olimpia de Plata); Gerónimo Saccardi (FCO, G, OVR 65, 41 de titular en 41 PJ) suma +1.9 (fórmula +3.8 contra +1.8, lectura +1.6 contra +1.7)
- 1974 ROY: Daniel Alberto Passarella (RIV, PF, OVR 72, 20 de titular en 22 PJ); Oscar Rogelio Quiroga (TAL, C, OVR 62, 25 de titular en 25 PJ) suma +2.0 (fórmula +2.9 contra +1.1, lectura +2.3 contra +2.1)
- 1975 MID: Juan José López (RIV, SG, OVR 70, 53 de titular en 53 PJ); Miguel Ángel Brindisi (HUR, SG, OVR 76, 48 de titular en 48 PJ) suma +4.4 (fórmula +4.0 contra -0.3, lectura +1.9 contra +1.9)
- 1975 MIP: José Luis Saldaño (COL, SF, OVR 67, 31 de titular en 33 PJ); Sergio Apolo Robles (NOB, SF, OVR 67, 29 de titular en 30 PJ) suma +6.0 (fórmula +2.6 contra -3.6, lectura +1.8 contra +2.0)
- 1976 STR: José Luis Saldaño (COL, F, OVR 66, 25 de titular en 26 PJ); Daniel Astegiano (IND, F, OVR 65, 42 de titular en 42 PJ) suma +1.7 (fórmula +2.5 contra +0.9, lectura +1.7 contra +1.6)
- 1976 WNG: René Houseman (HUR, SF, OVR 77, 35 de titular en 35 PJ); Daniel Bertoni (IND, SF, OVR 78, 42 de titular en 42 PJ) suma +1.5 (fórmula +2.3 contra +1.1, lectura +2.4 contra +2.1)
- 1976 MID: Américo Gallego (NOB, G, OVR 73, 43 de titular en 44 PJ); Carlos Alberto Leone (HUR, G, OVR 66, 46 de titular en 46 PJ) suma +2.1 (fórmula +2.6 contra +0.9, lectura +2.0 contra +1.6)
- 1976 FB: Jorge Carrascosa (HUR, GF, OVR 69, 35 de titular en 35 PJ); Andrés Orlando Rebottaro (NOB, GF, OVR 66, 48 de titular en 48 PJ) suma +2.1 (fórmula +2.3 contra -0.5, lectura +1.2 contra +1.8)
- 1977 MVP: Ubaldo Fillol (RIV, C, OVR 80, 56 de titular en 56 PJ) (Olimpia de Plata); René Houseman (HUR, SF, OVR 73, 44 de titular en 44 PJ) suma +2.5 (fórmula +4.1 contra +1.1, lectura +1.7 contra +2.2)
- 1977 FB: José Jorge González (ROS, GF, OVR 66, 55 de titular en 55 PJ); Víctor Bottaniz (UNI, GF, OVR 66, 53 de titular en 53 PJ) suma +2.2 (fórmula +4.9 contra +1.6, lectura +0.7 contra +1.7)
- 1978 FB: Víctor Bottaniz (UNI, GF, OVR 67, 40 de titular en 40 PJ); Jorge Alberto García (ROS, GF, OVR 64, 51 de titular en 51 PJ) suma +1.6 (fórmula +3.5 contra +1.0, lectura +1.1 contra +2.0)
- 1979 DPOY: Daniel Alberto Passarella (RIV, PF, OVR 82, 28 de titular en 28 PJ); Ricardo Fertonani (COL, GF, OVR 64, 32 de titular en 32 PJ) suma +1.6 (fórmula +3.3 contra +0.1, lectura +1.0 contra +2.6)
- 1979 FB: Eduardo Saporiti (RIV, GF, OVR 68, 28 de titular en 28 PJ); Víctor Bottaniz (UNI, GF, OVR 65, 32 de titular en 32 PJ) suma +1.9 (fórmula +2.7 contra +0.2, lectura +1.4 contra +2.0)
- 1980 STR: Ramón Díaz (RIV, F, OVR 67, 25 de titular en 40 PJ); Humberto Rafael Bravo (TAL, F, OVR 65, 42 de titular en 47 PJ) suma +1.9 (fórmula +3.8 contra +1.4, lectura +1.6 contra +2.0)
- 1980 MID: Juan José López (RIV, SG, OVR 71, 38 de titular en 39 PJ); Jorge Ribolzi (BOC, G, OVR 64, 36 de titular en 36 PJ) suma +2.7 (fórmula +3.6 contra +0.0, lectura +0.9 contra +1.7)
- 1980 FB: Alberto Tarantini (RIV, GF, OVR 67, 36 de titular en 36 PJ); Hugo Ismael López (UNI, GF, OVR 65, 48 de titular en 48 PJ) suma +2.1 (fórmula +2.1 contra -0.6, lectura +1.2 contra +1.8)
- 1981 DPOY: Daniel Alberto Passarella (RIV, PF, OVR 80, 36 de titular en 36 PJ); Gerónimo Saccardi (FCO, G, OVR 69, 46 de titular en 46 PJ) suma +2.5 (fórmula +2.4 contra -0.0, lectura +2.2 contra +2.1)
- 1981 CB: Daniel Alberto Passarella (RIV, PF, OVR 80, 36 de titular en 36 PJ); Edgardo Bauza (ROS, PF, OVR 69, 41 de titular en 41 PJ) suma +1.7 (fórmula +4.0 contra +1.1, lectura +0.8 contra +2.0)
- 1982 MVP: Hugo Orlando Gatti (BOC, C, OVR 78, 50 de titular en 50 PJ) (Olimpia de Plata); Roberto Gasparini (CAR, PG, OVR 74, 51 de titular en 51 PJ) suma +3.5 (fórmula +4.1 contra +1.1, lectura +2.0 contra +1.4)
- 1982 DPOY: Hugo Orlando Gatti (BOC, C, OVR 78, 50 de titular en 50 PJ) (Olimpia de Plata); José Luis Brown (EST, FC, OVR 69, 48 de titular en 48 PJ) suma +3.8 (fórmula +3.0 contra +0.0, lectura +2.4 contra +1.5)
- 1983 MID: Claudio Marangoni (IND, G, OVR 69, 47 de titular en 47 PJ); Rubén Darío Insúa (SLO, G, OVR 67, 45 de titular en 45 PJ) suma +2.0 (fórmula +3.7 contra +1.5, lectura +1.6 contra +1.9)
- 1983 FB: Néstor Clausen (IND, GF, OVR 67, 30 de titular en 33 PJ); Oscar Agonil (FCO, GF, OVR 66, 44 de titular en 45 PJ) suma +2.8 (fórmula +2.4 contra -0.2, lectura +1.7 contra +1.5)
- 1983 MIP: Oscar Agonil (FCO, GF, OVR 66, 44 de titular en 45 PJ); José Daniel Ponce (EST, SG, OVR 68, 30 de titular en 30 PJ) suma +1.8 (fórmula +3.4 contra +1.5, lectura +2.2 contra +2.4)
- 1984 MVP: Alberto Márcico (FCO, F, OVR 76, 37 de titular en 39 PJ) (Olimpia de Plata); Enzo Francescoli (RIV, SG, OVR 77, 39 de titular en 41 PJ) suma +2.0 (fórmula +4.4 contra +2.8, lectura +2.4 contra +2.0)
- 1984 WNG: José Antonio Castro (ARG, SF, OVR 71, 37 de titular en 39 PJ); Claudio Morresi (HUR, SF, OVR 68, 42 de titular en 42 PJ) suma +2.0 (fórmula +3.8 contra +1.7, lectura +1.5 contra +1.6)
- 1984 FB: Oscar Garré (FCO, GF, OVR 68, 31 de titular en 32 PJ); Lucio Román del Mul (CAR, GF, OVR 64, 42 de titular en 42 PJ) suma +1.7 (fórmula +3.0 contra +0.7, lectura +1.1 contra +1.8)
- 1984 SUB: Juan José López (ARG, PG, OVR 59, 10 de titular en 26 PJ); Juan Antonio Crespin (SLO, SF, OVR 47, 10 de titular en 26 PJ) suma +4.2 (fórmula +2.1 contra -2.3, lectura +1.2 contra +1.5)
- 1985 MVP: Sergio Batista (ARG, G, OVR 77, 6 de titular en 6 PJ); Claudio Morresi (HUR, SG, OVR 70, 9 de titular en 9 PJ) suma +4.0 (fórmula +4.6 contra -0.7, lectura +1.2 contra +2.5)
- 1985 DPOY: Sergio Batista (ARG, G, OVR 77, 6 de titular en 6 PJ); Fabián Basualdo (NOB, GF, OVR 66, 10 de titular en 10 PJ) suma +2.4 (fórmula +1.8 contra -1.6, lectura +1.4 contra +2.4)
- 1985 MID: Sergio Batista (ARG, G, OVR 77, 6 de titular en 6 PJ); Claudio Morresi (HUR, SG, OVR 70, 9 de titular en 9 PJ) suma +3.6 (fórmula +4.6 contra -0.3, lectura +1.2 contra +2.4)
- 1986 Golden Glove: Nery Pumpido (RIV, C, OVR 74, 27 de titular en 27 PJ); Norberto Scoponi (NOB, C, OVR 71, 36 de titular en 36 PJ) suma +2.2 (fórmula +1.3 contra -1.1, lectura +1.6 contra +1.9)
- 1988 DPOY: Jorge Pautasso (NOB, PF, OVR 70, 36 de titular en 36 PJ); Jorge Theiler (NOB, FC, OVR 70, 38 de titular en 38 PJ) suma +1.5 (fórmula +0.5 contra -0.9, lectura +2.6 contra +2.5)
- 1988 WNG: Rubén Paz (RAC, SF, OVR 82, 21 de titular en 22 PJ); José Luis Rodríguez (CDE, SF, OVR 76, 34 de titular en 34 PJ) suma +1.7 (fórmula +2.2 contra +0.4, lectura +2.1 contra +2.2)
- 1989 DPOY: Juan Simón (BOC, FC, OVR 73, 35 de titular en 35 PJ); Luis Alberto Correa (CDE, G, OVR 64, 37 de titular en 37 PJ) suma +1.6 (fórmula +2.2 contra +0.1, lectura +1.4 contra +1.9)
- 1992 DPOY: Oscar Ruggeri (VEL, PF, OVR 80, 34 de titular en 34 PJ); Ariel Gustavo Orellano (PLA, PF, OVR 66, 37 de titular en 37 PJ) suma +1.8 (fórmula +2.2 contra -0.5, lectura +1.1 contra +2.0)
- 1992 MID: José María Bianco (GIM, G, OVR 70, 35 de titular en 35 PJ); Raúl Cascini (PLA, G, OVR 67, 37 de titular en 37 PJ) suma +1.8 (fórmula +2.7 contra +0.9, lectura +1.6 contra +1.5)
- 1993 MVP: Ramón Ismael Medina Bello (RIV, F, OVR 72, 36 de titular en 37 PJ); Roberto Monserrat (BEL, SG, OVR 69, 28 de titular en 38 PJ) suma +1.5 (fórmula +3.1 contra +1.5, lectura +2.3 contra +2.3)
- 1993 DPOY: Carlos Navarro Montoya (BOC, C, OVR 74, 38 de titular en 38 PJ); Roberto Ayala (FCO, FC, OVR 67, 35 de titular en 36 PJ) suma +2.0 (fórmula +3.0 contra +0.0, lectura +1.2 contra +2.2)
- 1994 MVP: Carlos Navarro Montoya (BOC, C, OVR 75, 37 de titular en 37 PJ); Manteca Martínez (BOC, F, OVR 71, 33 de titular en 35 PJ) suma +2.8 (fórmula +4.5 contra +1.1, lectura +2.3 contra +2.9)
- 1994 WNG: Ariel Arnaldo Ortega (RIV, SF, OVR 70, 26 de titular en 29 PJ); Claudio Spontón (PLA, SF, OVR 66, 28 de titular en 31 PJ) suma +1.8 (fórmula +1.8 contra -0.9, lectura +0.6 contra +1.4)
- 1994 ROY: Javier Zanetti (BAN, SG, OVR 72, 36 de titular en 37 PJ); Hernán Crespo (RIV, F, OVR 67, 21 de titular en 25 PJ) suma +2.1 (fórmula +2.8 contra +0.9, lectura +2.3 contra +2.0)
- 1995 MID: Omar Arnaldo Palma (ROS, SG, OVR 71, 31 de titular en 33 PJ); Rodolfo Ramón García (LAN, SG, OVR 66, 33 de titular en 35 PJ) suma +2.4 (fórmula +4.5 contra +1.3, lectura +1.1 contra +1.9)
- 1996 MVP: José Luis Félix Chilavert (VEL, C, OVR 78, 34 de titular en 34 PJ); Ariel López (LAN, F, OVR 69, 36 de titular en 37 PJ) suma +1.7 (fórmula +3.9 contra +1.1, lectura +2.1 contra +3.1)
- 1996 STR: Turu Flores (VEL, F, OVR 75, 31 de titular en 33 PJ); Ariel López (LAN, F, OVR 69, 36 de titular en 37 PJ) suma +3.0 (fórmula +3.9 contra +0.8, lectura +2.1 contra +2.3)
- 1996 WNG: Ariel Arnaldo Ortega (RIV, SF, OVR 74, 19 de titular en 23 PJ); Claudio López (RAC, SF, OVR 71, 33 de titular en 35 PJ) suma +2.8 (fórmula +2.2 contra -0.2, lectura +1.2 contra +0.7)
- 1996 N10: Diego Maradona (BOC, PG, OVR 76, 20 de titular en 24 PJ); Rubén Oscar Capria (RAC, PG, OVR 71, 36 de titular en 37 PJ) suma +2.1 (fórmula +3.0 contra +0.7, lectura +1.3 contra +1.4)
- 1997 WNG: Ariel Arnaldo Ortega (RIV, SF, OVR 69, 12 de titular en 16 PJ); Guillermo Barros Schelotto (GIM, SF, OVR 68, 31 de titular en 33 PJ) suma +2.0 (fórmula +1.8 contra -0.4, lectura +0.8 contra +1.0)
- 1997 MID: Daniel Cravero (LAN, G, OVR 71, 32 de titular en 34 PJ); Roberto Monserrat (RIV, SG, OVR 68, 31 de titular en 34 PJ) suma +2.1 (fórmula +3.6 contra +1.9, lectura +2.4 contra +2.0)
- 1997 FB: Hugo Ibarra (COL, GF, OVR 65, 33 de titular en 35 PJ); Rodolfo Gustavo Aquino (COL, GF, OVR 62, 33 de titular en 35 PJ) suma +2.5 (fórmula +3.8 contra +0.9, lectura +0.8 contra +1.2)
- 1998 DPOY: José Luis Félix Chilavert (VEL, C, OVR 74, 35 de titular en 35 PJ); Juan José Serrizuela (LAN, GF, OVR 67, 33 de titular en 33 PJ) suma +1.9 (fórmula +2.8 contra +0.0, lectura +1.1 contra +2.0)
- 1998 MID: Leonardo Astrada (RIV, G, OVR 70, 20 de titular en 21 PJ); Liber Ernesto Vespa (ARG, SG, OVR 67, 29 de titular en 33 PJ) suma +3.2 (fórmula +3.3 contra -0.1, lectura +1.6 contra +1.8)
- 1998 FB: Hernán Díaz (RIV, GF, OVR 68, 27 de titular en 27 PJ); Juan José Serrizuela (LAN, GF, OVR 67, 33 de titular en 33 PJ) suma +3.9 (fórmula +4.5 contra +0.1, lectura +1.2 contra +1.8)
- 1998 SUB: Federico Hernán Domínguez (VEL, GF, OVR 54, 8 de titular en 22 PJ); Diego Mateo (NOB, SG, OVR 48, 7 de titular en 19 PJ) suma +1.5 (fórmula +3.1 contra -0.1, lectura +0.6 contra +2.2)
