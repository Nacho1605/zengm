# OVR de los históricos por temporada: cuadros de la propuesta

Lo arma `tools/argentina/historicos-ovr-temporada.py` con la planilla de
jugadores 1932-1966 del proyecto Anuarios y los 870 de 2026 (v3.2.1). La
explicación está en `historicos-ovr-propuesta-2026-12-02.md`.

- **Base:** la temporada contra los de su línea ese año (15 partidos o
  más), llevada a la escala de hoy.
- **Jer.:** jerarquía, lo que los números no ven (`historicos/jerarquia.json`,
  propuesta de Claude).
- **Propuesta:** base + jerarquía.
- **Lugar:** puesto entre los de su línea que jugaron 15 partidos o más ese año.

## La escala de hoy (2026, 15 partidos o más)

| Línea | Jugadores | Promedio | Desvío | El mejor |
|---|---|---|---|---|
| arqueros | 30 | 63.3 | 6.2 | 71 |
| defensores | 96 | 58.9 | 6.4 | 70 |
| medios | 175 | 57.3 | 6.5 | 80 |
| atacantes | 210 | 56.3 | 9.0 | 78 |

Los ocho de mayor OVR de 2026, con lo que les daría el mismo cálculo (lo
que les sobra es su jerarquía):

| Jugador | OVR | Línea | Por sus números | Jerarquía |
|---|---|---|---|---|
| Leandro Paredes | 80 | medios | 70 | +10 |
| Ángel Di María | 78 | atacantes | 76 | +2 |
| Gonzalo Montiel | 76 | medios | 66 | +10 |
| Thiago Almada | 75 | atacantes | 69 | +6 |
| Ángel Correa | 74 | atacantes | 73 | +1 |
| Lucas Zelarayán | 71 | atacantes | 69 | +2 |
| Sebastián Villa | 71 | atacantes | 73 | -2 |
| Miguel Merentiel | 71 | atacantes | 77 | -6 |

## Los que más se despegaron de su año (25 temporadas, 15 partidos o más)

| Año | Jugador | Línea | Club | PJ | Goles | Desvíos sobre su línea | Base |
|---|---|---|---|---|---|---|---|
| 1959 | José Francisco Sanfilippo | atacantes | San Lorenzo (campeón) | 30 | 31 | +3.21 | 85 |
| 1957 | Roberto Héctor Zarate | atacantes | River Plate (campeón) | 28 | 22 | +2.95 | 83 |
| 1957 | Oscar Hernán Mantegari | medios | River Plate (campeón) | 30 | 0 | +2.73 | 75 |
| 1932 | Bernabé Ferreyra | atacantes | River Plate (campeón) | 33 | 44 | +2.70 | 80 |
| 1960 | José Francisco Sanfilippo | atacantes | San Lorenzo | 30 | 34 | +2.64 | 80 |
| 1949 | Llamil Simes | atacantes | Racing Club (campeón) | 31 | 26 | +2.58 | 79 |
| 1966 | Juan José Rodriguez | atacantes | Racing Club (campeón) | 38 | 16 | +2.57 | 79 |
| 1961 | José Francisco Sanfilippo | atacantes | San Lorenzo | 24 | 26 | +2.56 | 79 |
| 1963 | Luis Artime | atacantes | River Plate | 23 | 24 | +2.54 | 79 |
| 1958 | José Francisco Sanfilippo | atacantes | San Lorenzo | 29 | 29 | +2.50 | 79 |
| 1937 | Arsenio Pastor Erico | atacantes | Independiente | 34 | 47 | +2.50 | 79 |
| 1952 | Eduardo Ricagni | atacantes | Huracán | 29 | 28 | +2.49 | 79 |
| 1966 | Jaime Donald Martinoli | atacantes | Racing Club (campeón) | 36 | 18 | +2.48 | 78 |
| 1939 | Arsenio Pastor Erico | atacantes | Independiente (campeón) | 33 | 40 | +2.47 | 78 |
| 1953 | Eliseo Prado | atacantes | River Plate (campeón) | 29 | 21 | +2.43 | 78 |
| 1954 | Héctor Raúl Otero | defensores | Boca Juniors (campeón) | 36 | 0 | +2.41 | 74 |
| 1962 | Luis Artime | atacantes | River Plate | 26 | 25 | +2.40 | 78 |
| 1963 | Mario Rodriguez | atacantes | Independiente (campeón) | 25 | 16 | +2.39 | 78 |
| 1944 | Angel Amadeo Labruna | atacantes | River Plate | 30 | 25 | +2.38 | 78 |
| 1965 | Juan Carlos Lallana | atacantes | River Plate | 32 | 14 | +2.38 | 78 |
| 1959 | David Carmelo Iñigo | defensores | San Lorenzo (campeón) | 30 | 0 | +2.36 | 74 |
| 1937 | Esteban Malazzo | medios | River Plate (campeón) | 35 | 1 | +2.36 | 73 |
| 1938 | Arsenio Pastor Erico | atacantes | Independiente (campeón) | 30 | 43 | +2.34 | 77 |
| 1961 | Juan José Pizzuti | atacantes | Racing Club (campeón) | 27 | 15 | +2.33 | 77 |
| 1965 | Alfredo Hugo Rojas | atacantes | Boca Juniors (campeón) | 34 | 17 | +2.33 | 77 |

## Diego Maradona (1976-1981, planilla 1967-1989)

Sin puestos en 1967-1989 (llegan con la parte 3), no hay base: solo
sus goles contra los goleadores de cada año (campeonatos sumados).

| Año | PJ | Goles | Goles por partido | Lugar entre los goleadores | El que le sigue (o lo supera) |
|---|---|---|---|---|---|
| 1976 | 11 | 2 | 0.18 | 261.º | Victor Rodolfo Marchetti, 31 en 52 |
| 1977 | 49 | 19 | 0.39 | 14.º | Roque Alberto Avallay, 34 en 58 |
| 1978 | 35 | 25 | 0.71 | 3.º | Norberto Daniel Outes, 35 en 54 |
| 1979 | 26 | 26 | 1.00 | 1.º | Sergio Elio Angel Fortunato, 20 en 24 |
| 1980 | 45 | 43 | 0.96 | 1.º | Dante Adrián Sanabria, 27 en 44 |
| 1981 | 40 | 28 | 0.70 | 1.º | Raúl De La Cruz Chaparro, 25 en 46 |

## Arqueros 1967-1989 (la planilla los marca)

Las 20 mejores temporadas (15 partidos o más), sin jerarquía:

| Año | Arquero | Club | PJ | Lugar | Base |
|---|---|---|---|---|---|
| 1970 | Antonio Roma | Boca Juniors (campeón) | 41 | 1.º de 27 | 76 |
| 1987 | Hugo Orlando Gatti | Boca Juniors | 35 | 1.º de 25 | 75 |
| 1968 | Edgardo Norberto Andrada | Rosario Central | 37 | 1.º de 21 | 75 |
| 1974 | Carlos Angel Biasutto | Rosario Central | 42 | 1.º de 33 | 75 |
| 1974 | Rubén Omar Sanchez | Boca Juniors | 47 | 2.º de 33 | 74 |
| 1979 | Agustín Mario Cejas | Racing Club | 32 | 1.º de 22 | 73 |
| 1970 | Miguel Angel Santoro | Independiente | 40 | 2.º de 27 | 73 |
| 1967 | Edgardo Norberto Andrada | Rosario Central | 37 | 1.º de 24 | 73 |
| 1967 | Miguel Angel Santoro | Independiente | 38 | 2.º de 24 | 73 |
| 1988 | Ubaldo Matildo Fillol | Racing Club | 35 | 1.º de 22 | 73 |
| 1974 | Hugo Orlando Gatti | Gimnasia y Esg. (LP) | 34 | 3.º de 33 | 73 |
| 1967 | Antonio Roma | Boca Juniors | 32 | 3.º de 24 | 73 |
| 1968 | Raúl Ramón Navarro | Huracán | 37 | 2.º de 21 | 73 |
| 1969 | Agustín Mario Cejas | Racing Club | 39 | 1.º de 24 | 73 |
| 1986 | Carlos Alfredo Gay | Huracán | 36 | 1.º de 20 | 73 |
| 1969 | Miguel Angel Santoro | Independiente | 37 | 2.º de 24 | 73 |
| 1979 | Ubaldo Matildo Fillol | River Plate (campeón) | 37 | 2.º de 22 | 73 |
| 1968 | Agustín Mario Cejas | Racing Club | 33 | 3.º de 21 | 73 |
| 1987 | Carlos Héctor Bertero | Estudiantes (LP) | 36 | 2.º de 25 | 73 |
| 1976 | Héctor Rodolfo Baley | Huracán | 48 | 1.º de 39 | 72 |

### Ubaldo Matildo Fillol

Jerarquía: +8 (el usuario: 'Carrizo y Fillol son los dos mejores arqueros de la historia de la liga'; sus números lo dejan en 73 (1979 y 1988), a la par de Gatti, Roma, Andrada o Biasutto (75); con +8 llega a 81, como Carrizo).

| Año | Club | PJ | Lugar | Base | Jer. | Propuesta |
|---|---|---|---|---|---|---|
| 1970 | Quilmes | 20 | 21.º de 27 | 58 | +8 | **66** |
| 1972 | Racing Club | 40 | 10.º de 23 | 66 | +8 | **74** |
| 1973 | Racing Club | 21 | 19.º de 26 | 57 | +8 | **65** |
| 1974 | River Plate | 22 | 15.º de 33 | 62 | +8 | **70** |
| 1975 | River Plate (campeón) | 58 | 6.º de 32 | 70 | +8 | **78** |
| 1976 | River Plate | 39 | 6.º de 39 | 70 | +8 | **78** |
| 1977 | River Plate | 56 | 4.º de 30 | 68 | +8 | **76** |
| 1978 | River Plate | 19 | 26.º de 33 | 58 | +8 | **66** |
| 1979 | River Plate (campeón) | 37 | 2.º de 22 | 73 | +8 | **81** |
| 1980 | River Plate (campeón) | 47 | 3.º de 30 | 71 | +8 | **79** |
| 1981 | River Plate | 43 | 5.º de 25 | 70 | +8 | **78** |
| 1982 | River Plate | 23 | 19.º de 32 | 62 | +8 | **70** |
| 1983 | Argentinos Juniors | 31 | 10.º de 29 | 68 | +8 | **76** |
| 1987 | Racing Club | 13 | — | 57 | +8 | **65** |
| 1988 | Racing Club | 35 | 1.º de 22 | 73 | +8 | **81** |
| 1989 | Racing Club | 24 | 15.º de 23 | 63 | +8 | **71** |
| **Mejor** | | | | | | **81** |

## 1967-1989: los de campo (con la parte 3 de los anuarios)

El puesto de cada temporada, el que más ocupó en las formaciones de los
campeonatos ese año (sin la jerarquía, salvo que se diga).
Temporadas de jugadores de campo: 15398; sin puesto: 488 (nunca titular), 4 (arquero en la formación, sin la marca de la parte 2).

Las líneas de 1967-1989 en la escala de hoy (2026, 15 partidos o más):

| Línea | Jugadores | Promedio | Desvío | El mejor |
|---|---|---|---|---|
| defensores (laterales con los defensores) | 171 | 58.3 | 6.2 | 76 |
| medios | 100 | 57.0 | 7.0 | 80 |
| atacantes | 210 | 56.3 | 9.0 | 78 |

### El mejor de cada línea, año por año

| Año | Defensor | Medio | Atacante |
|---|---|---|---|
| 1967 | David Acevedo (Independiente, central) 68 | Raúl Armando Savoy (Independiente, volante) 69 | Roberto Aníbal Tarabini (Independiente, puntero) 76 |
| 1968 | Oscar Osvaldo Calics (San Lorenzo, central) 68 | Alberto Rios (Vélez Sarsfield, volante) 70 | Oscar Mas (River Plate, puntero) 73 |
| 1969 | Roberto Domingo Rogel (Boca Juniors, central) 69 | Carlos Manuel Rodriguez (River Plate, volante) 69 | Oscar Mas (River Plate, puntero) 77 |
| 1970 | Roberto Domingo Rogel (Boca Juniors, central) 69 | Angel Antonio Landucci (Rosario Central, volante central) 69 | Roberto Artemio Gramajo (Rosario Central, puntero) 76 |
| 1971 | Francisco Pedro Manuel Sa (Independiente, central) 68 | José Omar Pastoriza (Independiente, volante) 68 | Carlos Bianchi (Vélez Sarsfield, centrodelantero) 75 |
| 1972 | Ramón Armando Heredia (San Lorenzo, central) 69 | Roberto Mario Esposito (San Lorenzo, volante central) 67 | Oscar Mas (River Plate, puntero) 74 |
| 1973 | Daniel Buglione (Huracán, central) 68 | Miguel Angel Brindisi (Huracán, volante) 66 | Osvaldo Rubén Potente (Boca Juniors, enganche) 74 |
| 1974 | Daniel Pedro Killer (Rosario Central, central) 70 | Carlos Daniel Aimar (Rosario Central, volante) 70 | Mario Alberto Kempes (Rosario Central, puntero) 79 |
| 1975 | Héctor Oscar Artico (River Plate, central) 70 | Juan José Lopez (River Plate, volante) 68 | Norberto Osvaldo Alonso (River Plate, enganche) 76 |
| 1976 | Daniel Alberto Passarella (River Plate, central) 70 | Carlos Alberto Leone (Huracán, volante central) 70 | René Orlando Houseman (Huracán, puntero) 75 |
| 1977 | Enzo Héctor Trossero (Independiente, central) 69 | Omar Rubén Larrosa (Independiente, volante) 67 | Ricardo Daniel Bertoni (Independiente, puntero) 75 |
| 1978 | Carlos Alberto Santos Mazzoni (Unión, central) 68 | Héctor Osvaldo Pitarch (Unión, volante) 67 | Norberto Osvaldo Alonso (River Plate, enganche) 73 |
| 1979 | Daniel Alberto Passarella (River Plate, central) 72 | Juan José Lopez (River Plate, volante) 71 | Diego Armando Maradona (Argentinos Juniors, enganche) 74 |
| 1980 | Daniel Alberto Passarella (River Plate, central) 69 | Juan José Lopez (River Plate, volante) 67 | Diego Armando Maradona (Argentinos Juniors, enganche) 78 |
| 1981 | Juan Domingo Antonio Rocchia (Ferro Carril Oeste, central) 69 | Carlos Alberto Arregui (Ferro Carril Oeste, volante) 69 | Diego Armando Maradona (Boca Juniors, enganche) 78 |
| 1982 | Enzo Héctor Trossero (Independiente, central) 69 | Angel Antonio Landucci (Estudiantes (LP), volante central) 67 | Carlos Manuel Morete (Independiente, centrodelantero) 73 |
| 1983 | Osvaldo René Biain (San Lorenzo, central) 68 | Rubén Darío Insua (San Lorenzo, volante central) 67 | Victor Rogelio Ramos (Newell's Old Boys, puntero) 72 |
| 1984 | Jorge Mario Olguin (Argentinos Juniors, central) 68 | José Daniel Ponce (Estudiantes (LP), volante) 69 | Pedro Pablo Pasculli (Argentinos Juniors, centrodelantero) 74 |
| 1985 | — | — | Jorge Alberto Comas (Vélez Sarsfield, puntero) 68 |
| 1986 | Oscar Alfredo Ruggeri (River Plate, central) 72 | Héctor Adolfo Enrique (River Plate, volante) 70 | Enzo Francescoli (River Plate, centrodelantero) 80 |
| 1987 | Edgardo Bauza (Rosario Central, central) 69 | Gerardo Daniel Martino (Newell's Old Boys, volante central) 67 | Omar Arnaldo Palma (Rosario Central, enganche) 74 |
| 1988 | Jorge Remigio Pautasso (Newell's Old Boys, central) 70 | Gerardo Daniel Martino (Newell's Old Boys, volante central) 69 | Raúl Roque Alfaro (Newell's Old Boys, puntero) 74 |
| 1989 | Pedro Damián Monzon (Independiente, central) 69 | José María Bianco (Independiente, volante) 71 | Carlos Alejandro Alfaro Moreno (Independiente, puntero) 75 |

### Las 30 temporadas que más se despegaron de su año

| Año | Jugador | Puesto | Club | PJ | Goles | Lugar | Desvíos | Base |
|---|---|---|---|---|---|---|---|---|
| 1986 | Enzo Francescoli | centrodelantero | River Plate (campeón) | 32 | 25 | 1.º de 102 | +2.67 | 80 |
| 1974 | Mario Alberto Kempes | puntero | Rosario Central | 34 | 29 | 1.º de 153 | +2.58 | 79 |
| 1981 | Diego Armando Maradona | enganche | Boca Juniors (campeón) | 40 | 28 | 1.º de 125 | +2.46 | 78 |
| 1980 | Diego Armando Maradona | enganche | Argentinos Juniors | 45 | 43 | 1.º de 126 | +2.38 | 78 |
| 1986 | Claudio Alberto Morresi | enganche | River Plate (campeón) | 34 | 16 | 2.º de 102 | +2.35 | 77 |
| 1969 | Oscar Mas | puntero | River Plate | 43 | 24 | 1.º de 102 | +2.35 | 77 |
| 1986 | Oscar Alfredo Ruggeri | central | River Plate (campeón) | 35 | 1 | 1.º de 93 | +2.26 | 72 |
| 1975 | Norberto Osvaldo Alonso | enganche | River Plate (campeón) | 40 | 28 | 1.º de 169 | +2.21 | 76 |
| 1967 | Roberto Aníbal Tarabini | puntero | Independiente | 35 | 23 | 1.º de 80 | +2.20 | 76 |
| 1979 | Daniel Alberto Passarella | central | River Plate (campeón) | 38 | 9 | 1.º de 95 | +2.17 | 72 |
| 1970 | Roberto Artemio Gramajo | puntero | Rosario Central | 36 | 23 | 1.º de 125 | +2.16 | 76 |
| 1986 | Luis Antonio Amuchastegui | puntero | River Plate (campeón) | 35 | 10 | 3.º de 102 | +2.15 | 75 |
| 1971 | Carlos Bianchi | centrodelantero | Vélez Sarsfield | 46 | 42 | 1.º de 125 | +2.13 | 75 |
| 1989 | Carlos Alejandro Alfaro Moreno | puntero | Independiente (campeón) | 33 | 14 | 1.º de 125 | +2.11 | 75 |
| 1979 | José Daniel Van Tuyne | central | Rosario Central | 35 | 1 | 2.º de 95 | +2.10 | 71 |
| 1976 | René Orlando Houseman | puntero | Huracán | 37 | 14 | 1.º de 180 | +2.10 | 75 |
| 1975 | Héctor Horacio Scotta | puntero | San Lorenzo | 57 | 60 | 2.º de 169 | +2.09 | 75 |
| 1979 | Omar Roberto Jorge | central | Vélez Sarsfield | 39 | 4 | 3.º de 95 | +2.09 | 71 |
| 1979 | Oscar Feliciano Craiyacich | central | Rosario Central | 34 | 0 | 4.º de 95 | +2.08 | 71 |
| 1970 | Delio Onnis | centrodelantero | Gimnasia y Esg. (LP) | 35 | 28 | 2.º de 125 | +2.06 | 75 |
| 1977 | Ricardo Daniel Bertoni | puntero | Independiente (campeón) | 34 | 22 | 1.º de 162 | +2.05 | 75 |
| 1970 | Roberto Aníbal Tarabini | puntero | Independiente | 33 | 21 | 3.º de 125 | +2.05 | 75 |
| 1971 | Alfredo Domingo Obberti | centrodelantero | Newell's Old Boys | 48 | 39 | 2.º de 125 | +2.04 | 75 |
| 1987 | Omar Arnaldo Palma | enganche | Rosario Central (campeón) | 38 | 20 | 1.º de 118 | +2.03 | 74 |
| 1986 | Alejandro Alfredo Montenegro | lateral | River Plate (campeón) | 34 | 2 | 2.º de 93 | +2.03 | 71 |
| 1979 | Diego Armando Maradona | enganche | Argentinos Juniors | 26 | 26 | 1.º de 113 | +2.02 | 74 |
| 1979 | Juan José Lopez | volante | River Plate (campeón) | 41 | 10 | 1.º de 54 | +2.01 | 71 |
| 1984 | Pedro Pablo Pasculli | centrodelantero | Argentinos Juniors | 45 | 30 | 1.º de 121 | +2.00 | 74 |
| 1986 | José Luis Rodriguez | puntero | Deportivo Español | 35 | 14 | 4.º de 102 | +1.99 | 74 |
| 1972 | Oscar Mas | puntero | River Plate | 38 | 27 | 1.º de 115 | +1.99 | 74 |

### Leyendas de la base que jugaron en 1967-1989

Su OVR en tu liga de 2023 contra su mejor temporada por sus números
(15 partidos o más; si no tiene ninguna, la de más partidos), y la
serie de todas sus temporadas de 5 partidos o más.

| Leyenda | Puesto | OVR 2023 | Mejor temporada | Lugar | Base | Jer. | Propuesta | Entre los 3 mejores de su línea |
|---|---|---|---|---|---|---|---|---|
| Diego Armando Maradona | enganche | 86 | 1981 (Boca Juniors, campeón; 40 PJ, 28 goles) | 1.º de 125 | 78 | +10 | **88** | 4 |
| Daniel Alberto Passarella | central | 74 | 1979 (River Plate, campeón; 38 PJ, 9 goles) | 1.º de 95 | 72 | +8 | **80** | 4 |
| Ricardo Enrique Bochini | enganche | 73 | 1974 (Independiente; 36 PJ, 15 goles) | 10.º de 153 | 70 | +9 | **79** | 0 |
| Norberto Osvaldo Alonso | enganche | 71 | 1975 (River Plate, campeón; 40 PJ, 28 goles) | 1.º de 169 | 76 | +3 | **79** | 4 |
| Mario Alberto Kempes | centrodelantero | 70 | 1974 (Rosario Central; 34 PJ, 29 goles) | 1.º de 153 | 79 | +2 | **81** | 1 |
| Enzo Francescoli | enganche | 70 | 1986 (River Plate, campeón; 32 PJ, 25 goles) | 1.º de 102 | 80 | +2 | **82** | 1 |
| Roberto Alfredo Perfumo | central | 69 | 1975 (River Plate, campeón; 47 PJ, 1 goles) | 2.º de 144 | 69 | +6 | **75** | 1 |
| Ubaldo Matildo Fillol | arquero | 69 | 1988 (Racing Club; 35 PJ) | 1.º de 22 | 73 | +8 | **81** | 3 |
| Fernando Carlos Redondo | volante central | 69 | 1989 (Argentinos Juniors; 36 PJ, 0 goles) | 7.º de 62 | 66 | +3 | **69** | 0 |
| Miguel Angel Brindisi | volante | 68 | 1981 (Boca Juniors, campeón; 45 PJ, 19 goles) | 3.º de 125 | 71 | +3 | **74** | 2 |
| Oscar Alfredo Ruggeri | central | 68 | 1986 (River Plate, campeón; 35 PJ, 1 goles) | 1.º de 93 | 72 | +4 | **76** | 1 |
| Juan Ramón Veron | puntero | 67 | 1967 (Estudiantes (LP), campeón; 30 PJ, 13 goles) | 7.º de 80 | 69 | +3 | **72** | 0 |
| Jorge Luis Burruchaga | puntero | 67 | 1983 (Independiente, campeón; 55 PJ, 23 goles) | 5.º de 135 | 70 | +2 | **72** | 0 |
| José Luis Félix Chilavert | arquero | 67 | 1987 (San Lorenzo; 31 PJ) | 8.º de 25 | 67 | +0 | **67** | 0 |
| Hugo Orlando Gatti | arquero | 66 | 1987 (Boca Juniors; 35 PJ) | 1.º de 25 | 75 | +0 | **75** | 7 |
| Sergio Daniel Batista | volante central | 65 | 1984 (Argentinos Juniors; 46 PJ, 4 goles) | 4.º de 61 | 67 | +0 | **67** | 0 |
| Rubén Walter Paz | puntero | 64 | 1989 (Racing Club; 27 PJ, 7 goles) | 35.º de 125 | 62 | +0 | **62** | 0 |
| José Omar Pastoriza | volante | 63 | 1971 (Independiente, campeón; 46 PJ, 15 goles) | 1.º de 56 | 68 | +0 | **68** | 1 |
| Antonio Alzamendi | puntero | 63 | 1979 (Independiente; 29 PJ, 17 goles) | 6.º de 113 | 72 | +0 | **72** | 0 |
| Héctor Adolfo Enrique | volante | 63 | 1986 (River Plate, campeón; 33 PJ, 3 goles) | 1.º de 51 | 70 | +0 | **70** | 1 |
| Sergio Javier Goycochea | arquero | 63 | 1987 (River Plate; 19 PJ) | 20.º de 25 | 57 | +0 | **57** | 0 |
| Héctor Casimiro Yazalde | centrodelantero | 62 | 1970 (Independiente; 35 PJ, 23 goles) | 4.º de 125 | 73 | +0 | **73** | 0 |
| Héctor Horacio Scotta | puntero | 62 | 1975 (San Lorenzo; 57 PJ, 60 goles) | 2.º de 169 | 75 | +0 | **75** | 2 |
| Juan Ernesto Simon | central | 62 | 1989 (Boca Juniors; 35 PJ, 0 goles) | 3.º de 99 | 68 | +0 | **68** | 1 |
| Alberto Federico Acosta | centrodelantero | 62 | 1989 (San Lorenzo; 34 PJ, 15 goles) | 5.º de 125 | 72 | +0 | **72** | 0 |
| Luis Alberto Islas | arquero | 61 | 1984 (Estudiantes (LP); 41 PJ) | 11.º de 25 | 66 | +0 | **66** | 0 |
| Roberto Luis Trotta | lateral | 59 | 1989 (Estudiantes (LP); 33 PJ, 3 goles) | 16.º de 62 | 63 | +0 | **63** | 0 |
| Ramón Ismael Medina Bello | centrodelantero | 58 | 1989 (Racing Club; 33 PJ, 8 goles) | 24.º de 125 | 65 | +0 | **65** | 0 |
| Néstor Leonel Scotta | centrodelantero | 57 | 1974 (Racing Club; 32 PJ, 19 goles) | 19.º de 153 | 68 | +0 | **68** | 0 |
| Néstor Ariel Fabbri | central | 57 | 1987 (Racing Club; 30 PJ, 0 goles) | 24.º de 106 | 64 | +0 | **64** | 0 |
| Carlos Javier Mac Allister | lateral | 55 | 1989 (Argentinos Juniors; 20 PJ, 0 goles) | 79.º de 99 | 52 | +0 | **52** | 0 |
| Jorge Orosman Da Silva | centrodelantero | 54 | 1988 (River Plate; 32 PJ, 14 goles) | 12.º de 117 | 68 | +0 | **68** | 0 |
| Carlos Alberto Enrique | lateral | 52 | 1989 (River Plate; 32 PJ, 0 goles) | 25.º de 99 | 64 | +0 | **64** | 0 |
| Diego Luis Soñora | volante | 48 | 1989 (Boca Juniors; 9 PJ, 0 goles) | — | 39 | +0 | **39** | 0 |

Series (base + jerarquía de cada temporada; * menos de 15 partidos, que al cargarlas se suavizan con sus vecinas):

- **Diego Armando Maradona** (+10): 1976 48* · 1977 75 · 1978 82 · 1979 84 · 1980 88 · 1981 88
- **Daniel Alberto Passarella** (+8): 1974 67 · 1975 68 · 1976 78 · 1977 77 · 1978 64 · 1979 80 · 1980 77 · 1981 75 · 1989 69
- **Ricardo Enrique Bochini** (+9): 1972 44* · 1973 63 · 1974 79 · 1975 73 · 1976 61 · 1977 76 · 1978 76 · 1979 74 · 1980 71 · 1981 75 · 1982 69 · 1983 74 · 1984 70 · 1985 42* · 1986 77 · 1987 78 · 1988 71 · 1989 78
- **Norberto Osvaldo Alonso** (+3): 1971 57 · 1972 74 · 1973 65 · 1974 64 · 1975 79 · 1976 53* · 1977 55* · 1978 76 · 1979 72 · 1980 74 · 1981 68 · 1982 67 · 1983 71 · 1984 70 · 1985 52* · 1986 61
- **Mario Alberto Kempes** (+2): 1973 53* · 1974 81 · 1975 71 · 1976 68 · 1981 70
- **Enzo Francescoli** (+2): 1983 63 · 1984 69 · 1985 47* · 1986 82
- **Roberto Alfredo Perfumo** (+6): 1967 67 · 1968 72 · 1969 73 · 1970 67 · 1975 75 · 1976 73 · 1977 61 · 1978 50*
- **Ubaldo Matildo Fillol** (+8): 1970 66 · 1972 74 · 1973 65 · 1974 70 · 1975 78 · 1976 78 · 1977 76 · 1978 66 · 1979 81 · 1980 79 · 1981 78 · 1982 70 · 1983 76 · 1987 65* · 1988 81 · 1989 71
- **Fernando Carlos Redondo** (+3): 1988 47* · 1989 69
- **Miguel Angel Brindisi** (+3): 1968 40* · 1969 68 · 1970 58 · 1971 64 · 1972 69 · 1973 69 · 1974 64 · 1975 70 · 1976 66 · 1979 49* · 1980 66 · 1981 74 · 1982 69 · 1983 48*
- **Oscar Alfredo Ruggeri** (+4): 1980 58 · 1981 70 · 1982 70 · 1983 58 · 1984 62 · 1986 76 · 1987 57 · 1988 64
- **Juan Ramón Veron** (+3): 1967 72 · 1968 62 · 1969 66 · 1970 67 · 1971 60 · 1972 53 · 1975 71 · 1980 60
- **Jorge Luis Burruchaga** (+2): 1982 72 · 1983 72 · 1984 64 · 1985 42*
- **José Luis Félix Chilavert** (+0): 1985 22* · 1986 66 · 1987 67 · 1988 67
- **Hugo Orlando Gatti** (+0): 1967 67 · 1968 62 · 1969 63 · 1970 67 · 1971 68 · 1972 67 · 1973 69 · 1974 73 · 1975 71 · 1976 72 · 1977 62 · 1978 66 · 1979 57 · 1980 71 · 1981 55* · 1982 71 · 1983 72 · 1984 57 · 1986 66 · 1987 75 · 1988 64
- **Sergio Daniel Batista** (+0): 1981 49 · 1982 61 · 1983 64 · 1984 67 · 1986 56 · 1987 58 · 1988 64 · 1989 60
- **Rubén Walter Paz** (+0): 1988 62 · 1989 62
- **José Omar Pastoriza** (+0): 1967 62 · 1968 56 · 1969 65 · 1970 59 · 1971 68 · 1972 47*
- **Antonio Alzamendi** (+0): 1978 67 · 1979 72 · 1980 68 · 1981 70 · 1982 64 · 1987 59 · 1988 64
- **Héctor Adolfo Enrique** (+0): 1983 42 · 1984 58 · 1986 70 · 1988 38* · 1989 44*
- **Sergio Javier Goycochea** (+0): 1983 44* · 1985 12* · 1986 45* · 1987 57 · 1988 47
- **Héctor Casimiro Yazalde** (+0): 1967 56* · 1968 67 · 1969 73 · 1970 73 · 1977 46* · 1978 64 · 1979 64 · 1980 59 · 1981 57
- **Héctor Horacio Scotta** (+0): 1970 50 · 1971 71 · 1972 61 · 1973 65 · 1974 74 · 1975 75 · 1976 54 · 1980 39* · 1981 60 · 1982 45*
- **Juan Ernesto Simon** (+0): 1979 62 · 1980 65 · 1981 64 · 1982 65 · 1983 53 · 1989 68
- **Alberto Federico Acosta** (+0): 1987 60 · 1988 56 · 1989 72
- **Luis Alberto Islas** (+0): 1983 59 · 1984 66 · 1985 27* · 1986 61 · 1987 55 · 1988 63
- **Roberto Luis Trotta** (+0): 1987 37* · 1988 42 · 1989 63
- **Ramón Ismael Medina Bello** (+0): 1987 62 · 1988 64 · 1989 65
- **Néstor Leonel Scotta** (+0): 1969 62 · 1970 56 · 1972 49 · 1973 65 · 1974 68 · 1975 62 · 1976 49* · 1981 48 · 1983 63
- **Néstor Ariel Fabbri** (+0): 1987 64 · 1988 62 · 1989 53
- **Carlos Javier Mac Allister** (+0): 1989 52
- **Jorge Orosman Da Silva** (+0): 1988 68 · 1989 61
- **Carlos Alberto Enrique** (+0): 1982 52 · 1983 61 · 1984 48 · 1986 63 · 1987 55 · 1988 60 · 1989 64
- **Diego Luis Soñora** (+0): 1989 39*

