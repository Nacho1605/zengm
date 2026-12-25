# Revisión de coherencia de los premios 1931-1998 (25/12/2026)

El usuario, 25/12/2026: "quiero que hagas una revisión extensiva de premios, nuevamente, desde 1931 hasta 1998 ... Tiene que haber consistencia y coherencia a lo largo de todo el archivo".

Cómo se hizo:

1. `tools/argentina/premios-coherencia.py` sobre el borrador con 1998 (las reglas, en su encabezado): primera vuelta, lista `premios/listas/propuesta-2026-12-25-coherencia.txt`.
2. Armado con esa lista: los premios mueven el OVR de los históricos (`premios-valores.ts`), así que se volvió a revisar: segunda vuelta, `propuesta-2026-12-25-coherencia-2.txt` (5 equipos ideales).
3. `propuesta-2026-12-25-coherencia-3.txt`: el MIP de 1964 vuelve a Cárdenas (no jugó en 1963; contra 1962 subió 4: la primera vuelta miraba solo el año anterior).
4. Vuelta final sobre el último armado: 0 cambios (estable).
5. Las votaciones (lugares 2 a 5) salen ahora de un solo orden por temporada (`premios-lugares.ts`): el OVR del año y las titularidades, con cada ganador primero entre los de su premio y cada integrante de un equipo ideal arriba de los de su línea que no entraron. El que va arriba de otro en una votación va arriba en todas.

Control (el mismo antes y después, con las líneas de cada época):

| Incoherencia | v3.11.0 | Ahora |
|---|---|---|
| MVP #2-5 fuera de los equipos ideales | 37 | 0 |
| DPOY #2-5 fuera de los equipos ideales | 58 | 0 |
| Dos votaciones con el orden al revés | 57 | 0 |
| Ganador de un premio de puesto fuera de su equipo ideal | 13 | 0 |
| ROY #2-5 fuera del All-Rookie | 99 | 0 |
| Votaciones de puesto con jugadores de otro puesto | 15 | 0 |
| MVP defensivo sin DPOY (Dellacha 1957) | 1 | 0 |

## Cuántos cambios, por premio

- TOTS-M: 46
- All-Rookie: 38
- TOTS-A: 34
- TOTS-D: 21
- ROY: 5
- SUB: 5
- DPOY: 1
- N10: 1
- Golden Glove: 1
- STR: 1
- WNG: 1
- MID: 1
- FB: 1
- CB: 1
- FMVP: 1
- MIP: 1
- Golden Boot: 1
- Playmaker Award: 1

## Primera vuelta: cambios, por temporada

### 1931

- TOTS-M: sale Esteban Malazzo, entra Antonio Sastre (IND, SG, OVR 75, 25 de titular en 25 PJ) — supera por 10.5 al más bajo sin premio (OVR 75 contra 64)
- TOTS-M: sale Ernesto Closas, entra Pedro Arico Suárez (BOC, GF, OVR 72, 28 de titular en 28 PJ) — supera por 4.9 al más bajo sin premio (OVR 72 contra 67)
- TOTS-A: sale Antonio Alberino, entra Alejandro Scopelli (EST, PG, OVR 77, 34 de titular en 34 PJ) — entra Alejandro Scopelli: tiene premio y va a su equipo ideal
- All-Rookie: sale Félix Pacheco — no era debutante
- All-Rookie: entra Enrique Guaita (EST, SF, OVR 73, 34 de titular en 34 PJ) — faltaba uno
- All-Rookie: sale Oscar José Sciarra, entra Francisco Varallo (BOC, F, OVR 74, 24 de titular en 24 PJ) — Francisco Varallo queda arriba de Oscar José Sciarra en el orden del año (por sus premios o su equipo ideal)

### 1932

- TOTS-M: sale Andrés Stagnaro, entra Antonio Sastre (IND, SG, OVR 80, 34 de titular en 34 PJ) — supera por 16.1 al más bajo sin premio (OVR 80 contra 65)

### 1933

- TOTS-M: sale Alberto Chividini, entra Antonio Sastre (IND, SG, OVR 80, 29 de titular en 29 PJ) — supera por 16.2 al más bajo sin premio (OVR 80 contra 64)
- TOTS-M: sale Martim, entra Pedro Arico Suárez (BOC, GF, OVR 70, 24 de titular en 24 PJ) — supera por 5.5 al más bajo sin premio (OVR 70 contra 64)
- TOTS-A: sale Arturo Naón, entra Delfín Benítez Cáceres (BOC, PG, OVR 78, 34 de titular en 34 PJ) — supera por 10.7 al más bajo sin premio (OVR 78 contra 68)

### 1934

- TOTS-M: sale Antonio Sastre — jugó de PG ese año: no es de esta línea
- TOTS-M: entra José María Minella (GIM, G, OVR 74, 35 de titular en 35 PJ) — faltaba uno
- TOTS-M: sale Roberto Sbarra, entra Pedro Arico Suárez (BOC, GF, OVR 71, 28 de titular en 28 PJ) — supera por 5.5 al más bajo sin premio (OVR 71 contra 65)
- TOTS-A: sale Agustín Cosso, entra Antonio Sastre (IND, PG, OVR 83, 35 de titular en 35 PJ) — entra Antonio Sastre: tiene premio y va a su equipo ideal
- All-Rookie: sale Moisés, entra Ernesto Lazzatti (BOC, G, OVR 73, 37 de titular en 37 PJ) — supera por 8.3 al más bajo (OVR 73 contra 65)

### 1935

- TOTS-M: sale Victorio Spinetto, entra Pedro Arico Suárez (BOC, GF, OVR 72, 29 de titular en 29 PJ) — supera por 5.1 al más bajo sin premio (OVR 72 contra 67)
- All-Rookie: sale Bernardo Gandulla, entra José Manuel Moreno (RIV, PG, OVR 75, 20 de titular en 20 PJ) — supera por 11.7 al más bajo (OVR 75 contra 62)

### 1936

- TOTS-M: sale Ismael Arrese, entra Antonio Sastre (IND, SG, OVR 78, 23 de titular en 23 PJ) — supera por 10.1 al más bajo sin premio (OVR 78 contra 67)
- TOTS-A: sale Enrique Guaita, entra Arsenio Erico (IND, F, OVR 77, 26 de titular en 26 PJ) — supera por 6.5 al más bajo sin premio (OVR 77 contra 70)

### 1938

- TOTS-M: sale Aarón Wergifker, entra José María Minella (RIV, G, OVR 74, 26 de titular en 26 PJ) — supera por 4.2 al más bajo sin premio (OVR 74 contra 69)
- All-Rookie: sale Dalmiro Farías, entra Ramón Atilio Ledesma (EST, C, OVR 63, 29 de titular en 29 PJ) — supera por 4.8 al más bajo (OVR 63 contra 58)
- All-Rookie: sale Ricardo Octavio Stagi, entra Carlos Marinelli (HUR, FC, OVR 57, 19 de titular en 19 PJ) — supera por 4.0 al más bajo (OVR 57 contra 52)

### 1939

- TOTS-D: sale Néstor Gilli, entra Jorge Alberti (HUR, PF, OVR 75, 34 de titular en 34 PJ) — supera por 6.0 al más bajo sin premio (OVR 75 contra 69)
- TOTS-M: sale Manuel Giúdice, entra Pedro Arico Suárez (BOC, GF, OVR 72, 31 de titular en 31 PJ) — supera por 4.0 al más bajo sin premio (OVR 72 contra 68)
- TOTS-A: sale Isidro Lángara, entra Enrique García (RAC, SF, OVR 77, 34 de titular en 34 PJ) — entra Enrique García: tiene premio y va a su equipo ideal
- All-Rookie: sale José Próspero Fabrini, entra Néstor Gilli (NOB, FC, OVR 69, 34 de titular en 34 PJ) — supera por 6.8 al más bajo (OVR 69 contra 63)

### 1940

- TOTS-M: sale Celestino Martínez, entra Ángel Perucca (NOB, G, OVR 75, 33 de titular en 33 PJ) — supera por 6.1 al más bajo sin premio (OVR 75 contra 69)
- TOTS-A: sale Isidro Lángara, entra José Manuel Moreno (RIV, PG, OVR 82, 33 de titular en 33 PJ) — supera por 7.9 al más bajo sin premio (OVR 82 contra 74)

### 1941

- TOTS-M: sale José Ramos, entra Antonio Sastre (IND, SG, OVR 77, 25 de titular en 25 PJ) — supera por 10.5 al más bajo sin premio (OVR 77 contra 66)
- TOTS-A: sale José Belermino Canteli, entra Manuel Pelegrina (EST, SF, OVR 74, 30 de titular en 30 PJ) — entra Manuel Pelegrina: tiene premio y va a su equipo ideal
- ROY: José Belermino Canteli (NOB, PG, OVR 72, 30 de titular en 30 PJ) → René Pontoni (NOB, F, OVR 76, 30 de titular en 30 PJ) — René Pontoni es debutante y queda arriba del ROY (STR, TOTS-A)

### 1942

- All-Rookie: sale Fortunato Ramón de Sagastizabal, entra Leopoldo Evaristo Carletti (ATL, C, OVR 59, 15 de titular en 15 PJ) — supera por 4.6 al más bajo (OVR 59 contra 54)

### 1943

- TOTS-D: sale Luis Antonio Ferreyra, entra José Salomón (RAC, FC, OVR 74, 30 de titular en 30 PJ) — supera por 4.3 al más bajo sin premio (OVR 74 contra 70)
- TOTS-A: sale Roberto Martino, entra Rinaldo Martino (SLO, PG, OVR 81, 27 de titular en 27 PJ) — supera por 9.6 al más bajo sin premio (OVR 81 contra 71)
- All-Rookie: sale Tomás Porfirio Etchepare, entra Roberto Rodríguez (GIM, PG, OVR 57, 26 de titular en 26 PJ) — supera por 8.7 al más bajo (OVR 57 contra 49)

### 1944

- TOTS-D: sale Eduardo Enrique Rodríguez, entra José Salomón (RAC, FC, OVR 74, 30 de titular en 30 PJ) — supera por 4.8 al más bajo sin premio (OVR 74 contra 70)
- TOTS-A: sale Severino Varela, entra Adolfo Pedernera (RIV, F, OVR 81, 27 de titular en 27 PJ) — supera por 5.8 al más bajo sin premio (OVR 81 contra 76)
- TOTS-A: sale Manuel Pelegrina, entra Rinaldo Martino (SLO, PG, OVR 80, 30 de titular en 30 PJ) — supera por 4.0 al más bajo sin premio (OVR 80 contra 76)

### 1945

- TOTS-M: sale Eusebio Videla, entra Carlos Sosa (BOC, GF, OVR 77, 20 de titular en 20 PJ) — supera por 8.7 al más bajo sin premio (OVR 77 contra 67)
- SUB: Federico Geronis (ROS, F, OVR 47, 14 de titular en 14 PJ) → Andrés Maximiliano Peñalva (SLO, C, OVR 55, 16 de titular en 16 PJ) — Andrés Maximiliano Peñalva está en el All-Rookie, es de rotación y es mejor que Federico Geronis (OVR 55 contra 47)

### 1947

- TOTS-M: sale Saúl Ongaro, entra Carlos Sosa (BOC, GF, OVR 75, 20 de titular en 20 PJ) — supera por 7.3 al más bajo sin premio (OVR 75 contra 67)

### 1948

- TOTS-M: sale Alberto Bouché, entra Carlos Sosa (BOC, GF, OVR 73, 23 de titular en 23 PJ) — supera por 7.7 al más bajo sin premio (OVR 73 contra 65)
- TOTS-A: sale Manuel Pelegrina, entra Ángel Labruna (RIV, PG, OVR 79, 22 de titular en 22 PJ) — supera por 4.0 al más bajo sin premio (OVR 79 contra 75)

### 1949

- TOTS-M: sale Manuel Rodríguez, entra Ángel Zubieta (SLO, GF, OVR 71, 28 de titular en 28 PJ) — supera por 6.3 al más bajo sin premio (OVR 71 contra 64)
- TOTS-A: sale Raúl Osvaldo Contini, entra Félix Loustau (RIV, SF, OVR 78, 34 de titular en 34 PJ) — supera por 4.0 al más bajo sin premio (OVR 78 contra 74)
- All-Rookie: sale Adolfo Pascual Trejo, entra Oscar Mantegari (ATL, GF, OVR 54, 26 de titular en 26 PJ) — supera por 5.9 al más bajo (OVR 54 contra 48)
- All-Rookie: sale José Domingo Martorelli, entra Carlos Lacasia (LAN, PG, OVR 54, 24 de titular en 24 PJ) — supera por 4.4 al más bajo (OVR 54 contra 50)

### 1950

- TOTS-D: sale Héctor Raúl Otero, entra Pedro Dellacha (QUI, FC, OVR 66, 32 de titular en 32 PJ) — supera por 4.7 al más bajo sin premio (OVR 66 contra 62)
- TOTS-M: sale Alberto Rastelli, entra Norberto Yácono (RIV, GF, OVR 70, 34 de titular en 34 PJ) — supera por 4.7 al más bajo sin premio (OVR 70 contra 66)
- TOTS-A: sale Llamil Simes, entra Ezra Sued (RAC, SF, OVR 74, 34 de titular en 34 PJ) — entra Ezra Sued: tiene premio y va a su equipo ideal
- TOTS-A: sale Mario Papa, entra Ángel Labruna (RIV, PG, OVR 81, 33 de titular en 33 PJ) — supera por 12.4 al más bajo sin premio (OVR 81 contra 69)
- All-Rookie: sale Enrique Esquide, entra Federico Vairo (ROS, GF, OVR 62, 23 de titular en 23 PJ) — supera por 4.3 al más bajo (OVR 62 contra 57)

### 1951

- TOTS-M: sale Julio Venini, entra Carlos Sosa (BOC, GF, OVR 71, 21 de titular en 21 PJ) — supera por 6.8 al más bajo sin premio (OVR 71 contra 63)
- TOTS-A: sale Gustavo Albella, entra Llamil Simes (RAC, PG, OVR 72, 31 de titular en 31 PJ) — supera por 6.5 al más bajo sin premio (OVR 72 contra 66)

### 1952

- TOTS-D: sale Oscar Luis Gaggino, entra Federico Vairo (ROS, PF, OVR 70, 29 de titular en 29 PJ) — supera por 4.1 al más bajo sin premio (OVR 70 contra 66)
- TOTS-M: sale Pascasio Sola, entra Natalio Pescia (BOC, GF, OVR 69, 27 de titular en 27 PJ) — supera por 7.9 al más bajo sin premio (OVR 69 contra 61)
- TOTS-A: sale Manuel Pelegrina, entra Carlos Lacasia (IND, F, OVR 63, 25 de titular en 25 PJ) — entra Carlos Lacasia: tiene premio y va a su equipo ideal

### 1953

- TOTS-M: sale Arnaldo Balay, entra Natalio Pescia (BOC, GF, OVR 68, 25 de titular en 25 PJ) — supera por 6.6 al más bajo sin premio (OVR 68 contra 61)
- TOTS-A: sale Norberto Conde, entra Ernesto Grillo (IND, PG, OVR 78, 23 de titular en 23 PJ) — supera por 4.1 al más bajo sin premio (OVR 78 contra 73)
- All-Rookie: sale Raúl Justo Gómez, entra Ángel Berni (SLO, SF, OVR 60, 15 de titular en 15 PJ) — supera por 10.9 al más bajo (OVR 60 contra 49)

### 1954

- TOTS-D: sale Héctor Raúl Otero, entra Pedro Dellacha (RAC, FC, OVR 73, 29 de titular en 29 PJ) — supera por 7.2 al más bajo sin premio (OVR 73 contra 67)
- TOTS-M: sale Doroteo Mario Civico, entra Rafael García Fierro (VEL, GF, OVR 65, 30 de titular en 30 PJ) — supera por 4.4 al más bajo sin premio (OVR 65 contra 61)
- TOTS-A: sale Ricardo Bonelli, entra Ángel Labruna (RIV, PG, OVR 78, 22 de titular en 22 PJ) — supera por 10.9 al más bajo sin premio (OVR 78 contra 66)
- TOTS-A: sale Ángel Berni, entra Ernesto Grillo (IND, PG, OVR 77, 28 de titular en 28 PJ) — supera por 7.7 al más bajo sin premio (OVR 77 contra 69)
- SUB: Gregorio Beraza (PLA, F, OVR 39, 14 de titular en 14 PJ) → Enrique Omar Sivori (RIV, PG, OVR 65, 16 de titular en 16 PJ) — Enrique Omar Sivori está en el All-Rookie, es de rotación y es mejor que Gregorio Beraza (OVR 65 contra 39)

### 1955

- TOTS-A: sale Oscar Alberto Massei, entra Ernesto Grillo (IND, PG, OVR 77, 29 de titular en 29 PJ) — supera por 14.3 al más bajo sin premio (OVR 77 contra 63)
- All-Rookie: sale Eugenio Aguilar, entra Dante Homérico Lugo (LAN, PG, OVR 59, 12 de titular en 12 PJ) — supera por 7.9 al más bajo (OVR 59 contra 50)

### 1956

- All-Rookie: sale Alfredo Rojas, entra Antonio Rattín (BOC, G, OVR 63, 14 de titular en 14 PJ) — supera por 9.1 al más bajo (OVR 63 contra 54)
- SUB: Alfredo Rojas (LAN, F, OVR 54, 13 de titular en 13 PJ) → Antonio Rattín (BOC, G, OVR 63, 14 de titular en 14 PJ) — Antonio Rattín está en el All-Rookie, es de rotación y es mejor que Alfredo Rojas (OVR 63 contra 54)

### 1957

- DPOY: Néstor Rossi (RIV, G, OVR 75, 19 de titular en 19 PJ) → Pedro Dellacha (RAC, FC, OVR 78, 21 de titular en 21 PJ) — el MVP es de un puesto defensivo: es también el DPOY
- All-Rookie: sale Miguel Ángel Ruiz, entra Juan Carlos Bertoldi (ROS, C, OVR 65, 30 de titular en 30 PJ) — supera por 8.6 al más bajo (OVR 65 contra 58)
- All-Rookie: sale Pedro Eugenio Callá, entra Marcelo Echegaray (ATL, PF, OVR 61, 30 de titular en 30 PJ) — supera por 4.1 al más bajo (OVR 61 contra 58)

### 1958

- All-Rookie: sale Indalecio Antonio López, entra Alfonso Luis Palminteri (CCR, C, OVR 63, 29 de titular en 29 PJ) — supera por 8.4 al más bajo (OVR 63 contra 55)

### 1959

- TOTS-M: sale Julio César Gianella, entra Antonio Rattín (BOC, G, OVR 69, 24 de titular en 24 PJ) — supera por 4.3 al más bajo sin premio (OVR 69 contra 64)
- All-Rookie: sale Anacleto Peano, entra Silvio Marzolini (FCO, PF, OVR 62, 23 de titular en 23 PJ) — supera por 4.6 al más bajo (OVR 62 contra 57)

### 1960

- TOTS-M: sale Víctor Benítez, entra Guillermo Reynoso (SLO, G, OVR 67, 29 de titular en 29 PJ) — supera por 6.1 al más bajo sin premio (OVR 67 contra 61)
- All-Rookie: sale Francisco Rodrigues, entra Tomás Rolan (IND, PF, OVR 65, 25 de titular en 25 PJ) — supera por 6.6 al más bajo (OVR 65 contra 58)
- All-Rookie: sale Eduardo Restivo, entra Edgardo Andrada (ROS, C, OVR 64, 25 de titular en 25 PJ) — supera por 4.7 al más bajo (OVR 64 contra 59)

### 1961

- TOTS-M: sale Federico Sacchi, entra José Varacka (RIV, G, OVR 66, 25 de titular en 25 PJ) — supera por 4.3 al más bajo sin premio (OVR 66 contra 62)
- All-Rookie: sale Carlos Luis Borges, entra Delém (RIV, PG, OVR 60, 16 de titular en 16 PJ) — supera por 7.4 al más bajo (OVR 60 contra 53)
- All-Rookie: sale Luis Eduardo Suárez, entra Enrique Righini (LAN, C, OVR 58, 25 de titular en 26 PJ) — supera por 5.7 al más bajo (OVR 58 contra 53)
- SUB: Aírton Diogo (ARG, PG, OVR 36, 11 de titular en 11 PJ) → Delém (RIV, PG, OVR 60, 16 de titular en 16 PJ) — Delém está en el All-Rookie, es de rotación y es mejor que Aírton Diogo (OVR 60 contra 36)

### 1962

- TOTS-D: sale Tomás Rolan, entra José Ramos Delgado (RIV, FC, OVR 74, 17 de titular en 17 PJ) — supera por 8.1 al más bajo sin premio (OVR 74 contra 65)
- TOTS-A: sale Delém, entra Martín Canseco (ARG, SF, OVR 63, 27 de titular en 27 PJ) — entra Martín Canseco: tiene premio y va a su equipo ideal
- All-Rookie: sale Jorge Hugo Fernández, entra Hugo Orlando Gatti (ATL, C, OVR 64, 12 de titular en 12 PJ) — supera por 6.6 al más bajo (OVR 64 contra 56)

### 1963

- TOTS-M: sale Ángel Clemente Rojas, entra José Sanfilippo (BOC, PG, OVR 69, 20 de titular en 20 PJ) — supera por 7.8 al más bajo sin premio (OVR 69 contra 61)
- TOTS-M: sale Tomás Rolan, entra Yaya Rodríguez (HUR, PG, OVR 67, 25 de titular en 25 PJ) — supera por 4.3 al más bajo sin premio (OVR 67 contra 63)
- All-Rookie: sale Roberto Fernando Frojuelo Roberto, entra Agustín Irusta (SLO, C, OVR 63, 19 de titular en 19 PJ) — supera por 6.5 al más bajo (OVR 63 contra 56)

### 1964

- TOTS-M: sale Osvaldo Mura, entra Norberto Santiago Raffo (BAN, PG, OVR 67, 26 de titular en 26 PJ) — supera por 7.5 al más bajo sin premio (OVR 67 contra 60)
- All-Rookie: sale Fernando José Arean, entra Roberto Perfumo (RAC, PF, OVR 67, 11 de titular en 11 PJ) — supera por 10.8 al más bajo (OVR 67 contra 55)
- All-Rookie: sale Luis Alberto Cubilla, entra Oscar Más (RIV, SF, OVR 65, 24 de titular en 24 PJ) — supera por 6.0 al más bajo (OVR 65 contra 59)

### 1966

- TOTS-D: sale Roberto Rogel, entra José Ramos Delgado (BAN, FC, OVR 71, 36 de titular en 36 PJ) — supera por 4.8 al más bajo sin premio (OVR 71 contra 66)
- ROY: Osvaldo Sosa (ARG, PG, OVR 61, 29 de titular en 29 PJ) → Alberto Ríos (VEL, SG, OVR 65, 38 de titular en 38 PJ) — Alberto Ríos es debutante y queda arriba del ROY (TOTS-M)

### 1967

- TOTS-D: sale Aurelio José Pascuttini, entra José Rafael Albrecht (SLO, PF, OVR 73, 29 de titular en 29 PJ) — supera por 4.2 al más bajo sin premio (OVR 73 contra 68)

### 1968

- TOTS-D: sale Julio Meléndez, entra Roberto Perfumo (RAC, FC, OVR 75, 38 de titular en 38 PJ) — supera por 8.3 al más bajo sin premio (OVR 75 contra 67)
- TOTS-D: sale Rubén Suñé, entra Roberto Matosas (RIV, GF, OVR 74, 32 de titular en 32 PJ) — supera por 5.8 al más bajo sin premio (OVR 74 contra 68)
- TOTS-A: sale Alfredo Obberti, entra Juan Ramón Verón (EST, SF, OVR 75, 26 de titular en 26 PJ) — supera por 7.8 al más bajo sin premio (OVR 75 contra 66)

### 1969

- TOTS-M: sale Norberto Madurga, entra José Pastoriza (IND, SG, OVR 71, 29 de titular en 31 PJ) — supera por 4.4 al más bajo sin premio (OVR 71 contra 67)
- All-Rookie: sale Eduardo Andrés Maglioni, entra Daniel Carnevali (ATL, C, OVR 66, 22 de titular en 22 PJ) — supera por 5.1 al más bajo (OVR 66 contra 63)

### 1970

- TOTS-M: sale Norberto Madurga, entra Miguel Ángel Brindisi (HUR, PG, OVR 72, 20 de titular en 20 PJ) — supera por 6.1 al más bajo sin premio (OVR 72 contra 67)
- TOTS-A: sale Delio Onnis, entra Juan Ramón Verón (EST, SF, OVR 75, 39 de titular en 39 PJ) — supera por 10.4 al más bajo sin premio (OVR 75 contra 65)
- All-Rookie: sale Adolfo Fernández Vázquez, entra Héctor Scotta (UNI, SG, OVR 66, 15 de titular en 15 PJ) — supera por 5.0 al más bajo (OVR 66 contra 61)

### 1971

- TOTS-D: sale Quique Wolff, entra Silvio Marzolini (BOC, GF, OVR 71, 31 de titular en 31 PJ) — supera por 4.8 al más bajo sin premio (OVR 71 contra 65)
- TOTS-M: sale Ángel Landucci, entra Miguel Ángel Brindisi (HUR, SG, OVR 73, 44 de titular en 44 PJ) — supera por 5.9 al más bajo sin premio (OVR 73 contra 67)

### 1972

- TOTS-D: sale Ramón Heredia, entra Silvio Marzolini (BOC, GF, OVR 72, 41 de titular en 41 PJ) — supera por 5.8 al más bajo sin premio (OVR 72 contra 67)

### 1973

- TOTS-M: sale Eduardo Solari, entra Norberto Alonso (RIV, PG, OVR 74, 23 de titular en 26 PJ) — supera por 8.0 al más bajo sin premio (OVR 74 contra 65)

### 1974

- TOTS-D: sale Jorge Olguín, entra Daniel Killer (ROS, PF, OVR 71, 38 de titular en 38 PJ) — supera por 5.1 al más bajo sin premio (OVR 71 contra 66)
- TOTS-M: sale Eduardo Solari, entra Norberto Alonso (RIV, PG, OVR 77, 24 de titular en 24 PJ) — supera por 7.9 al más bajo sin premio (OVR 77 contra 68)
- TOTS-A: sale Roberto Cecilio Cabral, entra Rubén Galletti (EST, SF, OVR 74, 31 de titular en 31 PJ) — supera por 5.7 al más bajo sin premio (OVR 74 contra 68)

### 1975

- TOTS-M: sale Víctor Marchetti, entra Ricardo Bochini (IND, PG, OVR 80, 35 de titular en 35 PJ) — supera por 11.0 al más bajo sin premio (OVR 80 contra 68)
- TOTS-A: sale Carlos Morete, entra Juan Ramón Verón (EST, SF, OVR 78, 44 de titular en 44 PJ) — supera por 5.5 al más bajo sin premio (OVR 78 contra 73)

### 1976

- TOTS-A: sale Daniel Astegiano, entra José Luis Saldaño (COL, F, OVR 66, 25 de titular en 26 PJ) — entra José Luis Saldaño: tiene premio y va a su equipo ideal

### 1977

- TOTS-M: sale Juan José López, entra Diego Maradona (ARG, PG, OVR 74, 49 de titular en 49 PJ) — supera por 5.0 al más bajo sin premio (OVR 74 contra 69)

### 1978

- TOTS-A: sale José Omar Reinaldi, entra Antonio Alzamendi (IND, SF, OVR 70, 39 de titular en 39 PJ) — supera por 5.7 al más bajo sin premio (OVR 70 contra 64)

### 1979

- TOTS-D: sale Ricardo Fertonani, entra Omar Roberto Jorge (VEL, PF, OVR 69, 32 de titular en 32 PJ) — supera por 5.0 al más bajo sin premio (OVR 69 contra 64)
- TOTS-M: sale Pedro Larraquy, entra Ricardo Bochini (IND, PG, OVR 80, 26 de titular en 26 PJ) — supera por 12.0 al más bajo sin premio (OVR 80 contra 68)
- TOTS-A: sale Sergio Fortunato, entra Fernando Husef Alí (UNI, SF, OVR 72, 31 de titular en 31 PJ) — supera por 7.9 al más bajo sin premio (OVR 72 contra 65)

### 1980

- TOTS-M: sale Jorge Ribolzi, entra Ricardo Bochini (IND, PG, OVR 78, 32 de titular en 32 PJ) — supera por 13.7 al más bajo sin premio (OVR 78 contra 64)

### 1981

- TOTS-D: sale Juan Domingo Rocchia, entra Oscar Garré (FCO, GF, OVR 67, 46 de titular en 46 PJ) — entra Oscar Garré: tiene premio y va a su equipo ideal
- TOTS-D: sale Mario Killer, entra Oscar Ruggeri (BOC, FC, OVR 74, 28 de titular en 29 PJ) — supera por 6.7 al más bajo sin premio (OVR 74 contra 66)
- TOTS-M: sale Juan Ramón Carrasco, entra Ricardo Bochini (IND, PG, OVR 79, 44 de titular en 44 PJ) — supera por 5.1 al más bajo sin premio (OVR 79 contra 74)
- TOTS-A: sale Raúl de la Cruz Chaparro, entra Carlos Bianchi (VEL, F, OVR 71, 33 de titular en 40 PJ) — entra Carlos Bianchi: tiene premio y va a su equipo ideal

### 1982

- TOTS-D: sale Hugo Villaverde, entra Oscar Ruggeri (BOC, FC, OVR 74, 42 de titular en 43 PJ) — supera por 6.5 al más bajo sin premio (OVR 74 contra 68)
- TOTS-M: sale Miguel Ángel Russo, entra Miguel Ángel Brindisi (BOC, PG, OVR 76, 33 de titular en 33 PJ) — supera por 6.9 al más bajo sin premio (OVR 76 contra 68)

### 1983

- TOTS-M: sale Rubén Darío Insúa, entra Enzo Francescoli (RIV, PG, OVR 75, 26 de titular en 26 PJ) — supera por 6.4 al más bajo sin premio (OVR 75 contra 67)

### 1984

- TOTS-M: sale Carlos Alberto Arregui, entra Ricardo Bochini (IND, PG, OVR 77, 27 de titular en 27 PJ) — supera por 8.0 al más bajo sin premio (OVR 77 contra 68)

### 1985

- TOTS-M: sale Mario Finarolli, entra Ricardo Bochini (IND, PG, OVR 77, 6 de titular en 6 PJ) — supera por 6.7 al más bajo sin premio (OVR 77 contra 69)
- TOTS-M: sale Claudio Morresi, entra Américo Gallego (RIV, G, OVR 76, 9 de titular en 9 PJ) — supera por 5.6 al más bajo sin premio (OVR 76 contra 70)
- All-Rookie: sale Mario Rubén Moyano, entra José Luis Rodríguez (CDE, SF, OVR 64, 8 de titular en 8 PJ) — supera por 17.0 al más bajo (OVR 64 contra 47)
- All-Rookie: sale Claudio Javier Nigretti, entra Osvaldo Rubén Ingrao (GIM, PF, OVR 61, 9 de titular en 9 PJ) — supera por 12.0 al más bajo (OVR 61 contra 50)
- All-Rookie: sale Jorge Villazán, entra Ricardo Daniel Kuzemka (GIM, G, OVR 61, 8 de titular en 8 PJ) — supera por 6.6 al más bajo (OVR 61 contra 56)

### 1986

- TOTS-A: sale Enzo Francescoli — jugó de PG ese año: no es de esta línea
- TOTS-M: sale Américo Gallego, entra Enzo Francescoli (RIV, PG, OVR 85, 32 de titular en 32 PJ) — entra Enzo Francescoli: tiene premio y va a su equipo ideal
- TOTS-A: entra Jorge Alberto Comas (VEL, SF, OVR 70, 22 de titular en 22 PJ) — faltaba uno
- All-Rookie: sale José Alberto Batista, entra Pedro Catalano (CDE, C, OVR 73, 36 de titular en 36 PJ) — supera por 8.9 al más bajo (OVR 73 contra 65)

### 1987

- TOTS-A: sale Alfredo Graciani, entra José Luis Rodríguez (CDE, SF, OVR 73, 28 de titular en 28 PJ) — supera por 4.8 al más bajo sin premio (OVR 73 contra 68)

### 1988

- TOTS-M: sale Blas Armando Giunta, entra Ricardo Bochini (IND, PG, OVR 81, 32 de titular en 32 PJ) — supera por 12.6 al más bajo sin premio (OVR 81 contra 68)
- ROY: Jorge Da Silva (RIV, F, OVR 72, 31 de titular en 32 PJ) → Rubén Paz (RAC, SF, OVR 82, 21 de titular en 22 PJ) — Rubén Paz es debutante y queda arriba del ROY (BDO, TOTS-A, WNG)
- All-Rookie: sale Raúl José Espindola, entra Jorge Ricardo Sarmiento (ARM, C, OVR 64, 36 de titular en 36 PJ) — supera por 5.5 al más bajo (OVR 64 contra 60)

### 1989

- TOTS-D: sale José Alberto Batista, entra Daniel Alberto Passarella (RIV, PF, OVR 74, 24 de titular en 24 PJ) — supera por 6.5 al más bajo sin premio (OVR 74 contra 66)

### 1990

- ROY: Félix Torres Rodríguez (MAN, F, OVR 69, 33 de titular en 35 PJ) → Rubén Da Silva (RIV, F, OVR 72, 18 de titular en 22 PJ) — Rubén Da Silva es debutante y queda arriba del ROY (TOTS-A)
- All-Rookie: sale Mauricio Roberto Pochettino, entra Rubén Da Silva (RIV, F, OVR 72, 18 de titular en 22 PJ) — entra el ROY

### 1992

- TOTS-A: sale Darío Scotto, entra Ariel Arnaldo Ortega (RIV, SF, OVR 62, 6 de titular en 14 PJ) — entra Ariel Arnaldo Ortega: tiene premio y va a su equipo ideal
- All-Rookie: sale Ariel Arnaldo Ortega, entra Osvaldo Javier Sodero (BEL, C, OVR 65, 38 de titular en 38 PJ) — supera por 6.4 al más bajo (OVR 65 contra 62)
- All-Rookie: sale Roberto Cabañas, entra Ariel Arnaldo Ortega (RIV, SF, OVR 62, 6 de titular en 14 PJ) — Ariel Arnaldo Ortega queda arriba de Roberto Cabañas en el orden del año (por sus premios o su equipo ideal)

### 1995

- TOTS-D: sale Roberto Ayala, entra Guillermo Sanguinetti (GIM, GF, OVR 67, 35 de titular en 36 PJ) — entra Guillermo Sanguinetti: tiene premio y va a su equipo ideal

### 1996

- TOTS-D: sale Celso Ayala, entra Carlos Mac Allister (BOC, GF, OVR 67, 32 de titular en 34 PJ) — entra Carlos Mac Allister: tiene premio y va a su equipo ideal

### 1997

- TOTS-A: sale Enzo Francescoli, entra Ariel Arnaldo Ortega (RIV, SF, OVR 69, 12 de titular en 16 PJ) — entra Ariel Arnaldo Ortega: tiene premio y va a su equipo ideal

### 1998 (nuevo: propuesta completa)

- N10: — → Patricio Alejandro Camps (VEL, PG, OVR 76, 37 de titular en 37 PJ) — el MVP gana el premio de su puesto
- Golden Glove: — → José Luis Félix Chilavert (VEL, C, OVR 74, 35 de titular en 35 PJ) — el DPOY gana el premio de su puesto
- STR: — → Roberto Carlos Sosa (GIM, F, OVR 73, 38 de titular en 38 PJ) — nuevo (1998)
- WNG: — → Martín Palermo (BOC, SF, OVR 74, 31 de titular en 32 PJ) — nuevo (1998)
- MID: — → Daniel Cravero (LAN, G, OVR 71, 33 de titular en 34 PJ) — nuevo (1998)
- FB: — → Andrés Guglielminpietro (GIM, GF, OVR 69, 38 de titular en 38 PJ) — nuevo (1998)
- CB: — → Federico Guillermo Lussenhoff (SLO, PF, OVR 71, 34 de titular en 34 PJ) — nuevo (1998)
- FMVP: — → Patricio Alejandro Camps (VEL, PG, OVR 76, 37 de titular en 37 PJ) — el MVP es del campeón
- SUB: — → Jorge Burruchaga (IND, PG, OVR 70, 18 de titular en 20 PJ) — nuevo (1998)
- ROY: — → Martín Mauricio Astudillo (GJU, G, OVR 67, 28 de titular en 31 PJ) — nuevo (1998)
- MIP: — → Christian Bassedas (VEL, SF, OVR 74, 30 de titular en 31 PJ) — nuevo (1998; de 66 a 74 contra 1997)
- Golden Boot: — → Roberto Carlos Sosa (GIM, F, OVR 73, 38 de titular en 38 PJ) — el que hizo más goles (28)
- Playmaker Award: — → Cristian Gastón Zermatten (ARG, SG, OVR 66, 28 de titular en 29 PJ) — el de más asistencias (202)


## Segunda vuelta (los OVR que movieron los premios)


### 1942

- TOTS-M: sale Norberto Yácono, entra Carlos Sosa (BOC, GF, OVR 74, 27 de titular en 27 PJ) — supera por 4.6 al más bajo sin premio (OVR 74 contra 69)

### 1953

- TOTS-D: sale Oscar Antonio Huss, entra Federico Vairo (ROS, PF, OVR 72, 25 de titular en 25 PJ) — supera por 4.3 al más bajo sin premio (OVR 72 contra 68)

### 1980

- TOTS-M: sale Patricio José Hernandez, entra Miguel Ángel Brindisi (HUR, SG, OVR 76, 36 de titular en 36 PJ) — supera por 5.4 al más bajo sin premio (OVR 76 contra 70)

### 1985

- TOTS-A: sale José Raúl Iglesias, entra Alberto Márcico (FCO, F, OVR 73, 6 de titular en 6 PJ) — supera por 6.4 al más bajo sin premio (OVR 73 contra 66)

### 1997

- TOTS-A: sale José Luis Calderón, entra Diego Latorre (BOC, SF, OVR 70, 33 de titular en 35 PJ) — supera por 4.3 al más bajo sin premio (OVR 70 contra 67)


## Dudas (no cambian nada)

Ganadores con 6 o más de OVR debajo del mejor de su premio (el usuario los eligió; las votaciones los ponen primeros igual):

- 1931 TOTS-A: 3 de EST (los que tienen premio)
- 1932 DPOY: José Della Torre (RAC, FC, OVR 66, 25 de titular en 25 PJ); el de más OVR del premio es José María Minella (GIM, G, OVR 73, 31 de titular en 31 PJ)
- 1932 MID: Juan Carlos Corazzo (IND, G, OVR 71, 34 de titular en 34 PJ); el de más OVR del premio es Antonio Sastre (IND, SG, OVR 80, 34 de titular en 34 PJ)
- 1932 SUB: Juan Raúl Echevarrieta (GIM, SF, OVR 55, 12 de titular en 12 PJ); el de más OVR del premio es Roberto Cherro (BOC, PG, OVR 65, 18 de titular en 18 PJ)
- 1933 SUB: Carlos Alberto Querzoli (VEL, F, OVR 49, 11 de titular en 11 PJ); el de más OVR del premio es Roberto Cherro (BOC, PG, OVR 65, 20 de titular en 20 PJ)
- 1934 STR: Evaristo Barrera (RAC, F, OVR 72, 34 de titular en 34 PJ); el de más OVR del premio es Delfín Benítez Cáceres (BOC, F, OVR 80, 34 de titular en 34 PJ)
- 1934 WNG: Vicente Cusatti (BOC, SF, OVR 69, 38 de titular en 38 PJ); el de más OVR del premio es Carlos Peucelle (RIV, SF, OVR 75, 35 de titular en 35 PJ)
- 1934 SUB: José Antonio Lamas (RIV, PG, OVR 48, 15 de titular en 15 PJ); el de más OVR del premio es Luis Manuel Fazio (IND, FC, OVR 68, 13 de titular en 13 PJ)
- 1935 SUB: Francisco Provvidente (BOC, F, OVR 43, 6 de titular en 6 PJ); el de más OVR del premio es José Manuel Moreno (RIV, PG, OVR 75, 20 de titular en 20 PJ)
- 1936 ROY: Lorenzo Tornaroli (ATL, F, OVR 62, 30 de titular en 30 PJ); el de más OVR del premio es Enrique García (RAC, SF, OVR 73, 30 de titular en 30 PJ)
- 1936 SUB: Genaro Canteli (SLO, F, OVR 59, 15 de titular en 15 PJ); el de más OVR del premio es Pedro Arico Suárez (BOC, GF, OVR 69, 20 de titular en 20 PJ)
- 1937 SUB: Francisco Provvidente (BOC, F, OVR 42, 8 de titular en 8 PJ); el de más OVR del premio es José María Minella (RIV, G, OVR 73, 17 de titular en 17 PJ)
- 1938 N10: Vicente de la Mata (IND, PG, OVR 78, 28 de titular en 28 PJ); el de más OVR del premio es José Manuel Moreno (RIV, PG, OVR 84, 31 de titular en 31 PJ)
- 1938 SUB: Alberto Lorenzo (SLO, F, OVR 60, 10 de titular en 10 PJ); el de más OVR del premio es Raúl Leguizamón (IND, G, OVR 69, 16 de titular en 16 PJ)
- 1939 SUB: Harry Hayes Jr. (ROS, F, OVR 47, 11 de titular en 11 PJ); el de más OVR del premio es Aarón Wergifker (RIV, GF, OVR 65, 18 de titular en 18 PJ)
- 1940 SUB: Rodolfo Danza (FCO, SF, OVR 55, 17 de titular en 17 PJ); el de más OVR del premio es Carlos Peucelle (RIV, SF, OVR 68, 13 de titular en 13 PJ)
- 1941 SUB: Juan Carlos Muñoz (RIV, SF, OVR 56, 14 de titular en 14 PJ); el de más OVR del premio es Emilio Baldonedo (HUR, PG, OVR 73, 17 de titular en 17 PJ)
- 1942 SUB: Roberto D'Alessandro (RIV, F, OVR 59, 8 de titular en 8 PJ); el de más OVR del premio es Jorge Alberti (HUR, PF, OVR 70, 18 de titular en 18 PJ)
- 1943 SUB: Mario Fernández (SLO, PG, OVR 48, 12 de titular en 12 PJ); el de más OVR del premio es Norberto Méndez (HUR, PG, OVR 73, 17 de titular en 17 PJ)
- 1944 STR: Atilio Mellone (HUR, F, OVR 66, 28 de titular en 28 PJ); el de más OVR del premio es Adolfo Pedernera (RIV, F, OVR 81, 27 de titular en 27 PJ)
- 1944 SUB: Osvaldo Bottini (VEL, PG, OVR 46, 14 de titular en 14 PJ); el de más OVR del premio es Sebastián Gualco (FCO, C, OVR 66, 17 de titular en 17 PJ)
- 1945 SUB: Andrés Maximiliano Peñalva (SLO, C, OVR 55, 16 de titular en 16 PJ); el de más OVR del premio es Juan Carlos Muñoz (RIV, SF, OVR 65, 14 de titular en 14 PJ)
- 1946 DPOY: Oscar Basso (SLO, PF, OVR 71, 30 de titular en 30 PJ); el de más OVR del premio es Carlos Sosa (BOC, GF, OVR 77, 29 de titular en 29 PJ)
- 1946 SUB: Alfredo Runzer (NOB, F, OVR 48, 12 de titular en 13 PJ); el de más OVR del premio es José Manuel Moreno (RIV, PG, OVR 78, 13 de titular en 13 PJ)
- 1947 SUB: Héctor Rial (SLO, PG, OVR 51, 8 de titular en 8 PJ); el de más OVR del premio es Ángel Labruna (RIV, PG, OVR 78, 18 de titular en 18 PJ)
- 1948 SUB: Juan Carlos Carrera (BAN, PG, OVR 52, 8 de titular en 8 PJ); el de más OVR del premio es René Pontoni (SLO, F, OVR 72, 16 de titular en 16 PJ)
- 1949 WNG: Santiago Vernazza (PLA, SF, OVR 71, 31 de titular en 31 PJ); el de más OVR del premio es Félix Loustau (RIV, SF, OVR 78, 34 de titular en 34 PJ)
- 1949 SUB: Mario Papa (SLO, PG, OVR 59, 16 de titular en 16 PJ); el de más OVR del premio es Carlos Sosa (BOC, GF, OVR 72, 16 de titular en 16 PJ)
- 1950 STR: Carlos Lacasia (IND, F, OVR 63, 32 de titular en 32 PJ); el de más OVR del premio es Walter Gómez (RIV, F, OVR 75, 34 de titular en 34 PJ)
- 1950 Golden Glove: Obdulio Diano (BOC, C, OVR 68, 27 de titular en 27 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 77, 33 de titular en 33 PJ)
- 1950 SUB: Manuel Blanco (RAC, F, OVR 56, 11 de titular en 11 PJ); el de más OVR del premio es Juan Carlos Fonda (RAC, GF, OVR 63, 13 de titular en 13 PJ)
- 1951 N10: Nicolás Moreno (BAN, PG, OVR 72, 30 de titular en 30 PJ); el de más OVR del premio es Ángel Labruna (RIV, PG, OVR 79, 29 de titular en 29 PJ)
- 1951 SUB: Juan Manuel Romay (IND, PG, OVR 49, 13 de titular en 13 PJ); el de más OVR del premio es Mario Boyé (RAC, SF, OVR 71, 14 de titular en 14 PJ)
- 1952 Golden Glove: Héctor Grisetti (RAC, C, OVR 68, 23 de titular en 23 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 76, 22 de titular en 22 PJ)
- 1952 SUB: Adalberto Rodríguez (BAN, PG, OVR 56, 14 de titular en 14 PJ); el de más OVR del premio es Norberto Méndez (RAC, PG, OVR 69, 18 de titular en 18 PJ)
- 1953 STR: Raúl Francisco Gutiérrez (GIM, F, OVR 65, 24 de titular en 24 PJ); el de más OVR del premio es Walter Gómez (RIV, F, OVR 75, 21 de titular en 21 PJ)
- 1953 SUB: Urbano Reynoso (LAN, PG, OVR 50, 15 de titular en 15 PJ); el de más OVR del premio es Eduardo Ricagni (HUR, PG, OVR 71, 12 de titular en 12 PJ)
- 1954 MVP: José Borello (BOC, F, OVR 71, 24 de titular en 24 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 80, 29 de titular en 29 PJ)
- 1954 DPOY: Julio Elías Musimessi (BOC, C, OVR 72, 25 de titular en 25 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 80, 29 de titular en 29 PJ)
- 1954 Golden Glove: Julio Elías Musimessi (BOC, C, OVR 72, 25 de titular en 25 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 80, 29 de titular en 29 PJ)
- 1955 DPOY: Pedro Dellacha (RAC, FC, OVR 74, 25 de titular en 25 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 80, 30 de titular en 30 PJ)
- 1955 STR: Francisco Loiácono (GIM, F, OVR 62, 28 de titular en 28 PJ); el de más OVR del premio es Walter Gómez (RIV, F, OVR 70, 15 de titular en 15 PJ)
- 1955 ROY: Julio Héctor Ravelli (CHA, F, OVR 55, 26 de titular en 26 PJ); el de más OVR del premio es Oreste Osmar Corbatta (RAC, SF, OVR 69, 14 de titular en 14 PJ)
- 1955 SUB: Mario Alfredo Pavez (CHA, PG, OVR 41, 14 de titular en 14 PJ); el de más OVR del premio es Walter Gómez (RIV, F, OVR 70, 15 de titular en 15 PJ)
- 1957 Golden Glove: Julio Cozzi (IND, C, OVR 71, 30 de titular en 30 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 78, 30 de titular en 30 PJ)
- 1957 SUB: Osvaldo Biaggio (BOC, PG, OVR 46, 12 de titular en 12 PJ); el de más OVR del premio es Osvaldo Nardiello (NOB, SF, OVR 65, 12 de titular en 12 PJ)
- 1958 DPOY: Marcelo Echegaray (ATL, PF, OVR 69, 30 de titular en 30 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 76, 20 de titular en 20 PJ)
- 1958 WNG: Osvaldo Nardiello (BOC, SF, OVR 71, 29 de titular en 29 PJ); el de más OVR del premio es Oreste Osmar Corbatta (RAC, SF, OVR 77, 25 de titular en 25 PJ)
- 1958 CB: Marcelo Echegaray (ATL, PF, OVR 69, 30 de titular en 30 PJ); el de más OVR del premio es Pedro Dellacha (RAC, FC, OVR 75, 21 de titular en 21 PJ)
- 1958 Golden Glove: Ángel Rocha (ATL, C, OVR 69, 30 de titular en 30 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 76, 20 de titular en 20 PJ)
- 1958 SUB: Pedro Mansilla (BOC, F, OVR 55, 16 de titular en 16 PJ); el de más OVR del premio es Federico Vairo (RIV, PF, OVR 73, 12 de titular en 12 PJ)
- 1959 DPOY: Rubén Marino Navarro (IND, FC, OVR 70, 30 de titular en 30 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 76, 15 de titular en 15 PJ)
- 1959 Golden Glove: Vladimiro Tarnawsky (NOB, C, OVR 67, 26 de titular en 26 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 76, 15 de titular en 15 PJ)
- 1959 ROY: Julio Orfilio Acosta (FCO, F, OVR 53, 23 de titular en 23 PJ); el de más OVR del premio es Miguel Ángel Sánchez (LAN, C, OVR 64, 30 de titular en 30 PJ)
- 1959 SUB: Manuel Alberto Murúa (RAC, SF, OVR 50, 9 de titular en 9 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 76, 15 de titular en 15 PJ)
- 1960 SUB: José Yudica (BOC, SF, OVR 60, 17 de titular en 17 PJ); el de más OVR del premio es David Carmelo Iñigo (SLO, PF, OVR 68, 11 de titular en 11 PJ)
- 1961 DPOY: José Ramos Delgado (RIV, FC, OVR 73, 30 de titular en 30 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 81, 28 de titular en 28 PJ)
- 1962 DPOY: Orlando Peçanha (BOC, PF, OVR 68, 28 de titular en 28 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 80, 20 de titular en 20 PJ)
- 1962 CB: Orlando Peçanha (BOC, PF, OVR 68, 28 de titular en 28 PJ); el de más OVR del premio es José Ramos Delgado (RIV, FC, OVR 74, 17 de titular en 17 PJ)
- 1962 Golden Glove: Antonio Roma (BOC, C, OVR 71, 18 de titular en 18 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 80, 20 de titular en 20 PJ)
- 1962 SUB: Adalberto Marchesi (HUR, PG, OVR 60, 13 de titular en 13 PJ); el de más OVR del premio es Ermindo Onega (RIV, PG, OVR 73, 10 de titular en 10 PJ)
- 1963 SUB: Néstor Gilberto Subiat (VEL, PG, OVR 50, 9 de titular en 9 PJ); el de más OVR del premio es Silvio Marzolini (BOC, GF, OVR 74, 11 de titular en 11 PJ)
- 1964 Golden Glove: Antonio Roma (BOC, C, OVR 72, 30 de titular en 30 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 78, 26 de titular en 26 PJ)
- 1965 ROY: Olindo Guzmán (PLA, F, OVR 61, 31 de titular en 31 PJ); el de más OVR del premio es Alberto Poletti (EST, C, OVR 67, 33 de titular en 33 PJ)
- 1965 SUB: Norberto Menéndez (BOC, F, OVR 55, 14 de titular en 14 PJ); el de más OVR del premio es Amadeo Carrizo (RIV, C, OVR 75, 19 de titular en 19 PJ)
- 1967 DPOY: Oscar Malbernat (EST, GF, OVR 70, 37 de titular en 37 PJ); el de más OVR del premio es Roberto Perfumo (RAC, FC, OVR 80, 26 de titular en 26 PJ)
- 1967 CB: Ramón Aguirre Suárez (EST, FC, OVR 69, 33 de titular en 33 PJ); el de más OVR del premio es Roberto Perfumo (RAC, FC, OVR 80, 26 de titular en 26 PJ)
- 1967 SUB: Héctor Yazalde (IND, F, OVR 63, 10 de titular en 10 PJ); el de más OVR del premio es Antonio Rattín (BOC, G, OVR 71, 20 de titular en 20 PJ)
- 1970 SUB: Antonio Cabrera (BOC, SG, OVR 51, 8 de titular en 16 PJ); el de más OVR del premio es Carlos Bianchi (VEL, F, OVR 74, 21 de titular en 23 PJ)
- 1971 DPOY: Ricardo Pavoni (IND, GF, OVR 69, 44 de titular en 44 PJ); el de más OVR del premio es Hugo Orlando Gatti (GIM, C, OVR 75, 43 de titular en 43 PJ)
- 1971 SUB: Carlos Alberto Bulla (RIV, F, OVR 56, 12 de titular en 30 PJ); el de más OVR del premio es Juan Ramón Verón (EST, SF, OVR 72, 25 de titular en 25 PJ)
- 1972 FB: Quique Wolff (RAC, GF, OVR 66, 41 de titular en 41 PJ); el de más OVR del premio es Silvio Marzolini (BOC, GF, OVR 72, 41 de titular en 41 PJ)
- 1972 SUB: José Sanfilippo (SLO, SF, OVR 59, 12 de titular en 27 PJ); el de más OVR del premio es Héctor Scotta (SLO, SF, OVR 71, 22 de titular en 24 PJ)
- 1973 DPOY: Daniel Buglione (HUR, FC, OVR 67, 42 de titular en 43 PJ); el de más OVR del premio es Hugo Orlando Gatti (GIM, C, OVR 77, 40 de titular en 40 PJ)
- 1973 Golden Glove: Héctor Roganti (HUR, C, OVR 69, 47 de titular en 47 PJ); el de más OVR del premio es Hugo Orlando Gatti (GIM, C, OVR 77, 40 de titular en 40 PJ)
- 1973 SUB: Rubén Peracca (BOC, SG, OVR 62, 16 de titular en 33 PJ); el de más OVR del premio es Ricardo Bochini (IND, PG, OVR 75, 19 de titular en 21 PJ)
- 1974 SUB: Alfredo Letanú (BOC, SF, OVR 58, 14 de titular en 33 PJ); el de más OVR del premio es Daniel Alberto Passarella (RIV, PF, OVR 72, 20 de titular en 22 PJ)
- 1975 MID: Juan José López (RIV, SG, OVR 70, 53 de titular en 53 PJ); el de más OVR del premio es Miguel Ángel Brindisi (HUR, SG, OVR 76, 48 de titular en 48 PJ)
- 1975 SUB: Alejandro Sabella (RIV, PG, OVR 59, 13 de titular en 30 PJ); el de más OVR del premio es Daniel Alberto Passarella (RIV, GF, OVR 75, 17 de titular en 29 PJ)
- 1976 ROY: Pedro Coronel (STE, SF, OVR 62, 38 de titular en 40 PJ); el de más OVR del premio es Julio César Falcioni (VEL, C, OVR 68, 42 de titular en 42 PJ)
- 1976 SUB: Mario Cabrera (HUR, SF, OVR 59, 9 de titular en 21 PJ); el de más OVR del premio es Ricardo Bochini (IND, PG, OVR 78, 19 de titular en 19 PJ)
- 1977 N10: Víctor Marchetti (RIV, PG, OVR 74, 45 de titular en 45 PJ); el de más OVR del premio es Ricardo Bochini (IND, PG, OVR 80, 53 de titular en 53 PJ)
- 1977 SUB: Jorge Oscar Santecchia (EST, SF, OVR 60, 25 de titular en 51 PJ); el de más OVR del premio es Hugo Orlando Gatti (BOC, C, OVR 74, 25 de titular en 25 PJ)
- 1978 SUB: Armando Mario Husillos (BOC, F, OVR 50, 11 de titular en 24 PJ); el de más OVR del premio es Hugo Orlando Gatti (BOC, C, OVR 73, 28 de titular en 28 PJ)
- 1979 SUB: Ramón Díaz (RIV, SF, OVR 62, 7 de titular en 16 PJ); el de más OVR del premio es Hugo Orlando Gatti (BOC, C, OVR 74, 15 de titular en 15 PJ)
- 1980 Golden Glove: Carlos Biasutto (PLA, C, OVR 75, 43 de titular en 43 PJ); el de más OVR del premio es Ubaldo Fillol (RIV, C, OVR 81, 47 de titular en 47 PJ)
- 1980 SUB: Víctor Ramos (NOB, SF, OVR 59, 17 de titular en 36 PJ); el de más OVR del premio es Juan Ramón Verón (EST, SF, OVR 71, 24 de titular en 32 PJ)
- 1981 STR: Carlos Bianchi (VEL, F, OVR 71, 33 de titular en 40 PJ); el de más OVR del premio es Miguel Ángel Brindisi (BOC, F, OVR 80, 41 de titular en 43 PJ)
- 1981 SUB: Alberto Márcico (FCO, SF, OVR 54, 9 de titular en 40 PJ); el de más OVR del premio es Norberto Alonso (RIV, PG, OVR 73, 27 de titular en 27 PJ)
- 1982 N10: Roberto Gasparini (CAR, PG, OVR 74, 51 de titular en 51 PJ); el de más OVR del premio es Jorge Burruchaga (IND, PG, OVR 80, 51 de titular en 52 PJ)
- 1982 SUB: Rubén Alcides Molina (CAR, F, OVR 52, 15 de titular en 34 PJ); el de más OVR del premio es Ricardo Bochini (IND, PG, OVR 78, 23 de titular en 26 PJ)
- 1983 DPOY: Héctor Cúper (FCO, FC, OVR 71, 44 de titular en 44 PJ); el de más OVR del premio es Hugo Orlando Gatti (BOC, C, OVR 77, 42 de titular en 42 PJ)
- 1983 SUB: Darío Campagna (ROS, PG, OVR 50, 13 de titular en 31 PJ); el de más OVR del premio es Ubaldo Fillol (ARG, C, OVR 77, 27 de titular en 27 PJ)
- 1984 SUB: Juan José López (ARG, PG, OVR 59, 10 de titular en 26 PJ); el de más OVR del premio es Américo Gallego (RIV, G, OVR 73, 25 de titular en 25 PJ)
- 1985 STR: Pedro Pablo Pasculli (ARG, F, OVR 67, 6 de titular en 6 PJ); el de más OVR del premio es Alberto Márcico (FCO, F, OVR 73, 6 de titular en 6 PJ)
- 1985 CB: Héctor Cúper (FCO, FC, OVR 68, 7 de titular en 7 PJ); el de más OVR del premio es Oscar Ruggeri (RIV, PF, OVR 76, 9 de titular en 9 PJ)
- 1985 ROY: Victor Hugo Crema (ERC, F, OVR 49, 7 de titular en 7 PJ); el de más OVR del premio es José Luis Rodríguez (CDE, SF, OVR 64, 8 de titular en 8 PJ)
- 1985 SUB: Osvaldo Mattei (INS, SF, OVR 36, 4 de titular en 10 PJ); el de más OVR del premio es Nery Pumpido (RIV, C, OVR 73, 5 de titular en 5 PJ)
- 1986 SUB: Néstor Gorosito (RIV, G, OVR 54, 7 de titular en 32 PJ); el de más OVR del premio es Claudio Borghi (ARG, F, OVR 67, 21 de titular en 21 PJ)
- 1987 MVP: Omar Arnaldo Palma (ROS, SG, OVR 75, 38 de titular en 38 PJ); el de más OVR del premio es Ricardo Bochini (IND, PG, OVR 82, 38 de titular en 38 PJ)
- 1987 DPOY: Héctor Cúper (FCO, FC, OVR 70, 38 de titular en 38 PJ); el de más OVR del premio es Hugo Orlando Gatti (BOC, C, OVR 79, 35 de titular en 35 PJ)
- 1987 N10: Miguel Ángel Colombatti (RAC, PG, OVR 71, 38 de titular en 38 PJ); el de más OVR del premio es Ricardo Bochini (IND, PG, OVR 82, 38 de titular en 38 PJ)
- 1987 SUB: José Percudani (IND, F, OVR 52, 9 de titular en 24 PJ); el de más OVR del premio es Ubaldo Fillol (RAC, C, OVR 78, 13 de titular en 13 PJ)
- 1988 DPOY: Jorge Pautasso (NOB, PF, OVR 70, 36 de titular en 36 PJ); el de más OVR del premio es Ubaldo Fillol (RAC, C, OVR 80, 35 de titular en 35 PJ)
- 1988 N10: Roque Alfaro (NOB, PG, OVR 71, 33 de titular en 38 PJ); el de más OVR del premio es Ricardo Bochini (IND, PG, OVR 81, 32 de titular en 32 PJ)
- 1988 SUB: Abel Eduardo Balbo (NOB, F, OVR 60, 6 de titular en 23 PJ); el de más OVR del premio es Omar Arnaldo Palma (RIV, SG, OVR 67, 14 de titular en 15 PJ)
- 1989 SUB: Patricio Mac Allister (EST, SF, OVR 53, 10 de titular en 24 PJ); el de más OVR del premio es Claudio Borghi (RIV, PG, OVR 71, 18 de titular en 19 PJ)
- 1992 SUB: Gustavo López (IND, SG, OVR 61, 8 de titular en 18 PJ); el de más OVR del premio es Roberto Cabañas (BOC, F, OVR 69, 21 de titular en 25 PJ)
- 1993 WNG: Jorge Orlando López (SMT, SF, OVR 67, 32 de titular en 34 PJ); el de más OVR del premio es Manteca Martínez (BOC, SF, OVR 77, 32 de titular en 34 PJ)
- 1994 SUB: Carlos Alfaro Moreno (IND, SF, OVR 63, 10 de titular en 14 PJ); el de más OVR del premio es Oscar Ruggeri (SLO, PF, OVR 78, 9 de titular en 13 PJ)
- 1995 SUB: Christian Bassedas (VEL, SF, OVR 64, 17 de titular en 21 PJ); el de más OVR del premio es Roberto Trotta (VEL, FC, OVR 70, 20 de titular en 24 PJ)
- 1997 SUB: Carlos Ramón Rosas (GJU, SG, OVR 47, 14 de titular en 18 PJ); el de más OVR del premio es Patricio Alejandro Camps (VEL, PG, OVR 69, 19 de titular en 23 PJ)
