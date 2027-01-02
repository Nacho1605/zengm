# La lista de Glavisted (mejores argentinos, hasta 2012) contra el archivo

02/01/2027, sobre el borrador v.3.13.0.2. La lista, tal cual: `fuente/glavisted-mejores-argentinos-2012.txt`.
El usuario: "tengo algunas discrepancias con la lista, pero... son gustos de autor". Se usa como alarma por tramos,
no como orden.

**Aplicado el 02/01/2027, borrador v.3.13.0.3.** El usuario: "Acepto todos los cambios que propongas y agrego: 1. Revisá
los All-Star/All-League de estos jugadores 2. Asegurate que los que no figuran en esta lista no estén
desproporcionadamente sobrevalorados". Los seis subieron; lo demás, en "Lo que se hizo".

"Nivel" = promedio de los cinco mejores OVR; "lugar" = entre los de su línea con 3 temporadas o más.

## Los seis que subieron

- **Federico Sacchi** (CEN): nivel 62.2 → 66.6, lugar 204.º → 73.º. 1961: 66 → 71, 1962: 65 → 70, 1963: 62 → 68, 1964: 58 → 64. 8.º central de la lista. 15 partidos en la Selección (1960-1965), campeón con Racing en 1961 (TOTS-M) y con Boca en 1965, titular del combinado de la AFA en 1961. Es el caso más claro: los otros centrales de su altura en la lista (Ramos Delgado 74, Basso 71, Albrecht 76) están mucho más arriba.
- **Juan Carlos Muñoz** (EXT): nivel 66.2 → 69.8, lugar 55.º → 30.º. 1942: 61 → 66, 1943: 65 → 69, 1944: 69 → 72, 1945: 69 → 72, 1946: 67 → 70. 6.º extremo derecho. Puntero de La Máquina: campeón en 1941, 1942 y 1945, Playmaker de 1944, 11 partidos en la Selección y campeón de América en 1945. Queda debajo de Boyé, Loustau y Pelegrina todos los años.
- **Norberto Menéndez** (DEL): nivel 63.2 → 67.6, lugar 85.º → 39.º. 1957: 66 → 71, 1958: 64 → 69, 1959: 63 → 67, 1960: 62 → 66, 1962: 61 → 65. 12.º segundo delantero. Campeón seis veces (River 1955-1957, Boca 1962, 1964 y 1965), STR y 3.º del MVP en 1957, 14 partidos en la Selección.
- **Ángel Clemente Rojas** (DEL): nivel 66.0 → 69.0, lugar 55.º → 29.º. 1964: 66 → 69, 1965: 70 → 73, 1966: 64 → 67, 1968: 62 → 65, 1969: 67 → 71. 13.º segundo delantero. Campeón con Boca en 1964, 1965, 1969 y 1970; 2.º del MVP y N10 en 1965, FMVP en 1969. En 1965 queda debajo de Artime y de Alfredo Rojas.
- **Roberto Cherro** (OFE): nivel 70.4 → 72.6, lugar 25.º → 20.º. 1931: 70 → 73, 1934: 70 → 74, 1935: 72 → 74, 1937: 70 → 72. 9.º centrodelantero, con Boca como equipo insignia. Campeón en 1931, 1934 y 1935, 16 partidos en la Selección (1926-1937), en la lista mundial de 1926, 1928 y 1930. Queda debajo de Diego García (75) y de Moreno (75) en 1935.
- **Raúl Bernao** (EXT): nivel 65.2 → 68.4, lugar 64.º → 41.º. 1964: 62 → 66, 1966: 65 → 68, 1967: 66 → 70, 1969: 65 → 68, 1970: 67 → 70. 10.º extremo derecho. Campeón con Independiente en 1963 y 1967, Playmaker de 1967 y 1970, 15 partidos en la Selección (1963-1969). Queda debajo de Más y de Juan Ramón Verón.

## Los que también quedan lejos, sin propuesta

- **Julio Cozzi** (6.º arquero; 32.º acá) y **Miguel Marín** (13.º; 38.º): su mejor época fue afuera (Millonarios, Cruz Azul). Cozzi ya es 2.º o 3.º arquero de sus mejores años acá.
- **Rogelio Domínguez** (7.º; 55.º) y **Julio Olarticoechea** (5.º lateral derecho; 62.º): subidos el 02/01/2027 por la Selección; lo demás de su fama es de Real Madrid y de los Mundiales.
- **Sergio Goycochea** (9.º; 138.º): por la Selección y Olimpia; en la liga argentina fue poco titular.
- **Oscar Rossi** (8.º mediocampista ofensivo; 66.º): 5.º ofensivo de 1959 y 1960, con STR y TOTS-A en 1959.
- **Osvaldo Cruz**, **Mouzo**, **Sá**, **Basualdo** y **Yazalde**: entre 7 y 30 lugares más abajo de lo que se esperaría, dentro de lo normal.

## Puestos distintos

- **Alberto Márcico** y **Claudio Borghi:** él los pone de mediapuntas; en el archivo son delanteros hasta 1985 y 1987 por su lugar en las formaciones de los anuarios (Márcico, enganche desde 1993).
- **Jorge Olguín:** lateral derecho en la lista, central en el archivo (jugó de lateral en la liga en 1973 y 1974).
- **Federico Vairo:** lateral izquierdo en la lista, central en el archivo.

## Lo que se hizo (borrador v.3.13.0.3)

### Equipos ideales

- **Error encontrado** (de Claude, desde la revisión del 25/12/2026): cada jugador se mide con dos miradas, la fórmula del
  juego y la lectura de los partidos. Hasta 1961 la fórmula les daba cero a todos los enganches y a los half laterales
  (esa fórmula no tiene esos puestos en esos años), así que entraban solo por la otra mirada. Arreglado en
  `premios-coherencia.py`: se usa la fórmula del equipo ideal donde el juego sí tiene el puesto, y un puesto con menos de
  cinco jugadores en el año se mide contra toda su línea.
- **Regla nueva:** si uno de la lista y otro de afuera rindieron parejo ese año (hasta medio desvío entre las dos miradas) y
  el de la lista tiene 4 puntos más de OVR o más, entra el de la lista. Con las reglas de siempre (dos por club, cuatro
  clubes, tres centrales y dos laterales, la mitad de los partidos). Desde 1990 sigue mandando el promedio de El Gráfico.
- **Entran** (año: entra, por quién sale): 1932 Antonio Sastre y Arico Suárez (Dañil y Stagnaro) · 1933 Sastre y Arico
  Suárez (Martim y Pompey) · 1934 Arico Suárez (Spitale) y Cherro (Cosso) · 1939 y 1940 Moreno (Lángara) · 1941 Sastre
  (Zubieta) · 1942 Carlos Sosa (Rodolfi) · 1943 Rinaldo Martino (Roberto Martino) · 1944 Salomón (Eduardo Rodríguez) y
  Rinaldo Martino (Severino Varela) · 1947 Pescia (Luis Villa) · 1949 Loustau (Contini) · 1950 Labruna (Walter Gómez) ·
  1951 Pescia (Venini) · 1952 Vairo (Gaggino) y Pescia (Sola) · 1954 Grillo y Labruna (Bonelli y Berni) · 1955 Daponte
  (Brunetti) y Sívori (Massei) · 1959 Murúa (Ambrosich) · 1966 Albrecht (Rogel) · 1969 Pastoriza (Madurga) · 1971
  Brindisi (Zanabria) · 1974 Bertoni (García Cambón) · 1975 Bochini (Potente) · 1976 Ardiles (Leone) · 1980 Brindisi
  (Ribolzi) · 1981 Arregui (Cañete) · 1984 Alonso (Arregui) · 1985 Olarticoechea (Finarolli).
- **Los quintetos que había elegido el usuario el 26/12/2026** (aceptado el mismo día, en la v3.13.1; lista 64). Entran: 1938 Minella y
  Arico Suárez (por Wergifker y del Felice) · 1939 Arico Suárez (Spinetto) · 1953 Mouriño y Ernesto Gutiérrez (Balay y
  Minni) · 1956 Lombardo (Cap) · 1962 Ramos Delgado (Clariá) · 1970 Perfumo y Marzolini (Laraignée y Frassoldatti) · 1982
  Ruggeri (Cúper). Son 10 cambios en 7 años.
- ROY, SUB y MIP, con la regla única y los OVR nuevos: ROY 1939 Perucca y 1959 Marzolini; SUB 1978 Mastrángelo; MIP 1948
  Cerioni, 1949 Pesarini, 1956 Bendazzi, 1967 Navarro, 1978 Trama, 1980 Sanabria, 1985 Videla, 1988 Cornaglia y 1991 Pico.
  Todo, en `listas/2027-01-02-63-all-league-lista-glavisted.txt`.

### Estrellas

- Los de la lista ganan 18 y pierden 5. Los que siguen sin Estrella en un año de OVR alto jugaron poco la primera mitad
  (Labruna 1947, Bianchi 1970, Pescia 1943, Cherro 1933, Crespo 1994): es la regla de mitad de temporada. Nada a mano.

### Los que no están en la lista

- **Tope al empujón de los premios:** un premio suma como mucho 4 puntos al que no tiene otro respaldo (la lista, diez
  partidos en la Selección o la jerarquía que le había puesto el usuario; el MVP de ese año, sin tope). 93 temporadas.
  `EMPUJON=libre` arma sin él.
- **Trece bajados a mano** (nivel antes → ahora): Juárez 71,2 → 68,8 · Biasutto 74,6 → 72,2 · Spilinga 71,6 → 69,2 ·
  Potente 72,6 → 70,2 · Benito 70,2 → 68,2 · Cervino 71,4 → 69,4 · Minoian 69,6 → 67,6 · Noce 70,4 → 68,4 · Ricagni
  69,8 → 68,0 · Vernazza 74,4 → 73,0 · Higinio García 71,6 → 70,2 · Carone 71,4 → 70,2 · Malazzo 68,4 → 67,2. El porqué de
  cada uno, en `historicos/analisis-ovr-revision.json`.
- **Bajan solo por el tope:** Severino Varela 75,0 → 72,7 · Cañete 68,2 → 66,0 · Almirón 73,4 → 71,8 · Iglesias 72,0 → 70,4 ·
  José Luis Rodríguez 71,8 → 70,2 · Orte 69,2 → 67,8 · Carrasco 67,7 → 66,3 · Gottardi 72,2 → 71,2 · Alfaro 71,8 → 71,0.
- **Quedan altos, con razón:** los extranjeros (la lista es solo de argentinos: Erico, Francescoli, Chilavert, Paz,
  Alzamendi, Walter Gómez, Benítez Cáceres...), los MVP Alfaro y Palma, y Diego García, Baldonedo, Vaghi, Latorre, Daniel
  Onega, Simes, Tarabini, Comas, Galletti, Astrada e Ibagaza (premios y números de sus años).

## Los 147

| Sección | N.º | Lista | En el archivo | Línea y lugar | Nivel | Mejor OVR | Salón |
|---|---|---|---|---|---|---|---|
| Arqueros | 1 | CARRIZO, Amadeo (River Plate) | Amadeo Carrizo (1926), 1945-1968, 519 PJ | ARQ 2.º | 80.4 | 81 | sí |
| Arqueros | 2 | FILLOL, Ubaldo (River Plate) | Ubaldo Fillol (1950), 1969-1991, 547 PJ | ARQ 1.º | 80.6 | 81 | sí |
| Arqueros | 3 | TESORIERE, Américo (Boca Juniors) | no está | | | | |
| Arqueros | 4 | ROMA, Antonio (Boca Juniors) | Antonio Roma (1932), 1955-1972, 395 PJ | ARQ 9.º | 72.6 | 74 | sí |
| Arqueros | 5 | GATTI, Hugo (Boca Juniors) | Hugo Orlando Gatti (1944), 1962-1989, 723 PJ | ARQ 3.º | 78.6 | 79 | sí |
| Arqueros | 6 | COZZI, Julio (Millonarios) | Julio Cozzi (1922), 1941-1958, 266 PJ | ARQ 32.º | 70.2 | 71 |  |
| Arqueros | 7 | DOMÍNGUEZ, Rogelio (Real Madrid) | Rogelio Domínguez (1931), 1951-1965, 166 PJ | ARQ 55.º | 68.6 | 70 |  |
| Arqueros | 8 | SANTORO, Miguel Ángel (Independiente) | Miguel Ángel Santoro (1942), 1962-1974, 340 PJ | ARQ 10.º | 72.6 | 74 |  |
| Arqueros | 9 | GOYCOCHEA, Sergio (Olimpia) | Sergio Goycochea (1963), 1983-1998, 154 PJ | ARQ 138.º | 63.0 | 72 |  |
| Arqueros | 10 | PUMPIDO, Nery (River Plate) | Nery Pumpido (1957), 1976-1992, 349 PJ | ARQ 12.º | 72.2 | 74 |  |
| Arqueros | 11 | GUALCO, Sebastián (San Lorenzo) | Sebastián Gualco (1912), 1931-1946, 412 PJ | ARQ 22.º | 70.8 | 72 |  |
| Arqueros | 12 | CEJAS, Agustín (Racing Club) | Agustín Cejas (1945), 1962-1981, 367 PJ | ARQ 8.º | 73.0 | 73 |  |
| Arqueros | 13 | MARÍN, Miguel (Cruz Azul) | Miguel Marin (1945), 1964-1971, 222 PJ | ARQ 38.º | 69.8 | 72 |  |
| Arqueros | 14 | BELLO, Fernando (Independiente) | Fernando Bello (1910), 1933-1944, 301 PJ | ARQ 21.º | 71.0 | 73 | sí |
| Arqueros | 15 | ANDRADA, Edgardo (Rosario Central) | Edgardo Andrada (1939), 1960-1982, 420 PJ | ARQ 7.º | 73.0 | 74 | sí |
| Defensas Centrales | 1 | PASSARELLA, Daniel (River Plate) | Daniel Alberto Passarella (1953), 1974-1989, 265 PJ | CEN 1.º | 81.0 | 82 | sí |
| Defensas Centrales | 2 | PERFUMO, Roberto (Racing Club) | Roberto Perfumo (1942), 1964-1978, 311 PJ | CEN 3.º | 78.0 | 81 | sí |
| Defensas Centrales | 3 | RUGGERI, Óscar (River Plate) | Oscar Ruggeri (1962), 1980-1998, 414 PJ | CEN 2.º | 78.8 | 80 | sí |
| Defensas Centrales | 4 | AYALA, Roberto (Valencia) | Roberto Ayala (1973), 1992-1995, 113 PJ | CEN 48.º | 68.0 | 72 |  |
| Defensas Centrales | 5 | DELLACHA, Pedro (Racing Club) | Pedro Dellacha (1926), 1950-1959, 248 PJ | CEN 4.º | 75.8 | 78 | sí |
| Defensas Centrales | 6 | SALOMÓN, José (Racing Club) | José Salomón (1916), 1934-1945, 311 PJ | CEN 5.º | 75.0 | 77 | sí |
| Defensas Centrales | 7 | BIDOGLIO, Ludovico (Boca Juniors) | Ludovico Bidoglio (1900), 1931-1931, 29 PJ | CEN - | 71.0 | 71 |  |
| Defensas Centrales | 8 | SACCHI, Federico (Racing Club) | Federico Sacchi (1936), 1958-1966, 170 PJ | CEN 204.º | 62.2 | 66 |  |
| Defensas Centrales | 9 | RAMOS DELGADO, José (Santos) | José Ramos Delgado (1935), 1956-1967, 281 PJ | CEN 8.º | 73.8 | 74 | sí |
| Defensas Centrales | 10 | BASSO, Óscar (San Lorenzo) | Oscar Basso (1922), 1941-1954, 236 PJ | CEN 30.º | 68.8 | 71 |  |
| Defensas Centrales | 11 | ALBRECHT, Rafael (San Lorenzo) | José Rafael Albrecht (1941), 1960-1970, 294 PJ | CEN 7.º | 74.4 | 76 | sí |
| Defensas Centrales | 12 | SÁ, Francisco (Independiente) | Francisco Sá (1945), 1969-1982, 346 PJ | CEN 36.º | 68.6 | 71 |  |
| Defensas Centrales | 13 | SAMUEL, Walter (AS Roma) | Walter Samuel (1978), 1996-2000, 119 PJ | CEN 41.º | 68.2 | 73 |  |
| Defensas Centrales | 14 | SENSINI, Roberto (Parma) | Roberto Sensini (1966), 1987-1989, 70 PJ | LAT 97.º | 63.3 | 66 |  |
| Defensas Centrales | 15 | PIAZZA, Osvaldo (Saint-Étienne) | Osvaldo Piazza (1947), 1968-1981, 203 PJ | CEN 183.º | 62.8 | 64 |  |
| Defensas Centrales | 16 | MOUZO, Roberto (Boca Juniors) | Roberto Mouzo (1953), 1971-1985, 394 PJ | CEN 44.º | 68.2 | 69 |  |
| Laterales Derechos | 1 | ZANETTI, Javier (Inter de Milán) | Javier Zanetti (1973), 1994-1995, 66 PJ | MED - | 68.0 | 69 |  |
| Laterales Derechos | 2 | SOSA, Carlos (Boca Juniors) | Carlos Sosa (1919), 1939-1951, 309 PJ | LAT 1.º | 77.2 | 79 | sí |
| Laterales Derechos | 3 | EVARISTO, Juan (Boca Juniors) | Juan Evaristo (1902), 1931-1936, 32 PJ | LAT 331.º | 55.8 | 67 |  |
| Laterales Derechos | 4 | YÁCONO, Norberto (River Plate) | Norberto Yácono (1919), 1939-1953, 392 PJ | LAT 6.º | 70.8 | 72 | sí |
| Laterales Derechos | 5 | OLARTICOECHEA, Julio (Racing Club) | Julio Olarticoechea (1958), 1976-1993, 444 PJ | LAT 62.º | 65.0 | 69 |  |
| Laterales Derechos | 6 | OLGUÍN, Jorge (San Lorenzo) | Jorge Olguín (1952), 1971-1988, 511 PJ | CEN 32.º | 68.8 | 70 | sí |
| Laterales Derechos | 7 | WOLFF, Enrique (Real Madrid) | Quique Wolff (1949), 1967-1979, 210 PJ | LAT 28.º | 67.0 | 70 |  |
| Laterales Derechos | 8 | IBARRA, Hugo (Boca Juniors) | Hugo Ibarra (1974), 1996-2000, 136 PJ | LAT 47.º | 66.0 | 69 | sí |
| Laterales Derechos | 9 | LOMBARDO, Francisco (Boca Juniors) | Francisco Lombardo (1925), 1947-1961, 311 PJ | LAT 21.º | 67.2 | 69 | sí |
| Laterales Izquierdos | 1 | MARZOLINI, Silvio (Boca Juniors) | Silvio Marzolini (1940), 1959-1972, 385 PJ | LAT 2.º | 74.2 | 75 | sí |
| Laterales Izquierdos | 2 | SORÍN, Juan Pablo (Cruzeiro) | Juan Pablo Sorín (1976), 1995-2000, 98 PJ | LAT 157.º | 61.2 | 68 |  |
| Laterales Izquierdos | 3 | PESCIA, Natalio (Boca Juniors) | Natalio Pescia (1922), 1942-1956, 346 PJ | LAT 5.º | 71.4 | 72 | sí |
| Laterales Izquierdos | 4 | TARANTINI, Alberto (Boca Juniors) | Alberto Tarantini (1955), 1973-1983, 271 PJ | LAT 16.º | 68.0 | 70 | sí |
| Laterales Izquierdos | 5 | CARRASCOSA, Jorge (Huracán) | Jorge Carrascosa (1948), 1969-1979, 390 PJ | LAT 19.º | 67.2 | 69 |  |
| Laterales Izquierdos | 6 | VAIRO, Federico (River Plate) | Federico Vairo (1930), 1950-1959, 199 PJ | CEN 6.º | 75.0 | 79 | sí |
| Laterales Izquierdos | 7 | SUÁREZ, Pedro (Boca Juniors) | Pedro Arico Suárez (1908), 1931-1942, 292 PJ | LAT 4.º | 72.2 | 73 | sí |
| Laterales Izquierdos | 8 | RAMOS, José (River Plate) | José Ramos (1918), 1939-1952, 332 PJ | LAT 7.º | 69.8 | 71 | sí |
| Laterales Izquierdos | 9 | GUTIÉRREZ, Ernesto (Racing Club) | Ernesto Gutiérrez (1925), 1944-1959, 276 PJ | LAT 9.º | 69.4 | 72 | sí |
| Mediocampistas Defensivos | 1 | MONTI, Luis (Juventus) | no está | | | | |
| Mediocampistas Defensivos | 2 | REDONDO, Fernando (Real Madrid) | Fernando Redondo (1970), 1986-1990, 65 PJ | MED 247.º | 58.0 | 66 |  |
| Mediocampistas Defensivos | 3 | ROSSI, Néstor (River Plate) | Néstor Rossi (1925), 1945-1961, 208 PJ | MED 11.º | 73.0 | 75 | sí |
| Mediocampistas Defensivos | 4 | RATTÍN, Antonio (Boca Juniors) | Antonio Rattín (1937), 1956-1970, 352 PJ | MED 5.º | 75.2 | 76 | sí |
| Mediocampistas Defensivos | 5 | PERUCCA, Ángel (Newell's Old Boys) | Ángel Perucca (1919), 1939-1949, 274 PJ | MED 10.º | 74.0 | 75 | sí |
| Mediocampistas Defensivos | 6 | MASCHERANO, Javier (Barcelona) | no está | | | | |
| Mediocampistas Defensivos | 7 | OLAZAR, Francisco (Racing Club) | no está | | | | |
| Mediocampistas Defensivos | 8 | MOURIÑO, Eliseo (Boca Juniors) | Eliseo Mouriño (1927), 1948-1960, 277 PJ | MED 20.º | 69.6 | 71 | sí |
| Mediocampistas Defensivos | 9 | GALLEGO, Américo (River Plate) | Américo Gallego (1955), 1974-1988, 421 PJ | MED 9.º | 74.0 | 76 | sí |
| Mediocampistas Defensivos | 10 | BATISTA, Sergio (Argentinos Juniors) | Sergio Batista (1962), 1981-1991, 299 PJ | MED 6.º | 75.0 | 77 | sí |
| Mediocampistas Defensivos | 11 | MARANGONI, Claudio (Independiente) | Claudio Marangoni (1954), 1974-1991, 542 PJ | MED 22.º | 69.2 | 70 |  |
| Mediocampistas Defensivos | 12 | ALMEYDA, Matías (River Plate) | Matías Almeyda (1973), 1992-1997, 68 PJ | MED 323.º | 55.8 | 62 |  |
| Mediocampistas Centrales | 1 | ARDILES, Osvaldo (Tottenham Hotspur) | Osvaldo César Ardiles (1952), 1973-1977, 139 PJ | MED 70.º | 65.2 | 72 |  |
| Mediocampistas Centrales | 2 | BRINDISI, Miguel Ángel (Huracán) | Miguel Ángel Brindisi (1950), 1968-1983, 414 PJ | MED 2.º | 76.8 | 79 | sí |
| Mediocampistas Centrales | 3 | VERÓN, Juan Sebastián (Estudiantes de La Plata) | Juan Sebastián Verón (1975), 1994-1996, 39 PJ | MED - | 61.5 | 67 |  |
| Mediocampistas Centrales | 4 | SIMEONE, Diego (Atlético Madrid) | Diego Simeone (1970), 1988-1990, 76 PJ | MED 192.º | 60.7 | 66 |  |
| Mediocampistas Centrales | 5 | LAZZATTI, Ernesto (Boca Juniors) | Ernesto Lazzatti (1914), 1934-1947, 352 PJ | MED 7.º | 75.0 | 76 | sí |
| Mediocampistas Centrales | 6 | CAMBIASSO, Esteban (Inter de Milán) | Esteban Cambiasso (1980), 1999-2000, 63 PJ | MED - | 68.5 | 69 |  |
| Mediocampistas Centrales | 7 | MINELLA, José María (River Plate) | José María Minella (1909), 1931-1941, 285 PJ | MED 8.º | 74.2 | 75 | sí |
| Mediocampistas Centrales | 8 | GIUSTI, Ricardo (Independiente) | Ricardo Giusti (1956), 1974-1992, 445 PJ | MED 24.º | 68.8 | 71 |  |
| Mediocampistas Centrales | 9 | BARBAS, Juan (Real Zaragoza) | Juan Barbas (1959), 1977-1994, 139 PJ | MED 221.º | 59.2 | 68 |  |
| Mediocampistas Centrales | 10 | BASUALDO, José (Vélez Sarsfield) | José Basualdo (1963), 1989-2000, 267 PJ | MED 43.º | 66.8 | 68 |  |
| Mediocampistas Ofensivos | 1 | BOCHINI, Ricardo (Independiente) | Ricardo Bochini (1954), 1972-1991, 594 PJ | OFE 5.º | 81.2 | 82 | sí |
| Mediocampistas Ofensivos | 2 | RIQUELME, Juan Román (Boca Juniors) | Juan Román Riquelme (1978), 1997-2000, 102 PJ | OFE 79.º | 65.0 | 71 |  |
| Mediocampistas Ofensivos | 3 | ALONSO, Norberto (River Plate) | Norberto Alonso (1953), 1971-1987, 412 PJ | OFE 8.º | 78.2 | 79 | sí |
| Mediocampistas Ofensivos | 4 | BURRUCHAGA, Jorge (Independiente) | Jorge Burruchaga (1962), 1982-1998, 222 PJ | MED 4.º | 75.2 | 80 | sí |
| Mediocampistas Ofensivos | 5 | AIMAR, Pablo (Valencia) | Pablo Aimar (1979), 1996-2000, 67 PJ | OFE 119.º | 61.5 | 73 |  |
| Mediocampistas Ofensivos | 6 | BABINGTON, Carlos (Huracán) | Carlos Babington (1949), 1969-1982, 298 PJ | OFE 9.º | 76.0 | 78 | sí |
| Mediocampistas Ofensivos | 7 | PASTORIZA, José Omar (Independiente) | José Pastoriza (1942), 1964-1972, 234 PJ | MED 14.º | 71.0 | 74 | sí |
| Mediocampistas Ofensivos | 8 | ROSSI, Óscar (San Lorenzo) | Oscar Rossi (1930), 1950-1964, 278 PJ | OFE 66.º | 65.8 | 69 |  |
| Mediocampistas Ofensivos | 9 | MARTINO, Gerardo (Newell's Old Boys) | Gerardo Martino (1962), 1980-1996, 473 PJ | MED 21.º | 69.4 | 70 |  |
| Mediocampistas Ofensivos | 10 | GOROSITO, Néstor (San Lorenzo) | Néstor Gorosito (1964), 1983-1999, 307 PJ | OFE 28.º | 70.2 | 73 |  |
| Mediapuntas | 1 | MARADONA, Diego (Nápoli) | Diego Maradona (1960), 1976-1998, 240 PJ | OFE 1.º | 84.4 | 88 | sí |
| Mediapuntas | 2 | MORENO, José Manuel (River Plate) | José Manuel Moreno (1916), 1935-1953, 360 PJ | OFE 2.º | 84.0 | 86 | sí |
| Mediapuntas | 3 | PEDERNERA, Adolfo (River Plate) | Adolfo Pedernera (1918), 1935-1954, 335 PJ | DEL 2.º | 81.2 | 83 | sí |
| Mediapuntas | 4 | SÍVORI, Omar (Juventus) | Enrique Omar Sívori (1935), 1954-1957, 63 PJ | OFE 17.º | 74.2 | 77 | sí |
| Mediapuntas | 5 | SASTRE, Antonio (Independiente) | Antonio Sastre (1911), 1931-1942, 341 PJ | MED 1.º | 81.6 | 83 | sí |
| Mediapuntas | 6 | MARTINO, Rinaldo (San Lorenzo) | Rinaldo Martino (1921), 1941-1951, 239 PJ | OFE 6.º | 81.0 | 82 | sí |
| Mediapuntas | 7 | ONEGA, Ermindo (River Plate) | Ermindo Onega (1940), 1957-1972, 251 PJ | OFE 18.º | 73.4 | 78 | sí |
| Mediapuntas | 8 | GRILLO, Ernesto (Independiente) | Ernesto Grillo (1929), 1949-1965, 283 PJ | OFE 10.º | 76.0 | 77 | sí |
| Mediapuntas | 9 | MASCHIO, Humberto (Racing Club) | Humberto Maschio (1934), 1954-1968, 137 PJ | OFE 13.º | 75.0 | 77 | sí |
| Mediapuntas | 10 | ORTEGA, Ariel (River Plate) | Ariel Arnaldo Ortega (1974), 1992-1997, 134 PJ | EXT 26.º | 70.2 | 74 | sí |
| Mediapuntas | 11 | MÁRCICO, Alberto (Ferro Carril Oeste) | Alberto Márcico (1960), 1980-1999, 335 PJ | DEL 18.º | 73.4 | 76 | sí |
| Mediapuntas | 12 | BORGHI, Claudio (Argentinos Juniors) | Claudio Borghi (1964), 1981-1993, 125 PJ | DEL 16.º | 73.4 | 78 | sí |
| Extremos Derechos | 1 | CORBATTA, Omar (Racing Club) | Oreste Osmar Corbatta (1936), 1955-1965, 195 PJ | EXT 3.º | 77.8 | 80 | sí |
| Extremos Derechos | 2 | PEUCELLE, Carlos (River Plate) | Carlos Peucelle (1908), 1931-1941, 307 PJ | EXT 4.º | 77.0 | 80 | sí |
| Extremos Derechos | 3 | HOUSEMAN, René (Huracán) | René Houseman (1953), 1973-1984, 276 PJ | EXT 10.º | 74.6 | 77 | sí |
| Extremos Derechos | 4 | CANIGGIA, Claudio (Atalanta) | Claudio Caniggia (1967), 1986-1998, 102 PJ | EXT 156.º | 60.2 | 68 |  |
| Extremos Derechos | 5 | BERTONI, Daniel (Independiente) | Daniel Bertoni (1955), 1973-1977, 178 PJ | EXT 8.º | 75.4 | 80 | sí |
| Extremos Derechos | 6 | MUÑOZ, Juan Carlos (River Plate) | Juan Carlos Muñoz (1919), 1939-1953, 223 PJ | EXT 55.º | 66.2 | 69 |  |
| Extremos Derechos | 7 | AYALA, Rubén (Atlético Madrid) | Rubén Hugo Ayala (1950), 1968-1973, 117 PJ | DEL 39.º | 67.4 | 73 |  |
| Extremos Derechos | 8 | SCOTTA, Héctor (San Lorenzo) | Héctor Scotta (1950), 1970-1982, 258 PJ | DEL 10.º | 75.0 | 80 | sí |
| Extremos Derechos | 9 | BOYÉ, Mario (Boca Juniors) | Mario Boyé (1922), 1941-1955, 312 PJ | EXT 1.º | 79.0 | 81 | sí |
| Extremos Derechos | 10 | BERNAO, Raúl (Independiente) | Raúl Bernao (1941), 1961-1974, 251 PJ | EXT 64.º | 65.2 | 67 |  |
| Extremos Izquierdos | 1 | ORSI, Raimundo (Juventus) | Raimundo Orsi (1901), 1935-1938, 93 PJ | EXT 247.º | 56.0 | 58 |  |
| Extremos Izquierdos | 2 | LOUSTAU, Félix (River Plate) | Félix Loustau (1922), 1942-1958, 374 PJ | EXT 2.º | 79.0 | 81 | sí |
| Extremos Izquierdos | 3 | MÁS, Óscar (River Plate) | Oscar Más (1946), 1964-1985, 417 PJ | EXT 6.º | 76.0 | 78 | sí |
| Extremos Izquierdos | 4 | GARCÍA, Enrique (Racing Club) | Enrique García (1912), 1936-1944, 233 PJ | EXT 7.º | 75.6 | 77 | sí |
| Extremos Izquierdos | 5 | GUAITA, Enrique (Estudiantes de La Plata) | Enrique Guaita (1910), 1931-1939, 148 PJ | EXT 42.º | 68.4 | 73 |  |
| Extremos Izquierdos | 6 | PELEGRINA, Manuel (Estudiantes de La Plata) | Manuel Pelegrina (1919), 1938-1956, 490 PJ | EXT 9.º | 75.4 | 76 | sí |
| Extremos Izquierdos | 7 | PERINETTI, Juan (Racing Club) | Natalio Perinetti (1900), 1931-1934, 93 PJ | EXT 141.º | 61.0 | 68 |  |
| Extremos Izquierdos | 8 | VERÓN, Juan Ramón (Estudiantes de La Plata) | Juan Ramón Verón (1945), 1962-1981, 288 PJ | EXT 5.º | 76.0 | 78 | sí |
| Extremos Izquierdos | 9 | CUCCHIARONI, Ernesto (Sampdoria) | Ernesto Cucchiaroni (1927), 1949-1956, 99 PJ | EXT 164.º | 59.8 | 70 |  |
| Extremos Izquierdos | 10 | CRUZ, Osvaldo (Independiente) | Osvaldo Héctor Cruz (1931), 1951-1961, 236 PJ | EXT 47.º | 67.6 | 68 |  |
| Segundos Delanteros | 1 | DI STÉFANO, Alfredo (Real Madrid) | Alfredo Di Stéfano (1926), 1945-1949, 91 PJ | DEL 31.º | 68.8 | 77 | sí |
| Segundos Delanteros | 2 | MESSI, Lionel (Barcelona) | no está | | | | |
| Segundos Delanteros | 3 | KEMPES, Mario (Valencia) | Mario Alberto Kempes (1954), 1973-1981, 146 PJ | DEL 13.º | 74.4 | 77 | sí |
| Segundos Delanteros | 4 | LABRUNA, Ángel (River Plate) | Ángel Labruna (1918), 1939-1959, 515 PJ | OFE 3.º | 82.4 | 84 | sí |
| Segundos Delanteros | 5 | SEOANE, Manuel (Independiente) | Manuel Seoane (1902), 1931-1933, 56 PJ | DEL 20.º | 72.3 | 73 |  |
| Segundos Delanteros | 6 | OHACO, Alberto (Racing Club) | no está | | | | |
| Segundos Delanteros | 7 | MÉNDEZ, Norberto (Racing Club) | Norberto Méndez (1923), 1939-1958, 391 PJ | OFE 7.º | 80.2 | 84 | sí |
| Segundos Delanteros | 8 | FERREIRA, Manuel (Estudiantes de La Plata) | Manuel Ferreira (1905), 1931-1936, 116 PJ | OFE 64.º | 65.8 | 72 |  |
| Segundos Delanteros | 9 | OCHOA, Pedro (Racing Club) | Pedro Ochoa (1900), 1931-1931, 5 PJ | OFE - | 50.0 | 50 |  |
| Segundos Delanteros | 10 | DE LA MATA, Vicente (Independiente) | Vicente de la Mata (1918), 1937-1952, 386 PJ | OFE 11.º | 75.4 | 80 | sí |
| Segundos Delanteros | 11 | TÉVEZ, Carlos (Boca Juniors) | no está | | | | |
| Segundos Delanteros | 12 | MENÉNDEZ, Norberto (Boca Juniors) | Norberto Menéndez (1936), 1954-1968, 250 PJ | DEL 85.º | 63.2 | 66 |  |
| Segundos Delanteros | 13 | ROJAS, Ángel Clemente (Boca Juniors) | Ángel Clemente Rojas (1944), 1963-1977, 211 PJ | DEL 55.º | 66.0 | 70 |  |
| Segundos Delanteros | 14 | DÍAZ, Ramón (River Plate) | Ramón Díaz (1959), 1978-1993, 165 PJ | DEL 37.º | 67.8 | 75 | sí |
| Centrodelanteros | 1 | BATISTUTA, Gabriel (Fiorentina) | Gabriel Batistuta (1969), 1989-1991, 65 PJ | DEL 60.º | 65.0 | 73 |  |
| Centrodelanteros | 2 | FERREYRA, Bernabé (River Plate) | Bernabé Ferreyra (1909), 1931-1939, 196 PJ | DEL 4.º | 78.4 | 81 | sí |
| Centrodelanteros | 3 | PONTONI, René (San Lorenzo) | René Pontoni (1920), 1941-1954, 212 PJ | DEL 6.º | 77.6 | 81 | sí |
| Centrodelanteros | 4 | ARTIME, Luis (Nacional) | Luis Artime (1938), 1959-1968, 219 PJ | DEL 7.º | 77.4 | 80 | sí |
| Centrodelanteros | 5 | CRESPO, Hernán (Parma) | Hernán Crespo (1975), 1994-1996, 62 PJ | DEL 58.º | 65.3 | 72 |  |
| Centrodelanteros | 6 | SANFILIPPO, José (San Lorenzo) | José Sanfilippo (1935), 1953-1972, 327 PJ | OFE 4.º | 82.0 | 85 | sí |
| Centrodelanteros | 7 | MASANTONIO, Herminio (Huracán) | Herminio Masantonio (1910), 1931-1945, 358 PJ | DEL 12.º | 74.8 | 78 | sí |
| Centrodelanteros | 8 | VARALLO, Francisco (Boca Juniors) | Francisco Varallo (1910), 1931-1939, 209 PJ | DEL 8.º | 76.4 | 79 | sí |
| Centrodelanteros | 9 | CHERRO, Roberto (Boca Juniors) | Roberto Cherro (1907), 1931-1938, 173 PJ | OFE 25.º | 70.4 | 72 |  |
| Centrodelanteros | 10 | ANGELILLO, Antonio (Inter de Milán) | Antonio Angelillo (1937), 1955-1957, 43 PJ | DEL 25.º | 69.7 | 75 | sí |
| Centrodelanteros | 11 | BIANCHI, Carlos (Stade de Reims) | Carlos Bianchi (1949), 1967-1984, 318 PJ | DEL 15.º | 74.2 | 77 | sí |
| Centrodelanteros | 12 | STÁBILE, Guillermo (Huracán) | no está | | | | |
| Centrodelanteros | 13 | LIBONATTI, Julio (Torino) | no está | | | | |
| Centrodelanteros | 14 | VALDANO, Jorge (Real Madrid) | Jorge Alberto Francisco Valdano (1953), 1973-1975, 46 PJ | EXT 386.º | 50.3 | 52 |  |
| Centrodelanteros | 15 | PALERMO, Martín (Boca Juniors) | Martín Palermo (1973), 1992-2000, 174 PJ | DEL 19.º | 72.6 | 78 | sí |
| Centrodelanteros | 16 | ONNIS, Delio (AS Mónaco) | Delio Onnis (1948), 1969-1971, 80 PJ | DEL 109.º | 61.3 | 65 |  |
| Centrodelanteros | 17 | YAZALDE, Héctor (Sporting Lisboa) | Héctor Yazalde (1946), 1967-1982, 227 PJ | DEL 34.º | 68.6 | 75 |  |
| Centrodelanteros | 18 | TARASCONI, Domingo (Boca Juniors) | Domingo Tarasconi (1903), 1931-1936, 36 PJ | OFE 217.º | 56.0 | 67 |  |
| Centrodelanteros | 19 | SARLANGA, Jaime (Boca Juniors) | Jaime Sarlanga (1916), 1935-1950, 302 PJ | DEL 11.º | 75.0 | 78 | sí |
| Centrodelanteros | 20 | MILITO, Diego (Inter de Milán) | Diego Milito (1980), 2000-2000, 12 PJ | DEL - | 39.0 | 39 |  |
