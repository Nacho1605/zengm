# Revisión objetiva de los premios 1932-1966 (06/12/2026, v3.5.9)

El usuario: "es mucho más probable que YO cometa un error que lo cometas vos.
Tenés libertad creativa para solucionar todos los problemas que encuentres con
respecto a la asignación de awards. Yo soy un ser subjetivo y acá debería
premiar la objetividad."

Herramienta: `tools/argentina/premios-objetivos.py` (la regla completa está
en su encabezado). Escribe la lista `listas/2026-12-06-6-objetiva.txt`, que
se pasó con `premios-lista.ts` (las listas del usuario quedan como estaban en
`listas/`; `a-mano.json` de la v3.5.8 se puede recuperar con git).

## La medida

Para cada jugador y temporada, el **puntaje** con que se arma su OVR de ese
año (`historicos-ovr-temporada.py`): minutos, titularidades, goles en la
escala de su época, puntos por partido de su club y si salió campeón, contra
los de su línea ese año, a la escala de hoy. Sin la jerarquía (lo que "no ven
los números"), sin el suavizado entre temporadas y con la edad fija en 27: la
edad de los históricos es estimada (debut a los 20) y no tiene que decidir un
premio (en 1967-1989 ya se mide así).

## La regla

- El elegido se queda si está a menos de **4 puntos** del mejor que podía
  ganarlo; si no, el premio pasa al mejor. Así quedan casi todos los que
  estaban "en la pelea"; cambian los que estaban claramente atrás.
- Podían ganarlo los **titulares** de ese año (la mitad de los partidos del
  que más jugó en su club, o más), del puesto o la línea del premio en esa
  temporada (puestos por temporada de la v3.5.8).
- **BDO, ROY y All-Rookie** (todas las líneas): puntos sobre el titular
  promedio de su línea (si no, ganan los arqueros: el titular promedio tiene
  63 y el atacante 56).
- **Golden Glove:** la valla menos vencida (goles en contra por partido de su
  club); el elegido se queda si su club recibió menos de 0,15 por partido más
  que la mejor.
- **Defensores** (DPOY, CB, FB, TOTS-D): su puntaje casi solo ve minutos y
  la fuerza del club, así que para cambiarlo, además, el club del otro tuvo
  que recibir menos goles.
- **ROY y All-Rookie:** los que debutaron en Primera ese año (también los que
  llegaron del exterior, como los eligió el usuario) con un cuarto de los
  partidos del que más jugó en su club; el elegido también vale si había
  jugado 3 partidos o menos antes (como se decidió en la v3.5.8). 1932 no se
  revisa (no hay 1931).
- **MIP:** no se busca "el mejor" (el puntaje mezcla nivel y minutos): el
  elegido se queda si es titular, ya había jugado y mejoró 3 puntos o más.
- **Equipos ideales:** cada uno contra el mejor de su mismo puesto que no está
  en el equipo, con el reparto por club (2; 3 si fue el campeón) y cada
  jugador en un solo equipo ideal por año. All-Rookie, sin puestos y con el
  mismo reparto.
- **No se revisan:** Golden Boot y Playmaker (ya son los datos), SUB y FMVP
  (no hay una medida).

## Resultado

1.048 premios revisados (cada jugador de un equipo ideal cuenta uno);
**cambian 122** (12 %), en 105 líneas de la lista:

| Premio | Cambian | De |
|---|---|---|
| BDO | 11 | 35 |
| Golden Glove | 4 | 35 |
| DPOY / CB | 0 | 35 / 35 |
| FB | 1 | 5 |
| MID | 5 | 35 |
| N10 | 6 | 35 |
| WNG | 8 | 35 |
| STR | 1 | 35 |
| ROY | 12 | 34 |
| MIP | 1 | 34 |
| TOTS-D | 3 | 175 |
| TOTS-M | 21 | 175 |
| TOTS-A | 12 | 175 |
| All-Rookie | 37 | 170 |

Lo más grande: el BDO de 1950 (Walter Gómez, 20 goles en 34 partidos con
River: 15.º de los titulares del año) pasa a Llamil Simes (Racing
campeón); los BDO a arqueros y defensores (Musimessi 1954, Roma 1964, Perfumo
1966) y a Rattin 1965 pasan a los atacantes de mejor año. Moreno (1941),
Pedernera (1942 y el STR de 1943) y Pontoni (1946) pierden el BDO por los
números de ese año (Canteli: 31 goles en 30 partidos); las leyendas siguen
sin frenos (`premios-valores.ts`). En los All-Rookie salen los debutantes que
jugaron poco o rindieron menos que otros de su camada (Erico 1934, Corbatta
1955, Artime 1959, Gatti 1962...).

## Cada cambio

"Puntaje": el de su línea; "sobre el titular promedio": BDO y ROY; en los
equipos ideales, el que sale y el que entra.

| Año | Premio | Estaba | Pasa a |
|---|---|---|---|
| 1933 | ROY | Petronilho Brito (SLO): +3.6 sobre el titular promedio de su línea, 19 PJ, 13 goles, F | Martim (BOC): +9.6 sobre el titular promedio de su línea, 28 PJ, 0 goles, G |
| 1934 | WNG | Roberto Arnaldo Bugueyro (RAC): puntaje 64.4, 33 PJ, 10 goles, SF | Vicente Carlos Cusatti (BOC): puntaje 70.0, 38 PJ, 14 goles, SF |
| 1934 | All-Rookie | Arsenio Erico (IND) +1.2 → Adolfo Martínez (IND) +9.2 (31 PJ, 7 goles, SF); Juan Alberto Penner (TRE) +1.9 → Rubén Obdulio Cavadini (SLO) +6.7 (26 PJ, 12 goles, SF) | |
| 1935 | ROY | Domingos Antonio Da Guia (BOC): +12.4 sobre el titular promedio de su línea, 32 PJ, 0 goles, FC | Luis Alberto Mata (IND): +17.3 sobre el titular promedio de su línea, 27 PJ, 22 goles, F |
| 1936 | TOTS-M | Victorio Luis Spinetto (VEL) 65.4 → Mario Rosario Scavone (SLO) 69.4 (31 PJ, 1 goles, G) | |
| 1936 | All-Rookie | Luis Rudecindo Pérez (GIM) -6.7 → Roberto Neira (QUI) +1.7 (30 PJ, 7 goles, SF) | |
| 1937 | MID | Victorio Luis Spinetto (VEL): puntaje 68.0, 34 PJ, 11 goles, G | Esteban Malazzo (RIV): puntaje 72.3, 35 PJ, 1 goles, GF |
| 1937 | All-Rookie | Juan Andrés Marvezy (TIG) -1.7 → Ramón Bresoli (ATL) +6.8 (33 PJ, 0 goles, C) | |
| 1938 | MID | Antonio Sastre (1912) (IND): puntaje 65.6, 27 PJ, 2 goles, SG | Aaron Wergifker (RIV): puntaje 71.1, 32 PJ, 0 goles, GF |
| 1938 | TOTS-A | Emilio Baldonedo (HUR) 67.3 → José Manuel Moreno (RIV) 75.0 (31 PJ, 24 goles, PG); Enrique García (RAC) 69.1 → José Vilariño (IND) 74.1 (31 PJ, 17 goles, SF) | |
| 1938 | All-Rookie | José Liztherman (ATL) -3.3 → Gabino Ballesteros (SLO) +5.2 (27 PJ, 5 goles, PG) | |
| 1939 | MIP | Daniel Cornelio Sabio (LAN) (no era titular): mejora +8.8 contra 1938, no era titular | Rogelio Barros (CHA): mejora +16.6 contra 1938 |
| 1939 | WNG | Enrique García (RAC): puntaje 67.3, 34 PJ, 16 goles, SF | José Zorrilla (IND): puntaje 73.4, 33 PJ, 14 goles, SF |
| 1939 | TOTS-M | Pedro Bonifacio "arico" Suárez (BOC) 62.8 → Jorge Antonio Titonell (HUR) 68.3 (35 PJ, 0 goles, GF) | |
| 1940 | ROY | Gregorio Blasco (RIV): -9.9 sobre el titular promedio de su línea, 18 PJ, 0 goles, C | José Pedro Battagliero (1920) (ATL): +3.2 sobre el titular promedio de su línea, 33 PJ, 0 goles, GF |
| 1940 | TOTS-A | Ángel Ricardo Laferrara (EST) 66.4 → Jaime Sarlanga (BOC) 71.0 (30 PJ, 22 goles, F) | |
| 1940 | All-Rookie | Jorge Enrique Grandin (LAN) -10.7 → Marino Valentín López (LAN) +1.1 (29 PJ, 0 goles, PF); Gregorio Blasco (RIV) -9.9 → Carmelo Sangenito (FCO) -0.3 (29 PJ, 0 goles, GF) | |
| 1941 | BDO | José Manuel Moreno (RIV): +16.9 sobre el titular promedio de su línea, 29 PJ, 14 goles, PG | José Belermino Canteli (NOB): +23.0 sobre el titular promedio de su línea, 30 PJ, 31 goles, PG |
| 1941 | Golden Glove | Sebastián Inocencio Gualco (FCO): 1.80 goles en contra por partido de su club, 26 PJ | Julio Barrios (RIV): 1.17 goles en contra por partido de su club, 26 PJ |
| 1941 | N10 | José Manuel Moreno (RIV): puntaje 73.2, 29 PJ, 14 goles, PG | José Belermino Canteli (NOB): puntaje 79.3, 30 PJ, 31 goles, PG |
| 1942 | BDO | Adolfo Pedernera (RIV): +16.6 sobre el titular promedio de su línea, 24 PJ, 23 goles, F | Rinaldo Martino (SLO): +22.2 sobre el titular promedio de su línea, 30 PJ, 26 goles, PG |
| 1942 | All-Rookie | Félix Loustau (RIV) -9.3 → Juan Pedro Riephoff (CHA) -1.3 (27 PJ, 5 goles, PG) | |
| 1943 | STR | Adolfo Pedernera (RIV): puntaje 68.9, 26 PJ, 15 goles, F | Jaime Sarlanga (BOC): puntaje 74.1, 28 PJ, 21 goles, F |
| 1943 | TOTS-A | Roberto D'Alessandro (RAC) 59.9 → Raúl Frutos (PLA) 68.4 (30 PJ, 23 goles, F) | |
| 1943 | All-Rookie | Eduardo Antonio Lettieri (RIV) -8.7 → Miguel Turello (ATL) +1.5 (24 PJ, 10 goles, SF) | |
| 1944 | TOTS-M | Saúl Fortunato Ongaro (EST) 62.9 → Luis Villa (EST) 67.3 (30 PJ, 0 goles, G) | |
| 1944 | All-Rookie | Emilio Pablo Jorge Fizel (SLO) -2.3 → José María Fracuelli (RAC) +4.0 (26 PJ, 1 goles, G) | |
| 1945 | TOTS-A | Juan José Ferraro (VEL) 56.1 → Adolfo Pedernera (RIV) 66.8 (29 PJ, 11 goles, F) | |
| 1945 | All-Rookie | Federico Geronis (ROS) -15.4 → Oscar Chiarini (GIM) -2.6 (27 PJ, 1 goles, FC) | |
| 1946 | BDO | René Pontoni (SLO): +15.3 sobre el titular promedio de su línea, 29 PJ, 20 goles, F | Mario Emilio Heriberto Boyé (BOC): +19.8 sobre el titular promedio de su línea, 29 PJ, 24 goles, SF |
| 1946 | TOTS-M | Néstor Raúl Rossi (RIV) 64.5 → León Strembel (RAC) 68.7 (30 PJ, 2 goles, G) | |
| 1946 | All-Rookie | Pedro Manuel Cacheiro (FCO) -14.5 → César Héctor Castagno (ROS) +5.0 (28 PJ, 0 goles, G); Juan Bautista Collere (TIG) -7.2 → Lidoro Soria (ROS) +1.6 (26 PJ, 0 goles, PF); Pascual Giorgetti (TIG) -3.5 → Pedro Rubén Villafañe (TIG) +2.5 (28 PJ, 0 goles, C) | |
| 1947 | TOTS-M | Natalio Pescia (BOC) 63.7 → Norberto Antonio Yacono (RIV) 68.3 (28 PJ, 0 goles, GF) | |
| 1947 | All-Rookie | Héctor José Rial (SLO) -7.3 → Washington Santiago Gómez (BAN) +0.8 (28 PJ, 0 goles, G); Antonio Gómez (TIG) -5.5 → Edgardo Napoleón Botto (TIG) +0.5 (27 PJ, 0 goles, C) | |
| 1948 | TOTS-M | Carlos Sosa (BOC) 60.4 → Alberto Bouche (EST) 68.3 (25 PJ, 0 goles, GF) | |
| 1949 | ROY | Carlos Lacasia (LAN): -5.5 sobre el titular promedio de su línea, 24 PJ, 14 goles, PG | Roque Saverio Marapodi (FCO): +7.2 sobre el titular promedio de su línea, 34 PJ, 0 goles, C |
| 1949 | All-Rookie | Carlos Lacasia (LAN) -5.5 → Roque Saverio Marapodi (FCO) +7.2 (34 PJ, 0 goles, C) | |
| 1950 | BDO | Walter Gómez (RIV): +12.6 sobre el titular promedio de su línea, 34 PJ, 20 goles, F | Llamil Simes (RAC): +20.1 sobre el titular promedio de su línea, 31 PJ, 19 goles, PG |
| 1950 | Golden Glove | Julio Elías Musimessi (NOB): 1.56 goles en contra por partido de su club, 30 PJ | Obdulio Diano (BOC): 1.35 goles en contra por partido de su club, 27 PJ |
| 1950 | WNG | Raúl Osvaldo Contini (NOB): puntaje 68.6, 34 PJ, 17 goles, SF | Ezra Sued (RAC): puntaje 73.2, 34 PJ, 8 goles, SF |
| 1950 | N10 | Mario Raúl Papa (SLO): puntaje 71.2, 30 PJ, 23 goles, PG | Llamil Simes (RAC): puntaje 76.4, 31 PJ, 19 goles, PG |
| 1950 | TOTS-A | Alfredo Runzer (ATL) 62.1 → Juan José Ferraro (BOC) 66.3 (33 PJ, 16 goles, F) | |
| 1950 | All-Rookie | Adolfo Alberto Paraja (QUI) +1.1 → Antonio Amaya (IND) +6.1 (31 PJ, 0 goles, GF) | |
| 1951 | BDO | Manuel Gregorio Pelegrina (EST): +11.9 sobre el titular promedio de su línea, 32 PJ, 19 goles, SF | Santiago Julio Vernazza (RIV): +18.5 sobre el titular promedio de su línea, 30 PJ, 22 goles, SF |
| 1951 | Golden Glove | Amadeo Carrizo (RIV): 1.31 goles en contra por partido de su club, 30 PJ | Manuel Orlando Graneros (BAN): 1.03 goles en contra por partido de su club, 32 PJ |
| 1951 | ROY | Osvaldo Héctor Cruz (IND): +1.3 sobre el titular promedio de su línea, 22 PJ, 7 goles, SF | Juan Carlos Huarte (BAN): +10.4 sobre el titular promedio de su línea, 31 PJ, 4 goles, SF |
| 1951 | WNG | Manuel Gregorio Pelegrina (EST): puntaje 68.1, 32 PJ, 19 goles, SF | Santiago Julio Vernazza (RIV): puntaje 74.8, 30 PJ, 22 goles, SF |
| 1951 | N10 | Oscar Coll (PLA): puntaje 61.2, 26 PJ, 18 goles, PG | Nicolás Moreno (BAN): puntaje 72.2, 30 PJ, 16 goles, PG |
| 1951 | TOTS-M | Alberto Inocencio Rastelli (RAC) 63.5 → Julio Luis Venini (RIV) 67.8 (31 PJ, 0 goles, G); Norberto Antonio Yacono (RIV) 65.0 → Héctor Alfredo D'Angelo (BAN) 69.2 (34 PJ, 0 goles, GF) | |
| 1951 | TOTS-A | Oscar Coll (PLA) 61.2 → Nicolás Moreno (BAN) 72.2 (30 PJ, 16 goles, PG) | |
| 1952 | BDO | Félix Loustau (RIV): +13.6 sobre el titular promedio de su línea, 30 PJ, 6 goles, SF | Eduardo Ricagni (1924) (HUR): +21.9 sobre el titular promedio de su línea, 29 PJ, 28 goles, PG |
| 1952 | ROY | Antonio Osvaldo Barta (CHA): +3.9 sobre el titular promedio de su línea, 26 PJ, 13 goles, F | Rodolfo Joaquín Micheli (IND): +13.4 sobre el titular promedio de su línea, 30 PJ, 12 goles, SF |
| 1952 | WNG | Félix Loustau (RIV): puntaje 69.9, 30 PJ, 6 goles, SF | Santiago Julio Vernazza (RIV): puntaje 76.5, 30 PJ, 18 goles, SF |
| 1952 | TOTS-D | Juan Carlos Colman (1925) (BOC) (no era titular) 55.4 → Luis Oscar Gaggino (HUR) 64.2 (28 PJ, 0 goles, FC) | |
| 1952 | TOTS-M | Natalio Pescia (BOC) 60.5 → Enrique Constantino Cerioni (HUR) 64.6 (29 PJ, 1 goles, GF) | |
| 1952 | All-Rookie | Manuel Alberto Murua (PLA) -0.2 → Norberto Conde (VEL) +7.5 (28 PJ, 9 goles, SF) | |
| 1953 | ROY | Oscar Alberto Massei (ROS): +3.4 sobre el titular promedio de su línea, 25 PJ, 13 goles, F | Ernesto Sansone (VEL): +14.0 sobre el titular promedio de su línea, 30 PJ, 10 goles, SF |
| 1953 | All-Rookie | Rubén Evaristo Fernández Real (BOC) -12.0 → Héctor Andrés Barci (GIM) -3.2 (19 PJ, 4 goles, SF) | |
| 1954 | BDO | Julio Elías Musimessi (BOC): +3.1 sobre el titular promedio de su línea, 25 PJ, 0 goles, C | Rodolfo Joaquín Micheli (IND): +19.6 sobre el titular promedio de su línea, 29 PJ, 17 goles, SF |
| 1954 | All-Rookie | Gregorio Beraza (PLA) -4.4 → Jorge Alfredo Boveri (NOB) -0.4 (26 PJ, 0 goles, GF) | |
| 1955 | WNG | Luis Pentrelli (GIM): puntaje 64.4, 28 PJ, 10 goles, SF | Ernesto Bernardo Cucchiaroni (BOC): puntaje 71.9, 30 PJ, 10 goles, SF |
| 1955 | TOTS-D | Federico Vairo (RIV) 59.4 → Jorge Carlos Mousegne (IND) 65.5 (28 PJ, 0 goles, PF) | |
| 1955 | TOTS-M | Juan Héctor Guidi (LAN) 58.8 → Enrique Horacio Brunetti (TIG) 65.4 (30 PJ, 0 goles, G) | |
| 1955 | All-Rookie | Oreste Osmar Corbatta (RAC) -9.5 → Néstor Lucas Cardoso (ROS) +0.3 (27 PJ, 1 goles, PF) | |
| 1956 | BDO | Antonio Valentín Angelillo (BOC): +14.5 sobre el titular promedio de su línea, 29 PJ, 14 goles, F | Dante Homérico Lugo (LAN): +20.1 sobre el titular promedio de su línea, 30 PJ, 15 goles, PG |
| 1956 | N10 | Ernesto Grillo (IND): puntaje 70.4, 28 PJ, 17 goles, PG | Dante Homérico Lugo (LAN): puntaje 76.3, 30 PJ, 15 goles, PG |
| 1956 | All-Rookie | Juan Carlos Nakwacki (ARG) -8.3 → Rodolfo Antonio Mascarello (ARG) +4.3 (30 PJ, 0 goles, FC) | |
| 1957 | TOTS-D | Pedro Rodolfo Dellacha (RAC) 58.8 → Orlando José Peloso (HUR) 63.5 (26 PJ, 4 goles, FC) | |
| 1957 | TOTS-M | José Varacka (IND) 61.8 → Rafael José García Fierro (VEL) 67.2 (30 PJ, 0 goles, GF); Néstor Raúl Rossi (RIV) 63.1 → Jorge Ismael Ruiz (HUR) 67.6 (28 PJ, 0 goles, G) | |
| 1957 | All-Rookie | Norberto Santiago Raffo (IND) +0.7 → Miguel Ángel Ruiz (SLO) +5.2 (18 PJ, 10 goles, F) | |
| 1958 | Golden Glove | Amadeo Carrizo (RIV): 1.50 goles en contra por partido de su club, 20 PJ | Ángel Rocha (ATL): 1.10 goles en contra por partido de su club, 30 PJ |
| 1958 | ROY | Eduardo Pascual Federico (CCR): +1.1 sobre el titular promedio de su línea, 24 PJ, 11 goles, F | Javier Ambrois (BOC): +11.1 sobre el titular promedio de su línea, 25 PJ, 13 goles, PG |
| 1958 | TOTS-A | Alfredo Hugo Rojas (LAN) 63.2 → Héctor Edelmiro Antonio (EST) 71.5 (30 PJ, 19 goles, PG) | |
| 1959 | ROY | Julio Orfilio Acosta (FCO): -0.4 sobre el titular promedio de su línea, 23 PJ, 10 goles, F | Victor Hugo Alarcón (1939) (EST): +6.7 sobre el titular promedio de su línea, 30 PJ, 8 goles, PF |
| 1959 | TOTS-M | José Varacka (IND) 59.1 → Julio César Gianella (RAC) 68.1 (29 PJ, 2 goles, GF); Arnaldo Balay (FCO) 60.0 → Victor Rodolfo Rodríguez (IND) 67.0 (30 PJ, 3 goles, G); Federico Sacchi (NOB) 60.4 → Raúl Martina (SLO) 65.8 (24 PJ, 0 goles, GF) | |
| 1959 | All-Rookie | Luis Artime (ATL) -8.0 → Victor Hugo Alarcón (1939) (EST) +6.7 (30 PJ, 8 goles, PF); Julio Orfilio Acosta (FCO) -0.4 → José Rosendo Toledo (EST) +4.9 (30 PJ, 0 goles, C); Silvio Marzolini (FCO) -0.0 → Miguel Ángel Sánchez (LAN) +4.7 (30 PJ, 0 goles, C) | |
| 1960 | WNG | Oreste Osmar Corbatta (RAC): puntaje 61.3, 18 PJ, 14 goles, SF | Roberto Zárate (RIV): puntaje 67.4, 27 PJ, 11 goles, SF |
| 1960 | TOTS-A | Oreste Osmar Corbatta (RAC) 61.3 → Roberto Zárate (RIV) 67.4 (27 PJ, 11 goles, SF) | |
| 1960 | All-Rookie | Paulo Ángelo Valentim (BOC) -0.7 → Martín Roberto Canseco (ARG) +9.2 (29 PJ, 5 goles, SF) | |
| 1961 | MID | Federico Sacchi (RAC): puntaje 62.6, 23 PJ, 2 goles, SG | Roberto Blanco (RAC): puntaje 68.5, 27 PJ, 0 goles, GF |
| 1961 | TOTS-M | Orlando (BOC) 59.8 → Roberto Blanco (RAC) 68.5 (27 PJ, 0 goles, GF); José Varacka (RIV) 61.8 → Anacleto Peano (RAC) 67.0 (26 PJ, 2 goles, G) | |
| 1961 | All-Rookie | Pepillo (RIV) -2.6 → Juan Carlos Mesias (RAC) +12.3 (29 PJ, 0 goles, PF); Luis Eduardo Suárez (IND) +1.7 → Roberto (RIV) +7.0 (24 PJ, 7 goles, SF) | |
| 1962 | ROY | Adalberto Horacio Marchesi (HUR): -4.6 sobre el titular promedio de su línea, 13 PJ, 11 goles, PG | Vladem Lázaro Ruiz Quevedo Delem (RIV): +21.5 sobre el titular promedio de su línea, 25 PJ, 19 goles, F |
| 1962 | WNG | Martín Roberto Canseco (ARG): puntaje 62.9, 27 PJ, 12 goles, SF | Alberto Mario González (BOC): puntaje 68.0, 28 PJ, 1 goles, SF |
| 1962 | TOTS-M | Ernesto Grillo (BOC) 54.9 → Edgardo Jorge D'Ascenzo (IND) 68.4 (26 PJ, 12 goles, PG) | |
| 1962 | All-Rookie | Federico Horster (EST) -17.6 → Vladem Lázaro Ruiz Quevedo Delem (RIV) +21.5 (25 PJ, 19 goles, F); Hugo Orlando Gatti (ATL) -14.8 → Enrique Santiago Fernández (ROS) +6.2 (28 PJ, 5 goles, PG); Daniel Alberto Willington (VEL) -9.1 → Juan Carlos Guzmán (CHA) +2.6 (24 PJ, 0 goles, PF) | |
| 1963 | N10 | Pedro Prospitti (EST): puntaje 72.3, 26 PJ, 17 goles, PG | Mario Rodríguez (IND): puntaje 79.4, 25 PJ, 16 goles, PG |
| 1963 | MID | César Luis Menotti (ROS): puntaje 63.7, 24 PJ, 12 goles, SG | Tomás Rolan (IND): puntaje 68.0, 23 PJ, 6 goles, G |
| 1963 | TOTS-M | Jorge Raúl Solari (VEL) 56.4 → Ángel Clemente Rojas (BOC) 61.4 (21 PJ, 6 goles, SG) | |
| 1963 | TOTS-A | Norberto Santiago Raffo (BAN) 63.1 → Raúl Armando Savoy (IND) 70.1 (22 PJ, 9 goles, PG) | |
| 1963 | All-Rookie | Oscar Osvaldo Calics (BAN) +1.7 → Roberto Fernando Frojuelo Roberto (RIV) +6.0 (22 PJ, 3 goles, SF) | |
| 1964 | BDO | Antonio Roma (BOC): +8.5 sobre el titular promedio de su línea, 30 PJ, 0 goles, C | Ermindo Ángel Onega (RIV): +19.8 sobre el titular promedio de su línea, 29 PJ, 15 goles, PG |
| 1964 | ROY | Fernando José Arean (SLO): +2.2 sobre el titular promedio de su línea, 20 PJ, 9 goles, PG | Roberto Matosas (RIV): +9.3 sobre el titular promedio de su línea, 29 PJ, 0 goles, SG |
| 1964 | MID | Antonio Ubaldo Rattin (BOC): puntaje 64.7, 23 PJ, 2 goles, G | Carlos Timoteo Griguol (ATL): puntaje 69.2, 30 PJ, 4 goles, G |
| 1964 | TOTS-M | Alberto Rendo (HUR) 58.2 → Roberto Matosas (RIV) 66.6 (29 PJ, 0 goles, SG) | |
| 1965 | BDO | Antonio Ubaldo Rattin (BOC): +11.5 sobre el titular promedio de su línea, 33 PJ, 1 goles, G | Oscar Más (RIV): +22.8 sobre el titular promedio de su línea, 33 PJ, 16 goles, SF |
| 1965 | ROY | Enrique José Topini (PLA): -1.3 sobre el titular promedio de su línea, 26 PJ, 0 goles, C | Olindo Baudilio Guzmán (PLA): +8.0 sobre el titular promedio de su línea, 31 PJ, 8 goles, F |
| 1965 | TOTS-M | Héctor Rubén Beron (FCO) 64.7 → Juan Carlos Sarnari (RIV) 68.9 (32 PJ, 3 goles, PG) | |
| 1965 | TOTS-A | Eladio Zarate (HUR) 71.5 → Juan Carlos Lallana (RIV) 77.0 (32 PJ, 14 goles, F) | |
| 1965 | All-Rookie | Ricardo Elbio Pavoni (IND) -2.9 → Alberto José Poletti (EST) +6.2 (33 PJ, 0 goles, C) | |
| 1966 | BDO | Roberto Perfumo (RAC): +12.1 sobre el titular promedio de su línea, 32 PJ, 2 goles, FC | Jaime Donald Martinoli (RAC): +23.8 sobre el titular promedio de su línea, 36 PJ, 18 goles, SF |
| 1966 | N10 | Juan Carlos Sarnari (RIV): puntaje 67.3, 31 PJ, 5 goles, PG | Juan José Rodríguez (RAC): puntaje 78.2, 38 PJ, 16 goles, PG |
| 1966 | FB | Silvio Marzolini (BOC): puntaje 64.8, 31 PJ, 1 goles, GF, su club recibió 0.84 por partido | Rubén Osvaldo Díaz (RAC): puntaje 72.5, 38 PJ, 6 goles, GF, su club recibió 0.63 por partido |
| 1966 | TOTS-A | Ángel Clemente Rojas (BOC) 55.8 → Héctor Rodolfo Veira (SLO) 73.3 (32 PJ, 18 goles, F) | |
| 1966 | All-Rookie | Jorge Héctor Olmedo (CHA) +0.3 → Idalino Monges (IND) +6.7 (33 PJ, 0 goles, FC); Daniel Germán Onega (RIV) +0.7 → Héctor Enrique Notaris (ARG) +6.4 (38 PJ, 0 goles, FC) | |

## Después, en la v3.5.10 (homónimos separados)

Con los homónimos que separó el usuario, la misma revisión
(`premios-objetivos.py`, margen 4) cambia un solo premio
(`premios/listas/2026-12-06-7-homonimos.txt`):

| 1938 | All-Rookie | Ricardo Octavio Stagi (ALM) −3,1 → Roberto Rodríguez (1918) (CHA) +2,0 (29 PJ, 8 goles, SF) | |

Antes, el Roberto Rodríguez de Chacarita era el mismo jugador que el de
Quilmes de 1935: no contaba como debutante en 1938.
