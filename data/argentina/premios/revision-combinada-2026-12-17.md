# Segunda revisión de los premios 1931-1989: fórmulas del juego y partidos, combinadas (17/12/2026)

Propuesta, **sin aplicar**. Por premio y, dentro de cada uno, por año.

Cómo se hizo:

- Dos miradas sobre los mismos candidatos: la **fórmula del juego** con los partidos de cada año (`premios-formula.ts`) y la **lectura de los partidos** (goles, pases de gol, valla, puntos de su club con él, minutos, lugar del club, OVR del año, la lista mundial y mis listas anteriores; `premios-revision2.py`).
- Cada mirada en desvíos dentro de los candidatos, sumadas. **Un ganador cambia solo si otro le gana en las dos miradas** y queda al menos 1,0 adelante en la suma. Si las miradas no coinciden, queda el tuyo; si la diferencia es grande, va como **duda**.
- No se tocan: el **Golden Boot** (el que hizo más goles de verdad: la fórmula mira puntos del motor), los **MVP del Olimpia de Plata** (1967-1989, premio real; tampoco pierden el premio de su puesto) y el **FMVP** (el juego lo da con los partidos de la final; solo cambia si el MVP nuevo es del campeón).
- **SUB antes de 1967** (tu regla): el que no fue titular habitual, entre un sexto y el 60 % de los partidos de su club, sin arqueros. Cuenta ese año, no la carrera (como tus SUB: Yudica 1960 jugó el 57 % y Menotti 1964 el 60 %).
- Reglas de tus listas: el DPOY es el mejor de los que ganaron el premio de su puesto y entra a su equipo ideal (el mediocampista, al TOTS-M); el MVP o el premio de puesto que cambia lleva al nuevo a su equipo ideal (como en tus listas: 58 de tus 59 CB están en un equipo); sin arqueros en los equipos; un jugador en un solo equipo por año; como mucho 2 del mismo club entre los que entran (3 el campeón); el ROY, en el All-Rookie; el MIP nuevo tiene que haber subido de OVR; en 1931 (todos debutan) el ROY y el All-Rookie quedan como están. En los equipos ideales y el DPOY, la fórmula de cada uno se mide contra los de su puesto (antes de 1962 las líneas mezclan puestos que la fórmula pesa distinto).
- "Fórmula 3.º, partidos 1.º": el lugar en cada mirada.

**Resumen:** de 853 premios individuales, cambiarían 114; en los equipos ideales, 108 de 1180 lugares.

| Premio | Cambia | Por una regla | Dudas | Queda |
|---|---|---|---|---|
| MVP | 10 | 0 | 17 | 49 |
| DPOY | 4 | 3 | 4 | 52 |
| Golden Glove | 3 | 0 | 8 | 56 |
| Golden Boot | 0 | 0 | 0 | 59 |
| Playmaker | 7 | 0 | 0 | 52 |
| FMVP | 0 | 3 | 0 | 56 |
| ROY | 8 | 0 | 14 | 51 |
| SUB | 15 | 0 | 10 | 44 |
| MIP | 28 | 0 | 15 | 30 |
| STR | 5 | 0 | 1 | 54 |
| WNG | 9 | 0 | 8 | 50 |
| N10 | 5 | 0 | 7 | 54 |
| MID | 6 | 0 | 14 | 53 |
| FB | 3 | 0 | 14 | 25 |
| CB | 5 | 0 | 16 | 54 |
| TOTS-D (lugares) | 17 | 3 | — | 275 |
| TOTS-M (lugares) | 24 | 2 | — | 269 |
| TOTS-A (lugares) | 17 | 5 | — | 273 |
| All-Rookie (lugares) | 39 | 2 | — | 254 |

## MVP

Cambia (10):
- **1949**: Norberto Méndez (RAC) → **Llamil Simes (RAC)**. Tuyo: fórmula 14.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Llamil Simes: 31 PJ, 26 goles, 11 pases de gol [lista 1949; campeón]
- **1950**: Norberto Méndez (RAC) → **Llamil Simes (RAC)**. Tuyo: fórmula 24.º, partidos 2.º; nuevo: fórmula 9.º, partidos 1.º. Llamil Simes: 31 PJ, 19 goles, 5 pases de gol [campeón]
- **1951**: Walter Gómez (RIV) → **Santiago Vernazza (RIV)**. Tuyo: fórmula 5.º, partidos 4.º; nuevo: fórmula 1.º, partidos 1.º. Santiago Vernazza: 30 PJ, 22 goles (10 de penal), 6 pases de gol
- **1952**: Félix Loustau (RIV) → **Eduardo Ricagni (1926) (HUR)**. Tuyo: fórmula 42.º, partidos 4.º; nuevo: fórmula 1.º, partidos 3.º. Eduardo Ricagni: 29 PJ, 28 goles (4 de penal), 2 pases de gol
- **1954**: Rodolfo Micheli (IND) → **José Borello (BOC)**. Tuyo: fórmula 4.º, partidos 4.º; nuevo: fórmula 1.º, partidos 2.º. José Borello: 24 PJ, 19 goles, 8 pases de gol [campeón]
- **1956**: Enrique Omar Sivori (RIV) → **Oreste Osmar Corbatta (RAC)**. Tuyo: fórmula 10.º, partidos 6.º; nuevo: fórmula 1.º, partidos 3.º. Oreste Osmar Corbatta: 30 PJ, 15 goles (10 de penal), 6 pases de gol [lista 1957]
- **1963**: Amadeo Carrizo (RIV) → **Luis Artime (RIV)**. Tuyo: fórmula 63.º, partidos 5.º; nuevo: fórmula 1.º, partidos 1.º. Luis Artime: 23 PJ, 24 goles, 2 pases de gol [subcampeón]
- **1966**: Roberto Perfumo (RAC) → **Jaime Martinoli (RAC)**. Tuyo: fórmula 175.º, partidos 2.º; nuevo: fórmula 2.º, partidos 1.º. Jaime Martinoli: 36 PJ, 18 goles (1 de penal), 11 pases de gol [campeón]
- **1983**: Ricardo Bochini (IND) → **Víctor Ramos (NOB)**. Tuyo: fórmula 22.º, partidos 8.º; nuevo: fórmula 1.º, partidos 1.º. Víctor Ramos: 48 PJ, 36 goles (6 de penal)
- **1985**: Sergio Batista (ARG) → **Luis Amuchástegui (RIV)**. Tuyo: fórmula 244.º, partidos 3.º; nuevo: fórmula 4.º, partidos 1.º. Luis Amuchástegui: 12 PJ (2 desde el banco), 9 goles

Dudas, queda el tuyo (17):
- **1935**: queda Delfín Benítez Cáceres (BOC) (fórmula 4.º, partidos 1.º); la fórmula prefiere a Agustín Cosso (VEL) (fórmula 1.º, partidos 17.º: 29 PJ, 33 goles (1 de penal), 3 pases de gol); los partidos, al tuyo
- **1940**: queda Emilio Baldonedo (HUR) (fórmula 13.º, partidos 6.º); la fórmula prefiere a Isidro Lángara (SLO) (fórmula 1.º, partidos 28.º: 34 PJ, 33 goles (6 de penal), 2 pases de gol [lista 1940, lista 1941]); los partidos, al tuyo
- **1941**: queda José Manuel Moreno (RIV) (fórmula 7.º, partidos 1.º); la fórmula prefiere a Isidro Lángara (SLO) (fórmula 1.º, partidos 9.º: 30 PJ, 24 goles (3 de penal), 5 pases de gol [lista 1941; subcampeón]); los partidos, al tuyo
- **1946**: queda René Pontoni (SLO) (fórmula 4.º, partidos 1.º); la fórmula prefiere a Mario Boyé (BOC) (fórmula 1.º, partidos 3.º: 29 PJ, 23 goles, 8 pases de gol [lista 1946, lista 1947; subcampeón]); los partidos, al tuyo
- **1953**: queda Ángel Labruna (RIV) (fórmula 6.º, partidos 1.º); la fórmula prefiere a Eliseo Prado (RIV) (fórmula 1.º, partidos 2.º: 29 PJ, 21 goles (2 de penal), 8 pases de gol [campeón]); los partidos, al tuyo
- **1961**: queda José Sanfilippo (SLO) (fórmula 2.º, partidos 1.º); la fórmula prefiere a Luis Artime (ATL) (fórmula 1.º, partidos 3.º: 30 PJ, 24 goles, 3 pases de gol); los partidos, al tuyo
- **1965**: queda Oscar Más (RIV) (fórmula 7.º, partidos 2.º); la fórmula prefiere a Alfredo Rojas (BOC) (fórmula 1.º, partidos 4.º: 34 PJ, 17 goles, 4 pases de gol [campeón]); los partidos, al tuyo
- **1968**: queda Rodolfo Fischer (SLO), Olimpia de Plata (fórmula 2.º, partidos 1.º); las dos miradas darían a Alfredo Obberti (AND) (fórmula 1.º, partidos 18.º)
- **1970**: queda Héctor Yazalde (IND), Olimpia de Plata (fórmula 3.º, partidos 6.º); las dos miradas darían a Delio Onnis (GIM) (fórmula 2.º, partidos 14.º)
- **1972**: queda Ángel Hugo Bargas (CHA), Olimpia de Plata (fórmula 102.º, partidos 30.º); las dos miradas darían a Miguel Ángel Brindisi (HUR) (fórmula 1.º, partidos 1.º)
- **1973**: queda Miguel Ángel Brindisi (HUR), Olimpia de Plata (fórmula 4.º, partidos 1.º); las dos miradas darían a Juan Antonio Gómez Voglino (ATL) (fórmula 1.º, partidos 4.º)
- **1974**: queda Miguel Ángel Raimondo (IND), Olimpia de Plata (fórmula 72.º, partidos 25.º); las dos miradas darían a Mario Alberto Kempes (ROS) (fórmula 2.º, partidos 1.º)
- **1976**: queda Daniel Alberto Passarella (RIV), Olimpia de Plata (fórmula 9.º, partidos 2.º); las dos miradas darían a Víctor Marchetti (UNI) (fórmula 1.º, partidos 1.º)
- **1977**: queda Ubaldo Fillol (RIV), Olimpia de Plata (fórmula 67.º, partidos 5.º); las dos miradas darían a Daniel Bertoni (IND) (fórmula 22.º, partidos 1.º)
- **1978**: queda Diego Maradona (ARG) (fórmula 3.º, partidos 1.º); la fórmula prefiere a Norberto Outes (IND) (fórmula 1.º, partidos 10.º: 54 PJ, 35 goles (15 de penal) [campeón]); los partidos, al tuyo
- **1982**: queda Hugo Orlando Gatti (BOC), Olimpia de Plata (fórmula 59.º, partidos 30.º); las dos miradas darían a Carlos Morete (IND) (fórmula 1.º, partidos 1.º)
- **1988**: queda Roque Alfaro (NOB) (fórmula 5.º, partidos 1.º); la fórmula prefiere a Wálter Perazzo (SLO) (fórmula 1.º, partidos 13.º: 37 PJ, 16 goles (5 de penal) [subcampeón]); los partidos, al tuyo

Quedan (49): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1953, 1955, 1957, 1958, 1959, 1960, 1961, 1962, 1964, 1965, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1984, 1986, 1987, 1988, 1989.

## DPOY

Cambia (7):
- **1954**: Julio Elías Musimessi (BOC) → **Juan Carlos Colman (1922) (BOC)**. Tuyo: fórmula 1.º de los arqueros, partidos 3.º; nuevo: fórmula 4.º de los centrales, partidos 2.º. Juan Carlos Colman: 26 PJ, su club recibió 0,73 cada 90' con él [campeón]
- **1956**: Amadeo Carrizo (RIV) → **Federico Vairo (RIV)**. Tuyo: fórmula 1.º de los arqueros, partidos 2.º; nuevo: fórmula 3.º de los centrales, partidos 1.º. Federico Vairo: 27 PJ, su club recibió 1,00 cada 90' con él, 1 gol [lista 1956; campeón]
- **1969**: Julio Meléndez (BOC) → **Rubén Suñé (BOC)** (regla: el tuyo pierde el CB → Roberto Domingo Rogel; el DPOY sale de los ganadores de los premios de puesto). Tuyo: fórmula 6.º de los centrales, partidos 3.º; nuevo: fórmula 6.º de los laterales, partidos 1.º. Rubén Suñé: 39 PJ, su club recibió 0,54 cada 90' con él, 8 goles [campeón]
- **1971**: Miguel Ángel López (1942) (IND) → **Ricardo Pavoni (IND)** (regla: el tuyo pierde el CB → Francisco Pedro Manuel Sa; el DPOY sale de los ganadores de los premios de puesto). Tuyo: fórmula 7.º de los centrales, partidos 4.º; nuevo: fórmula 6.º de los laterales, partidos 2.º. Ricardo Pavoni: 45 PJ, su club recibió 0,71 cada 90' con él, 7 goles [campeón]
- **1981**: Daniel Alberto Passarella (RIV) → **Gerónimo Saccardi (FCO)**. Tuyo: fórmula 16.º de los centrales, partidos 3.º; nuevo: fórmula 2.º de los volantes centrales, partidos 1.º. Gerónimo Saccardi: 52 PJ, 6 goles
- **1982**: Hugo Orlando Gatti (BOC) → **José Luis Brown (EST)**. Tuyo: fórmula 2.º de los arqueros, partidos 11.º; nuevo: fórmula 1.º de los centrales, partidos 1.º. José Luis Brown: 52 PJ, su club recibió 0,62 cada 90' con él, 10 goles [campeón]
- **1987**: Jorge Theiler (NOB) → **Héctor Cúper (FCO)** (regla: el tuyo pierde el CB → Héctor Cúper; el DPOY sale de los ganadores de los premios de puesto). Tuyo: fórmula 9.º de los centrales, partidos 7.º; nuevo: fórmula 1.º de los centrales, partidos 3.º. Héctor Cúper: 38 PJ, su club recibió 0,84 cada 90' con él

Dudas, queda el tuyo (4):
- **1955**: queda Pedro Dellacha (RAC) (fórmula 4.º de los centrales, partidos 4.º); la fórmula prefiere a José Varacka (IND) (fórmula 1.º de los volantes centrales, partidos 8.º: 30 PJ, 0 goles, 2 pases de gol); los partidos, al tuyo
- **1968**: queda José Rafael Albrecht (SLO) (fórmula 6.º de los centrales, partidos 1.º); la fórmula prefiere a Antonio Rattín (BOC) (fórmula 1.º de los volantes centrales, partidos 5.º: 36 PJ, 5 goles); los partidos, al tuyo
- **1977**: queda Ubaldo Fillol (RIV) (fórmula 1.º de los arqueros, partidos 2.º); la fórmula prefiere a José Jorge González (ROS) (fórmula 4.º de los laterales, partidos 7.º: 55 PJ, su club recibió 0,85 cada 90' con él, 3 goles); los partidos, al tuyo
- **1985**: queda Sergio Batista (ARG) (fórmula 34.º de los volantes centrales, partidos 1.º); la fórmula prefiere a Héctor Cúper (FCO) (fórmula 14.º de los centrales, partidos 2.º: 11 PJ, su club recibió 0,55 cada 90' con él); los partidos, al tuyo

- **1937**: queda Esteban Malazzo (RIV): hoy no gana el premio de su puesto (tu excepción)
- **1939**: queda Raúl Leguizamón (IND): hoy no gana el premio de su puesto (tu excepción)

Quedan (52): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1955, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1970, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1983, 1984, 1985, 1986, 1988, 1989.

## Golden Glove

Cambia (3):
- **1937**: Sebastián Sirni (RIV) → **Jaime José Rotman (VEL)**. Tuyo: fórmula 19.º, partidos 5.º; nuevo: fórmula 2.º, partidos 2.º. Jaime José Rotman: 34 PJ, 1,71 goles en contra cada 90', 5 invictas
- **1948**: Julio Elías Musimessi (NOB) → **Miguel Armando Rugilo (VEL)**. Tuyo: fórmula 7.º, partidos 4.º; nuevo: fórmula 3.º, partidos 2.º. Miguel Armando Rugilo: 23 PJ, 1,30 goles en contra cada 90', 8 invictas
- **1989**: Ubaldo Fillol (RAC) → **Gustavo Adolfo Moriconi (GIM)**. Tuyo: fórmula 16.º, partidos 6.º; nuevo: fórmula 1.º, partidos 2.º. Gustavo Adolfo Moriconi: 38 PJ, 0,79 goles en contra cada 90', 15 invictas

Dudas, queda el tuyo (8):
- **1936**: queda Juan Yustrich (BOC) (fórmula 10.º, partidos 1.º); la fórmula prefiere a Juan Estrada (HUR) (fórmula 1.º, partidos 3.º: 32 PJ, 1,25 goles en contra cada 90', 7 invictas); los partidos, al tuyo
- **1939**: queda Fernando Bello (IND) (fórmula 12.º, partidos 1.º); la fórmula prefiere a Juan Estrada (BOC) (fórmula 1.º, partidos 2.º: 29 PJ, 1,24 goles en contra cada 90', 10 invictas); los partidos, al tuyo
- **1955**: queda Rogelio Domínguez (RAC) (fórmula 7.º, partidos 1.º); la fórmula prefiere a Amadeo Carrizo (RIV) (fórmula 1.º, partidos 2.º: 30 PJ, 1,17 goles en contra cada 90', 9 invictas [campeón]); los partidos, al tuyo
- **1965**: queda Amadeo Carrizo (RIV) (fórmula 18.º, partidos 1.º); la fórmula prefiere a Ediberto Luis Righi (BAN) (fórmula 2.º, partidos 3.º: 34 PJ, 0,94 goles en contra cada 90', 14 invictas); los partidos, al tuyo
- **1966**: queda Amadeo Carrizo (RIV) (fórmula 9.º, partidos 1.º); la fórmula prefiere a Carlos Adolfo Buttice (SLO) (fórmula 1.º, partidos 4.º: 38 PJ, 0,89 goles en contra cada 90', 15 invictas); los partidos, al tuyo
- **1982**: queda Hugo Orlando Gatti (BOC), Olimpia de Plata (fórmula 6.º, partidos 4.º); las dos miradas darían a Juan Carlos Ángel Delmenico (EST) (fórmula 1.º, partidos 1.º)
- **1986**: queda Nery Pumpido (RIV) (fórmula 18.º, partidos 1.º); la fórmula prefiere a Norberto Scoponi (NOB) (fórmula 2.º, partidos 2.º: 36 PJ, 0,83 goles en contra cada 90', 17 invictas [subcampeón]); los partidos, al tuyo
- **1988**: queda Norberto Scoponi (NOB) (fórmula 19.º, partidos 1.º); la fórmula prefiere a Ubaldo Fillol (RAC) (fórmula 2.º, partidos 3.º: 35 PJ, 0,91 goles en contra cada 90', 12 invictas); los partidos, al tuyo

Quedan (56): 1931, 1932, 1933, 1934, 1935, 1936, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988.

## Golden Boot

Sin cambios.

Quedan (59): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989.

## Playmaker

Cambia (7):
- **1977**: Ricardo Bochini (IND) → **Daniel Vicente Arico (COL)** (el tuyo no entra en la regla). Tuyo: fórmula —, partidos —; nuevo: fórmula 3.º, partidos 1.º. Daniel Vicente Arico: 52 PJ, 18 goles (pases estimados, candidatos del 09/12)
- **1978**: Diego Maradona (ARG) → **Alberto Alejandro Monzon (COL)** (el tuyo no entra en la regla). Tuyo: fórmula —, partidos —; nuevo: fórmula 2.º, partidos 1.º. Alberto Alejandro Monzon: 46 PJ, 6 goles (pases estimados, candidatos del 09/12)
- **1979**: Diego Maradona (ARG) → **Félix Orte (ROS)** (el tuyo no entra en la regla). Tuyo: fórmula —, partidos —; nuevo: fórmula 3.º, partidos 1.º. Félix Orte: 38 PJ, 10 goles (pases estimados, candidatos del 09/12)
- **1980**: Diego Maradona (ARG) → **Emilio Nicolás Commisso (RIV)** (el tuyo no entra en la regla). Tuyo: fórmula —, partidos —; nuevo: fórmula 3.º, partidos 1.º. Emilio Nicolás Commisso: 43 PJ, 5 goles (pases estimados, candidatos del 09/12) [campeón]
- **1981**: Diego Maradona (BOC) → **Emilio Nicolás Commisso (RIV)** (el tuyo no entra en la regla). Tuyo: fórmula —, partidos —; nuevo: fórmula 2.º, partidos 1.º. Emilio Nicolás Commisso: 41 PJ, 6 goles (pases estimados, candidatos del 09/12) [subcampeón]
- **1983**: Ricardo Bochini (IND) → **Rubens Enrique Navarro (SLO)** (el tuyo no entra en la regla). Tuyo: fórmula —, partidos —; nuevo: fórmula 3.º, partidos 1.º. Rubens Enrique Navarro: 43 PJ, 4 goles (pases estimados, candidatos del 09/12)
- **1989**: Ricardo Bochini (IND) → **Carlos Adolfo Ereros (ARG)** (el tuyo no entra en la regla). Tuyo: fórmula —, partidos —; nuevo: fórmula 2.º, partidos 1.º. Carlos Adolfo Ereros: 33 PJ, 5 goles (pases estimados, candidatos del 09/12)

Quedan (52): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1982, 1984, 1985, 1986, 1987, 1988.

## FMVP

Cambia (3):
- **1949**: Norberto Méndez (RAC) → **Llamil Simes (RAC)** (regla: el MVP nuevo es del campeón)
- **1950**: Norberto Méndez (RAC) → **Llamil Simes (RAC)** (regla: el MVP nuevo es del campeón)
- **1966**: Roberto Perfumo (RAC) → **Jaime Martinoli (RAC)** (regla: el MVP nuevo es del campeón)

Quedan (56): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989.

## ROY

Cambia (8):
- **1942**: Francisco de la Mata (SLO) → **Fortunato Ramón de Sagastizabal (EST)**. Tuyo: fórmula 21.º, partidos 4.º; nuevo: fórmula 1.º, partidos 3.º. Fortunato Ramón de Sagastizabal: 18 PJ, 11 goles, 5 pases de gol
- **1959**: Víctor Hugo Alarcón (EST) → **Julio Orfilio Acosta (FCO)**. Tuyo: fórmula 8.º, partidos 20.º; nuevo: fórmula 1.º, partidos 8.º. Julio Orfilio Acosta: 23 PJ, 10 goles, 4 pases de gol
- **1962**: Enrique Fernández (ROS) → **Adalberto Marchesi (HUR)**. Tuyo: fórmula 3.º, partidos 5.º; nuevo: fórmula 1.º, partidos 3.º. Adalberto Marchesi: 13 PJ, 11 goles, 2 pases de gol
- **1967**: Jorge Recio (PLA) → **Héctor Salvador Minniti (LAN)**. Tuyo: fórmula 7.º, partidos 3.º; nuevo: fórmula 2.º, partidos 2.º. Héctor Salvador Minniti: 31 PJ, 10 goles
- **1971**: Santiago Santamaría (NOB) → **Héctor Hugo Eugui (ARG)**. Tuyo: fórmula 5.º, partidos 16.º; nuevo: fórmula 1.º, partidos 9.º. Héctor Hugo Eugui: 31 PJ, 11 goles
- **1974**: Daniel Alberto Passarella (RIV) → **Oscar Fachetti (TAL)**. Tuyo: fórmula 17.º, partidos 3.º; nuevo: fórmula 1.º, partidos 2.º. Oscar Fachetti: 25 PJ (4 desde el banco), 11 goles (3 de penal)
- **1977**: Héctor Arrieta (IND) → **Lorenzo Ovidio Ojeda (LAN)**. Tuyo: fórmula 5.º, partidos 12.º; nuevo: fórmula 2.º, partidos 6.º. Lorenzo Ovidio Ojeda: 39 PJ (1 desde el banco), su club recibió 1,18 cada 90' con él, 1 gol
- **1984**: Enrique Borrelli (CHA) → **Gustavo Adrián Yalve (CHA)**. Tuyo: fórmula 4.º, partidos 5.º; nuevo: fórmula 1.º, partidos 2.º. Gustavo Adrián Yalve: 39 PJ (1 desde el banco), 11 goles

Dudas, queda el tuyo (14):
- **1933**: queda Martim (BOC) (fórmula 19.º, partidos 1.º); la fórmula prefiere a Federico Tello (RIV) (fórmula 4.º, partidos 3.º: 23 PJ, 9 goles, 8 pases de gol); los partidos, al tuyo
- **1935**: queda Domingos Da Guia (BOC) (fórmula 22.º, partidos 1.º); la fórmula prefiere a Luis Alberto Mata (IND) (fórmula 1.º, partidos 2.º: 27 PJ, 22 goles, 7 pases de gol [subcampeón]); los partidos, al tuyo
- **1949**: queda Roque Marrapodi (FCO) (fórmula 14.º, partidos 1.º); la fórmula prefiere a Elio Rubén Montaño (NOB) (fórmula 1.º, partidos 4.º: 24 PJ, 13 goles); los partidos, al tuyo
- **1952**: queda Rodolfo Micheli (IND) (fórmula 6.º, partidos 1.º); la fórmula prefiere a Héctor Mario Catoira (LAN) (fórmula 1.º, partidos 8.º: 22 PJ, 15 goles, 3 pases de gol); los partidos, al tuyo
- **1953**: queda Ernesto Sansone (VEL) (fórmula 2.º, partidos 1.º); la fórmula prefiere a Oscar Alberto Massei (ROS) (fórmula 1.º, partidos 2.º: 25 PJ, 13 goles, 3 pases de gol); los partidos, al tuyo
- **1961**: queda Moacir (RIV) (fórmula 2.º, partidos 3.º); la fórmula prefiere a Luis Eduardo Suárez (IND) (fórmula 1.º, partidos 8.º: 20 PJ, 13 goles); los partidos, al tuyo
- **1964**: queda Roberto Matosas (RIV) (fórmula 17.º, partidos 1.º); la fórmula prefiere a Fernando José Arean (SLO) (fórmula 1.º, partidos 3.º: 20 PJ, 9 goles, 4 pases de gol); los partidos, al tuyo
- **1968**: queda Sergio Villar (SLO) (fórmula 22.º, partidos 1.º); la fórmula prefiere a Edemir Araquem de Melo (HUR) (fórmula 1.º, partidos 5.º: 30 PJ (2 desde el banco), 13 goles (3 de penal)); los partidos, al tuyo
- **1970**: queda Ángel Landucci (ROS) (fórmula 5.º, partidos 1.º); la fórmula prefiere a Daniel José Tagliani (BAN) (fórmula 1.º, partidos 2.º: 39 PJ, su club recibió 1,06 cada 90' con él); los partidos, al tuyo
- **1976**: queda Abelardo Cheves (HUR) (fórmula 10.º, partidos 1.º); la fórmula prefiere a Pedro Alberto Coronel (STE) (fórmula 1.º, partidos 14.º: 39 PJ (2 desde el banco), 15 goles (5 de penal)); los partidos, al tuyo
- **1985**: queda Jorge Villazán (RIV) (fórmula 17.º, partidos 2.º); la fórmula prefiere a Victor Hugo Crema (ERC) (fórmula 1.º, partidos 4.º: 9 PJ, 5 goles); los partidos, al tuyo
- **1986**: queda Norberto Ortega Sánchez (SLO) (fórmula 2.º, partidos 1.º); la fórmula prefiere a Daniel Fabio Andrada (CDE) (fórmula 1.º, partidos 2.º: 31 PJ, 10 goles); los partidos, al tuyo
- **1987**: queda Miguel Ángel Colombatti (RAC) (fórmula 2.º, partidos 1.º); la fórmula prefiere a Franco Enrique Navarro (IND) (fórmula 1.º, partidos 2.º: 32 PJ (2 desde el banco), 17 goles); los partidos, al tuyo
- **1989**: queda Wilmar Cabrera (MAN) (fórmula 10.º, partidos 3.º); la fórmula prefiere a Lorenzo Oscar Saez (NOB) (fórmula 1.º, partidos 12.º: 28 PJ (4 desde el banco), 11 goles (1 de penal)); los partidos, al tuyo

Quedan (51): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1960, 1961, 1963, 1964, 1965, 1966, 1968, 1969, 1970, 1972, 1973, 1975, 1976, 1978, 1979, 1980, 1981, 1982, 1983, 1985, 1986, 1987, 1988, 1989.

## SUB

Cambia (15):
- **1934**: José Antonio Lamas (RIV) → **Arturo Naón (GIM)**. Tuyo: fórmula 15.º, partidos 9.º; nuevo: fórmula 1.º, partidos 1.º. Arturo Naón: 23 PJ, 25 goles (1 de penal), 2 pases de gol
- **1935**: Francisco Provvidente (BOC) → **Arsenio Erico (IND)**. Tuyo: fórmula 48.º, partidos 5.º; nuevo: fórmula 1.º, partidos 3.º. Arsenio Erico: 18 PJ, 22 goles (1 de penal), 2 pases de gol [subcampeón]
- **1938**: Alberto Lorenzo (SLO) → **Evaristo Barrera (RAC)**. Tuyo: fórmula 4.º, partidos 13.º; nuevo: fórmula 1.º, partidos 5.º. Evaristo Barrera: 18 PJ, 25 goles (2 de penal), 7 pases de gol
- **1944**: Osvaldo Bottini (VEL) → **Luciano Eufemio Agnolin (ATL)**. Tuyo: fórmula 3.º, partidos 5.º; nuevo: fórmula 1.º, partidos 2.º. Luciano Eufemio Agnolin: 18 PJ, 21 goles, 1 pase de gol
- **1945**: Federico Geronis (ROS) → **Tomás Pedaci (IND)**. Tuyo: fórmula 5.º, partidos 46.º; nuevo: fórmula 1.º, partidos 6.º. Tomás Pedaci: 16 PJ, 9 goles, 1 pase de gol
- **1947**: Héctor Rial (SLO) → **Ángel Labruna (RIV)**. Tuyo: fórmula 5.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Ángel Labruna: 18 PJ, 16 goles, 7 pases de gol [campeón]
- **1953**: Urbano Reynoso (LAN) → **Eduardo Ricagni (1926) (HUR)**. Tuyo: fórmula 2.º, partidos 20.º; nuevo: fórmula 1.º, partidos 3.º. Eduardo Ricagni: 12 PJ, 9 goles (3 de penal), 3 pases de gol
- **1956**: Alfredo Rojas (LAN) → **Urbano Reynoso (LAN)**. Tuyo: fórmula 3.º, partidos 6.º; nuevo: fórmula 1.º, partidos 1.º. Urbano Reynoso: 17 PJ, 12 goles, 4 pases de gol [subcampeón]
- **1960**: José Yudica (BOC) → **Oreste Osmar Corbatta (RAC)**. Tuyo: fórmula 5.º, partidos 4.º; nuevo: fórmula 1.º, partidos 1.º. Oreste Osmar Corbatta: 18 PJ, 14 goles (6 de penal), 8 pases de gol [lista 1961]
- **1961**: Aírton Diogo (ARG) → **Carlos Luis Borges (RAC)**. Tuyo: fórmula 3.º, partidos 25.º; nuevo: fórmula 1.º, partidos 1.º. Carlos Luis Borges: 13 PJ, 9 goles, 1 pase de gol [campeón]
- **1966**: Juan Carlos Lallana (RIV) → **Daniel Willington (VEL)**. Tuyo: fórmula 14.º, partidos 4.º; nuevo: fórmula 4.º, partidos 3.º. Daniel Willington: 14 PJ, 3 goles, 6 pases de gol
- **1970**: Antonio Cabrera (BOC) → **Enrique Alberto Cavoli (NOB)**. Tuyo: fórmula —, partidos 6.º; nuevo: fórmula 3.º, partidos 4.º. Enrique Alberto Cavoli: 21 PJ (14 desde el banco), 4 goles
- **1983**: Darío Campagna (ROS) → **Fabián Alberto Vázquez (VEL)**. Tuyo: fórmula 3.º, partidos 5.º; nuevo: fórmula 2.º, partidos 2.º. Fabián Alberto Vázquez: 32 PJ (22 desde el banco), 5 goles
- **1984**: Juan José López (1950) (ARG) → **José Carlos Fantaguzzi (FCO)**. Tuyo: fórmula 127.º, partidos 4.º; nuevo: fórmula 13.º, partidos 2.º. José Carlos Fantaguzzi: 30 PJ (18 desde el banco), 0 goles [campeón]
- **1989**: Patricio Mac Allister (EST) → **Sergio César Merlini (IND)**. Tuyo: fórmula 23.º, partidos 6.º; nuevo: fórmula 2.º, partidos 5.º. Sergio César Merlini: 24 PJ (18 desde el banco), 1 gol [campeón]

Dudas, queda el tuyo (10):
- **1936**: queda Genaro Canteli (SLO) (fórmula 6.º, partidos 14.º); la fórmula prefiere a Alberto Zozaya (EST) (fórmula 1.º, partidos 17.º: 20 PJ, 19 goles (1 de penal), 3 pases de gol); los partidos, al tuyo
- **1937**: queda Francisco Provvidente (BOC) (fórmula 12.º, partidos 4.º); la fórmula prefiere a Jaime Sarlanga (FCO) (fórmula 1.º, partidos 13.º: 18 PJ, 15 goles, 2 pases de gol); los partidos, al tuyo
- **1941**: queda Juan Carlos Muñoz (RIV) (fórmula 20.º, partidos 1.º); la fórmula prefiere a Jaime Sarlanga (BOC) (fórmula 1.º, partidos 6.º: 17 PJ, 18 goles (4 de penal)); los partidos, al tuyo
- **1942**: queda Roberto D'Alessandro (RIV) (fórmula 11.º, partidos 1.º); la fórmula prefiere a Fortunato Ramón de Sagastizabal (EST) (fórmula 2.º, partidos 2.º: 18 PJ, 11 goles, 5 pases de gol); los partidos, al tuyo
- **1950**: queda Manuel Blanco (RAC) (fórmula 14.º, partidos 1.º); la fórmula prefiere a Rubí Orlando Cerioni (QUI) (fórmula 1.º, partidos 12.º: 13 PJ, 11 goles (1 de penal), 1 pase de gol); los partidos, al tuyo
- **1957**: queda Osvaldo Biaggio (BOC) (fórmula 6.º, partidos 3.º); la fórmula prefiere a Yaya Rodríguez (BOC) (fórmula 1.º, partidos 4.º: 17 PJ, 8 goles, 2 pases de gol); los partidos, al tuyo
- **1965**: queda Norberto Menéndez (BOC) (fórmula 7.º, partidos 3.º); la fórmula prefiere a Ermindo Onega (RIV) (fórmula 2.º, partidos 4.º: 14 PJ, 6 goles (1 de penal), 1 pase de gol [subcampeón]); los partidos, al tuyo
- **1975**: queda Alejandro Sabella (RIV) (fórmula 4.º, partidos 4.º); la fórmula prefiere a Hugo Paulino Sánchez (BOC) (fórmula 1.º, partidos 8.º: 29 PJ (16 desde el banco), 11 goles); los partidos, al tuyo
- **1985**: queda Osvaldo Mattei (INS) (fórmula 1.º, partidos 11.º); los partidos prefieren a Juan José López (1950) (ARG) (fórmula 4.º, partidos 1.º: 11 PJ (8 desde el banco), 2 goles [campeón]); la fórmula, al tuyo
- **1986**: queda Néstor Gorosito (RIV) (fórmula 8.º, partidos 1.º); la fórmula prefiere a Osvaldo Mattei (INS) (fórmula 1.º, partidos 18.º: 23 PJ (19 desde el banco), 2 goles); los partidos, al tuyo

Quedan (44): 1931, 1932, 1933, 1936, 1937, 1939, 1940, 1941, 1942, 1943, 1946, 1948, 1949, 1950, 1951, 1952, 1954, 1955, 1957, 1958, 1959, 1962, 1963, 1964, 1965, 1967, 1968, 1969, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1985, 1986, 1987, 1988.

## MIP

Cambia (28):
- **1932**: Arturo Naón (GIM) → **Manuel Seoane (IND)**. Tuyo: fórmula —, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Manuel Seoane: 1931: 24 PJ, 12 goles, OVR 63 → 28 PJ, 22 goles, OVR 72 [subcampeón]
- **1935**: Ángel Eduardo Alfonso (LAN) → **Juan Estrada (HUR)**. Tuyo: fórmula —, partidos 9.º; nuevo: fórmula 27.º, partidos 2.º. Juan Estrada: 1934: 9 PJ, 0 goles, OVR 62 → 30 PJ, 0 goles, OVR 68
- **1939**: Rogelio Barros (CHA) → **Herminio Masantonio (HUR)**. Tuyo: fórmula 24.º, partidos 26.º; nuevo: fórmula 5.º, partidos 9.º. Herminio Masantonio: 1938: 32 PJ, 23 goles, OVR 75 → 35 PJ, 30 goles, OVR 78 [lista 1939, lista 1940; subcampeón]
- **1940**: Jaime Sarlanga (BOC) → **Rodolfo Danza (FCO)**. Tuyo: fórmula 62.º, partidos 7.º; nuevo: fórmula 1.º, partidos 5.º. Rodolfo Danza: 1939: 15 PJ, 3 goles, OVR 50 → 17 PJ, 11 goles, OVR 55
- **1941**: Jorge Alcalde (BAN) → **Julio Ezequiel Gagliardo (EST)**. Tuyo: fórmula —, partidos 17.º; nuevo: fórmula 2.º, partidos 3.º. Julio Ezequiel Gagliardo: 1940: 9 PJ, 2 goles, OVR 53 → 23 PJ, 15 goles, OVR 59
- **1944**: Ricardo Infante (EST) → **Juan Carlos Salvini (HUR)**. Tuyo: fórmula —, partidos 3.º; nuevo: fórmula 37.º, partidos 1.º. Juan Carlos Salvini: 1943: 21 PJ, 8 goles, OVR 58 → 28 PJ, 12 goles, OVR 63
- **1948**: Fernando Walter (GIM) → **Benjamín Santos (ROS)**. Tuyo: fórmula 5.º, partidos 37.º; nuevo: fórmula 1.º, partidos 3.º. Benjamín Santos: 1947: 28 PJ, 11 goles, OVR 65 → 20 PJ, 21 goles, OVR 71
- **1950**: Juan Silverio Oroz (GIM) → **Alberto Piovano (FCO)**. Tuyo: fórmula 4.º, partidos 18.º; nuevo: fórmula 2.º, partidos 4.º. Alberto Piovano: 1949: 16 PJ, 3 goles, OVR 53 → 31 PJ, 17 goles, OVR 61
- **1951**: José Barreiro (1920) (EST) → **Oscar Coll (PLA)**. Tuyo: fórmula 5.º, partidos 18.º; nuevo: fórmula 1.º, partidos 8.º. Oscar Coll: 1950: 18 PJ, 7 goles, OVR 53 → 26 PJ, 18 goles, OVR 61
- **1953**: Norberto Conde (VEL) → **Eliseo Prado (RIV)**. Tuyo: fórmula —, partidos 4.º; nuevo: fórmula 1.º, partidos 2.º. Eliseo Prado: 1952: 22 PJ, 13 goles, OVR 70 → 29 PJ, 21 goles, OVR 76 [campeón]
- **1956**: Oreste Osmar Corbatta (RAC) → **Carmelo Simeone (VEL)**. Tuyo: fórmula —, partidos 13.º; nuevo: fórmula 5.º, partidos 7.º. Carmelo Simeone: 1955: 14 PJ, 0 goles, OVR 49 → 20 PJ, 0 goles, OVR 56
- **1960**: Urbano Reynoso (GIM) → **Oreste Osmar Corbatta (RAC)**. Tuyo: fórmula 11.º, partidos 14.º; nuevo: fórmula 1.º, partidos 3.º. Oreste Osmar Corbatta: 1959: 21 PJ, 7 goles, OVR 75 → 18 PJ, 14 goles, OVR 76 [lista 1961]
- **1962**: Alfredo Rojas (GIM) → **Martín Canseco (ARG)**. Tuyo: fórmula —, partidos 21.º; nuevo: fórmula 2.º, partidos 7.º. Martín Canseco: 1961: 27 PJ, 3 goles, OVR 61 → 27 PJ, 12 goles, OVR 63
- **1963**: Pedro Prospitti (EST) → **Ermindo Onega (RIV)**. Tuyo: fórmula —, partidos 10.º; nuevo: fórmula 3.º, partidos 8.º. Ermindo Onega: 1962: 10 PJ, 2 goles, OVR 73 → 26 PJ, 13 goles, OVR 78 [lista 1964; subcampeón]
- **1967**: Ricardo Palma (ROS) → **Juan Ramón Verón (EST)**. Tuyo: fórmula 48.º, partidos 3.º; nuevo: fórmula 4.º, partidos 1.º. Juan Ramón Verón: 1966: 20 PJ, 0 goles, OVR 69 → 30 PJ, 13 goles, OVR 76 [lista 1967, lista 1968 3.º del podio; campeón]
- **1968**: Jorge Olmedo (1944) (HUR) → **Carlos José Veglio (SLO)**. Tuyo: fórmula 26.º, partidos 11.º; nuevo: fórmula 3.º, partidos 1.º. Carlos José Veglio: 1967: 17 PJ, 1 gol, OVR 56 → 28 PJ, 14 goles, OVR 64 [campeón]
- **1969**: Osvaldo José Lamelza (RAC) → **Héctor Raúl Pignani (GIM)**. Tuyo: fórmula 12.º, partidos 3.º; nuevo: fórmula 4.º, partidos 1.º. Héctor Raúl Pignani: 1968: 15 PJ, 2 goles, OVR 51 → 14 PJ, 9 goles, OVR 59
- **1971**: Carlos Alberto Vidal (1949) (FCO) → **Antonio García Ameijenda (SLO)**. Tuyo: fórmula —, partidos 30.º; nuevo: fórmula 3.º, partidos 2.º. Antonio García Ameijenda: 1970: 18 PJ, 0 goles, OVR 62 → 38 PJ, 11 goles, OVR 69
- **1973**: Rodolfo Domínguez (1951) (RAC) → **Juan Antonio Gómez Voglino (ATL)**. Tuyo: fórmula —, partidos 42.º; nuevo: fórmula 1.º, partidos 13.º. Juan Antonio Gómez Voglino: 1972: 36 PJ, 10 goles, OVR 69 → 49 PJ, 32 goles, OVR 73
- **1974**: Oscar Fornari (VEL) → **Pedro Rafael Confesor (AHZ)**. Tuyo: fórmula 16.º, partidos 12.º; nuevo: fórmula 3.º, partidos 10.º. Pedro Rafael Confesor: 1973: 21 PJ, 2 goles, OVR 47 → 18 PJ, 6 goles, OVR 51
- **1977**: Jorge Carlos Pellegrini (VEL) → **Roque Avallay (CHA)**. Tuyo: fórmula —, partidos 52.º; nuevo: fórmula 4.º, partidos 9.º. Roque Avallay: 1976: 36 PJ, 6 goles, OVR 62 → 58 PJ, 34 goles, OVR 65
- **1978**: José Luis Petti (PLA) → **Diego Maradona (ARG)**. Tuyo: fórmula 28.º, partidos 107.º; nuevo: fórmula 1.º, partidos 13.º. Diego Maradona: 1977: 49 PJ, 19 goles, OVR 74 → 35 PJ, 25 goles, OVR 82 [lista 1979 1.º del podio]
- **1979**: Héctor Chazarreta (ROS) → **Antonio Alzamendi (IND)**. Tuyo: fórmula 178.º, partidos 19.º; nuevo: fórmula 3.º, partidos 2.º. Antonio Alzamendi: 1978: 45 PJ, 12 goles, OVR 70 → 29 PJ, 17 goles, OVR 76
- **1980**: Edgardo Luis Paruzzo (TIG) → **Patricio José Hernandez (EST)**. Tuyo: fórmula —, partidos 17.º; nuevo: fórmula 1.º, partidos 7.º. Patricio José Hernandez: 1979: 23 PJ, 6 goles, OVR 66 → 45 PJ, 22 goles, OVR 73
- **1981**: José Luis Cuciuffo (TAL) → **Luis Amuchástegui (CAR)**. Tuyo: fórmula —, partidos 11.º; nuevo: fórmula 1.º, partidos 1.º. Luis Amuchástegui: 1980: 18 PJ, 5 goles, OVR 58 → 11 PJ, 12 goles, OVR 63
- **1982**: Néstor Di Luca (HUR) → **Roberto Gasparini (CAR)**. Tuyo: fórmula —, partidos 19.º; nuevo: fórmula 1.º, partidos 7.º. Roberto Gasparini: 1981: 14 PJ, 4 goles, OVR 64 → 53 PJ, 28 goles, OVR 74
- **1984**: Omar Alberto Alegre (PLA) → **Ángel Guillermo Hoyos (TAL)**. Tuyo: fórmula —, partidos 46.º; nuevo: fórmula 3.º, partidos 4.º. Ángel Guillermo Hoyos: 1983: 24 PJ, 2 goles, OVR 57 → 40 PJ, 15 goles, OVR 62
- **1986**: Omar Alberto Bastia (GIM) → **Daniel Guadalupe Pighin (GIM)**. Tuyo: fórmula —, partidos 34.º; nuevo: fórmula 1.º, partidos 16.º. Daniel Guadalupe Pighin: 1985: 9 PJ, 0 goles, OVR 44 → 25 PJ, 0 goles, OVR 52

Dudas, queda el tuyo (15):
- **1936**: queda José Manuel Moreno (RIV) (fórmula —, partidos 1.º); la fórmula prefiere a Eibar Ríos (TIG) (fórmula 1.º, partidos 25.º: 1935: 32 PJ, 6 goles, OVR 49 → 29 PJ, 15 goles, OVR 53); los partidos, al tuyo
- **1938**: queda Florencio Caffaratti (VEL) (fórmula —, partidos 2.º); la fórmula prefiere a Vicente de la Mata (IND) (fórmula 2.º, partidos 4.º: 1937: 27 PJ, 15 goles, OVR 71 → 28 PJ, 27 goles, OVR 78 [lista 1938, lista 1939; campeón]); los partidos, al tuyo
- **1942**: queda Rinaldo Martino (SLO) (fórmula —, partidos 1.º); la fórmula prefiere a Adolfo Pedernera (RIV) (fórmula 1.º, partidos 6.º: 1941: 21 PJ, 13 goles, OVR 79 → 24 PJ, 23 goles, OVR 83 [lista 1942 2.º del podio, lista 1943; campeón]); los partidos, al tuyo
- **1943**: queda Raúl Frutos (PLA) (fórmula —, partidos 1.º); la fórmula prefiere a Ángel Labruna (RIV) (fórmula 1.º, partidos 2.º: 1942: 28 PJ, 15 goles, OVR 81 → 23 PJ, 23 goles, OVR 84 [lista 1943, lista 1944; subcampeón]); los partidos, al tuyo
- **1949**: queda Juan José Pizzuti (BAN) (fórmula —, partidos 1.º); la fórmula prefiere a Santiago Vernazza (PLA) (fórmula 1.º, partidos 2.º: 1948: 22 PJ, 9 goles, OVR 62 → 31 PJ, 20 goles, OVR 71); los partidos, al tuyo
- **1952**: queda Ernesto Álvarez (BAN) (fórmula 8.º, partidos 4.º); la fórmula prefiere a Pablo Ignacio Dupuy (ATL) (fórmula 1.º, partidos 14.º: 1951: 10 PJ, 3 goles, OVR 32 → 20 PJ, 13 goles, OVR 40); los partidos, al tuyo
- **1955**: queda Francisco Loiácono (GIM) (fórmula —, partidos 2.º); la fórmula prefiere a Oscar Alberto Massei (ROS) (fórmula 3.º, partidos 15.º: 1954: 28 PJ, 10 goles, OVR 59 → 27 PJ, 21 goles, OVR 63); los partidos, al tuyo
- **1961**: queda Paulo Valentim (BOC) (fórmula 2.º, partidos 6.º); la fórmula prefiere a César Luis Menotti (ROS) (fórmula 1.º, partidos 7.º: 1960: 14 PJ, 5 goles, OVR 49 → 22 PJ, 14 goles, OVR 60); los partidos, al tuyo
- **1964**: queda Juan Carlos Cárdenas (RAC) (fórmula —, partidos 2.º); la fórmula prefiere a José Rafael Albrecht (SLO) (fórmula 1.º, partidos 9.º: 1963: 25 PJ, 2 goles, OVR 67 → 21 PJ, 8 goles, OVR 69); los partidos, al tuyo
- **1966**: queda Roberto Salomone (ATL) (fórmula —, partidos 3.º); la fórmula prefiere a Jaime Martinoli (RAC) (fórmula 2.º, partidos 5.º: 1965: 20 PJ, 5 goles, OVR 64 → 36 PJ, 18 goles, OVR 73 [campeón]); los partidos, al tuyo
- **1975**: queda José Luis Saldaño (COL) (fórmula —, partidos 6.º); la fórmula prefiere a Sergio Apolo Robles (NOB) (fórmula 1.º, partidos 8.º: 1974: 34 PJ, 6 goles, OVR 64 → 30 PJ, 19 goles, OVR 67); los partidos, al tuyo
- **1976**: queda Sergio Fortunato (RAC) (fórmula 7.º, partidos 5.º); la fórmula prefiere a Daniel Alberto Passarella (RIV) (fórmula 1.º, partidos 28.º: 1975: 29 PJ, 9 goles, OVR 75 → 35 PJ, 24 goles, OVR 80 [lista 1976, lista 1977; subcampeón]); los partidos, al tuyo
- **1983**: queda Oscar Agonil (FCO) (fórmula 15.º, partidos 2.º); la fórmula prefiere a José Daniel Ponce (EST) (fórmula 2.º, partidos 17.º: 1982: 52 PJ, 4 goles, OVR 70 → 38 PJ, 9 goles, OVR 71 [subcampeón]); los partidos, al tuyo
- **1988**: queda Juan Manuel Ramos (CAR) (fórmula —, partidos 1.º); la fórmula prefiere a Roque Alfaro (NOB) (fórmula 4.º, partidos 2.º: 1987: 13 PJ, 0 goles, OVR 71 → 38 PJ, 14 goles, OVR 75 [campeón]); los partidos, al tuyo
- **1989**: queda Juan Ramón Comas (CAR) (fórmula —, partidos 1.º); la fórmula prefiere a Néstor Gorosito (SLO) (fórmula 1.º, partidos 2.º: 1988: 16 PJ, 0 goles, OVR 63 → 37 PJ, 20 goles, OVR 71); los partidos, al tuyo

Quedan (30): 1933, 1934, 1936, 1937, 1938, 1942, 1943, 1945, 1946, 1947, 1949, 1952, 1954, 1955, 1957, 1958, 1959, 1961, 1964, 1965, 1966, 1970, 1972, 1975, 1976, 1983, 1985, 1987, 1988, 1989.

## STR

Cambia (5):
- **1955**: Francisco Loiácono (GIM) → **Oscar Alberto Massei (ROS)**. Tuyo: fórmula 2.º, partidos 5.º; nuevo: fórmula 1.º, partidos 1.º. Oscar Alberto Massei: 27 PJ, 21 goles, 2 pases de gol
- **1975**: Carlos Morete (RIV) → **Mario Alberto Kempes (ROS)**. Tuyo: fórmula 2.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Mario Alberto Kempes: 49 PJ, 35 goles (8 de penal) [lista 1976]
- **1976**: José Luis Saldaño (HUR) → **Daniel Ricardo Astegiano (IND)**. Tuyo: fórmula 4.º, partidos 2.º; nuevo: fórmula 3.º, partidos 1.º. Daniel Ricardo Astegiano: 42 PJ, 24 goles (1 de penal)
- **1979**: Guillermo Trama (ROS) → **Sergio Fortunato (EST)**. Tuyo: fórmula 2.º, partidos 3.º; nuevo: fórmula 1.º, partidos 2.º. Sergio Fortunato: 24 PJ, 20 goles (2 de penal)
- **1981**: Carlos Bianchi (VEL) → **Miguel Ángel Brindisi (BOC)**. Tuyo: fórmula 5.º, partidos 3.º; nuevo: fórmula 2.º, partidos 1.º. Miguel Ángel Brindisi: 45 PJ, 19 goles (2 de penal) [campeón]

Dudas, queda el tuyo (1):
- **1980**: queda Ramón Díaz (RIV) (fórmula 2.º, partidos 1.º); la fórmula prefiere a Humberto Rafael Bravo (TAL) (fórmula 1.º, partidos 2.º: 47 PJ, 25 goles); los partidos, al tuyo

Quedan (54): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1956, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1977, 1978, 1980, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989.

## WNG

Cambia (9):
- **1932**: Carlos Peucelle (RIV) → **Gabriel Magán (SLO)**. Tuyo: fórmula 4.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Gabriel Magán: 32 PJ, 24 goles, 7 pases de gol
- **1935**: Rubén Cavadini (SLO) → **Carlos Peucelle (RIV)**. Tuyo: fórmula 4.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Carlos Peucelle: 32 PJ, 10 goles, 11 pases de gol [lista 1936]
- **1945**: Félix Loustau (RIV) → **Mario Boyé (BOC)**. Tuyo: fórmula 7.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Mario Boyé: 27 PJ, 19 goles (1 de penal), 9 pases de gol [lista 1946; subcampeón]
- **1952**: Félix Loustau (RIV) → **Santiago Vernazza (RIV)**. Tuyo: fórmula 8.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Santiago Vernazza: 30 PJ, 18 goles (5 de penal), 5 pases de gol [campeón]
- **1960**: Roberto Zárate (RIV) → **Oreste Osmar Corbatta (RAC)**. Tuyo: fórmula 2.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Oreste Osmar Corbatta: 18 PJ, 14 goles (6 de penal), 8 pases de gol [lista 1961]
- **1976**: René Houseman (HUR) → **Daniel Bertoni (IND)**. Tuyo: fórmula 10.º, partidos 3.º; nuevo: fórmula 3.º, partidos 2.º. Daniel Bertoni: 42 PJ, 21 goles [lista 1977]
- **1979**: Félix Orte (ROS) → **Antonio Alzamendi (IND)**. Tuyo: fórmula 3.º, partidos 3.º; nuevo: fórmula 1.º, partidos 1.º. Antonio Alzamendi: 29 PJ, 17 goles
- **1983**: Jorge Burruchaga (IND) → **Víctor Ramos (NOB)**. Tuyo: fórmula 2.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Víctor Ramos: 48 PJ, 36 goles (6 de penal)
- **1988**: Rubén Paz (RAC) → **José Luis Rodríguez (1965) (CDE)**. Tuyo: fórmula 10.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. José Luis Rodríguez: 34 PJ, 18 goles (3 de penal)

Dudas, queda el tuyo (8):
- **1947**: queda Félix Loustau (RIV) (fórmula 3.º, partidos 1.º); la fórmula prefiere a Mario Boyé (BOC) (fórmula 1.º, partidos 2.º: 26 PJ, 18 goles, 5 pases de gol [lista 1947; subcampeón]); los partidos, al tuyo
- **1950**: queda Ezra Sued (RAC) (fórmula 11.º, partidos 1.º); la fórmula prefiere a Santiago Vernazza (PLA) (fórmula 1.º, partidos 5.º: 33 PJ, 18 goles (4 de penal), 5 pases de gol); los partidos, al tuyo
- **1965**: queda Oscar Más (RIV) (fórmula 2.º, partidos 1.º); la fórmula prefiere a Juan Carlos Carone (VEL) (fórmula 1.º, partidos 2.º: 34 PJ, 19 goles, 3 pases de gol); los partidos, al tuyo
- **1973**: queda René Houseman (HUR) (fórmula 4.º, partidos 1.º); la fórmula prefiere a Omar Larrosa (HUR) (fórmula 1.º, partidos 2.º: 47 PJ, 16 goles (8 de penal) [campeón]); los partidos, al tuyo
- **1978**: queda Luis Andreuchi (QUI) (fórmula 3.º, partidos 1.º); la fórmula prefiere a Sergio Fortunato (EST) (fórmula 1.º, partidos 2.º: 50 PJ, 29 goles (4 de penal)); los partidos, al tuyo
- **1984**: queda José Antonio Castro (ARG) (fórmula 3.º, partidos 1.º); la fórmula prefiere a Claudio Morresi (HUR) (fórmula 1.º, partidos 5.º: 44 PJ, 19 goles (4 de penal)); los partidos, al tuyo
- **1985**: queda Jorge Alberto Comas (1960) (VEL) (fórmula 5.º, partidos 1.º); la fórmula prefiere a Luis Amuchástegui (RIV) (fórmula 3.º, partidos 2.º: 12 PJ, 9 goles); los partidos, al tuyo
- **1986**: queda Luis Amuchástegui (RIV) (fórmula 8.º, partidos 1.º); la fórmula prefiere a José Luis Rodríguez (1965) (CDE) (fórmula 1.º, partidos 2.º: 35 PJ, 14 goles (1 de penal)); los partidos, al tuyo

Quedan (50): 1931, 1933, 1934, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1946, 1947, 1948, 1949, 1950, 1951, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1977, 1978, 1980, 1981, 1982, 1984, 1985, 1986, 1987, 1989.

## N10

Cambia (5):
- **1949**: Norberto Méndez (RAC) → **Llamil Simes (RAC)**. Tuyo: fórmula 7.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Llamil Simes: 31 PJ, 26 goles, 11 pases de gol [lista 1949; campeón]
- **1950**: Norberto Méndez (RAC) → **Llamil Simes (RAC)**. Tuyo: fórmula 10.º, partidos 2.º; nuevo: fórmula 4.º, partidos 1.º. Llamil Simes: 31 PJ, 19 goles, 5 pases de gol [campeón]
- **1962**: César Luis Menotti (ROS) → **José Sanfilippo (SLO)**. Tuyo: fórmula 2.º, partidos 3.º; nuevo: fórmula 1.º, partidos 1.º. José Sanfilippo: 27 PJ, 23 goles (7 de penal), 1 pase de gol
- **1967**: Daniel Willington (VEL) → **Bernardo Acosta (LAN)**. Tuyo: fórmula 2.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Bernardo Acosta: 36 PJ, 23 goles
- **1989**: Ricardo Bochini (IND) → **Rubén Darío Insúa (IND)**. Tuyo: fórmula 5.º, partidos 3.º; nuevo: fórmula 1.º, partidos 1.º. Rubén Darío Insúa: 38 PJ, 11 goles (1 de penal) [campeón]

Dudas, queda el tuyo (7):
- **1941**: queda José Manuel Moreno (RIV) (fórmula 2.º, partidos 1.º); la fórmula prefiere a José Belermino Canteli (NOB) (fórmula 1.º, partidos 2.º: 30 PJ, 31 goles (1 de penal), 2 pases de gol); los partidos, al tuyo
- **1953**: queda Ángel Labruna (RIV) (fórmula 5.º, partidos 1.º); la fórmula prefiere a Eliseo Prado (RIV) (fórmula 1.º, partidos 2.º: 29 PJ, 21 goles (2 de penal), 8 pases de gol [campeón]); los partidos, al tuyo
- **1956**: queda Enrique Omar Sivori (RIV) (fórmula 6.º, partidos 2.º); la fórmula prefiere a Ernesto Grillo (IND) (fórmula 2.º, partidos 5.º: 28 PJ, 17 goles, 2 pases de gol); los partidos, al tuyo
- **1969**: queda Leonardo Recúpero (CHA) (fórmula 3.º, partidos 1.º); la fórmula prefiere a Eduardo Raúl Flores (EST) (fórmula 1.º, partidos 2.º: 19 PJ, 12 goles); los partidos, al tuyo
- **1973**: queda Carlos Babington (HUR) (fórmula 5.º, partidos 1.º); la fórmula prefiere a Juan Antonio Gómez Voglino (ATL) (fórmula 1.º, partidos 3.º: 49 PJ, 32 goles (10 de penal)); los partidos, al tuyo
- **1982**: queda Jorge Burruchaga (IND) (fórmula 3.º, partidos 1.º); la fórmula prefiere a Roberto Gasparini (CAR) (fórmula 1.º, partidos 2.º: 53 PJ, 28 goles (14 de penal)); los partidos, al tuyo
- **1985**: queda Mario Hernán Videla (ARG) (fórmula 11.º, partidos 1.º); la fórmula prefiere a Mario Finarolli (TEM) (fórmula 1.º, partidos 2.º: 10 PJ, 5 goles); los partidos, al tuyo

Quedan (54): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1961, 1963, 1964, 1965, 1966, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988.

## MID

Cambia (6):
- **1931**: Esteban Malazzo (RIV) → **Manuel Dañil (RIV)**. Tuyo: fórmula 215.º, partidos 2.º; nuevo: fórmula 9.º, partidos 1.º. Manuel Dañil: 28 PJ, 0 goles, 2 pases de gol
- **1961**: Roberto Blanco (RAC) → **Antonio Rattín (BOC)**. Tuyo: fórmula 92.º, partidos 2.º; nuevo: fórmula 2.º, partidos 1.º. Antonio Rattín: 30 PJ, 1 gol
- **1968**: Roberto Telch (SLO) → **Antonio Rattín (BOC)**. Tuyo: fórmula 12.º, partidos 4.º; nuevo: fórmula 1.º, partidos 3.º. Antonio Rattín: 36 PJ, 5 goles
- **1969**: Juan Carlos Rulli (RAC) → **Miguel Ángel Brindisi (HUR)**. Tuyo: fórmula 5.º, partidos 9.º; nuevo: fórmula 1.º, partidos 8.º. Miguel Ángel Brindisi: 35 PJ, 13 goles
- **1975**: Juan José López (1950) (RIV) → **Miguel Ángel Brindisi (HUR)**. Tuyo: fórmula 41.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Miguel Ángel Brindisi: 48 PJ, 26 goles (11 de penal)
- **1984**: Sergio Batista (ARG) → **Enzo Francescoli (RIV)**. Tuyo: fórmula 17.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Enzo Francescoli: 49 PJ, 29 goles (10 de penal) [lista 1984 3.º del podio]

Dudas, queda el tuyo (14):
- **1943**: queda Carlos Sosa (BOC) (fórmula 36.º, partidos 1.º); la fórmula prefiere a Ernesto Lazzatti (BOC) (fórmula 5.º, partidos 2.º: 30 PJ, 0 goles, 2 pases de gol [lista 1943; campeón]); los partidos, al tuyo
- **1946**: queda Ángel Zubieta (SLO) (fórmula 387.º, partidos 1.º); la fórmula prefiere a Néstor Rossi (RIV) (fórmula 7.º, partidos 3.º: 25 PJ, 2 goles [lista 1947]); los partidos, al tuyo
- **1949**: queda Norberto Yácono (RIV) (fórmula 480.º, partidos 1.º); la fórmula prefiere a Alberto Inocencio Rastelli (RAC) (fórmula 14.º, partidos 5.º: 30 PJ, 1 gol [campeón]); los partidos, al tuyo
- **1950**: queda Ernesto Gutiérrez (RAC) (fórmula 249.º, partidos 1.º); la fórmula prefiere a Alberto Inocencio Rastelli (RAC) (fórmula 16.º, partidos 3.º: 28 PJ, 2 goles, 1 pase de gol [campeón]); los partidos, al tuyo
- **1952**: queda Ernesto Gutiérrez (RAC) (fórmula 223.º, partidos 1.º); la fórmula prefiere a Eliseo Mouriño (BAN) (fórmula 5.º, partidos 6.º: 27 PJ, 1 gol, 1 pase de gol); los partidos, al tuyo
- **1957**: queda Oscar Mantegari (RIV) (fórmula 236.º, partidos 1.º); la fórmula prefiere a Néstor Rossi (RIV) (fórmula 17.º, partidos 2.º: 19 PJ, 0 goles [lista 1957; campeón]); los partidos, al tuyo
- **1966**: queda Juan Carlos Rulli (RAC) (fórmula 21.º, partidos 1.º); la fórmula prefiere a Roberto Telch (SLO) (fórmula 2.º, partidos 4.º: 34 PJ, 2 goles, 5 pases de gol); los partidos, al tuyo
- **1967**: queda Carlos Pachamé (EST) (fórmula 6.º, partidos 1.º); la fórmula prefiere a Eduardo Collado (FCO) (fórmula 2.º, partidos 12.º: 31 PJ, 10 goles (2 de penal)); los partidos, al tuyo
- **1970**: queda Ángel Landucci (ROS) (fórmula 3.º, partidos 2.º); la fórmula prefiere a Raúl Alberto Poncio (CHA) (fórmula 1.º, partidos 4.º: 39 PJ, 4 goles); los partidos, al tuyo
- **1974**: queda Miguel Ángel Raimondo (IND), Olimpia de Plata (fórmula 9.º, partidos 6.º); las dos miradas darían a Gerónimo Saccardi (FCO) (fórmula 1.º, partidos 5.º)
- **1977**: queda Omar Larrosa (IND) (fórmula 18.º, partidos 1.º); la fórmula prefiere a Pedro Larraquy (VEL) (fórmula 1.º, partidos 5.º: 47 PJ, 12 goles); los partidos, al tuyo
- **1980**: queda Juan José López (1950) (RIV) (fórmula 27.º, partidos 2.º); la fórmula prefiere a Jorge Daniel Ribolzi (BOC) (fórmula 1.º, partidos 18.º: 36 PJ, 13 goles (10 de penal)); los partidos, al tuyo
- **1983**: queda Claudio Marangoni (IND) (fórmula 7.º, partidos 1.º); la fórmula prefiere a Carlos Alberto Acuña (NCH) (fórmula 1.º, partidos 15.º: 45 PJ, 14 goles (5 de penal)); los partidos, al tuyo
- **1985**: queda Sergio Batista (ARG) (fórmula 41.º, partidos 1.º); la fórmula prefiere a Claudio Morresi (HUR) (fórmula 1.º, partidos 9.º: 9 PJ, 5 goles (3 de penal)); los partidos, al tuyo

Quedan (53): 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1962, 1963, 1964, 1965, 1966, 1967, 1970, 1971, 1972, 1973, 1974, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1985, 1986, 1987, 1988, 1989.

## FB

Cambia (3):
- **1969**: Silvio Marzolini (BOC) → **Rubén Suñé (BOC)**. Tuyo: fórmula 5.º, partidos 2.º; nuevo: fórmula 1.º, partidos 1.º. Rubén Suñé: 39 PJ, su club recibió 0,54 cada 90' con él, 8 goles [campeón]
- **1977**: José Antonio Lencina (IND) → **José Jorge González (ROS)**. Tuyo: fórmula 40.º, partidos 5.º; nuevo: fórmula 3.º, partidos 2.º. José Jorge González: 55 PJ, su club recibió 0,85 cada 90' con él, 3 goles
- **1983**: Néstor Clausen (IND) → **Oscar Agonil (FCO)**. Tuyo: fórmula 32.º, partidos 3.º; nuevo: fórmula 1.º, partidos 1.º. Oscar Agonil: 46 PJ, su club recibió 0,75 cada 90' con él, 2 goles

Dudas, queda el tuyo (14):
- **1968**: queda Antonio Rosl (SLO) (fórmula 13.º, partidos 1.º); la fórmula prefiere a Rubén Suñé (BOC) (fórmula 1.º, partidos 6.º: 32 PJ, su club recibió 0,56 cada 90' con él, 7 goles); los partidos, al tuyo
- **1970**: queda Rubén Suñé (BOC) (fórmula 5.º, partidos 1.º); la fórmula prefiere a Franco Frassoldatti (CHA) (fórmula 1.º, partidos 3.º: 40 PJ, su club recibió 1,07 cada 90' con él, 2 goles); los partidos, al tuyo
- **1972**: queda Rubén Glaría (SLO) (fórmula 21.º, partidos 2.º); la fórmula prefiere a Enrique Ernesto Wolff (RAC) (fórmula 1.º, partidos 4.º: 41 PJ, su club recibió 1,28 cada 90' con él, 13 goles); los partidos, al tuyo
- **1973**: queda Jorge Carrascosa (HUR) (fórmula 23.º, partidos 1.º); la fórmula prefiere a Ricardo Pavoni (IND) (fórmula 2.º, partidos 10.º: 32 PJ, su club recibió 1,16 cada 90' con él, 10 goles); los partidos, al tuyo
- **1974**: queda José Jorge González (ROS) (fórmula 14.º, partidos 1.º); la fórmula prefiere a Ricardo Pavoni (IND) (fórmula 1.º, partidos 7.º: 40 PJ, su club recibió 1,20 cada 90' con él, 15 goles); los partidos, al tuyo
- **1975**: queda Pablo Agustín Comelles (RIV) (fórmula 12.º, partidos 2.º); la fórmula prefiere a Franco Frassoldatti (EST) (fórmula 2.º, partidos 3.º: 56 PJ, su club recibió 1,09 cada 90' con él, 6 goles [subcampeón]); los partidos, al tuyo
- **1976**: queda Jorge Carrascosa (HUR) (fórmula 42.º, partidos 2.º); la fórmula prefiere a Víctor Bottaniz (UNI) (fórmula 2.º, partidos 8.º: 47 PJ, su club recibió 1,09 cada 90' con él, 2 goles); los partidos, al tuyo
- **1978**: queda Víctor Bottaniz (UNI) (fórmula 10.º, partidos 1.º); la fórmula prefiere a Jorge Alberto García (ROS) (fórmula 1.º, partidos 7.º: 51 PJ, su club recibió 0,85 cada 90' con él, 2 goles); los partidos, al tuyo
- **1979**: queda Eduardo Saporiti (RIV) (fórmula 23.º, partidos 1.º); la fórmula prefiere a Víctor Bottaniz (UNI) (fórmula 4.º, partidos 4.º: 34 PJ, su club recibió 1,18 cada 90' con él, 1 gol [subcampeón]); los partidos, al tuyo
- **1980**: queda Alberto Tarantini (RIV) (fórmula 28.º, partidos 1.º); la fórmula prefiere a Osvaldo Cortés (PLA) (fórmula 1.º, partidos 4.º: 48 PJ, su club recibió 0,92 cada 90' con él); los partidos, al tuyo
- **1981**: queda Oscar Garré (FCO) (fórmula 5.º, partidos 1.º); la fórmula prefiere a Víctor Bottaniz (UNI) (fórmula 1.º, partidos 18.º: 40 PJ, su club recibió 1,07 cada 90' con él, 2 goles); los partidos, al tuyo
- **1984**: queda Oscar Garré (FCO) (fórmula 15.º, partidos 2.º); la fórmula prefiere a Lucio Román del Mul (CAR) (fórmula 1.º, partidos 6.º: 44 PJ, su club recibió 0,95 cada 90' con él); los partidos, al tuyo
- **1986**: queda Alejandro Montenegro (RIV) (fórmula 34.º, partidos 1.º); la fórmula prefiere a Luis Rogelio Luquez (GIM) (fórmula 2.º, partidos 12.º: 35 PJ, su club recibió 0,95 cada 90' con él); los partidos, al tuyo
- **1988**: queda Roberto Sensini (NOB) (fórmula 35.º, partidos 1.º); la fórmula prefiere a Oscar Agonil (FCO) (fórmula 1.º, partidos 6.º: 36 PJ, su club recibió 0,86 cada 90' con él); los partidos, al tuyo

Quedan (25): 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1978, 1979, 1980, 1981, 1982, 1984, 1985, 1986, 1987, 1988, 1989.

## CB

Cambia (5):
- **1957**: Pedro Dellacha (RAC) → **Federico Roberto Edwards (BOC)**. Tuyo: fórmula 21.º, partidos 5.º; nuevo: fórmula 6.º, partidos 3.º. Federico Roberto Edwards: 28 PJ, su club recibió 1,00 cada 90' con él
- **1969**: Julio Meléndez (BOC) → **Roberto Domingo Rogel (BOC)**. Tuyo: fórmula 17.º, partidos 2.º; nuevo: fórmula 4.º, partidos 1.º. Roberto Domingo Rogel: 37 PJ, su club recibió 0,55 cada 90' con él, 5 goles [campeón]
- **1970**: Ángel Hugo Bargas (CHA) → **José Rafael Albrecht (SLO)**. Tuyo: fórmula 8.º, partidos 3.º; nuevo: fórmula 2.º, partidos 2.º. José Rafael Albrecht: 34 PJ, su club recibió 1,07 cada 90' con él, 14 goles
- **1971**: Miguel Ángel López (1942) (IND) → **Francisco Pedro Manuel Sa (IND)**. Tuyo: fórmula 20.º, partidos 2.º; nuevo: fórmula 6.º, partidos 1.º. Francisco Pedro Manuel Sa: 44 PJ, su club recibió 0,84 cada 90' con él, 2 goles [campeón]
- **1987**: Jorge Theiler (NOB) → **Héctor Cúper (FCO)**. Tuyo: fórmula 13.º, partidos 3.º; nuevo: fórmula 1.º, partidos 1.º. Héctor Cúper: 38 PJ, su club recibió 0,84 cada 90' con él

Dudas, queda el tuyo (16):
- **1933**: queda Alberto Cuello (RIV) (fórmula 13.º, partidos 3.º); la fórmula prefiere a Fermín Díaz de Lecea (IND) (fórmula 3.º, partidos 5.º: 32 PJ, su club recibió 1,19 cada 90' con él); los partidos, al tuyo
- **1938**: queda Sabino Coletta (IND) (fórmula 17.º, partidos 1.º); la fórmula prefiere a Víctor Valussi (BOC) (fórmula 1.º, partidos 5.º: 31 PJ, su club recibió 1,68 cada 90' con él); los partidos, al tuyo
- **1939**: queda Sabino Coletta (IND) (fórmula 22.º, partidos 1.º); la fórmula prefiere a Víctor Valussi (BOC) (fórmula 1.º, partidos 5.º: 34 PJ, su club recibió 1,18 cada 90' con él); los partidos, al tuyo
- **1943**: queda José Marante (BOC) (fórmula 27.º, partidos 1.º); la fórmula prefiere a Jorge Alberti (HUR) (fórmula 1.º, partidos 5.º: 30 PJ, su club recibió 1,70 cada 90' con él, 3 goles); los partidos, al tuyo
- **1946**: queda Oscar Basso (SLO) (fórmula 21.º, partidos 1.º); la fórmula prefiere a Ricardo Vaghi (RIV) (fórmula 3.º, partidos 3.º: 28 PJ, su club recibió 1,11 cada 90' con él); los partidos, al tuyo
- **1947**: queda Ricardo Vaghi (RIV) (fórmula 31.º, partidos 1.º); la fórmula prefiere a José Marante (BOC) (fórmula 7.º, partidos 2.º: 28 PJ, su club recibió 1,46 cada 90' con él [subcampeón]); los partidos, al tuyo
- **1948**: queda Juan Carlos Colman (1922) (NOB) (fórmula 6.º, partidos 3.º); la fórmula prefiere a Ángel Allegri (VEL) (fórmula 1.º, partidos 7.º: 24 PJ, su club recibió 1,38 cada 90' con él, 3 goles); los partidos, al tuyo
- **1953**: queda Alfredo Pérez (1929) (RIV) (fórmula 16.º, partidos 1.º); la fórmula prefiere a Pedro Dellacha (RAC) (fórmula 2.º, partidos 2.º: 30 PJ, su club recibió 1,33 cada 90' con él); los partidos, al tuyo
- **1955**: queda Pedro Dellacha (RAC) (fórmula 14.º, partidos 2.º); la fórmula prefiere a Juan Pío Barraza (IND) (fórmula 2.º, partidos 3.º: 29 PJ, su club recibió 0,97 cada 90' con él); los partidos, al tuyo
- **1965**: queda José Ramos Delgado (RIV) (fórmula 14.º, partidos 2.º); la fórmula prefiere a José Rafael Albrecht (SLO) (fórmula 1.º, partidos 5.º: 32 PJ, su club recibió 0,97 cada 90' con él, 10 goles); los partidos, al tuyo
- **1966**: queda Roberto Perfumo (RAC) (fórmula 34.º, partidos 1.º); la fórmula prefiere a Roberto Domingo Rogel (GIM) (fórmula 1.º, partidos 11.º: 38 PJ, su club recibió 1,08 cada 90' con él); los partidos, al tuyo
- **1972**: queda Ángel Hugo Bargas (CHA), Olimpia de Plata (fórmula 12.º, partidos 6.º); las dos miradas darían a Humberto Zuccarelli (COL) (fórmula 1.º, partidos 5.º)
- **1974**: queda Aurelio José Pascuttini (ROS) (fórmula 31.º, partidos 2.º); la fórmula prefiere a Juan Domingo Antonio Rocchia (FCO) (fórmula 1.º, partidos 11.º: 34 PJ, su club recibió 1,34 cada 90' con él, 10 goles); los partidos, al tuyo
- **1980**: queda Daniel Alberto Passarella (RIV) (fórmula 9.º, partidos 1.º); la fórmula prefiere a Edgardo Bauza (ROS) (fórmula 1.º, partidos 3.º: 56 PJ, su club recibió 1,07 cada 90' con él, 23 goles [subcampeón]); los partidos, al tuyo
- **1981**: queda Daniel Alberto Passarella (RIV) (fórmula 7.º, partidos 1.º); la fórmula prefiere a Edgardo Bauza (ROS) (fórmula 1.º, partidos 12.º: 43 PJ, su club recibió 1,21 cada 90' con él, 20 goles); los partidos, al tuyo
- **1988**: queda Jorge Pautasso (NOB) (fórmula 23.º, partidos 2.º); la fórmula prefiere a Carlos Gerardo Russo (GIM) (fórmula 2.º, partidos 5.º: 36 PJ, su club recibió 0,86 cada 90' con él, 9 goles); los partidos, al tuyo

Quedan (54): 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1945, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1958, 1959, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1967, 1968, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1988, 1989.

## TOTS-D

Cambia (20 lugares):
- **1931**: entra **Félix Venancio Pacheco (SLO)** por Armando Nery (EST). Sale: fórmula 16.º de los centrales, partidos 7.º; entra: fórmula 10.º de los centrales, partidos 4.º. Félix Venancio Pacheco: 30 PJ, su club recibió 1,50 cada 90' con él [subcampeón]
- **1945**: entra **Eduardo Enrique Rodríguez (RIV)** por José Marante (BOC). Sale: fórmula 10.º de los centrales, partidos 4.º; entra: fórmula 6.º de los centrales, partidos 2.º. Eduardo Enrique Rodríguez: 29 PJ, su club recibió 1,17 cada 90' con él [campeón]
- **1956**: entra **Oscar Antonio Huss (VEL)** por Jorge Carlos Mousegne (IND). Sale: fórmula 9.º de los centrales, partidos 10.º; entra: fórmula 2.º de los centrales, partidos 6.º. Oscar Antonio Huss: 28 PJ, su club recibió 1,43 cada 90' con él
- **1964**: entra **José Ramos Delgado (RIV)** por Roberto Ferreiro (IND). Sale: fórmula 17.º de los laterales, partidos 5.º; entra: fórmula 6.º de los centrales, partidos 4.º. José Ramos Delgado: 28 PJ, su club recibió 1,04 cada 90' con él [lista 1965]
- **1967**: entra **Roberto Matosas (RIV)** por David Acevedo (IND). Sale: fórmula 10.º de los centrales, partidos 9.º; entra: fórmula 2.º de los centrales, partidos 8.º. Roberto Matosas: 37 PJ, su club recibió 1,03 cada 90' con él, 7 goles
- **1967**: entra **Roberto Perfumo (RAC)** por Ricardo Pavoni (IND). Sale: fórmula 24.º de los laterales, partidos 4.º; entra: fórmula 4.º de los centrales, partidos 2.º. Roberto Perfumo: 27 PJ, su club recibió 0,78 cada 90' con él, 4 goles [lista 1967]
- **1969**: entra **Rubén Suñé (BOC)** por José Rafael Albrecht (SLO) (regla: el DPOY va a su equipo)
- **1969**: entra **Roberto Domingo Rogel (BOC)** por Julio Meléndez (BOC) (regla: el CB va a su equipo)
- **1971**: entra **Jorge Alberto Buzzo (CHA)** por José Demetrio Solorzano (NOB). Sale: fórmula 17.º de los centrales, partidos 9.º; entra: fórmula 1.º de los centrales, partidos 7.º. Jorge Alberto Buzzo: 47 PJ, su club recibió 0,97 cada 90' con él, 2 goles
- **1971**: entra **Franco Frassoldatti (CHA)** por Ricardo José de Rienzo (NOB). Sale: fórmula 29.º de los laterales, partidos 10.º; entra: fórmula 3.º de los laterales, partidos 8.º. Franco Frassoldatti: 44 PJ, su club recibió 0,95 cada 90' con él, 5 goles
- **1973**: entra **Roberto Domingo Rogel (BOC)** por Sergio Villar (SLO). Sale: fórmula 30.º de los laterales, partidos 12.º; entra: fórmula 3.º de los centrales, partidos 4.º. Roberto Domingo Rogel: 44 PJ, su club recibió 1,18 cada 90' con él, 3 goles
- **1974**: entra **Roberto Domingo Rogel (BOC)** por Miguel Alberto Nicolau (BOC). Sale: fórmula 12.º de los centrales, partidos 7.º; entra: fórmula 4.º de los centrales, partidos 2.º. Roberto Domingo Rogel: 46 PJ, su club recibió 0,99 cada 90' con él, 1 gol
- **1975**: entra **Daniel José Tagliani (VEL)** por Carlos Alberto Trullet (UNI). Sale: fórmula 21.º de los centrales, partidos 20.º; entra: fórmula 1.º de los centrales, partidos 17.º. Daniel José Tagliani: 56 PJ, su club recibió 1,13 cada 90' con él
- **1975**: entra **Rubén Oscar Pagnanini (EST)** por Roberto Mouzo (BOC). Sale: fórmula 16.º de los centrales, partidos 10.º; entra: fórmula 4.º de los laterales, partidos 7.º. Rubén Oscar Pagnanini: 54 PJ, su club recibió 1,18 cada 90' con él, 2 goles [subcampeón]
- **1977**: entra **José Jorge González (ROS)** por José Antonio Lencina (IND) (regla: el FB va a su equipo)
- **1982**: entra **Héctor Cúper (FCO)** por Juan Domingo Antonio Rocchia (FCO). Sale: fórmula 19.º de los centrales, partidos 7.º; entra: fórmula 3.º de los centrales, partidos 3.º. Héctor Cúper: 55 PJ, su club recibió 0,87 cada 90' con él, 8 goles [subcampeón]
- **1982**: entra **Miguel Ángel Gette (EST)** por Enzo Trossero (IND). Sale: fórmula 13.º de los centrales, partidos 9.º; entra: fórmula 2.º de los centrales, partidos 4.º. Miguel Ángel Gette: 48 PJ, su club recibió 0,62 cada 90' con él [campeón]
- **1984**: entra **Oscar Agonil (FCO)** por José Luis Pavoni (ARG). Sale: fórmula 18.º de los centrales, partidos 7.º; entra: fórmula 6.º de los laterales, partidos 3.º. Oscar Agonil: 47 PJ, su club recibió 0,58 cada 90' con él [campeón]
- **1984**: entra **Pedro Larraquy (VEL)** por Abel Herrera (EST). Sale: fórmula 26.º de los laterales, partidos 12.º; entra: fórmula 6.º de los centrales, partidos 9.º. Pedro Larraquy: 42 PJ, su club recibió 0,90 cada 90' con él, 6 goles
- **1989**: entra **José Alberto Batista (CDE)** por Mario Alfonso Ballarino (TAL). Sale: fórmula 6.º de los centrales, partidos 16.º; entra: fórmula 2.º de los laterales, partidos 10.º. José Alberto Batista: 38 PJ, su club recibió 0,82 cada 90' con él, 2 goles

Quedan igual (45 años): 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943, 1944, 1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1957, 1958, 1959, 1960, 1961, 1962, 1963, 1965, 1966, 1968, 1970, 1972, 1976, 1978, 1979, 1980, 1981, 1983, 1985, 1986, 1987, 1988.

## TOTS-M

Cambia (26 lugares):
- **1936**: entra **Ernesto Lazzatti (BOC)** por Antonio Sastre (1911) (IND). Sale: fórmula 1.º de los mediocentros, partidos 7.º; entra: fórmula 6.º de los volantes centrales, partidos 3.º. Ernesto Lazzatti: 28 PJ, 0 goles, 1 pase de gol
- **1939**: entra **Ángel Perucca (NOB)** por Jorge Antonio Titonell (HUR). Sale: fórmula 4.º de los laterales, partidos 9.º; entra: fórmula 1.º de los volantes centrales, partidos 6.º. Ángel Perucca: 34 PJ, 2 goles, 1 pase de gol
- **1941**: entra **Ernesto Lazzatti (BOC)** por Antonio Sastre (1911) (IND). Sale: fórmula 1.º de los mediocentros, partidos 7.º; entra: fórmula 1.º de los volantes centrales, partidos 6.º. Ernesto Lazzatti: 30 PJ, 1 gol
- **1946**: entra **Néstor Rossi (RIV)** por León Strembel (RAC). Sale: fórmula 12.º de los volantes centrales, partidos 10.º; entra: fórmula 7.º de los volantes centrales, partidos 3.º. Néstor Rossi: 25 PJ, 2 goles [lista 1947]
- **1948**: entra **Ángel Perucca (SLO)** por Natalio Pescia (BOC). Sale: fórmula 9.º de los laterales, partidos 12.º; entra: fórmula 3.º de los volantes centrales, partidos 11.º. Ángel Perucca: 23 PJ, 0 goles
- **1961**: entra **Antonio Rattín (BOC)** por Anacleto Peano (RAC) (regla: el MID va a su equipo)
- **1962**: entra **José Sanfilippo (SLO)** por Martín Esteban Pando (RIV). Sale: fórmula 9.º de los mediapuntas, partidos 6.º; entra: fórmula 1.º de los mediapuntas, partidos 3.º. José Sanfilippo: 27 PJ, 23 goles (7 de penal), 1 pase de gol
- **1963**: entra **Mario Rodríguez Varela (IND)** por Vladislao Cap (RIV). Sale: fórmula 14.º de los volantes centrales, partidos 5.º; entra: fórmula 2.º de los mediapuntas, partidos 1.º. Mario Rodríguez Varela: 25 PJ, 16 goles, 4 pases de gol [campeón]
- **1963**: entra **Yaya Rodríguez (HUR)** por Ángel Clemente Rojas (BOC). Sale: fórmula 2.º de los mediocentros, partidos 11.º; entra: fórmula 4.º de los mediapuntas, partidos 7.º. Yaya Rodríguez: 25 PJ, 10 goles, 5 pases de gol
- **1964**: entra **Ermindo Onega (RIV)** por Roberto Telch (SLO). Sale: fórmula 9.º de los volantes centrales, partidos 7.º; entra: fórmula 1.º de los mediapuntas, partidos 2.º. Ermindo Onega: 29 PJ, 15 goles (4 de penal), 4 pases de gol [lista 1964]
- **1965**: entra **Ángel Clemente Rojas (BOC)** por Juan Carlos Sarnari (RIV). Sale: fórmula 21.º de los mediapuntas, partidos 8.º; entra: fórmula 3.º de los mediapuntas, partidos 2.º. Ángel Clemente Rojas: 31 PJ, 13 goles, 2 pases de gol [campeón]
- **1966**: entra **Yaya Rodríguez (RAC)** por Juan Carlos Sarnari (RIV). Sale: fórmula 12.º de los mediapuntas, partidos 7.º; entra: fórmula 1.º de los mediapuntas, partidos 1.º. Yaya Rodríguez: 38 PJ, 16 goles, 6 pases de gol [campeón]
- **1969**: entra **Miguel Ángel Brindisi (HUR)** por Orlando José Medina (BOC) (regla: el MID va a su equipo)
- **1969**: entra **Norberto Madurga (BOC)** por Juan Carlos Rulli (RAC). Sale: fórmula 3.º de los mediocentros, partidos 8.º; entra: fórmula 1.º de los volantes centrales, partidos 2.º. Norberto Madurga: 27 PJ, 9 goles [campeón]
- **1970**: entra **Raúl Alberto Poncio (CHA)** por Miguel Ángel Raimondo (IND). Sale: fórmula 19.º de los volantes centrales, partidos 10.º; entra: fórmula 1.º de los volantes centrales, partidos 6.º. Raúl Alberto Poncio: 39 PJ, 4 goles
- **1971**: entra **Ángel Landucci (ROS)** por Antonio García Ameijenda (SLO). Sale: fórmula 4.º de los mediapuntas, partidos 7.º; entra: fórmula 1.º de los volantes centrales, partidos 5.º. Ángel Landucci: 47 PJ, 15 goles (8 de penal) [subcampeón]
- **1972**: entra **Roberto Telch (SLO)** por Roberto Mario Esposito (SLO). Sale: fórmula 20.º de los volantes centrales, partidos 7.º; entra: fórmula 5.º de los volantes centrales, partidos 4.º. Roberto Telch: 32 PJ, 5 goles [campeón]
- **1980**: entra **Jorge Daniel Ribolzi (BOC)** por Carlos Alberto Vidal (1955) (ARG). Sale: fórmula 21.º de los mediocentros, partidos 38.º; entra: fórmula 1.º de los volantes centrales, partidos 24.º. Jorge Daniel Ribolzi: 36 PJ, 13 goles (10 de penal)
- **1982**: entra **Víctor Ramos (NOB)** por José Daniel Ponce (EST). Sale: fórmula 13.º de los mediapuntas, partidos 23.º; entra: fórmula 2.º de los mediapuntas, partidos 2.º. Víctor Ramos: 48 PJ, 20 goles
- **1983**: entra **Roberto Gasparini (CAR)** por Carlos Alberto Arregui (FCO). Sale: fórmula 5.º de los mediocentros, partidos 7.º; entra: fórmula 1.º de los mediapuntas, partidos 4.º. Roberto Gasparini: 45 PJ, 21 goles (9 de penal)
- **1984**: entra **Carlos Alberto Arregui (FCO)** por Roque Alfaro (RIV). Sale: fórmula 10.º de los mediapuntas, partidos 9.º; entra: fórmula 3.º de los mediocentros, partidos 3.º. Carlos Alberto Arregui: 45 PJ, 3 goles [campeón]
- **1985**: entra **Claudio Morresi (HUR)** por Ricardo Bochini (IND). Sale: fórmula 16.º de los mediapuntas, partidos 25.º; entra: fórmula 1.º de los mediocentros, partidos 13.º. Claudio Morresi: 9 PJ, 5 goles (3 de penal)
- **1985**: entra **Mario Finarolli (TEM)** por Norberto Alonso (RIV). Sale: fórmula 6.º de los mediapuntas, partidos 26.º; entra: fórmula 1.º de los mediapuntas, partidos 6.º. Mario Finarolli: 10 PJ, 5 goles
- **1986**: entra **Enzo Francescoli (RIV)** por Héctor Enrique (RIV). Sale: fórmula 25.º de los mediocentros, partidos 4.º; entra: fórmula 1.º de los mediapuntas, partidos 1.º. Enzo Francescoli: 32 PJ, 25 goles (6 de penal) [campeón]
- **1987**: entra **José Carlos Fantaguzzi (FCO)** por Ricardo Giusti (IND). Sale: fórmula 13.º de los mediocentros, partidos 13.º; entra: fórmula 3.º de los volantes centrales, partidos 10.º. José Carlos Fantaguzzi: 33 PJ, 2 goles
- **1988**: entra **Jorge Manuel Díaz (ROS)** por Miguel Ángel Ludueña (RAC). Sale: fórmula 8.º de los mediocentros, partidos 15.º; entra: fórmula 1.º de los mediocentros, partidos 11.º. Jorge Manuel Díaz: 33 PJ, 10 goles

Quedan igual (36 años): 1931, 1932, 1933, 1934, 1935, 1937, 1938, 1940, 1942, 1943, 1944, 1945, 1947, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1956, 1957, 1958, 1959, 1960, 1967, 1968, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1981, 1989.

## TOTS-A

Cambia (22 lugares):
- **1931**: entra **Antonio Américo Alberino (BOC)** por Herminio Masantonio (HUR). Sale: fórmula 3.º de los delanteros, partidos 16.º; entra: fórmula 1.º de los extremos, partidos 5.º. Antonio Américo Alberino: 34 PJ, 12 goles, 10 pases de gol [campeón]
- **1934**: entra **Vicente Cusatti (BOC)** por Roberto Cherro (BOC). Sale: fórmula 2.º de los mediapuntas, partidos 4.º; entra: fórmula 3.º de los extremos, partidos 3.º. Vicente Cusatti: 38 PJ, 14 goles, 13 pases de gol [campeón]
- **1935**: entra **Carlos Peucelle (RIV)** por Luis Alberto Mata (IND) (regla: el WNG va a su equipo)
- **1940**: entra **Enrique García (1912) (RAC)** por Herminio Masantonio (HUR). Sale: fórmula 3.º de los delanteros, partidos 12.º; entra: fórmula 3.º de los extremos, partidos 7.º. Enrique García: 34 PJ, 14 goles (3 de penal), 18 pases de gol [lista 1940]
- **1946**: entra **Manuel Pelegrina (EST)** por Norberto Méndez (HUR). Sale: fórmula 4.º de los mediapuntas, partidos 8.º; entra: fórmula 3.º de los extremos, partidos 5.º. Manuel Pelegrina: 28 PJ, 15 goles, 13 pases de gol
- **1948**: entra **Manuel Pelegrina (EST)** por Benjamín Santos (ROS). Sale: fórmula 5.º de los mediapuntas, partidos 10.º; entra: fórmula 5.º de los extremos, partidos 7.º. Manuel Pelegrina: 22 PJ, 11 goles (4 de penal), 9 pases de gol
- **1953**: entra **Rodolfo Micheli (IND)** por Juan José Pizzuti (RAC). Sale: fórmula 5.º de los mediapuntas, partidos 8.º; entra: fórmula 1.º de los extremos, partidos 3.º. Rodolfo Micheli: 30 PJ, 11 goles, 9 pases de gol
- **1955**: entra **Luis Pentrelli (GIM)** por Francisco Loiácono (GIM). Sale: fórmula 2.º de los delanteros, partidos 22.º; entra: fórmula 1.º de los extremos, partidos 16.º. Luis Pentrelli: 28 PJ, 10 goles (3 de penal), 7 pases de gol
- **1955**: entra **Ernesto Cucchiaroni (BOC)** por Benito Cejas (LAN). Sale: fórmula 4.º de los delanteros, partidos 12.º; entra: fórmula 3.º de los extremos, partidos 6.º. Ernesto Cucchiaroni: 30 PJ, 10 goles, 4 pases de gol
- **1959**: entra **Norberto Constante Boggio (SLO)** por Rubén Héctor Sosa (RAC). Sale: fórmula 3.º de los mediapuntas, partidos 5.º; entra: fórmula 3.º de los extremos, partidos 3.º. Norberto Constante Boggio: 30 PJ, 14 goles, 6 pases de gol [campeón]
- **1960**: entra **Oreste Osmar Corbatta (RAC)** por Pedro Eugenio Callá (VEL) (regla: el WNG va a su equipo)
- **1962**: entra **José Sanfilippo (SLO)** (regla: el N10 va a su equipo)
- **1963**: entra **Juan Carlos Carone (ATL)** por Raúl Armando Savoy (IND). Sale: fórmula 3.º de los mediapuntas, partidos 11.º; entra: fórmula 3.º de los extremos, partidos 4.º. Juan Carlos Carone: 26 PJ, 11 goles, 3 pases de gol
- **1974**: entra **Carlos Morete (RIV)** por Daniel Bertoni (IND). Sale: fórmula 11.º de los extremos, partidos 6.º; entra: fórmula 2.º de los delanteros, partidos 3.º. Carlos Morete: 31 PJ, 25 goles (6 de penal)
- **1975**: entra **Rubén Galletti (EST)** por Oscar Más (RIV). Sale: fórmula 13.º de los extremos, partidos 6.º; entra: fórmula 2.º de los extremos, partidos 5.º. Rubén Galletti: 51 PJ, 25 goles (4 de penal) [subcampeón]
- **1976**: entra **Mario Alberto Kempes (ROS)** por René Houseman (HUR). Sale: fórmula 10.º de los extremos, partidos 3.º; entra: fórmula 5.º de los extremos, partidos 1.º. Mario Alberto Kempes: 22 PJ, 21 goles (1 de penal) [lista 1976]
- **1977**: entra **Ernesto Mastrángelo (BOC)** por Leopoldo Jacinto Luque (RIV). Sale: fórmula 11.º de los delanteros, partidos 11.º; entra: fórmula 10.º de los extremos, partidos 6.º. Ernesto Mastrángelo: 27 PJ, 16 goles
- **1979**: entra **Sergio Fortunato (EST)** por Leopoldo Jacinto Luque (RIV) (regla: el STR va a su equipo)
- **1979**: entra **Hugo Gottardi (EST)** por Norberto Outes (IND). Sale: fórmula 4.º de los delanteros, partidos 9.º; entra: fórmula 2.º de los extremos, partidos 3.º. Hugo Gottardi: 26 PJ, 14 goles
- **1981**: entra **Miguel Ángel Brindisi (BOC)** por Claudio Crocco (FCO) (regla: el STR va a su equipo)
- **1985**: entra **Sergio Almirón (NOB)** por Claudio Borghi (ARG). Sale: fórmula 43.º de los delanteros, partidos 14.º; entra: fórmula 1.º de los extremos, partidos 4.º. Sergio Almirón: 13 PJ, 8 goles (2 de penal)
- **1987**: entra **Oscar Dertycia (INS)** por Walter René Fernández (RAC). Sale: fórmula 3.º de los extremos, partidos 7.º; entra: fórmula 2.º de los extremos, partidos 2.º. Oscar Dertycia: 27 PJ, 16 goles (1 de penal)

Quedan igual (36 años): 1932, 1933, 1936, 1937, 1938, 1939, 1941, 1942, 1943, 1944, 1945, 1947, 1949, 1950, 1951, 1952, 1954, 1956, 1957, 1958, 1961, 1962, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1978, 1980, 1982, 1983, 1984, 1988, 1989.

## All-Rookie

Cambia (41 lugares):
- **1933**: entra **Iván Mayo (VEL)** por Petronilho Brito (SLO). Sale: fórmula 2.º de los delanteros, partidos 8.º; entra: fórmula 1.º de los mediapuntas, partidos 5.º. Iván Mayo: 20 PJ, 10 goles, 3 pases de gol
- **1934**: entra **Roberto Jorge Novara (VEL)** por Adolfo Martínez (IND). Sale: fórmula 4.º de los extremos, partidos 17.º; entra: fórmula 1.º de los arqueros, partidos 6.º. Roberto Jorge Novara: 35 PJ, su club recibió 1,74 cada 90' con él
- **1934**: entra **Arsenio Erico (IND)** por Ernesto Lazzatti (BOC). Sale: fórmula 2.º de los volantes centrales, partidos 5.º; entra: fórmula 2.º de los delanteros, partidos 3.º. Arsenio Erico: 21 PJ, 12 goles, 6 pases de gol [subcampeón]
- **1937**: entra **Floreal Libertario Garro (GIM)** por Alfredo Borgnia (FCO). Sale: fórmula 4.º de los mediapuntas, partidos 7.º; entra: fórmula 2.º de los laterales, partidos 6.º. Floreal Libertario Garro: 28 PJ, su club recibió 1,71 cada 90' con él
- **1938**: entra **Rodolfo Carreras (EST)** por Gabino Ballesteros (SLO). Sale: fórmula 7.º de los mediapuntas, partidos 11.º; entra: fórmula 1.º de los laterales, partidos 3.º. Rodolfo Carreras: 27 PJ, su club recibió 2,37 cada 90' con él
- **1938**: entra **Ramón Atilio Ledesma (EST)** por Roberto Rodríguez (1918) (CHA). Sale: fórmula 2.º de los extremos, partidos 12.º; entra: fórmula 1.º de los arqueros, partidos 2.º. Ramón Atilio Ledesma: 29 PJ, su club recibió 2,17 cada 90' con él
- **1939**: entra **José Próspero Fabrini (NOB)** por Fabio Juan Cassan (CHA). Sale: fórmula 3.º de los delanteros, partidos 24.º; entra: fórmula 1.º de los mediapuntas, partidos 12.º. José Próspero Fabrini: 27 PJ, 16 goles, 1 pase de gol
- **1939**: entra **Plácido Guillermo Rodríguez (HUR)** por Luis Eduardo Arrieta (LAN). Sale: fórmula 2.º de los delanteros, partidos 10.º; entra: fórmula 1.º de los extremos, partidos 6.º. Plácido Guillermo Rodríguez: 20 PJ, 13 goles, 5 pases de gol [subcampeón]
- **1940**: entra **Juan Silvano Ferreyra (NOB)** por Marino Valentín López (LAN). Sale: fórmula 4.º de los centrales, partidos 12.º; entra: fórmula 3.º de los extremos, partidos 3.º. Juan Silvano Ferreyra: 13 PJ, 6 goles, 3 pases de gol
- **1941**: entra **Mario Boyé (BOC)** por Waldino Aguirre (ROS). Sale: fórmula 3.º de los mediapuntas, partidos 12.º; entra: fórmula 1.º de los extremos, partidos 5.º. Mario Boyé: 18 PJ, 6 goles, 8 pases de gol
- **1941**: entra **Juan Alberto Honores (NOB)** por José Valle (ATL). Sale: fórmula 1.º de los volantes centrales, partidos 9.º; entra: fórmula 2.º de los arqueros, partidos 3.º. Juan Alberto Honores: 30 PJ, su club recibió 1,67 cada 90' con él
- **1942**: entra **Félix Loustau (RIV)** por Juan Pedro Riephoff (CHA). Sale: fórmula 2.º de los mediapuntas, partidos 11.º; entra: fórmula 2.º de los extremos, partidos 1.º. Félix Loustau: 11 PJ, 3 goles (1 de penal), 4 pases de gol [campeón]
- **1947**: entra **Héctor Rial (SLO)** por Eduardo Fernández Meyzán (VEL). Sale: fórmula 3.º de los extremos, partidos 6.º; entra: fórmula 1.º de los mediapuntas, partidos 4.º. Héctor Rial: 8 PJ, 9 goles, 3 pases de gol
- **1947**: entra **Santiago Vernazza (PLA)** por Washington Santiago Gómez (BAN). Sale: fórmula 1.º de los volantes centrales, partidos 15.º; entra: fórmula 1.º de los extremos, partidos 9.º. Santiago Vernazza: 22 PJ, 5 goles (3 de penal), 4 pases de gol
- **1949**: entra **Claudio González (FCO)** por Joel Carmen Gauna (FCO). Sale: fórmula 5.º de los mediapuntas, partidos 16.º; entra: fórmula 1.º de los centrales, partidos 5.º. Claudio González: 34 PJ, su club recibió 1,74 cada 90' con él
- **1952**: entra **Manuel Alberto Murúa (PLA)** por Antonio Osvaldo Barta (CHA). Sale: fórmula 2.º de los delanteros, partidos 6.º; entra: fórmula 1.º de los extremos, partidos 3.º. Manuel Alberto Murúa: 22 PJ, 6 goles, 13 pases de gol
- **1955**: entra **Oreste Osmar Corbatta (RAC)** por Néstor Lucas Cardoso (ROS). Sale: fórmula 1.º de los centrales, partidos 13.º; entra: fórmula 1.º de los extremos, partidos 1.º. Oreste Osmar Corbatta: 14 PJ, 2 goles, 5 pases de gol [subcampeón]
- **1956**: entra **José Poi (ROS)** por Miguel Antonio Juárez (ROS). Sale: fórmula 4.º de los delanteros, partidos 9.º; entra: fórmula 1.º de los laterales, partidos 5.º. José Poi: 26 PJ, su club recibió 1,35 cada 90' con él
- **1958**: entra **Alfonso Luis Palminteri (CCR)** por Fernando Alberto Bertral (CCR). Sale: fórmula 4.º de los mediapuntas, partidos 15.º; entra: fórmula 1.º de los arqueros, partidos 6.º. Alfonso Luis Palminteri: 29 PJ, su club recibió 2,14 cada 90' con él
- **1959**: entra **Julio Orfilio Acosta (FCO)** por Víctor Hugo Alarcón (EST) (regla: el ROY va a su equipo)
- **1961**: entra **Luis Eduardo Suárez (IND)** por Roberto (RIV). Sale: fórmula 4.º de los extremos, partidos 10.º; entra: fórmula 1.º de los delanteros, partidos 8.º. Luis Eduardo Suárez: 20 PJ, 13 goles
- **1962**: entra **Juan Carlos Carone (ATL)** por Roberto Rodolfo Aguirre (QUI). Sale: fórmula 1.º de los volantes centrales, partidos 13.º; entra: fórmula 1.º de los extremos, partidos 6.º. Juan Carlos Carone: 18 PJ, 4 goles, 2 pases de gol
- **1963**: entra **Oscar Osvaldo Calics (BAN)** por Horacio Florencio Troche (HUR). Sale: fórmula 2.º de los centrales, partidos 14.º; entra: fórmula 1.º de los centrales, partidos 3.º. Oscar Osvaldo Calics: 25 PJ, su club recibió 1,04 cada 90' con él
- **1967**: entra **Rubén Suñé (BOC)** por Mario Rodolfo Carnevale (LAN). Sale: fórmula 3.º de los centrales, partidos 6.º; entra: fórmula 2.º de los laterales, partidos 5.º. Rubén Suñé: 19 PJ, su club recibió 0,95 cada 90' con él
- **1969**: entra **Eduardo Andrés Maglioni (IND)** por Miguel Ángel Adorno (RAC). Sale: fórmula 4.º de los mediapuntas, partidos 15.º; entra: fórmula 1.º de los mediapuntas, partidos 3.º. Eduardo Andrés Maglioni: 20 PJ, 8 goles
- **1970**: entra **Adolfo Fernández Vázquez (ATL)** por Pereira Martins Marcos (NOB). Sale: fórmula 5.º de los extremos, partidos 21.º; entra: fórmula 1.º de los laterales, partidos 6.º. Adolfo Fernández Vázquez: 30 PJ, su club recibió 0,97 cada 90' con él
- **1971**: entra **Hugo Osvaldo Peña (ARG)** por Miguel Ángel Mico (FCO). Sale: fórmula 3.º de los extremos, partidos 20.º; entra: fórmula 1.º de los centrales, partidos 8.º. Hugo Osvaldo Peña: 42 PJ, su club recibió 1,45 cada 90' con él, 2 goles
- **1971**: entra **Héctor Carlos Pelaez (FCO)** por Gustavo Jorge Ripke (COL). Sale: fórmula 2.º de los mediapuntas, partidos 18.º; entra: fórmula 1.º de los laterales, partidos 7.º. Héctor Carlos Pelaez: 47 PJ, su club recibió 1,34 cada 90' con él, 1 gol
- **1971**: entra **José Artemio Luñiz (JUV)** por Santiago Santamaría (NOB). Sale: fórmula 2.º de los extremos, partidos 16.º; entra: fórmula 1.º de los delanteros, partidos 12.º. José Artemio Luñiz: 14 PJ, 10 goles (1 de penal)
- **1972**: entra **Carlos Alfredo Guerini (BEL)** por Zezinho (CHA). Sale: fórmula 2.º de los extremos, partidos 10.º; entra: fórmula 1.º de los extremos, partidos 2.º. Carlos Alfredo Guerini: 13 PJ, 11 goles (2 de penal)
- **1974**: entra **Oscar Rogelio Quiroga (TAL)** por Daniel Alberto Passarella (RIV). Sale: fórmula 3.º de los centrales, partidos 3.º; entra: fórmula 1.º de los arqueros, partidos 1.º. Oscar Rogelio Quiroga: 25 PJ, su club recibió 0,88 cada 90' con él
- **1975**: entra **Anastasio Malaquin (VEL)** por Pedro Alcides Bareiro (RIV). Sale: fórmula 14.º de los extremos, partidos 17.º; entra: fórmula 1.º de los laterales, partidos 13.º. Anastasio Malaquin: 44 PJ, su club recibió 1,44 cada 90' con él
- **1976**: entra **Pedro Alberto Coronel (STE)** por Jorge Nelson Forgues (GIM). Sale: fórmula 2.º de los extremos, partidos 16.º; entra: fórmula 1.º de los extremos, partidos 14.º. Pedro Alberto Coronel: 39 PJ, 15 goles (5 de penal)
- **1977**: entra **Lorenzo Ovidio Ojeda (LAN)** por Antonio Horacio Lobos (ATL) (regla: el ROY va a su equipo)
- **1980**: entra **Oscar Ruggeri (BOC)** por Jorge Julio Gutiérrez (HUR). Sale: fórmula 3.º de los volantes centrales, partidos 9.º; entra: fórmula 1.º de los centrales, partidos 8.º. Oscar Ruggeri: 22 PJ, su club recibió 0,97 cada 90' con él, 2 goles
- **1983**: entra **Jorge Nicolás Higuain (SLO)** por Rubens Enrique Navarro (SLO). Sale: fórmula 2.º de los extremos, partidos 9.º; entra: fórmula 1.º de los centrales, partidos 3.º. Jorge Nicolás Higuain: 39 PJ, su club recibió 1,08 cada 90' con él, 4 goles
- **1986**: entra **José Alberto Batista (CDE)** por Pedro Catalano (CDE). Sale: fórmula 2.º de los arqueros, partidos 4.º; entra: fórmula 1.º de los laterales, partidos 3.º. José Alberto Batista: 28 PJ, su club recibió 0,88 cada 90' con él, 3 goles
- **1986**: entra **Gustavo Daniel Fernández (GIM)** por Juan José Sánchez (1966) (SLO). Sale: fórmula 1.º de los centrales, partidos 6.º; entra: fórmula 1.º de los arqueros, partidos 5.º. Gustavo Daniel Fernández: 30 PJ, su club recibió 0,83 cada 90' con él
- **1988**: entra **Raúl José Espindola (ARG)** por José Luis Villarreal (BOC). Sale: fórmula 3.º de los mediapuntas, partidos 17.º; entra: fórmula 2.º de los delanteros, partidos 9.º. Raúl José Espindola: 26 PJ, 11 goles
- **1988**: entra **Carlos Alberto Argüeso (ARM)** por Toribio Daniel Aquino (BAN). Sale: fórmula 2.º de los extremos, partidos 13.º; entra: fórmula 1.º de los centrales, partidos 10.º. Carlos Alberto Argüeso: 33 PJ, su club recibió 1,06 cada 90' con él
- **1989**: entra **Rubén Martín Ruiz Díaz (TAL)** por Claudio Ariel Sponton (PLA). Sale: fórmula 5.º de los extremos, partidos 13.º; entra: fórmula 1.º de los arqueros, partidos 5.º. Rubén Martín Ruiz Díaz: 36 PJ, su club recibió 1,11 cada 90' con él

Quedan igual (27 años): 1931, 1932, 1935, 1936, 1943, 1944, 1945, 1946, 1948, 1950, 1951, 1953, 1954, 1957, 1960, 1964, 1965, 1966, 1968, 1973, 1978, 1979, 1981, 1982, 1984, 1985, 1987.

