# OVR con el contexto de la Selección Argentina (02/01/2027)

El usuario mandó el anexo de Wikipedia con todos los jugadores de la Selección ("deberás utilizar de contexto") y los planteles campeones de la Copa América (`seleccion/copas-america-campeones.txt`). De los 1136 que jugaron en la Selección entre 1925 y 2026, 918 están en el archivo. Estos son los 48 que cambian entre las dos versiones de abajo: los que, jugando en la liga, tenían un OVR bajo para lo que fueron en la Selección: casi todos defensores y mediocampistas, a los que los goles y los pases no les muestran el nivel. Los demás ya estaban en su lugar.

- Solo suben, y en los años en que eran de la Selección (las temporadas de al lado acompañan un poco).
- El anexo da los partidos de toda la carrera, no por año: a los que jugaron en la Selección sobre todo desde afuera (Simeone, Verón, Crespo, Caniggia...) se les sube poco.
- Los valores los puso Claude mirando a cada uno (`seleccion/ovr-seleccion.json`): si alguno no cierra, el usuario lo corrige en la página de retirados.

Antes: `BBGM_Argentina_2026_v.3.12.0.8_futbol.json`. Después: `BBGM_Argentina_2026_v.3.12.0.10_futbol.json`.

| Jugador | Clubes | Partidos | Años | Campeón | Cambio | Su mejor año |
|---|---|---|---|---|---|---|
| Gabriel Batistuta | BOC/RIV/NOB | 78 | 1991-2002 | 1991, 1993 | 1991: 71 → 73 | 71 → 73 |
| Claudio Caniggia | RIV/BOC | 50 | 1987-2002 | 1991 | 1996: 67 → 68; 1988: 60 → 65 | 67 → 68 |
| José Daniel Valencia | TAL/GJU | 41 | 1975-1982 | 1978 (Mundial) | 1976: 50 → 62; 1977: 52 → 66; 1978: – → 69; 1979: – → 68; 1980: – → 67; 1981: – → 65; 1982: – → 64 | 52 → 69 |
| Ludovico Bidoglio | BOC | 34 | 1921-1928 | 1925, 1927 | 1931: 68 → 71 | 68 → 71 |
| Raúl Oscar Belén | RAC/NOB | 31 | 1959-1963 | 1959 | 1959: 70 → 72; 1960: 68 → 71 | 70 → 72 |
| Leonardo Adrián Rodríguez | VEL/SLO/ARG | 29 | 1991-1994 | 1991, 1993 | 1991: 68 → 70 | 68 → 70 |
| Fernando Redondo | ARG | 29 | 1992-1999 | 1993 | 1989: 60 → 63; 1990: 60 → 66 | 60 → 66 |
| Eliseo Mouriño | BOC/BAN | 26 | 1952-1959 | 1955, 1959 | 1954: 68 → 70; 1955: 66 → 71; 1957: 66 → 69; 1960: 66 → 65 | 69 → 71 |
| Osvaldo Héctor Cruz | IND | 25 | 1953-1958 | 1955, 1957 | 1955: 66 → 68; 1957: 66 → 68; 1958: 65 → 66 | 67 → 68 |
| Juan Evaristo | BOC/ARG/IND | 25 | 1922-1930 | 1927, 1929 | 1931: 55 → 67; 1932: 49 → 60 | 55 → 67 |
| Domingo Tarasconi | BOC/ARG | 24 | 1922-1929 | 1925, 1929 | 1931: 61 → 67 | 61 → 67 |
| Ernesto Gutiérrez | RAC/FCO/ARG | 23 | 1947-1956 | 1947, 1955 | 1954: 59 → 65 | 72 → 72 |
| Manuel Ferreira | EST/RIV | 21 | 1927-1930 | 1927, 1929 | 1931: 63 → 72; 1932: 61 → 70; 1933: 60 → 66; 1934: 58 → 63 | 63 → 72 |
| Manuel Seoane | IND | 18 | 1924-1929 | 1925, 1927, 1929 | 1931: 63 → 71; 1932: 72 → 73; 1933: 73 → 73 | 73 → 73 |
| Juan Carlos Iribarren | CHA/RIV | 17 | 1922-1937 | 1937 | 1935: 60 → 64; 1936: 59 → 65; 1937: 55 → 63 | 67 → 67 |
| Fernando Paternoster | RAC/ARG | 16 | 1928-1930 | 1929 | 1931: 51 → 67; 1932: 50 → 63 | 51 → 67 |
| Adolfo Bernabé Zumelzú | TIG | 13 | 1927-1930 | 1927, 1929 | 1931: 36 → 57 | 36 → 57 |
| Pedro Eugenio Callá | ARG/VEL/BOC | 13 | 1959-1962 | 1959 | 1959: 67 → 69; 1960: 68 → 69 | 68 → 69 |
| Alfredo Demetrio Carricaberry | HUR/ARG | 12 | 1923-1931 | 1927 | 1932: 47 → 57 | 47 → 57 |
| Octavio Díaz | ATL | 11 | 1920-1928 | 1927 | 1932: 35 → 50 | 35 → 50 |
| Juan Carlos Muñoz | RIV/PLA | 11 | 1942-1945 | 1945 | 1944: 67 → 69; 1945: 65 → 69 | 67 → 69 |
| Vladislao Cap | RAC/RIV/HUR | 11 | 1959-1962 | 1959 | 1959: 65 → 69; 1960: 63 → 65 | 68 → 69 |
| Juan Andrés Marvezzi | TIG/RAC | 9 | 1937-1941 | 1941 | 1940: 64 → 65; 1941: 64 → 66 | 64 → 66 |
| Mario Evaristo | IND/BOC | 9 | 1929-1930 | 1929 | 1931: 40 → 58; 1932: 42 → 56; 1933: 44 → 54 | 44 → 58 |
| Juan Félix Maglio | CHA/GIM/VEL | 9 | 1925-1931 | 1927 | 1932: 37 → 50; 1933: 38 → 50; 1934: 39 → 50 | 39 → 50 |
| Pablo Juan Bartolucci | TIG | 7 | 1924-1932 | 1929 | 1933: 43 → 50 | 43 → 50 |
| Héctor Ricardo | HUR/ROS/RAC | 7 | 1945-1945 | 1945 | 1944: 66 → 68; 1945: 65 → 68 | 67 → 68 |
| Roberto Leonardo Brookes | CHA/HUR | 7 | 1957-1962 | 1957, 1959 | 1956: 47 → 55; 1960: 60 → 62 | 63 → 63 |
| Héctor Blotto | EST/VEL/GIM | 6 | 1937-1942 | 1937 | 1936: 57 → 60; 1937: 57 → 61 | 63 → 63 |
| Carlos Spadaro | LAN | 5 | 1928-1931 | – | 1932: 50 → 56; 1933: 51 → 56 | 51 → 56 |
| Héctor de Bourgoing | TIG/RIV | 5 | 1956-1957 | 1957 | 1957: 64 → 66 | 64 → 66 |
| Jorge Bernardo Griffa | NOB | 4 | 1959-1959 | 1959 | 1957: 57 → 60; 1958: 53 → 63 | 57 → 63 |
| Emilio Castro | RIV/GIM | 3 | 1931-1931 | – | 1931: 52 → 57 | 52 → 57 |
| Arnaldo Balay | RAC/FCO | 3 | 1955-1958 | 1955 | 1954: 60 → 63; 1955: 57 → 62 | 62 → 63 |
| Pedro Ochoa | RAC | 2 | 1927-1928 | 1927 | 1931: 36 → 50 | 36 → 50 |
| Mario Celio Artel | RIV/TRE/HUR | 2 | 1931-1931 | – | 1931: 48 → 54 | 48 → 54 |
| Fortunato Grimoldi | FCO/ATL/CHA | 2 | 1931-1931 | – | 1931: 38 → 48; 1932: 41 → 48 | 41 → 48 |
| José Gargiulo | HUR | 2 | 1931-1931 | – | 1932: 42 → 50 | 42 → 50 |
| Jorge Alonso | ATL/TIG | 2 | 1928-1929 | – | 1931: 44 → 50 | 44 → 50 |
| Aquiles Esteban Baglietto | TIG | 2 | 1932-1932 | – | 1931: 49 → 53; 1933: 50 → 54 | 51 → 54 |
| Juan Feliciano Gayol | NOB/AQU/GIM | 2 | 1941-1941 | 1941 | 1940: 53 → 56; 1941: 53 → 57 | 53 → 57 |
| Osvaldo Oscar Güenzatti | ATL/VEL/CHA | 2 | 1959-1959 | 1959 | 1958: 54 → 58; 1959: 48 → 56 | 58 → 58 |
| Saturnino Roberto Yebra | ROS/RAC/BAN | 1 | 1945-1945 | 1945 | 1945: 56 → 60 | 56 → 60 |
| Obdulio Diano | BOC/AQU | 1 | 1947-1947 | 1947 | 1947: 59 → 62 | 68 → 68 |
| Francisco Campana | CHA/BOC | 1 | 1947-1947 | 1947 | 1947: 58 → 61 | 66 → 66 |
| Luis Ángel Bagnato | BAN | 1 | 1955-1955 | 1955 | 1954: 58 → 62 | 71 → 71 |
| Julio Alberto Nuín | ATL/RIV | 1 | 1959-1959 | 1959 | 1958: 54 → 57; 1959: 55 → 59 | 61 → 62 |
| Guillermo Enrique Leguía | SLO/QUI/TIG | 0 | - | 1955 | 1954: 49 → 55 | 49 → 55 |
