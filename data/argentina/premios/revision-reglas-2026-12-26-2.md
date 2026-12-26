# Premios 1931-1998: tus decisiones, la regla de los cuatro clubes y los equipos ideales de El Gráfico (26/12/2026, segunda vuelta)

Sobre la revisión del 26/12 (`revision-reglas-2026-12-26.md`). Lo que pediste:

- "Acepto todos los cambios entre 1932 y 1989... Los únicos cambios 1932-1989 que no acepto son: 1. STR 1981 2. MID 1984 3. SUB 1986 4. N10 1989": vuelven a la v3.11.0 y quedan fijos (`premios/decisiones-usuario.json`).
- "En 1931 es imposible establecer con claridad la cuestión de los rookies": el ROY y el All-Rookie de 1931, como en la v3.11.0 (Masantonio; Fassora, Masantonio, Sciarra, Pacheco y Sastre), fijos; sus candidatos son esos cinco.
- "El guante de 1992 de Luis Islas es producto del Olimpia de plata": fijo (`premios/reconocidos.json`).
- "Para el TOTS-D y TOTS-M... deben haber jugadores de cuatro equipos diferentes en el quinteto": en todos los años. Si un quinteto tenía dos clubes con dos, sale el que menos se pierde (el más bajo de esos clubes, por el mejor de la línea de otro club); los que tienen premio no salen.
- "Una revisión un poco más ardua del tema de los Equipos Ideales de El Gráfico según sus puntajes promedio" (1990-1998): los tres quintetos se rehicieron con el promedio de El Gráfico de la temporada (abajo, cómo).
- Gustavo Bartelt y Nolberto Solano, con su nombre (`historicos/nombres.json`). Los otros de un solo nombre, en `historicos/un-solo-nombre-2026-12-26.md`.

Al hacerlo encontré que en los reconocimientos me faltaba Batistuta (TOTS-A 1991, tu lista del 21/12): ya está. Y el MID 1997 de Astrada no se estaba respetando (lo pisaba el DPOY, Cravero): ahora queda Astrada y, como el DPOY tiene que ser el mejor de su puesto, el DPOY 1997 pasa a Astrada.

**Cómo se eligieron los equipos ideales de 1990-1998.** Primero los que tienen premio o un reconocimiento de afuera (como siempre). Después, los mejores promedios de El Gráfico de la línea, con puntaje en el 60 % de los partidos de su club o más (lo que usa El Gráfico en sus equipos ideales: 12 de 19) y la mitad de los partidos del año; en 1996-97 las fichas no traen promedio y se usa la lista "Mejores por puesto (temporada)" de la revista (los 5 mejores de cada puesto). Con el tope por club y los cuatro clubes del TOTS-D y el TOTS-M. La línea es la del puesto de ese año en el archivo (defensores; volantes y enganches; extremos y delanteros).

Vueltas hasta 0 cambios: 81, 3, 0 y 0 (la cuarta confirmó que la medida y los candidatos quedan iguales).

## Cuántos cambiaron contra la revisión del 26/12: 76 premios-año

TOTS-D 33, TOTS-M 20, TOTS-A 9, ROY 3, All-Rookie 3, MID 2, STR 1, SUB 1, N10 1, Guante 1, CB 1, DPOY 1

## Cambios, por temporada

### 1931

- **ROY**: Antonio Alberino (BOC) → Herminio Masantonio (HUR)
  - tu decisión (premios/decisiones-usuario.json)
- **TOTS-D**: sale Félix Pacheco (SLO); entra Ernesto Cichino (CHA)
  - sale Félix Pacheco, entra Ernesto Cichino (CHA, PF, OVR 68, 34 de titular en 34 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de SLO, 2 de BOC; sale el que menos se pierde
- **TOTS-M**: sale Francisco Corsetti (SLO); entra Bartolomé Brizuela (CHA)
  - sale Francisco Corsetti, entra Bartolomé Brizuela (CHA, G, OVR 66, 30 de titular en 30 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de SLO; sale el que menos se pierde
- **All-Rookie**: sale Antonio Alberino (BOC); entra Antonio Sastre (IND)
  - tu decisión (premios/decisiones-usuario.json)

### 1935

- **TOTS-D**: sale Luis Manuel Fazio (IND); entra Arturo Scarcella (RAC)
  - sale Luis Manuel Fazio, entra Arturo Scarcella (RAC, PF, OVR 63, 29 de titular en 29 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de BOC, 2 de IND; sale el que menos se pierde
- **TOTS-M**: sale Juan Carlos Corazzo (IND); entra Miguel Ángel Garavano (FCO)
  - sale Juan Carlos Corazzo, entra Miguel Ángel Garavano (FCO, G, OVR 64, 32 de titular en 32 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de BOC, 2 de IND; sale el que menos se pierde

### 1936

- **TOTS-M**: sale Ismael Arrese (SLO); entra Victorio Spinetto (VEL)
  - sale Ismael Arrese, entra Victorio Spinetto (VEL, G, OVR 68, 32 de titular en 32 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de SLO, 2 de RIV; sale el que menos se pierde

### 1937

- **TOTS-D**: sale Alberto Cuello (RIV); entra Lorenzo Gilli (SLO)
  - sale Alberto Cuello, entra Lorenzo Gilli (SLO, PF, OVR 67, 34 de titular en 34 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de IND; sale el que menos se pierde

### 1938

- **TOTS-D**: sale Alberto Cuello (RIV); entra Eusebio Oscar Montañes (GIM)
  - sale Alberto Cuello, entra Eusebio Oscar Montañes (GIM, FC, OVR 66, 31 de titular en 31 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de IND, 2 de RIV; sale el que menos se pierde
- **TOTS-M**: sale Aarón Wergifker (RIV); entra Antonio José del Felice (ATL)
  - sale Aarón Wergifker, entra Antonio José del Felice (ATL, G, OVR 61, 30 de titular en 30 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de IND, 2 de RIV; sale el que menos se pierde

### 1939

- **TOTS-M**: sale Jorge Titonell (HUR); entra Victorio Spinetto (VEL)
  - sale Jorge Titonell, entra Victorio Spinetto (VEL, G, OVR 60, 24 de titular en 24 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de HUR, 2 de IND; sale el que menos se pierde

### 1940

- **TOTS-M**: sale Celestino Martínez (IND); entra Ángel Perucca (NOB)
  - sale Celestino Martínez, entra Ángel Perucca (NOB, G, OVR 75, 33 de titular en 33 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de BOC, 2 de IND; sale el que menos se pierde

### 1943

- **TOTS-D**: sale Víctor Valussi (BOC); entra José Salomón (RAC)
  - sale Víctor Valussi, entra José Salomón (RAC, FC, OVR 74, 30 de titular en 30 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de BOC; sale el que menos se pierde
- **TOTS-M**: sale Bruno Rodolfi (RIV); entra Norberto José Toledo (PLA)
  - sale Bruno Rodolfi, entra Norberto José Toledo (PLA, G, OVR 63, 28 de titular en 28 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de BOC, 2 de RIV; sale el que menos se pierde

### 1946

- **TOTS-D**: sale José Marante (BOC); entra Juan Carlos Sobrero (NOB)
  - sale José Marante, entra Juan Carlos Sobrero (NOB, PF, OVR 63, 30 de titular en 30 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de BOC; sale el que menos se pierde
- **TOTS-M**: sale Norberto Yácono (RIV); entra León Strembel (RAC)
  - sale Norberto Yácono, entra León Strembel (RAC, G, OVR 66, 30 de titular en 30 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de BOC, 2 de RIV; sale el que menos se pierde

### 1948

- **TOTS-M**: sale Alberto Bouché (EST); entra Ubiré Durán (HUR)
  - sale Alberto Bouché, entra Ubiré Durán (HUR, G, OVR 59, 25 de titular en 25 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de EST, 2 de RAC; sale el que menos se pierde

### 1950

- **TOTS-D**: sale José García Pérez (RAC); entra Juan Manuel Filgueiras (HUR)
  - sale José García Pérez, entra Juan Manuel Filgueiras (HUR, PF, OVR 63, 30 de titular en 30 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RAC, 2 de BOC; sale el que menos se pierde

### 1951

- **TOTS-D**: sale Osvaldo Ferretti (BAN); entra Salvador Calvente (LAN)
  - sale Osvaldo Ferretti, entra Salvador Calvente (LAN, FC, OVR 61, 29 de titular en 29 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RAC, 2 de BAN; sale el que menos se pierde

### 1953

- **TOTS-M**: sale Pascasio Sola (RIV); entra José Miguel Minni (ROS)
  - sale Pascasio Sola, entra José Miguel Minni (ROS, G, OVR 57, 29 de titular en 29 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de VEL; sale el que menos se pierde

### 1954

- **TOTS-D**: sale Héctor Raúl Otero (BOC); entra Pedro Dellacha (RAC)
  - sale Héctor Raúl Otero, entra Pedro Dellacha (RAC, FC, OVR 73, 29 de titular en 29 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de BOC, 2 de IND; sale el que menos se pierde

### 1956

- **TOTS-M**: sale Nicolás Daponte (LAN); entra José Varacka (IND)
  - sale Nicolás Daponte, entra José Varacka (IND, G, OVR 64, 29 de titular en 29 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de LAN, 2 de RIV; sale el que menos se pierde

### 1958

- **TOTS-D**: sale Pedro Dellacha (RAC); entra Luis Raúl Cardoso (BOC)
  - sale Pedro Dellacha, entra Luis Raúl Cardoso (BOC, FC, OVR 65, 29 de titular en 29 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de ATL, 2 de RAC; sale el que menos se pierde

### 1960

- **TOTS-D**: sale Tomás Rolan (IND); entra Ángel Allegri (VEL)
  - sale Tomás Rolan, entra Ángel Allegri (VEL, FC, OVR 66, 30 de titular en 30 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de IND; sale el que menos se pierde

### 1962

- **TOTS-D**: sale Jorge Maldonado (IND); entra Oscar Clariá (ATL)
  - sale Jorge Maldonado, entra Oscar Clariá (ATL, FC, OVR 68, 27 de titular en 27 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de BOC, 2 de IND; sale el que menos se pierde

### 1963

- **TOTS-D**: sale José Varacka (RIV); entra Oscar Clariá (ATL)
  - sale José Varacka, entra Oscar Clariá (ATL, FC, OVR 68, 26 de titular en 26 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de IND; sale el que menos se pierde

### 1968

- **TOTS-D**: sale Julio Meléndez (BOC); entra Armando Luis Mareque (COL)
  - sale Julio Meléndez, entra Armando Luis Mareque (COL, GF, OVR 62, 37 de titular en 37 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de SLO, 2 de BOC; sale el que menos se pierde

### 1970

- **TOTS-D**: sale Roberto Rogel (BOC); entra Daniel José Tagliani (BAN)
  - sale Roberto Rogel, entra Daniel José Tagliani (BAN, FC, OVR 65, 39 de titular en 39 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de CHA, 2 de BOC; sale el que menos se pierde

### 1971

- **TOTS-D**: sale Franco Frassoldatti (CHA); entra Héctor Carlos Pelaez (FCO)
  - sale Franco Frassoldatti, entra Héctor Carlos Pelaez (FCO, GF, OVR 63, 47 de titular en 47 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de IND, 2 de CHA; sale el que menos se pierde

### 1975

- **TOTS-D**: sale Rubén Pagnanini (EST); entra Horacio Miguel de Filippo (FCO)
  - sale Rubén Pagnanini, entra Horacio Miguel de Filippo (FCO, GF, OVR 65, 51 de titular en 51 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de EST; sale el que menos se pierde

### 1976

- **TOTS-D**: sale Roberto Perfumo (RIV); entra Horacio Antonio Milozzi (QUI)
  - sale Roberto Perfumo, entra Horacio Antonio Milozzi (QUI, FC, OVR 66, 49 de titular en 49 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de BOC; sale el que menos se pierde

### 1977

- **TOTS-D**: sale Hugo Villaverde (IND); entra Víctor Bottaniz (UNI)
  - sale Hugo Villaverde, entra Víctor Bottaniz (UNI, GF, OVR 66, 53 de titular en 53 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de IND, 2 de ROS; sale el que menos se pierde

### 1979

- **TOTS-M**: sale Carlos Ischia (VEL); entra Carlos Babington (HUR)
  - sale Carlos Ischia, entra Carlos Babington (HUR, PG, OVR 70, 24 de titular en 24 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de VEL, 2 de RIV; sale el que menos se pierde

### 1980

- **TOTS-D**: sale Osvaldo Cortés (PLA); entra Luis Adolfo Galván (TAL)
  - sale Osvaldo Cortés, entra Carlos Daniel Schamberger (SLO, GF, OVR 49, 19 de titular en 27 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de RIV, 2 de PLA; sale el que menos se pierde
  - sale Carlos Daniel Schamberger, entra Luis Adolfo Galván (TAL, FC, OVR 64, 48 de titular en 48 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +2.1 contra -0.2, lectura de los partidos +1.2 contra +0.1 (suma +3.4)

### 1981

- **STR**: Miguel Ángel Brindisi (BOC) → Carlos Bianchi (VEL)
  - tu decisión (premios/decisiones-usuario.json)
- **TOTS-A**: sale Raúl de la Cruz Chaparro (INS); entra Carlos Bianchi (VEL)
  - sale Raúl de la Cruz Chaparro, entra Carlos Bianchi (VEL, F, OVR 71, 33 de titular en 40 PJ) — entra Carlos Bianchi: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal

### 1982

- **TOTS-D**: sale Hugo Villaverde (IND); entra Omar Roberto Jorge (VEL)
  - sale Hugo Villaverde, entra Lorenzo Ovidio Ojeda (HUR, GF, OVR 56, 19 de titular en 26 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de EST, 2 de IND; sale el que menos se pierde
  - sale Lorenzo Ovidio Ojeda, entra Omar Roberto Jorge (VEL, PF, OVR 64, 46 de titular en 47 PJ) — le gana en las dos miradas al más bajo sin premio: fórmula del juego +1.9 contra -0.4, lectura de los partidos +1.1 contra +0.2 (suma +3.2)

### 1983

- **TOTS-D**: sale Hugo Villaverde (IND); entra Pablo de las Mercedes Cárdenas (UNI)
  - sale Hugo Villaverde, entra Pablo de las Mercedes Cárdenas (UNI, PF, OVR 65, 47 de titular en 47 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de FCO, 2 de IND; sale el que menos se pierde

### 1984

- **MID**: Enzo Francescoli (RIV) → Sergio Batista (ARG)
  - tu decisión (premios/decisiones-usuario.json)
- **TOTS-D**: sale José Luis Pavoni (ARG); entra Lucio Román del Mul (CAR)
  - sale José Luis Pavoni, entra Lucio Román del Mul (CAR, GF, OVR 64, 42 de titular en 42 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de FCO, 2 de ARG; sale el que menos se pierde

### 1986

- **SUB**: Norberto Alonso (RIV) → Néstor Gorosito (RIV)
  - tu decisión (premios/decisiones-usuario.json)

### 1989

- **N10**: Rubén Darío Insúa (IND) → Ricardo Bochini (IND)
  - tu decisión (premios/decisiones-usuario.json)
- **TOTS-D**: sale Guillermo Daniel Ríos (IND); entra César Javier Vega (MAN)
  - sale Guillermo Daniel Ríos, entra César Javier Vega (MAN, FC, OVR 63, 38 de titular en 38 PJ) — cuatro clubes distintos en el quinteto (tu regla del 26/12): tenía 2 de IND, 2 de CDE; sale el que menos se pierde
- **All-Rookie**: sale Antonio Humberto Vattimos (TAL); entra César Javier Vega (MAN)
  - sale Antonio Humberto Vattimos, entra César Javier Vega (MAN, FC, OVR 63, 38 de titular en 38 PJ) — César Javier Vega queda arriba de Antonio Humberto Vattimos en el orden del año (por sus premios o su equipo ideal)

### 1990

- **TOTS-D**: sale Osvaldo Inre Coloccini (VEL); entra Juan Amador Sánchez (PLA)
  - sale Osvaldo Inre Coloccini, entra Juan Amador Sánchez (PLA, FC, OVR 66, 31 de titular en 33 PJ) — entra Juan Amador Sánchez: promedio de El Gráfico 6.03 en 33 partidos calificados, 5.º de la línea; sale Osvaldo Inre Coloccini: promedio de El Gráfico 5.82 en 36 partidos calificados, 16.º de la línea
- **TOTS-M**: sale Diego Simeone (VEL); entra Darío Andrés Siviski (SLO)
  - sale Diego Simeone, entra Darío Andrés Siviski (SLO, SG, OVR 61, 20 de titular en 24 PJ) — entra Darío Andrés Siviski: promedio de El Gráfico 6.26 en 23 partidos calificados, 2.º de la línea; sale Diego Simeone: promedio de El Gráfico 5.96 en 32 partidos calificados, 11.º de la línea
- **TOTS-A**: sale Ariel Cozzoni (NOB); entra Juan Gilberto Funes (VEL)
  - sale Ariel Cozzoni, entra Juan Gilberto Funes (VEL, F, OVR 64, 21 de titular en 25 PJ) — entra Juan Gilberto Funes: promedio de El Gráfico 6.16 en 25 partidos calificados, 3.º de la línea; sale Ariel Cozzoni: promedio de El Gráfico 5.60 en 35 partidos calificados, 14.º de la línea

### 1991

- **TOTS-D**: sale Juan Simón (BOC); entra Héctor Cúper (HUR)
  - sale Juan Simón, entra Héctor Cúper (HUR, FC, OVR 67, 37 de titular en 38 PJ) — entra Héctor Cúper: promedio de El Gráfico 6.19 en 37 partidos calificados, 3.º de la línea; sale Juan Simón: promedio de El Gráfico 6.11 en 36 partidos calificados, 4.º de la línea
- **TOTS-M**: sale Gerardo Martino (NOB); entra Claudio Martín Cabrera (ARG)
  - sale Gerardo Martino, entra Claudio Martín Cabrera (ARG, SG, OVR 61, 20 de titular en 24 PJ) — entra Claudio Martín Cabrera: promedio de El Gráfico 6.29 en 24 partidos calificados, 2.º de la línea; sale Gerardo Martino: promedio de El Gráfico 6.26 en 23 partidos calificados, 3.º de la línea
- **TOTS-A**: sale Cristian Enrique Ruffini (NOB); entra Rolando Francisco Mannarino (GIM)
  - sale Cristian Enrique Ruffini, entra Rolando Francisco Mannarino (GIM, F, OVR 61, 30 de titular en 32 PJ) — entra Rolando Francisco Mannarino: promedio de El Gráfico 6.09 en 32 partidos calificados, 1.º de la línea; sale Cristian Enrique Ruffini: promedio de El Gráfico 6.00 en 27 partidos calificados, 3.º de la línea

### 1992

- **Guante**: Carlos Navarro Montoya (BOC) → Luis Islas (IND)
- **ROY**: Hugo Romeo Guerra (GIM) → Osvaldo Javier Sodero (BEL)
  - Hugo Romeo Guerra (GIM, F, OVR 70, 37 de titular en 37 PJ) → Osvaldo Javier Sodero (BEL, C, OVR 65, 38 de titular en 38 PJ) — Ariel Arnaldo Ortega es debutante y queda arriba del ROY (TOTS-A, WNG)
- **TOTS-D**: sale Juan Simón (BOC); entra Alejandro Victor Giuntini (BOC)
  - sale Juan Simón, entra Alejandro Victor Giuntini (BOC, PF, OVR 65, 27 de titular en 29 PJ) — entra Alejandro Victor Giuntini: promedio de El Gráfico 6.29 en 28 partidos calificados, 1.º de la línea; sale Juan Simón: promedio de El Gráfico 5.92 en 36 partidos calificados, 10.º de la línea
- **TOTS-M**: sale Rubén Paz (RAC), Alejandro Mancuso (VEL), Sergio Berti (RIV); entra Mariano Dalla Libera (PLA), Luis Alberto Carranza (RAC), Daniel Guillermo Enrique Primo (BEL)
  - sale Rubén Paz, entra Mariano Dalla Libera (PLA, PG, OVR 66, 28 de titular en 28 PJ) — entra Mariano Dalla Libera: promedio de El Gráfico 6.21 en 28 partidos calificados, 1.º de la línea; sale Rubén Paz: promedio de El Gráfico 5.61 en 31 partidos calificados, 25.º de la línea
  - sale Alejandro Mancuso, entra Luis Alberto Carranza (RAC, SG, OVR 67, 34 de titular en 36 PJ) — entra Luis Alberto Carranza: promedio de El Gráfico 6.06 en 36 partidos calificados, 2.º de la línea; sale Alejandro Mancuso: promedio de El Gráfico 5.74 en 34 partidos calificados, 17.º de la línea
  - sale Sergio Berti, entra Daniel Guillermo Enrique Primo (BEL, G, OVR 67, 31 de titular en 33 PJ) — entra Daniel Guillermo Enrique Primo: promedio de El Gráfico 6.00 en 31 partidos calificados, 3.º de la línea; sale Sergio Berti: promedio de El Gráfico 5.71 en 24 partidos calificados, 20.º de la línea
- **TOTS-A**: sale Esteban Fernando González (VEL), Hugo Romeo Guerra (GIM); entra Darío Scotto (PLA), José Luis Rodríguez (CDE)
  - sale Esteban Fernando González, entra Darío Scotto (PLA, F, OVR 69, 32 de titular en 32 PJ) — entra Darío Scotto: promedio de El Gráfico 6.00 en 32 partidos calificados, 2.º de la línea; sale Esteban Fernando González: promedio de El Gráfico 5.83 en 30 partidos calificados, 5.º de la línea
  - sale Hugo Romeo Guerra, entra José Luis Rodríguez (CDE, F, OVR 65, 26 de titular en 27 PJ) — entra José Luis Rodríguez: promedio de El Gráfico 5.88 en 26 partidos calificados, 3.º de la línea; sale Hugo Romeo Guerra: promedio de El Gráfico 5.87 en 37 partidos calificados, 4.º de la línea
- **All-Rookie**: sale Roberto Cabañas (BOC); entra Osvaldo Javier Sodero (BEL)
  - sale Ariel Arnaldo Ortega, entra Osvaldo Javier Sodero (BEL, C, OVR 65, 38 de titular en 38 PJ) — entra el ROY
  - sale Roberto Cabañas, entra Ariel Arnaldo Ortega (RIV, SF, OVR 64, 6 de titular en 14 PJ) — Ariel Arnaldo Ortega queda arriba de Roberto Cabañas en el orden del año (por sus premios o su equipo ideal)

### 1993

- **TOTS-D**: sale Pedro Barrios (MAN), Jorge Borelli (RAC); entra Carlos Mac Allister (BOC), Sergio Zanetti (CDE)
  - sale Pedro Barrios, entra Carlos Mac Allister (BOC, GF, OVR 67, 35 de titular en 36 PJ) — entra Carlos Mac Allister: promedio de El Gráfico 5.80 en 36 partidos calificados, 4.º de la línea; sale Pedro Barrios: promedio de El Gráfico 5.76 en 38 partidos calificados, 7.º de la línea
  - sale Jorge Borelli, entra Sergio Zanetti (CDE, GF, OVR 67, 36 de titular en 37 PJ) — entra Sergio Zanetti: promedio de El Gráfico 5.79 en 37 partidos calificados, 5.º de la línea; sale Jorge Borelli: promedio de El Gráfico 5.69 en 29 partidos calificados, 11.º de la línea
- **TOTS-M**: sale Roberto Monserrat (BEL); entra Mariano Dalla Libera (HUR)
  - sale Roberto Monserrat, entra Mariano Dalla Libera (HUR, PG, OVR 67, 25 de titular en 28 PJ) — entra Mariano Dalla Libera: promedio de El Gráfico 6.35 en 28 partidos calificados, 2.º de la línea; sale Roberto Monserrat: promedio de El Gráfico 6.18 en 38 partidos calificados, 5.º de la línea
- **TOTS-A**: sale Manteca Martínez (BOC), Esteban Fernando González (VEL); entra Claudio García (RAC), José Luis Rodríguez (ROS)
  - sale Manteca Martínez, entra Claudio García (RAC, F, OVR 64, 30 de titular en 32 PJ) — entra Claudio García: promedio de El Gráfico 6.31 en 32 partidos calificados, 1.º de la línea; sale Manteca Martínez: promedio de El Gráfico 5.97 en 33 partidos calificados, 4.º de la línea
  - sale Esteban Fernando González, entra José Luis Rodríguez (ROS, F, OVR 65, 31 de titular en 33 PJ) — entra José Luis Rodríguez: promedio de El Gráfico 6.09 en 32 partidos calificados, 2.º de la línea; sale Esteban Fernando González: promedio de El Gráfico 5.65 en 20 partidos calificados, sin puntaje en el 60 % de los partidos de su club

### 1994

- **ROY**: Javier Zanetti (BAN) → Hernán Crespo (RIV)
  - Javier Zanetti (BAN, SG, OVR 72, 36 de titular en 37 PJ) → Hernán Crespo (RIV, F, OVR 67, 21 de titular en 25 PJ) — Jorge Rubén Jiménez es debutante y queda arriba del ROY (TOTS-M)
- **CB**: Néstor Fabbri (LAN) → Pablo Rotchen (IND)
  - Néstor Fabbri (LAN, PF, OVR 72, 27 de titular en 30 PJ) → Pablo Rotchen (IND, FC, OVR 71, 32 de titular en 34 PJ) — le gana en las dos miradas: fórmula del juego +0.8 contra +0.2, lectura de los partidos +2.7 contra +2.0 (desvíos dentro de los candidatos; suma +1.3)
- **TOTS-D**: sale Pedro Barrios (HUR); entra Jorge Borelli (RAC)
  - sale Pedro Barrios, entra Jorge Borelli (RAC, FC, OVR 64, 19 de titular en 23 PJ) — entra Jorge Borelli: promedio de El Gráfico 5.82 en 23 partidos calificados, 4.º de la línea; sale Pedro Barrios: promedio de El Gráfico 5.79 en 34 partidos calificados, 5.º de la línea
- **TOTS-M**: sale Javier Zanetti (BAN); entra Jorge Rubén Jiménez (BAN)
  - sale Javier Zanetti, entra Jorge Rubén Jiménez (BAN, SG, OVR 66, 26 de titular en 29 PJ) — entra Jorge Rubén Jiménez: promedio de El Gráfico 6.13 en 29 partidos calificados, 4.º de la línea; sale Javier Zanetti: promedio de El Gráfico 6.02 en 37 partidos calificados, 8.º de la línea
- **TOTS-A**: sale Marcelo Delgado (ROS); entra Luis Alberto Carranza (BOC)
  - sale Marcelo Delgado, entra Luis Alberto Carranza (BOC, F, OVR 62, 25 de titular en 28 PJ) — entra Luis Alberto Carranza: promedio de El Gráfico 6.08 en 25 partidos calificados, 1.º de la línea; sale Marcelo Delgado: promedio de El Gráfico 5.80 en 35 partidos calificados, 7.º de la línea

### 1995

- **TOTS-D**: sale Pedro Barrios (HUR); entra Juan Andrés Gómez (ARG)
  - sale Pedro Barrios, entra Juan Andrés Gómez (ARG, PF, OVR 64, 33 de titular en 35 PJ) — entra Juan Andrés Gómez: promedio de El Gráfico 6.03 en 34 partidos calificados, 3.º de la línea; sale Pedro Barrios: promedio de El Gráfico 5.88 en 32 partidos calificados, 7.º de la línea
- **TOTS-M**: sale Fernando Galetto (SLO), Paulo Silas (SLO), Gustavo Barros Schelotto (GIM); entra Javier Zanetti (BAN), Guido Alvarenga (MAN), Hugo Norberto Castillo (CDE)
  - sale Fernando Galetto, entra Javier Zanetti (BAN, SG, OVR 68, 26 de titular en 29 PJ) — entra Javier Zanetti: promedio de El Gráfico 6.11 en 27 partidos calificados, 2.º de la línea; sale Fernando Galetto: promedio de El Gráfico 5.95 en 36 partidos calificados, 6.º de la línea
  - sale Paulo Silas, entra Guido Alvarenga (MAN, PG, OVR 65, 31 de titular en 33 PJ) — entra Guido Alvarenga: promedio de El Gráfico 6.03 en 33 partidos calificados, 4.º de la línea; sale Paulo Silas: promedio de El Gráfico 5.91 en 35 partidos calificados, 7.º de la línea
  - sale Gustavo Barros Schelotto, entra Hugo Norberto Castillo (CDE, PG, OVR 63, 25 de titular en 28 PJ) — entra Hugo Norberto Castillo: promedio de El Gráfico 5.96 en 28 partidos calificados, 5.º de la línea; sale Gustavo Barros Schelotto: promedio de El Gráfico 5.91 en 34 partidos calificados, 8.º de la línea
- **TOTS-A**: sale Claudio Biaggio (SLO); entra Silvio René Carrario (TAL)
  - sale Claudio Biaggio, entra Silvio René Carrario (TAL, F, OVR 62, 27 de titular en 30 PJ) — entra Silvio René Carrario: promedio de El Gráfico 6.00 en 29 partidos calificados, 3.º de la línea; sale Claudio Biaggio: promedio de El Gráfico 5.27 en 33 partidos calificados, 26.º de la línea

### 1996

- **TOTS-D**: sale Mauricio Pellegrino (VEL), Carlos Mac Allister (BOC); entra Roberto Trotta (VEL), Horacio Ameli (COL)
  - sale Mauricio Pellegrino, entra Roberto Trotta (VEL, FC, OVR 68, 21 de titular en 25 PJ) — entra Roberto Trotta: promedio de El Gráfico 5.96 en 25 partidos calificados, 2.º de la línea; sale Mauricio Pellegrino: promedio de El Gráfico 5.93 en 32 partidos calificados, 3.º de la línea
  - sale Carlos Mac Allister, entra Horacio Ameli (COL, FC, OVR 65, 28 de titular en 31 PJ) — entra Horacio Ameli: promedio de El Gráfico 5.93 en 31 partidos calificados, 4.º de la línea; sale Carlos Mac Allister: promedio de El Gráfico 5.88 en 34 partidos calificados, 5.º de la línea
- **TOTS-M**: sale Rubén Oscar Capria (RAC); entra Mariano Dalla Libera (PLA)
  - sale Rubén Oscar Capria, entra Mariano Dalla Libera (PLA, PG, OVR 64, 22 de titular en 26 PJ) — entra Mariano Dalla Libera: promedio de El Gráfico 6.15 en 26 partidos calificados, 2.º de la línea; sale Rubén Oscar Capria: promedio de El Gráfico 5.42 en 37 partidos calificados, 41.º de la línea
- **TOTS-A**: sale Claudio López (RAC), Ariel López (LAN); entra Guillermo Barros Schelotto (GIM), Martín Palermo (EST)
  - sale Claudio López, entra Guillermo Barros Schelotto (GIM, SF, OVR 67, 20 de titular en 24 PJ) — entra Guillermo Barros Schelotto: promedio de El Gráfico 6.33 en 24 partidos calificados, 1.º de la línea; sale Claudio López: promedio de El Gráfico 5.97 en 35 partidos calificados, 6.º de la línea
  - sale Ariel López, entra Martín Palermo (EST, F, OVR 62, 23 de titular en 27 PJ) — entra Martín Palermo: promedio de El Gráfico 6.03 en 27 partidos calificados, 4.º de la línea; sale Ariel López: promedio de El Gráfico 5.78 en 36 partidos calificados, 7.º de la línea

### 1997

- **DPOY**: Daniel Cravero (LAN) → Leonardo Astrada (RIV)
  - Daniel Cravero (LAN, G, OVR 71, 32 de titular en 34 PJ) → Leonardo Astrada (RIV, G, OVR 72, 32 de titular en 34 PJ) — el MID es fijo (Leonardo Astrada, de un puesto defensivo): el DPOY tiene que ser el mejor de su puesto
- **MID**: Daniel Cravero (LAN) → Leonardo Astrada (RIV)
  - Daniel Cravero (LAN, G, OVR 71, 32 de titular en 34 PJ) → Leonardo Astrada (RIV, G, OVR 72, 32 de titular en 34 PJ) — reconocimiento de afuera (premios/reconocidos.json)
- **TOTS-D**: sale Oscar Ruggeri (SLO), Jorge Daniel Martínez (IND); entra Mauricio Pellegrino (VEL), Ricardo Rocha (NOB)
  - sale Oscar Ruggeri, entra Mauricio Pellegrino (VEL, PF, OVR 68, 25 de titular en 28 PJ) — entra Mauricio Pellegrino: promedio de El Gráfico 6.11 en 27 partidos calificados, 3.º de la línea; sale Oscar Ruggeri: no está entre los 5 mejores de su puesto de El Gráfico (en 1996-97 las fichas no traen promedio)
  - sale Jorge Daniel Martínez, entra Ricardo Rocha (NOB, FC, OVR 60, 21 de titular en 25 PJ) — entra Ricardo Rocha: promedio de El Gráfico 6.04 en 25 partidos calificados, 4.º de la línea; sale Jorge Daniel Martínez: promedio de El Gráfico 5.75 en 33 partidos calificados, 10.º de la línea
- **TOTS-M**: sale Raúl Cascini (IND), Daniel Cravero (LAN); entra Fernando Héctor Quiroz (RAC), Guillermo Morigi (VEL)
  - sale Raúl Cascini, entra Fernando Héctor Quiroz (RAC, G, OVR 57, 20 de titular en 24 PJ) — entra Fernando Héctor Quiroz: promedio de El Gráfico 6.45 en 24 partidos calificados, 1.º de la línea; sale Raúl Cascini: promedio de El Gráfico 5.82 en 35 partidos calificados, 12.º de la línea
  - sale Daniel Cravero, entra Guillermo Morigi (VEL, SG, OVR 58, 23 de titular en 27 PJ) — entra Guillermo Morigi: promedio de El Gráfico 6.11 en 26 partidos calificados, 3.º de la línea; sale Daniel Cravero: promedio de El Gráfico 5.79 en 34 partidos calificados, 15.º de la línea
- **TOTS-A**: sale Ariel López (LAN); entra Guillermo Barros Schelotto (GIM)
  - sale Ariel López, entra Guillermo Barros Schelotto (GIM, SF, OVR 66, 31 de titular en 33 PJ) — entra Guillermo Barros Schelotto: promedio de El Gráfico 6.45 en 33 partidos calificados, 1.º de la línea; sale Ariel López: no está entre los 5 mejores de su puesto de El Gráfico (en 1996-97 las fichas no traen promedio)

### 1998

- **TOTS-D**: sale Sebastián Ariel Méndez (VEL), Eduardo Berizzo (RIV); entra Federico Guillermo Lussenhoff (SLO), Guillermo Sanguinetti (GIM)
  - sale Sebastián Ariel Méndez, entra Federico Guillermo Lussenhoff (SLO, PF, OVR 70, 34 de titular en 34 PJ) — entra Federico Guillermo Lussenhoff: promedio de El Gráfico 6.12 en 33 partidos calificados, 1.º de la línea; sale Sebastián Ariel Méndez: promedio de El Gráfico 5.75 en 28 partidos calificados, 6.º de la línea
  - sale Eduardo Berizzo, entra Guillermo Sanguinetti (GIM, GF, OVR 68, 35 de titular en 35 PJ) — entra Guillermo Sanguinetti: promedio de El Gráfico 5.91 en 35 partidos calificados, 2.º de la línea; sale Eduardo Berizzo: promedio de El Gráfico 5.73 en 30 partidos calificados, 9.º de la línea

## Dudas que tenés que mirar

- 1931 TOTS-A: no se cumple el tope por club (3 de EST, 2 de BOC): los que tienen premio
- 1997 TOTS-A: no se cumple el tope por club (3 de RIV): los que tienen premio

Los dos quintetos que no pueden cumplir el tope de 2 por club, porque los tres del club repetido tienen premio (y un premio lleva a su equipo ideal): 1931 TOTS-A, Guaita (WNG), Zozaya (MVP, Golden Boot y STR) y Scopelli (N10), los tres de Estudiantes; 1997 TOTS-A, Salas (MVP, ROY, STR y FMVP, Equipo Ideal de América), Ortega (WNG) y Francescoli (Equipo Ideal de América), los tres de River. Para cumplirlo, uno de esos premios tendría que ir a otro jugador (o dejar que en esos dos años haya tres): decime cuál.

## Los equipos ideales de 1990-1998, línea por línea (promedio de El Gráfico)

Los primeros de cada línea por el promedio de El Gráfico (con puntaje en el 60 % de los partidos de su club), y quién quedó en el quinteto. ✓ = en el equipo ideal; ★ = por un premio o un reconocimiento.

### 1990

- **TOTS-D**: 1. Jorge Higuain (RIV) 6.28 en 35 ✓; 2. Néstor Fabbri (RAC) 6.25 en 31 ✓; 3. Juan Simón (BOC) 6.16 en 23 ✓; 4. José Luis Cuciuffo (BOC) 6.08 en 24; 5. Juan Amador Sánchez (PLA) 6.03 en 33 ✓; 6. Horacio Aldo Humoller (UNI) 5.97 en 35; 7. Alberto Osvaldo Boggio (ROS) 5.96 en 31; 8. Jorge Manuel Gordillo (RIV) 5.93 en 30. También en el quinteto: Fabián Basualdo (RIV) ★
- **TOTS-M**: 1. Claudio Marangoni (BOC) 6.40 en 27 ✓; 2. Darío Andrés Siviski (SLO) 6.26 en 23 ✓; 3. Roberto Depietri (GIM) 6.24 en 33 ✓; 4. Héctor Chazarreta (TAL) 6.23 en 26; 5. José María Bianco (IND) 6.03 en 31; 6. Ricardo Javier Perdomo (MAN) 6.02 en 37; 7. Ernesto Corti (RIV) 6.00 en 37 ✓; 8. Alejandro Mancuso (VEL) 6.00 en 37. También en el quinteto: Ricardo Bochini (IND) ★
- **TOTS-A**: 1. Mario Bevilacqua (TAL) 6.42 en 33 ✓; 2. Juan Antonio Pizzi (ROS) 6.25 en 31 ✓; 3. Juan Gilberto Funes (VEL) 6.16 en 25 ✓; 4. Sergio Fabián Zarate (VEL) 6.10 en 30; 5. Carlos Alfaro Moreno (IND) 6.03 en 27 ✓; 6. Claudio Spontón (PLA) 6.00 en 28; 7. Pedro Ignacio Sallaberry (CFE) 5.96 en 32; 8. Alfredo Graciani (BOC) 5.86 en 23. También en el quinteto: Rubén Da Silva (RIV) ★

### 1991

- **TOTS-D**: 1. Fernando Gamboa (NOB) 6.28 en 36 ✓; 2. Jorge Higuain (RIV) 6.21 en 28 ✓; 3. Héctor Cúper (HUR) 6.19 en 37 ✓; 4. Juan Simón (BOC) 6.11 en 36; 5. Fernando Cáceres (ARG) 6.08 en 34; 6. Néstor Oscar Craviotto (IND) 6.03 en 31; 7. Fabián Basualdo (RIV) 5.93 en 33 ✓; 8. Carlos Enrique (RIV) 5.93 en 30. También en el quinteto: Oscar Ruggeri (VEL) ★
- **TOTS-M**: 1. Claudio Borghi (HUR) 6.33 en 27 ✓; 2. Claudio Martín Cabrera (ARG) 6.29 en 24 ✓; 3. Gerardo Martino (NOB) 6.26 en 23; 4. Fabián Gustavo Carrizo (SLO) 6.08 en 36; 5. Alejandro Mancuso (VEL) 6.08 en 36; 6. Julio Alberto Zamora (NOB) 6.05 en 35; 7. Darío Javier Franco (NOB) 6.00 en 38 ✓; 8. Ricardo Javier Perdomo (MAN) 6.00 en 32. También en el quinteto: Diego Latorre (BOC) ★, Leonardo Astrada (RIV) ★
- **TOTS-A**: 1. Rolando Francisco Mannarino (GIM) 6.09 en 32 ✓; 2. Ricardo Gareca (VEL) 6.03 en 33 ✓; 3. Cristian Enrique Ruffini (NOB) 6.00 en 27; 4. Claudio Spontón (PLA) 5.94 en 37; 5. Gabriel Omar Amato (GIM) 5.81 en 33; 6. Ariel Eduardo Boldrini (NOB) 5.80 en 36; 7. Carlos Alfaro Moreno (IND) 5.79 en 33 ✓; 8. Alejandro Martín Kenig (TAL) 5.68 en 31. También en el quinteto: Rubén Da Silva (RIV) ★, Gabriel Batistuta (BOC) ★

### 1992

- **TOTS-D**: 1. Alejandro Victor Giuntini (BOC) 6.29 en 28 ✓; 2. Fernando Gamboa (NOB) 6.29 en 24 ✓; 3. Jorge Borelli (RAC) 6.10 en 31; 4. Juan Manuel Llop (NOB) 6.06 en 35; 5. Oscar Ruggeri (VEL) 6.06 en 34 ✓; 6. Carlos Mac Allister (ARG) 6.04 en 25; 7. Sergio Fabián Vázquez (FCO) 6.00 en 26; 8. José Alberto Batista (CDE) 5.97 en 32. También en el quinteto: Fabián Basualdo (RIV) ★, Fernando Cáceres (ARG) ★
- **TOTS-M**: 1. Mariano Dalla Libera (PLA) 6.21 en 28 ✓; 2. Luis Alberto Carranza (RAC) 6.06 en 36 ✓; 3. Daniel Guillermo Enrique Primo (BEL) 6.00 en 31 ✓; 4. José María Bianco (GIM) 5.97 en 35 ✓; 5. Roberto Monserrat (BEL) 5.93 en 27; 6. Leonel Fernando Gancedo (ARG) 5.92 en 38; 7. Carlos Javier Odriozola (GIM) 5.92 en 26; 8. Raúl Alejandro Peralta (CDE) 5.90 en 31. También en el quinteto: Diego Latorre (BOC) ★
- **TOTS-A**: 1. Ramón Díaz (RIV) 6.03 en 30 ✓; 2. Darío Scotto (PLA) 6.00 en 32 ✓; 3. José Luis Rodríguez (CDE) 5.88 en 26 ✓; 4. Hugo Romeo Guerra (GIM) 5.87 en 37; 5. Esteban Fernando González (VEL) 5.83 en 30; 6. Ricardo Gareca (VEL) 5.77 en 26; 7. Turu Flores (VEL) 5.74 en 31; 8. Claudio García (RAC) 5.73 en 30. También en el quinteto: Ariel Arnaldo Ortega (RIV) ★, Alberto Acosta (SLO) ★

### 1993

- **TOTS-D**: 1. José Alberto Batista (CDE) 6.05 en 38 ✓; 2. Fernando Cáceres (RIV) 5.85 en 35 ✓; 3. Roberto Trotta (VEL) 5.81 en 37 ✓; 4. Carlos Mac Allister (BOC) 5.80 en 36 ✓; 5. Sergio Zanetti (CDE) 5.79 en 37 ✓; 6. Roberto Ayala (FCO) 5.77 en 36; 7. Pedro Barrios (MAN) 5.76 en 38; 8. Diego Soñora (BOC) 5.74 en 36
- **TOTS-M**: 1. Néstor Gorosito (SLO) 6.38 en 34 ✓; 2. Mariano Dalla Libera (HUR) 6.35 en 28 ✓; 3. Raúl Alejandro Peralta (CDE) 6.26 en 27; 4. Alberto Márcico (BOC) 6.22 en 32 ✓; 5. Roberto Monserrat (BEL) 6.18 en 38; 6. Oscar Román Acosta (SMT) 6.17 en 30; 7. Gustavo Zapata (RIV) 6.15 en 34; 8. Gustavo López (IND) 6.14 en 29. También en el quinteto: Rubén Da Silva (RIV) ★, Walter Reinaldo Pico (VEL) ★
- **TOTS-A**: 1. Claudio García (RAC) 6.31 en 32 ✓; 2. José Luis Rodríguez (ROS) 6.09 en 32 ✓; 3. Ramón Ismael Medina Bello (RIV) 6.08 en 35 ✓; 4. Manteca Martínez (BOC) 5.97 en 33; 5. Alberto Acosta (SLO) 5.95 en 37 ✓; 6. Walter Luis Pelletti (HUR) 5.87 en 32; 7. Luis Fabián Artime (BEL) 5.81 en 33; 8. Ricardo Gareca (IND) 5.81 en 32. También en el quinteto: Jorge Orlando López (SMT) ★

### 1994

- **TOTS-D**: 1. Néstor Fabbri (LAN) 6.40 en 30 ✓; 2. Roberto Ayala (FCO) 6.26 en 37 ✓; 3. Pablo Rotchen (IND) 6.17 en 34 ✓; 4. Jorge Borelli (RAC) 5.82 en 23 ✓; 5. Pedro Barrios (HUR) 5.79 en 34; 6. José Alberto Batista (CDE) 5.75 en 28 ✓; 7. Juan Ramón Jara (ROS) 5.72 en 29; 8. José Tiburcio Serrizuela (IND) 5.71 en 27
- **TOTS-M**: 1. Víctor Hugo Delgado (HUR) 6.39 en 33 ✓; 2. Fernando Galetto (LAN) 6.21 en 33 ✓; 3. Diego Cagna (IND) 6.16 en 37 ✓; 4. Jorge Rubén Jiménez (BAN) 6.13 en 29 ✓; 5. Alejandro Mancuso (BOC) 6.07 en 27; 6. Omar Arnaldo Palma (ROS) 6.06 en 32; 7. Alberto Márcico (BOC) 6.03 en 35 ✓; 8. Javier Zanetti (BAN) 6.02 en 37
- **TOTS-A**: 1. Luis Alberto Carranza (BOC) 6.08 en 25 ✓; 2. Ariel Arnaldo Ortega (RIV) 6.00 en 29 ✓; 3. Hernán Crespo (RIV) 5.95 en 23 ✓; 4. Sebastián Rambert (IND) 5.87 en 23 ✓; 5. Daniel Alejandro Delfino (BAN) 5.85 en 27; 6. Turu Flores (VEL) 5.83 en 24; 7. Marcelo Delgado (ROS) 5.80 en 35; 8. Guillermo Barros Schelotto (GIM) 5.79 en 34. También en el quinteto: Manteca Martínez (BOC) ★

### 1995

- **TOTS-D**: 1. Roberto Ayala (RIV) 6.15 en 23 ✓; 2. Oscar Ruggeri (SLO) 6.03 en 35 ✓; 3. Juan Andrés Gómez (ARG) 6.03 en 34 ✓; 4. Pablo Morant (GIM) 6.03 en 32 ✓; 5. Néstor Fabbri (BOC) 5.96 en 29; 6. Ricardo Daniel Altamirano (RIV) 5.93 en 29; 7. Pedro Barrios (HUR) 5.88 en 32; 8. Carlos Mac Allister (BOC) 5.82 en 23. También en el quinteto: Guillermo Sanguinetti (GIM) ★
- **TOTS-M**: 1. Omar Arnaldo Palma (ROS) 6.24 en 33 ✓; 2. Javier Zanetti (BAN) 6.11 en 27 ✓; 3. Alberto Márcico (BOC) 6.04 en 26 ✓; 4. Guido Alvarenga (MAN) 6.03 en 33 ✓; 5. Hugo Norberto Castillo (CDE) 5.96 en 28 ✓; 6. Fernando Galetto (SLO) 5.95 en 36; 7. Paulo Silas (SLO) 5.91 en 35; 8. Gustavo Barros Schelotto (GIM) 5.91 en 34
- **TOTS-A**: 1. Enzo Francescoli (RIV) 6.44 en 27 ✓; 2. Guillermo Barros Schelotto (GIM) 6.15 en 28 ✓; 3. Silvio René Carrario (TAL) 6.00 en 29 ✓; 4. Ariel Arnaldo Ortega (RIV) 6.00 en 25 ✓; 5. Turu Flores (VEL) 5.88 en 30 ✓; 6. Carlos Alejandro Dure (FCO) 5.88 en 24; 7. Mario Humberto Lobo (GJU) 5.76 en 26; 8. Wilson Núñez (CDE) 5.72 en 29

### 1996

- **TOTS-D**: 1. Raúl Cardozo (VEL) 5.97 en 35 ✓; 2. Roberto Trotta (VEL) 5.96 en 25 ✓; 3. Mauricio Pellegrino (VEL) 5.93 en 32; 4. Horacio Ameli (COL) 5.93 en 31 ✓; 5. Carlos Mac Allister (BOC) 5.88 en 34; 6. Mauro Esteban Navas (BAN) 5.85 en 34; 7. Sebastián Diego Peña (ARG) 5.84 en 32; 8. Pedro Barrios (HUR) 5.83 en 37 ✓. También en el quinteto: Celso Ayala (RIV) ★
- **TOTS-M**: 1. Ariel Ibagaza (LAN) 6.25 en 35 ✓; 2. Mariano Dalla Libera (PLA) 6.15 en 26 ✓; 3. Hugo Alberto Morales (LAN) 6.14 en 34 ✓; 4. Omar Arnaldo Palma (ROS) 6.04 en 28; 5. Diego Maradona (BOC) 6.00 en 24 ✓; 6. Alberto Márcico (BOC) 5.95 en 23; 7. Juan Sebastián Verón (BOC) 5.93 en 32; 8. Favio Damián Fernández (GIM) 5.91 en 36. También en el quinteto: Roberto Acuña (IND) ★
- **TOTS-A**: 1. Guillermo Barros Schelotto (GIM) 6.33 en 24 ✓; 2. Ariel Arnaldo Ortega (RIV) 6.26 en 23 ✓; 3. Turu Flores (VEL) 6.09 en 32 ✓; 4. Martín Palermo (EST) 6.03 en 27 ✓; 5. Iván César Gabrich (NOB) 6.00 en 35; 6. Claudio López (RAC) 5.97 en 35; 7. Ariel López (LAN) 5.78 en 36; 8. Christian Bassedas (VEL) 5.77 en 32. También en el quinteto: Enzo Francescoli (RIV) ★

### 1997

- **TOTS-D**: 1. Eduardo Berizzo (RIV) 6.35 en 34 ✓; 2. Hugo Ibarra (COL) 6.11 en 35 ✓; 3. Mauricio Pellegrino (VEL) 6.11 en 27 ✓; 4. Ricardo Rocha (NOB) 6.04 en 25 ✓; 5. Juan Pablo Sorín (RIV) 6.00 en 32; 6. Hernán Díaz (RIV) 5.92 en 27; 7. Gustavo Costas (GJU) 5.90 en 32; 8. Raúl Cardozo (VEL) 5.88 en 25. También en el quinteto: Celso Ayala (RIV) ★
- **TOTS-M**: 1. Fernando Héctor Quiroz (RAC) 6.45 en 24 ✓; 2. Sergio Berti (RIV) 6.17 en 28; 3. Guillermo Morigi (VEL) 6.11 en 26 ✓; 4. Juan Martín Parodi (CDE) 6.05 en 19; 5. Patricio Alejandro Camps (VEL) 5.95 en 23; 6. Omar Arnaldo Palma (ROS) 5.95 en 20; 7. Ariel Alfredo Montenegro (SLO) 5.91 en 24; 8. Victor Manuel López (FCO) 5.88 en 34. También en el quinteto: Leonardo Astrada (RIV) ★, Jorge Burruchaga (IND) ★, Marcelo Gallardo (RIV) ★
- **TOTS-A**: 1. Guillermo Barros Schelotto (GIM) 6.45 en 33 ✓; 2. José Luis Calderón (IND) 6.45 en 20 ✓; 3. Marcelo Salas (RIV) 6.28 en 21 ✓; 4. Martín Andrés Posse (VEL) 6.23 en 26; 5. Enzo Francescoli (RIV) 6.22 en 31 ✓; 6. Claudio García (HUR) 6.18 en 27; 7. Christian Bassedas (VEL) 6.18 en 22; 8. Rubén Da Silva (ROS) 6.12 en 33. También en el quinteto: Ariel Arnaldo Ortega (RIV) ★

### 1998

- **TOTS-D**: 1. Federico Guillermo Lussenhoff (SLO) 6.12 en 33 ✓; 2. Guillermo Sanguinetti (GIM) 5.91 en 35 ✓; 3. Hernán Díaz (RIV) 5.89 en 27 ✓; 4. Horacio Ángel Carbonari (ROS) 5.88 en 34; 5. Fernando Daniel Moner (PLA) 5.76 en 29; 6. Sebastián Ariel Méndez (VEL) 5.75 en 28; 7. Mauricio Pellegrino (VEL) 5.74 en 35 ✓; 8. Gustavo Lionel Siviero (LAN) 5.74 en 34. También en el quinteto: Jorge Bermúdez (BOC) ★
- **TOTS-M**: 1. Victor Manuel López (FCO) 6.26 en 35 ✓; 2. Marcelo Carracedo (ROS) 6.16 en 25; 3. Martín Mauricio Astudillo (GJU) 5.93 en 29; 4. Carlos Leonardo Morales Santos (GJU) 5.90 en 29; 5. Messera (GIM) 5.87 en 23; 6. Eduardo Coudet (ROS) 5.85 en 33; 7. Mauricio Fabio Hanuch (PLA) 5.84 en 25; 8. Néstor Gorosito (SLO) 5.83 en 35. También en el quinteto: Patricio Alejandro Camps (VEL) ★, Leonardo Astrada (RIV) ★, Diego Cagna (BOC) ★, Marcelo Gallardo (RIV) ★
- **TOTS-A**: 1. Christian Bassedas (VEL) 6.42 en 31 ✓; 2. Martín Andrés Posse (VEL) 6.23 en 35 ✓; 3. Andrés Guglielminpietro (GIM) 6.11 en 38 ✓; 4. Darío Fernando Husain (VEL) 6.00 en 24; 5. Roberto Carlos Sosa (GIM) 5.87 en 38 ✓; 6. Carlos Daniel Cordone (VEL) 5.74 en 31; 7. Diego Daniel Bustos (FCO) 5.56 en 32; 8. Guillermo Barros Schelotto (BOC) 5.55 en 31. También en el quinteto: Martín Palermo (BOC) ★

