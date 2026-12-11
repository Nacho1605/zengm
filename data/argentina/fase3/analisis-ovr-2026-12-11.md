# Análisis del OVR de los retirados, sin jerarquías (11/12/2026)

Pedido del usuario: "Antes que nada, me gustaría que les quitaras las
jerarquías a todos los jugadores retirados y volvieras a hacer un análisis
extensivo en profundidad de los OVR que merece cada uno de ellos."

Borrador `BBGM_Argentina_2026_v.3.6.9.1_futbol.json` (scratchpad, sin versión
nueva): la v3.6.9 con esto. Las páginas (retirados, escalera y premios) se
republicaron con él.

## 1. Las jerarquías, en cero (con copia)

- Las 120 jerarquías que no eran cero pasaron a 0 en `historicos/jerarquia.json`,
  y cada una tiene su línea en "cambios". Copia exacta de antes:
  `historicos/jerarquia-hasta-2026-12-11.json`.
- La de referencia (`historicos/jerarquia-referencia.json`) quedó vacía.
  Copia: `historicos/jerarquia-referencia-hasta-2026-12-11.json`.
- Al rehacer las tandas, esos 120 se movieron exactamente lo que valía su
  jerarquía, y nadie más. Ejemplos: Bochini 83→70, Passarella 82→70,
  Maradona 89→79, Simes 74→79, Alfaro Moreno 68→75.

## 2. El punto de partida: qué ven y qué no ven los números

Sin jerarquías, el OVR de cada temporada es el de los números: minutos,
titularidades, goles, puntos del club y campeón, contra los de su línea ese
año y a la escala de hoy.

**Lo que ven bien:** a los goleadores.

**Lo que no ven:** la calidad de defensores, volantes centrales y arqueros.
Cuando terminan arriba de su línea, es por haber jugado todo en el campeón.

| Línea | Mejor OVR de carrera (150 partidos o más) | Quién queda arriba |
|---|---|---|
| Defensores | 73 | Higinio García; Passarella 70 |
| Mediocampistas | 73 | Rubén Darío Insúa |
| Arqueros | 76 | Carrizo; Fillol 73, debajo de otros siete (Biasutto 75; Santoro, Rugilo, Gatti, Vidallé, Andrada y Roma 74) |
| Ofensivos | 84 | Sanfilippo; Labruna, Simes y Maradona 79 |
| Delanteros | 79 | Erico |

Los 83 de clubes argentinos que están en la lista mundial (los 23 mejores del
mundo de cada año, la de BigSoccer que mandó el usuario), en sus años de la
lista, promedian:

| Línea | OVR promedio |
|---|---|
| Defensores | 67 |
| Mediocampistas | 65 |
| Arqueros | 70 |
| Delanteros | 67 |
| Ofensivos | 70 |

## 3. Lo que se midió en los OVR de 2026 del usuario

Así cada corrección sale de la escala del usuario, no de una regla inventada.

- **Valla del club** (goles en contra): casi no mueve los OVR de 2026.
  - Arqueros: 0 puntos por desvío (correlación 0,01).
  - Defensores: 0,5 (correlación 0,14).
  - No se suma: los puntos del club ya lo cubren.
- **Asistencias:** en 2026, cada asistencia cada 90 minutos de más vale 9,1
  puntos en los atacantes y 4,9 en los medios y laterales. Se suma con los
  pases de gol de 1931-1966 (ver abajo).
- **La fama:** en 2026, los más reconocidos tienen unos 10 puntos más que sus
  números (Paredes +10,4, Montiel +9,9, Nicolás Barros Schelotto +10,5). La
  lista mundial es lo mismo para los históricos: es lo único de los datos del
  usuario que mide lo que los anuarios no ven.

## 4. El análisis

`tools/argentina/analisis-ovr.py` escribe `historicos/analisis-ovr.json`.
`historicos-tanda.py` lo suma a cada temporada antes del suavizado, como se
sumaba la jerarquía. Tiene tres partes.

### 4.1. Pases de gol (1931-1966)

Llegan a 3.321 jugadores.

- **Cómo se cuentan:** los pases de cada temporada, por partido; divididos
  por la cobertura de ese año y llevados a la escala de goles de 2026.
- **Contra quién:** contra el promedio de su línea ese año, con la medida de
  2026.
- **Con pocos minutos:** se acercan al promedio.
- **Efecto:** en las puntas es chico (de +1 a +3); se nota en los creativos.

### 4.2. Lista mundial

Llega a 83 jugadores y 175 listas.

**Qué cubre cada lista**

- Hasta 1985, cada lista cubre media temporada nuestra: la lista N, la
  segunda mitad de la N−1 y la primera de la N.
- Desde 1986, cubre una temporada entera (y cuenta como dos).

**OVR que pide la lista para cada temporada**

- Base: 77 + 5 × E, donde E es la evidencia de la temporada.
- Cada media temporada en la lista suma 0,5 a E.
- Con podio, ese 0,5 vale más: ×2 el 1.º, ×1,75 el 2.º, ×1,5 el 3.º.
- Quedan así:
  - una media lista: 79,5;
  - las dos listas de la temporada: 82;
  - 1.º en las dos listas: 87.
- Menos 0,25 por cada jugador de clubes argentinos en las listas de esa
  temporada por encima de 4. En 1939-1946 hubo hasta 15: ahí estar en la
  lista era estar entre los 15 mejores de la liga, no entre los 3.

**Cómo empuja**

- **Solo sube, nunca baja.**
- **Cuánto:** tres cuartos de lo que le falta, así los números conservan un
  cuarto. Además, el 65 % con una lista, el 80 % con dos y el 95 % con tres.
- **Cómo se reparte:**
  - casi todo, parejo en toda su carrera, como la jerarquía;
  - lo que todavía falta, en sus años de la lista;
  - el mejor año nunca pasa lo que pide la lista para él.
- **Sin frenos de los premios:** los 83 de la lista, como las leyendas (antes
  eran los de jerarquía de referencia positiva).

### 4.3. Revisión jugador por jugador

Archivo: `historicos/analisis-ovr-revision.json`, con el porqué de cada uno.

**Por qué hace falta.** La lista empuja más a los que tienen números bajos. A
los grandes con buenos números casi no les suma: Labruna quedaba en 81,
debajo de Pontoni y Martino.

Cada ajuste son puntos en todas las temporadas.

| Jugador | Ajuste | Por qué |
|---|---|---|
| Diego Maradona | +3 | Mejor del mundo en 1979 y 1980 en las dos listas y 2.º en 1981: lo más alto de la liga. Sus números cargan los puntos de un equipo chico. |
| José Manuel Moreno | +2 | Ocho listas (más que nadie) y mejor del mundo en 1941, 1942 y 1947; dos Balones de Oro. |
| Ángel Labruna | +3 | Cuatro Balones de Oro, seis listas en trece años, 652 partidos; con los mejores números de su época, la lista casi no le sumaba. |
| Adolfo Pedernera | +2 | Seis listas, 2.º del mundo en 1942, Balón de Oro 1942; el que más pases de gol dio. |
| Antonio Sastre | +2 | Siete listas seguidas (1933-1941), Balón de Oro 1934; jugó en todos los puestos. |
| Ricardo Bochini | +1 | Cuatro listas en diez años, dos Balones de Oro: enganche puro. |
| Amadeo Carrizo | +2 | Nueve Guantes de Oro y siete títulos; la lista casi no miró la liga en los 50, su mejor época. |
| Daniel Passarella | +2 | Seis listas seguidas (1976-1982): el defensor de la liga más reconocido afuera. |
| Carlos Sosa | +2 | 2.º del mundo en la lista de 1944: el único defensor de la liga en un podio. |
| Llamil Simes | −2 | Una sola lista (1949): quedaba encima de Boyé y Loustau, con cuatro cada uno. |
| Carlos Peucelle | −2 | Tres listas, sin podio ni Balón de Oro: quedaba encima de Pedernera y Labruna. |

Lo que el usuario anote desde ahora como jerarquía, en la página de
retirados, se suma encima del análisis: un punto de jerarquía es un punto de
OVR en todas las temporadas.

## 5. Resultado

Mejor OVR de la carrera de cada retirado en el borrador, con el de la v3.6.9
al lado.

### Los 40 mejores (mejor OVR de su carrera; al lado, el de la v3.6.9)

| # | Jugador | OVR | v3.6.9 | Listas mundiales |
|---|---|---|---|---|
| 1 | Diego Maradona (1976-1981) | 88 | 89 | 1979 (1.º), 1980 (1.º), 1981 (2.º) |
| 2 | José Manuel Moreno (1935-1953) | 86 | 84 | 1936, 1937 (3.º), 1938, 1939, 1941 (1.º), 1942 (1.º), 1943, 1947 (1.º) |
| 3 | Arsenio Erico (1934-1947) | 85 | 85 | 1937 (2.º), 1938 (1.º), 1939 (1.º) |
| 4 | José Sanfilippo (1953-1972) | 85 | 84 | 1959 (3.º), 1960 |
| 5 | Ángel Labruna (1939-1959) | 84 | 85 | 1943, 1944, 1945, 1946, 1953, 1955 |
| 6 | Enzo Francescoli (1983-1986) | 84 | 79 | 1983, 1984 (3.º) |
| 7 | Norberto Méndez (1939-1958) | 84 | 76 | 1945 (2.º), 1946, 1947, 1949 (3.º), 1950 |
| 8 | Ricardo Bochini (1972-1989) | 83 | 83 | 1974, 1977, 1983, 1984 |
| 9 | Adolfo Pedernera (1935-1954) | 83 | 82 | 1937, 1941, 1942 (2.º), 1943, 1945, 1946 |
| 10 | Antonio Sastre (1931-1942) | 83 | 80 | 1934, 1935, 1937, 1938, 1939, 1940, 1941 |
| 11 | Daniel Alberto Passarella (1974-1989) | 82 | 82 | 1976, 1977, 1978, 1979, 1981, 1982 |
| 12 | Rinaldo Martino (1941-1951) | 82 | 79 | 1942, 1945 (1.º), 1946 (2.º) |
| 13 | Amadeo Carrizo (1945-1968) | 81 | 81 | 1964 |
| 14 | Roberto Perfumo (1964-1978) | 81 | 81 | 1966, 1967 |
| 15 | Ubaldo Fillol (1969-1989) | 81 | 81 | 1975, 1977, 1978, 1979 |
| 16 | Bernabé Ferreyra (1931-1939) | 81 | 76 | 1932 (2.º), 1936, 1937 |
| 17 | Félix Loustau (1942-1958) | 81 | 76 | 1945, 1946, 1947, 1952 |
| 18 | René Pontoni (1941-1954) | 81 | 76 | 1942, 1945, 1946 (1.º), 1947 |
| 19 | Luis Artime (1959-1968) | 80 | 77 | 1967 |
| 20 | Llamil Simes (1943-1956) | 80 | 76 | 1949 |
| 21 | Daniel Bertoni (1973-1977) | 80 | 75 | 1977, 1978 |
| 22 | Mario Boyé (1941-1955) | 80 | 75 | 1943, 1944, 1946, 1947 |
| 23 | Carlos Peucelle (1931-1941) | 80 | 74 | 1932, 1936, 1937 |
| 24 | Delfín Benítez Cáceres (1932-1944) | 80 | 74 | 1934, 1935, 1940 |
| 25 | Oreste Osmar Corbatta (1955-1965) | 80 | 74 | 1957, 1958, 1961 |
| 26 | Vicente de la Mata (1937-1952) | 80 | 74 | 1938, 1939 |
| 27 | Norberto Alonso (1971-1987) | 79 | 78 | 1975 (3.º), 1979 |
| 28 | Hugo Orlando Gatti (1962-1989) | 79 | 76 | 1976, 1977 |
| 29 | Jorge Burruchaga (1982-1998) | 79 | 76 | 1983, 1984 |
| 30 | Miguel Ángel Brindisi (1968-1983) | 79 | 76 | 1972, 1973 (3.º) |
| 31 | Carlos Sosa (1939-1951) | 79 | 74 | 1943, 1944 (2.º) |
| 32 | Emilio Baldonedo (1935-1945) | 79 | 74 | 1940 (3.º) |
| 33 | Enrique Omar Sivori (1954-1957) | 79 | 74 | 1956, 1957 |
| 34 | Francisco Varallo (1931-1939) | 79 | 73 | 1931, 1933 |
| 35 | Walter Gómez (1950-1955) | 79 | 73 | 1951, 1952, 1953 |
| 36 | Federico Vairo (1950-1959) | 79 | 70 | 1955, 1956 |
| 37 | Héctor Scotta (1970-1982) | 78 | 76 | 1975 |
| 38 | Oscar Más (1964-1985) | 78 | 76 | — |
| 39 | Ermindo Onega (1957-1972) | 78 | 75 | 1964 |
| 40 | Ernesto Grillo (1949-1965) | 78 | 75 | 1953 |

### Los 8 mejores de cada línea (entre paréntesis, la v3.6.9)

- **Arqueros:** Amadeo Carrizo 81 (81); Ubaldo Fillol 81 (81); Hugo Orlando Gatti 79 (76); Carlos Biasutto 76 (75); Norberto Scoponi 75 (73); Antonio Roma 74 (75); Edgardo Andrada 74 (74); Miguel Ángel Santoro 74 (74)
- **Defensores:** Daniel Alberto Passarella 82 (82); Roberto Perfumo 81 (81); Carlos Sosa 79 (74); Federico Vairo 79 (70); Oscar Ruggeri 77 (77); José Salomón 77 (76); José Rafael Albrecht 76 (73); Pedro Dellacha 75 (75)
- **Mediocampistas:** Antonio Sastre 83 (80); Jorge Burruchaga 79 (76); Miguel Ángel Brindisi 79 (76); Rubén Paz 78 (74); Antonio Rattín 76 (74); Ernesto Lazzatti 76 (71); Américo Gallego 76 (69); Carlos Luis Ischia 75 (75)
- **Ofensivos:** Diego Maradona 88 (89); José Manuel Moreno 86 (84); José Sanfilippo 85 (84); Ángel Labruna 84 (85); Norberto Méndez 84 (76); Ricardo Bochini 83 (83); Adolfo Pedernera 83 (82); Félix Loustau 81 (76)
- **Delanteros:** Arsenio Erico 85 (85); Enzo Francescoli 84 (79); Rinaldo Martino 82 (79); Bernabé Ferreyra 81 (76); René Pontoni 81 (76); Francisco Varallo 79 (73); Walter Gómez 79 (73); Héctor Scotta 78 (76)

### Los que más suben (mejor OVR; L: de la lista mundial)

- Jorge Félix Alcalde (1939-1944): 61 → 71 (+10) L: 1939
- Federico Vairo (1950-1959): 70 → 79 (+9) L: 1955, 1956
- Juan Ramón Verón (1962-1981): 69 → 78 (+9) L: 1967, 1968 (3.º)
- Severino Varela (1943-1945): 69 → 78 (+9) L: 1943 (1.º), 1944
- Antonio Angelillo (1955-1957): 67 → 75 (+8) L: 1957 (3.º)
- Isidro Lángara (1939-1943): 68 → 76 (+8) L: 1940, 1941
- Norberto Méndez (1939-1958): 76 → 84 (+8) L: 1945 (2.º), 1946, 1947, 1949 (3.º), 1950
- Osvaldo César Ardiles (1973-1977): 64 → 72 (+8) L: 1978
- Américo Gallego (1974-1988): 69 → 76 (+7) L: 1976
- Rodolfo Micheli (1952-1959): 70 → 77 (+7) L: 1955
- Ángel Perucca (1939-1949): 68 → 75 (+7) L: 1942, 1945
- Carlos Peucelle (1931-1941): 74 → 80 (+6) L: 1932, 1936, 1937
- Delfín Benítez Cáceres (1932-1944): 74 → 80 (+6) L: 1934, 1935, 1940
- Eliseo Prado (1948-1962): 70 → 76 (+6)
- Francisco Varallo (1931-1939): 73 → 79 (+6) L: 1931, 1933
- Jaime Martinoli (1963-1969): 67 → 73 (+6)
- Oreste Osmar Corbatta (1955-1965): 74 → 80 (+6) L: 1957, 1958, 1961
- Pedro Arico Suárez (1931-1942): 66 → 72 (+6) L: 1940
- Roberto Matosas (1964-1968): 68 → 74 (+6) L: 1965
- Vicente de la Mata (1937-1952): 74 → 80 (+6) L: 1938, 1939
- Walter Gómez (1950-1955): 73 → 79 (+6) L: 1951, 1952, 1953
- Bernabé Ferreyra (1931-1939): 76 → 81 (+5) L: 1932 (2.º), 1936, 1937
- Carlos Babington (1969-1982): 73 → 78 (+5) L: 1973
- Carlos Sosa (1939-1951): 74 → 79 (+5) L: 1943, 1944 (2.º)
- Daniel Bertoni (1973-1977): 75 → 80 (+5) L: 1977, 1978

### Los que más bajan

- Delio Onnis (1969-1971): 70 → 65 (-5)
- Juan Carlos Cárdenas (1962-1976): 71 → 66 (-5)
- Miguel Ángel López (1964-1975): 72 → 68 (-4)
- Raúl Bernao (1961-1974): 71 → 67 (-4)
- Antonio Campilongo (1931-1938): 67 → 64 (-3)
- César Augusto Laraignee (1968-1972): 70 → 67 (-3)
- Fernando Redondo (1986-1989): 66 → 63 (-3)
- Manuel Alberto Murúa (1952-1960): 61 → 58 (-3)
- Miguel Ángel Lauri (1931-1936): 68 → 65 (-3)
- Pierino González (1949-1960): 63 → 60 (-3)
- Adolfo Segundo Juárez (1935-1939): 55 → 53 (-2)
- Alberto Edmundo Belén (1939-1947): 63 → 61 (-2)
- Antonio Castagna (1936-1937): 41 → 39 (-2)
- Fernando José Arean (1964-1968): 57 → 55 (-2)
- Francisco Pedro Viacava (1934-1937): 52 → 50 (-2)

### Cuántos cambian (mejor OVR, borrador − v3.6.9; ±6 o más, juntos)

-5: 2, -4: 2, -3: 6, -2: 23, -1: 584, +0: 8804, +1: 375, +2: 82, +3: 27, +4: 17, +5: 20, +6: 21

Total: 9963 retirados; 8804 quedan igual.

### Los 120 que tenían jerarquía

Jerarquía vieja entre paréntesis; mejor OVR v3.6.9 → ahora; L: está en la
lista mundial.

**Subidos por el usuario (75):** Claudio Borghi (+15) 70→69 L; Ricardo Bochini (+13) 83→83 L; Daniel Alberto Passarella (+12) 82→82 L; Adolfo Pedernera (+10) 82→83 L; Diego Maradona (+10) 89→88 L; Domingos Da Guia (+9) 73→74 L; Néstor Rossi (+9) 75→75 L; José Salomón (+8) 76→77 L; Oscar Ruggeri (+8) 77→77 L; Pedro Dellacha (+8) 75→75 L; Roberto Perfumo (+8) 81→81 L; Sergio Batista (+8) 75→75 L; Ubaldo Fillol (+8) 81→81 L; Alfredo Di Stéfano (+7) 76→77 L; Antonio Sastre (+7) 80→83 L; José Manuel Moreno (+7) 84→86 L; René Pontoni (+7) 76→81 L; Arsenio Erico (+6) 85→85 L; Carlos Sosa (+6) 74→79 L; Juan Carlos Cárdenas (+6) 71→66; Miguel Ángel Brindisi (+6) 76→79 L; Natalio Pescia (+6) 73→72 L; Ángel Labruna (+6) 85→84 L; Amadeo Carrizo (+5) 81→81 L; Antonio Rattín (+5) 74→76 L; Delio Onnis (+5) 70→65; Julio Meléndez (+5) 72→71; Miguel Ángel López (+5) 72→68; Rinaldo Martino (+5) 79→82 L; Rubén Paz (+5) 74→78 L; Alberto Edmundo Belén (+4) 63→61; Enrique Omar Sivori (+4) 74→79 L; Juan Carlos Muñoz (+4) 69→67; Manuel Alberto Murúa (+4) 61→58; Miguel Ángel Lauri (+4) 68→65; Oreste Osmar Corbatta (+4) 74→80 L; Raúl Bernao (+4) 71→67; Antonio Campilongo (+3) 67→64; Fernando Redondo (+3) 66→63; José Della Torre (+3) 67→66; José Rafael Albrecht (+3) 73→76 L; Juan Portaluppi (+3) 59→58; Juan Ramón Verón (+3) 69→78 L; Mario Manuel Tosoni (+3) 60→59; Norberto Alonso (+3) 78→79 L; Norberto Yácono (+3) 74→72; Orlando Peçanha (+3) 73→71; Oscar Malbernat (+3) 69→70; Pierino González (+3) 63→60; Walter Gómez (+3) 73→79 L; Atilio Mellone (+2) 67→66; Bernardo Acosta (+2) 69→68; Enrique García (+2) 73→77 L; Hugo Orlando Gatti (+2) 76→79 L; Héctor Veira (+2) 70→68; Jorge Burruchaga (+2) 76→79 L; José Borello (+2) 67→69; Juan Alberto Castro (+2) 65→63; Mario Alberto Kempes (+2) 76→77 L; Nery Pumpido (+2) 73→71; Oscar Alberto Massei (+2) 65→63; Rogelio Domínguez (+2) 73→71; Alberto Márcico (+1) 72→72; Antonio Roma (+1) 75→74; Bernabé Ferreyra (+1) 76→81 L; Carlos Bianchi (+1) 75→77 L; Carlos Lacasia (+1) 65→65; Evaristo Barrera (+1) 71→72; Félix Loustau (+1) 76→81 L; José Ramos Delgado (+1) 72→74 L; Manuel Pelegrina (+1) 74→76 L; Norberto Madurga (+1) 70→69; Norberto Outes (+1) 72→71; Omar Arnaldo Palma (+1) 73→74; Pedro Pablo Pasculli (+1) 72→71

**Bajados por el usuario (45):** Carlos Alfaro Moreno (-7) 71→75; Roberto Zárate (-6) 73→77; Rodolfo Micheli (-6) 70→77 L; Roque Alfaro (-6) 71→75; Eduardo Ricagni (-5) 72→77; Llamil Simes (-5) 76→80 L; Eliseo Prado (-4) 70→76; Esteban Malazzo (-4) 68→72; Higinio Florentino García (-4) 70→73; Jaime Martinoli (-4) 67→73; Omar Larrosa (-4) 72→76; Oscar Mantegari (-4) 70→73; Ramón Boveda (-4) 68→72; Sergio Almirón (-4) 71→75; Fermín Díaz de Lecea (-3) 71→72; Fernando Bello (-3) 72→73; José Luis Rodríguez (-3) 73→76; Luis Vasini (-3) 70→71; Raúl Leguizamón (-3) 69→72; Santiago Vernazza (-3) 75→78; Víctor Marchetti (-3) 73→76; Benjamín Santos (-2) 67→71; Carlos Mazzoni (-2) 67→68; Héctor Scotta (-2) 76→78 L; Héctor Yazalde (-2) 73→75; Jorge Theiler (-2) 69→70; José Antonio Castro (-2) 71→73; José Hipólito Fossa (-2) 69→71; Juan Antonio Gómez Voglino (-2) 69→73; Juan Carlos Carone (-2) 72→74; Luis Amuchástegui (-2) 71→73; Oscar Más (-2) 76→78; Agustín Cosso (-1) 70→73; Alfredo Obberti (-1) 73→74; Jorge Alberti (-1) 70→75 L; Jorge Alberto Comas (-1) 73→74; Jorge Pautasso (-1) 68→69; José Belermino Canteli (-1) 70→72; Juan Carlos Colman (-1) 69→71; Marcelo Echegaray (-1) 69→69; Miguel Ángel Raimondo (-1) 73→73; Norberto Scoponi (-1) 73→75; Oscar Dertycia (-1) 71→72; Ricardo Alfredo Vaghi (-1) 72→74; Rodolfo Fischer (-1) 73→74

### El GOAT

Los 13 primeros quedan en el mismo orden: Labruna, Bochini, Moreno, Erico,
Sanfilippo, Carrizo, Alonso, Maradona, Bernabé Ferreyra, Pedernera,
Passarella, Loustau y Brindisi. Del 14 al 20 suben Méndez (15.º → 14.º),
Benítez Cáceres (17.º → 15.º) y Boyé (18.º → 17.º), y baja Oscar Más
(14.º → 18.º). La cuenta es con `goat-ranking.py` y la fórmula del archivo,
sobre el borrador y sobre la v3.6.9.

## 6. Dudas para el usuario

1. **El orden de arriba.**
   - Maradona 88; Moreno 86; Erico y Sanfilippo 85.
   - Labruna, Francescoli y Méndez 84.
   - Bochini, Pedernera y Sastre 83.
   - Arqueros: Carrizo y Fillol 81. Defensores: Passarella 82, Perfumo 81.
2. **Los que más suben por la lista**, con sus listas:

   | Jugador | v3.6.9 → ahora | Listas |
   |---|---|---|
   | Jorge Félix Alcalde | 61 → 71 | 1939 (una sola) |
   | Federico Vairo | 70 → 79 | 1955, 1956 |
   | Juan Ramón Verón | 69 → 78 | 1967, 1968 (3.º) |
   | Severino Varela | 69 → 78 | 1943 (1.º), 1944 |
   | Norberto Méndez | 76 → 84 | 1945 (2.º), 1946, 1947, 1949 (3.º), 1950 |
   | Isidro Lángara | 68 → 76 | 1940, 1941 |
   | Osvaldo Ardiles | 64 → 72 | 1978 |
   | Antonio Angelillo | 67 → 75 | 1957 (3.º) |

3. **Los que el usuario había subido y no están en la lista** volvieron a sus
   números: Cárdenas 71→66, Onnis 70→65, Bernao 71→67, Miguel Ángel López
   72→68, Yácono 74→72, Rogelio Domínguez 73→71 y Pumpido 73→71.
4. **Los que el usuario había bajado**:
   - Volvieron a sus números: Zárate 73→77, Alfaro Moreno 71→75, Roque
     Alfaro 71→75, Ricagni 72→77, Prado 70→76 y Larrosa 72→76.
   - Simes (−5) y Micheli (−6) están en la lista y suben igual: Simes 76→80
     (con la revisión, −2) y Micheli 70→77.
   - Para dejar a cualquiera de los puntos 3 y 4 como antes, alcanza con
     anotarle la jerarquía en la página.
5. **Algunos premiados bajan un poco**, porque el empujón del premio mira a
   los de su línea y los que el usuario había subido ya no están arriba.
   Ejemplo: Laraignee, equipo ideal (defensa) de 1970, pasa de 70 a 67.
   Delante de él en 1970 estaban Miguel Ángel López y Meléndez, que tenían +5
   de jerarquía.
6. **Sin analizar:**
   - Las 30 leyendas de la base que jugaron después de los anuarios (después
     de 1989) siguen con el OVR de la base: Riquelme 72, Juan Sebastián Verón
     69, Palermo 66, Tévez 66, Córdoba, Bermúdez, Abbondanzieri y Salas 64...
   - Los 12 retirados de la planilla de libres.
   - Es otra decisión.
7. **Perfumo:** sus 81, 80 y 79 de 1966, 1967 y 1975
   (`temporadas-usuario.json`) siguen mandando. El análisis solo lo llevaba
   a 78.

## 7. Controles del borrador

| Control | Resultado |
|---|---|
| Control previo | Sin problemas. Desde ahora también frena si `analisis-ovr.json` cambió y las tandas no se rehicieron. |
| Validación (esquema oficial) | 0 errores |
| Auditoría | 61 controles, las mismas 5 alertas de siempre (draft 1, arqueros 21, altura 275, edades 2, mismo nombre 15) |
| Fichas de los premiados | 196 de 196 completas |
| GOAT | Los 13 primeros, en el mismo orden (ver arriba) |

**Comparación con la v3.6.9**

- Los mismos 14.848 jugadores y los mismos premios a mano.
- 8.804 de los 9.963 retirados conservan su mejor OVR.
- Cambian, como era de esperar:
  - los OVR de 1.802 jugadores;
  - el OVR y el POT del draft de 1.107;
  - el valor de 1.144;
  - las estadísticas de los retirados: los puntos por partido miran el OVR
    del año, y las avanzadas las calcula el juego con todo el club;
  - las Estrellas de 180 jugadores (salen del EWA y los WS).
