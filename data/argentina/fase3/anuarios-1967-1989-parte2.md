# Anuarios 1967-1989, parte 2 (02/12/2026)

Planilla del proyecto "Anuarios" del usuario:
`tablas-historicas/fuente/anuarios_1967_1989_parte2.xlsx` (huella sha256
`e43865ff980f026f…`). Responde al pedido
`tablas-historicas/pedido-anuarios-1967-1989.md`. La parte 3 (goles de cada
partido y formaciones) está anunciada en la hoja "Resumen".

## 1. Qué trae

| Hoja | Filas | Qué es |
|---|---|---|
| Torneos | 62 | Metropolitano, Nacional y Primera División, más Reclasificatorio, Promocional, Petit Torneo, clasificatorios y liguillas (estos últimos, según el anuario, no son campeonatos de Primera) |
| Todas | 1.117 | 125 tablas (por zona y fase), general, local y visitante |
| Partidos | 11.611 | 11.240 de liga y 371 de eliminación, finales y desempates; con público (salvo 1973) y penales (1988/89) |
| Goleadores | 1.884 | Por torneo, con goles de penal |
| Jugadores | 25.862 | Jugador, club y torneo: PJ, titular, entró, goles, de penal, expulsiones; 5.879 jugadores distintos |
| Clubes | 101 | Nombre, nombre completo, ciudad, provincia y temporadas |
| Ascensos y descensos | 78 | Con el cómo y la página |

Además: notas del anuario, los controles del proyecto y un resumen con los
criterios.

## 2. Control propio

Con `tools/argentina/anuarios-verificar.py`, sin mirar los controles del
proyecto:

- **Tablas:** G + E + P = PJ en las 1.117 filas.
  - Local + visitante = general en todas menos 2: Newell's y Central en
    1988/89, por el 0-1 a los dos que la tabla no reparte.
  - Ganados = perdidos y GF = GC en cada fase, salvo 3 fases: 1979 (ronda
    del descenso), 1982 (Nacional) y 1988/89.
  - Todo eso son errores del anuario que el proyecto ya había explicado.
- **Partidos contra tablas:** cierran 119 de las 125 tablas, contando el
  resultado oficial (dado por ganado, perdido por ambos) y los interzonales
  en la tabla de cada zona.
  - Las 6 que no cierran: los 5 errores del anuario que explicó el proyecto
    (1972 Nacional A y B, 1979 descenso, 1982 Nacional B, 1988/89).
  - Más la clasificación a la Libertadores de 1974, que no es un
    campeonato: sus partidos son desempates.
- **Jugadores:** sus goles dan los del club en 1.082 de 1.088 club-torneo.
  - Las 6 diferencias son de 1 a 4 goles: goles en contra, que la hoja no
    trae, y errores del anuario que el proyecto anotó.
  - PJ ≠ titular + entró en 264 filas: el anuario imprime un PJ distinto de
    las formaciones; el proyecto lo marca.
- **Goleadores:** coinciden con la hoja Jugadores. Las 44 diferencias son de
  forma: el club escrito "A / B" o el torneo "A y B" en lugar de "A + B".
  También Hernández 1984, error del anuario explicado por el proyecto.
- **Nombres:** un solo jugador escrito de dos formas (ZEZINHO, con y sin
  coma).

## 3. Los clubes en el archivo

- **72 de los 101 están entre los 169 equipos del archivo.** Se sumaron a
  `clubes-anuarios.json`. Deportivo Italiano es el Sportivo Italiano (ITA).
- **29 no están:** todos del interior, de los Nacionales ("fueraDelArchivo"
  en `clubes-anuarios.json`). Van en 718 de los 11.041 partidos de los
  campeonatos. El que más temporadas tiene es San Lorenzo de Mar del Plata,
  con 10.

## 4. Campeones de 1967-1985

El recuento de puntos que estaba pendiente:
`tablas-historicas/recuento-1967-1985.md` (con
`tools/argentina/anuarios-recuento.py`).
- Por año calendario, todos los partidos de los campeonatos de Primera.
- 2 puntos por victoria, con el resultado oficial y los descuentos de las
  tablas.
- La temporada 1985/86 va a 1986, como en `campeones.json`; 1985 tiene solo
  el Nacional.

En cinco años, el que más puntos sumó no fue campeón de ninguno de los dos
torneos: River 1969, Rosario Central 1974, Huracán 1976, Unión 1978 y Ferro
1981.

## 5. Leyendas en la hoja Jugadores

Nombre y apellido como en el archivo, con edad posible (15 a 45 años en la
temporada):

```
UNA PERSONA (33):
   José Pastoriza (1942, leyenda): 159 PJ (157 de titular), 29 goles, temporadas 1967-1972 (6), Independiente
   Roberto Perfumo (1942, leyenda): 239 PJ (239 de titular), 14 goles, temporadas 1967-1978 (8), Racing Club, River Plate
   Hugo Orlando Gatti (1945, leyenda): 699 PJ (698 de titular), 0 goles, temporadas 1967-1989 (22), River Plate, Gimnasia y Esg. (LP), Unión, Boca Juniors
   Juan Ramón Verón (1945, leyenda): 244 PJ (236 de titular), 68 goles, temporadas 1967-1981 (9), Estudiantes (LP)
   Héctor Yazalde (1946, leyenda): 233 PJ (225 de titular), 125 goles, temporadas 1967-1982 (10), Independiente, Newell's Old Boys, Huracán
   Néstor Scotta (1948, leyenda): 282 PJ (258 de titular), 104 goles, temporadas 1968-1983 (10), Unión, River Plate, Racing Club, Platense, Temperley
   Miguel Ángel Brindisi (1950, leyenda): 439 PJ (434 de titular), 190 goles, temporadas 1967-1983 (15), Huracán, Boca Juniors, Unión
   Ubaldo Fillol (1951, leyenda): 548 PJ (547 de titular), 0 goles, temporadas 1969-1989 (17), Quilmes, Racing Club, River Plate, Argentinos Juniors
   Héctor Scotta (1951, leyenda): 268 PJ (250 de titular), 151 goles, temporadas 1970-1982 (10), Unión, San Lorenzo, Ferro Carril Oeste, Boca Juniors
   Norberto Alonso (1953, leyenda): 447 PJ (417 de titular), 169 goles, temporadas 1971-1987 (16), River Plate, Vélez Sarsfield
   Ricardo Bochini (1954, leyenda): 590 PJ (579 de titular), 97 goles, temporadas 1972-1989 (17), Independiente
   Daniel Alberto Passarella (1954, leyenda): 298 PJ (284 de titular), 99 goles, temporadas 1974-1989 (9), River Plate
   Mario Alberto Kempes (1955, leyenda): 147 PJ (147 de titular), 111 goles, temporadas 1973-1981 (5), Instituto (Córdoba), Rosario Central, River Plate
   Antonio Alzamendi (1957, leyenda): 261 PJ (258 de titular), 105 goles, temporadas 1978-1988 (8), Independiente, River Plate
   Diego Maradona (1960, leyenda): 206 PJ (201 de titular), 143 goles, temporadas 1976-1981 (6), Argentinos Juniors, Boca Juniors
   Rubén Paz (1960, leyenda): 53 PJ (48 de titular), 17 goles, temporadas 1988-1989 (2), Racing Club
   Juan Simón (1960, leyenda): 235 PJ (235 de titular), 1 goles, temporadas 1977-1989 (7), Newell's Old Boys, Boca Juniors
   Jorge Da Silva (1962, leyenda): 58 PJ (56 de titular), 23 goles, temporadas 1988-1989 (2), River Plate
   Enzo Francescoli (1962, leyenda): 114 PJ (112 de titular), 68 goles, temporadas 1983-1986 (3), River Plate
   Oscar Ruggeri (1962, leyenda): 237 PJ (235 de titular), 16 goles, temporadas 1980-1988 (8), Boca Juniors, River Plate
   Sergio Batista (1963, leyenda): 286 PJ (286 de titular), 26 goles, temporadas 1981-1989 (8), Argentinos Juniors, River Plate
   Jorge Burruchaga (1963, leyenda): 146 PJ (144 de titular), 53 goles, temporadas 1982-1986 (4), Independiente
   Héctor Enrique (1963, leyenda): 117 PJ (95 de titular), 6 goles, temporadas 1983-1989 (6), River Plate
   Sergio Goycochea (1963, leyenda): 59 PJ (56 de titular), 0 goles, temporadas 1983-1988 (4), River Plate
   Carlos Enrique (1964, leyenda): 196 PJ (189 de titular), 2 goles, temporadas 1982-1989 (7), Independiente, River Plate
   José Luis Félix Chilavert (1966, leyenda): 122 PJ (122 de titular), 0 goles, temporadas 1986-1988 (3), San Lorenzo
   Luis Islas (1966, leyenda): 158 PJ (158 de titular), 0 goles, temporadas 1983-1988 (5), Estudiantes (LP), Independiente
   Diego Soñora (1967, leyenda): 18 PJ (12 de titular), 0 goles, temporadas 1989-1989 (1), Boca Juniors
   Rubén Da Silva (1969, leyenda): 1 PJ (0 de titular), 0 goles, temporadas 1989-1989 (1), River Plate
   Néstor Fabbri (1969, leyenda): 82 PJ (82 de titular), 3 goles, temporadas 1987-1989 (3), Racing Club
   Ramón Ismael Medina Bello (1969, leyenda): 110 PJ (93 de titular), 26 goles, temporadas 1987-1989 (3), Racing Club, River Plate
   Roberto Trotta (1969, leyenda): 61 PJ (49 de titular), 3 goles, temporadas 1987-1989 (3), Estudiantes (LP)
   Fernando Redondo (1970, leyenda): 61 PJ (55 de titular), 0 goles, temporadas 1986-1989 (3), Argentinos Juniors

AMBIGUOS (2):
   Alberto Acosta (1968, leyenda): 113 PJ (101 de titular), 34 goles, temporadas 1986-1989 (4), River Plate, Unión, San Lorenzo | VARIOS: ['ACOSTA, Alberto Federico', 'ACOSTA, Luis Alberto']
   Carlos Mac Allister (1969, leyenda): 56 PJ (42 de titular), 3 goles, temporadas 1987-1989 (3), Argentinos Juniors, Estudiantes (LP) | VARIOS: ['MAC ALLISTER, Carlos Javier', 'MAC ALLISTER, Carlos Patricio']

SIN FILAS EN 1967-1989 (39): Óscar Córdoba, Jorge Bermúdez, Roberto Abbondanzieri, Rolando Schiavi, Martín Palermo, Julio Cruz, Pablo Galdames, Hugo Ibarra, Marcelo Salas, Juan Sebastián Verón, Walter Samuel, Rodrigo Braña, Leandro Desábato, Claudio Morel Rodríguez, Diego Milito, Sebastián Torrico, Gabriel Milito, Santiago Silva, Nicolás Burdisso, Agustín Orión, Juan Román Riquelme, Maxi Rodríguez, Javier Saviola, Rodrigo Palacio, Carlos Tévez, Juan Manuel Martínez, Ignacio Scocco, Fernando Gago, Santiago García, Mariano Andujar, Rafael Pérez, Sergio Romero, Cristian Lema, Mauro Boselli, Carlos Sánchez, Gustavo Bou, Luciano Aued, Luis Miguel Rodríguez, Lautaro Acosta
```

## 6. Decisiones del usuario (pendientes)

1. **Campeón de cada año de 1967 a 1985:**
   - el campeón de los dos torneos con más puntos en el año;
   - o el que más puntos sumó, aunque no haya salido campeón;
   - o el recuento del usuario.
2. **Los 29 clubes que no están:** sumarlos como equipos históricos
   inactivos (hacen falta colores y escudo), o dejarlos fuera.
3. **Qué cuenta en la fila de temporada:** propuesta, solo los campeonatos
   (Metropolitano, Nacional y Primera División). Sin el Reclasificatorio, el
   Promocional, el Petit Torneo, los clasificatorios ni las liguillas.
4. **Jugadores:**
   - las carreras de las leyendas ahora, o esperar la parte 3, que trae los
     minutos de las formaciones;
   - si se suman los otros 5.800 jugadores de los anuarios como retirados
     (hay que inventarles nacimiento, puesto y OVR).
   - Dos dudas de nombre: Alberto Acosta ("Alberto Federico" o "Luis
     Alberto") y Carlos Mac Allister ("Carlos Javier" o "Carlos Patricio").
5. **1988/89:** 3 puntos por victoria y penales en los empates. El juego
   puede mostrar los 3 puntos de esa temporada, no el punto de los penales.
