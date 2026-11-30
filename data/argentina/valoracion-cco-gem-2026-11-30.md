# Valoración de Central Córdoba y Gimnasia de Mendoza (v2.31 y v2.32)

Datos del usuario del 30/11/2026: plantel y Rendimiento (capturas), debut e
inferiores, reserva, lesiones, capitán, parientes, Sofascore y rasgos. Sin
comentario del equipo: el `contexto` se armó con esos datos y las tablas.

## Cómo

- Modelo general ajustado sin cada equipo (`revision-modelo-sin.py`): el OVR
  "esperado" de cada jugador según cómo está valorado el resto de la liga.
- Modelo de defensores, pares por minutos (`pares-minutos.mjs`) y Sofascore
  por puesto.
- Cada valor, con un par concreto de la escalera.
- Nivel de equipo:
  - CCO (27.º, 27 puntos, 23-47): once 57,8, entre RIE (57,4) y ATU (60,0).
  - GEM (17.º, 41 puntos, 32-39, playoffs del Clausura): once 59,8, entre
    UNI (59,7) y SAR (59,6).
  - Contra el modelo (con todos los equipos): CCO +0,2 y GEM +0,7, en la
    línea de los últimos cargados (ALD +0,6, ATU +0,7, SAR +1,1).

Mod. = OVR esperado por el modelo ajustado sin el equipo.

## Central Córdoba (v2.31)

### Arqueros

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 1 | Alan Aguerre | 61 | 59 | Titular (2659'), Sofascore 6,99, capitán habitual. Tu lista del Apertura: 61. Como Sanguinetti (VEL, 61), arriba de Ayala (SAR, 58). |
| 25 | Javier Vallejos | 37 | 34 | Suplente: 311' en 4 partidos. Como Meza (HUR, 37; 360'). |

### Centrales

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 2 | Alejandro Maciel | 63 | 62 | El mejor del equipo (Sofascore 7,09), titular en sus 29 partidos. Un punto debajo de Ferreira (ATU, 64; 7,19). Defensores: 63,5. |
| 6 | Facundo Mansilla | 58 | 57 | 1854', Sofascore 6,84. Como Pombo (ALD, 58). |
| 17 | Yuri Casermeiro | 49 | 47 | 857', 15 partidos (7 desde el banco). Entre Arturia (SAR, 48) y Ferrari (ATU, 50). |
| 42 | Juan Pablo Pignani | 47 | 46 | 747' en 10 partidos. Como Sigali (ALD, 47). |
| 21 | Felipe Aguilar | 44 | 45 | Llegó en julio: 2 partidos (por partido). Como N. Paz (BAN, 44). |
| 32 | Nicolás Garrido | 42 | 42 | Llegó en agosto: 302' en 4 partidos. Como Laurelli (ALD, 42). |
| 26 | Lucas Bernabéu | 30 | 30 | 6'. Entre Tovo (RIE, 29) y D. Herrera (SLO, 31). |

### Laterales

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 20 | Fernando Martínez | 56 | 55 | 2017', 3 goles y asistencias ("llegada"). Como Galván (ATU, 56). |
| 33 | Santiago Moyano | 55 | 56 | Titular en sus 27 partidos (lo sacaron 15 veces). Como Villa (ATU, 55). |
| 23 | Darío Cáceres | 52 | 52 | 1438' en el año (DYJ + CCO). Como R. González (ALD, 52). |
| 3 | Leonardo Marchi | 44 | 41 | 429' en 10 partidos. Como R. Lozano (ERC, 44). |
| 13 | José Gómez | 36 | 39 | 113', todos desde el banco. Arriba de Olmos (TAL, 34). |

### Mediocampistas

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 22 | Matías Vera | 61 | 61 | Jugó casi todo (2694'), Sofascore 6,88. Como S. Sosa (DYJ, 61; 2709', 6,83). |
| 18 | Lucas González | 56 | 56 | 1879' (1,3 M€). Como Amarfil (PLA, 56). |
| 5 | Tiago Cravero | 50 | 48 | 866' en 18 partidos. Entre C. Villalba (SAR, 49) y Abrego (SLO, 52). |
| 8 | Fernando Juárez | 48 | 45 | Titular en los 5 partidos que jugó antes de romperse el cruzado (febrero). Arriba de Compagnucci (ATU, 47). |
| 55 | Juan Cardozo | 46 | 44 | 520' en 10 partidos. Como Sotelo (NOB, 46). |
| 41 | Tiziano Ramírez (prospecto) | 36 | — | 18 años, 219'. Con menos de 300', la regla vieja: −1 por la reserva (31.ª). Como Rafaelli (INS, 39) menos la reserva. |

### Ofensivos

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 7 | Diego Barrera | 57 | 57 | 2320', 4 goles y asistencias. Como Nicola (ATU, 57). |
| 10 | Marco Iacobellis | 55 | 55 | 1545', 4 goles y asistencias. Como Sosa (ALD, 55). |
| 28 | Leonardo Sequeira | 53 | 54 | 1042' en el año (HUR + CCO), 5 goles y asistencias. Como Bogarín (BAR, 53). |
| 11 | Horacio Tijanovich | 51 | 52 | 1189', 3 asistencias. Como W. Núñez (NOB, 51). |
| 29 | Joaquín Flores | 35 | 35 | 146', todos desde el banco. Como Feler (VEL, 35). |
| — | Lautaro Amarelle (prospecto) | 29 | — | 19 años, sin minutos; −1 por la reserva. |

### Delanteros

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 27 | Michael Santos | 61 | 60 | Goleador (9 goles y 3 asistencias), Sofascore 6,83. Jugó en la Selección de Uruguay. Como Estigarribia (UNI, 61) y Cóccaro (NOB, 61). |
| 19 | Ezequiel Naya | 50 | 50 | 2 goles en 1064'. Como Lencina (PLA, 50). |
| 9 | Lucas Varaldo | 42 | 43 | 485' sin goles. Como A. Chávez (ALD, 42). |
| 47 | Martín Cuitiño | 41 | 40 | 1 gol en 171' desde julio. Debajo de Hernández (BAN, 43). |
| 37 | Alan Daian Laprida | 40 | 40 | 413' sin goles. Debajo de Varaldo. |

## Gimnasia de Mendoza (v2.32)

### Arqueros

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 23 | César Rigamonti | 63 | 61 | Titular (2790'), Sofascore 7,21, el mejor del equipo. Tu lista del Apertura le daba 55: +8 por la temporada. Como Mansilla (UNI, 63; 7,03), que también subió por su año. |
| 31 | Lautaro Petruchi | 36 | 36 | Suplente: 270'. Tu lista: 39. Como Durso (ATU, 36). |

### Centrales

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 4 | Ezequiel Muñoz | 62 | 60 | Titular en sus 29 partidos a los 36, Sofascore 6,98. Como Insaurralde (SAR, 62) y Galván (INS, 62). Defensores: 61. |
| 2 | Diego Mondino | 60 | 59 | 2019', capitán habitual. Como Giampaoli (GIM, 60); arriba de Suárez (SAR, 59). |
| 6 | Imanol González | 50 | 50 | Titular en sus 7 partidos (578'). Como Funes Mori (EST, 50). |
| 42 | Lautaro Carrera | 50 | 48 | 974' en 18 partidos. Como Ferrari (ATU, 50). |
| 16 | Germán Guiffrey | 47 | 49 | Llegó en julio (sin partidos en Tigre): 5 partidos, 1 gol. Como Sigali (ALD, 47). |
| 41 | Gerónimo Patritti | 31 | 33 | 11'. Como D. Herrera (SLO, 31). |

### Laterales

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 3 | Matías Recalde | 58 | 58 | 2070'. Como Román (DYJ, 58). |
| 32 | Luciano Paredes | 57 | 57 | 2122', 1 gol. Como Souto (DYJ, 57). |
| 24 | Franco Saavedra | 52 | 51 | Titular en sus 13 partidos hasta el cruzado (julio). Entre Infante (ATU, 51) y Cufré (ALD, 53). |
| 22 | Juan Franco Arrellaga | 49 | 48 | 651' en 12 partidos. Como E. López (ALD, 49). |
| 36 | Ismael Cortéz | 45 | 44 | 366' en 8 partidos. Debajo de Cabrera (SAR, 46). |

### Mediocampistas

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 21 | Fermín Antonini | 56 | 57 | 1954', 2 asistencias. Como Amarfil (PLA, 56). |
| 5 | Nahuel Barboza | 51 | 50 | 991', 15 veces desde el banco. Como Gino (ALD, 51). |
| 19 | Julián Ceballos | 50 | 49 | 771' en 14 partidos. Como Cravero (CCO, 50). |
| 28 | Tomás O'Connor | 48 | 48 | 569', 2 asistencias. Entre Giaccone (UNI, 47) y C. Villalba (SAR, 49). |
| 20 | Tomás Ortiz | 36 | 38 | 38' en 2 partidos. Apenas arriba de Di Biasi (GIM, 35; 56'). |
| 25 | Martín Úbeda (prospecto) | 35 | — | 53' en 5 partidos; la reserva (12.ª) no suma ni resta. Como Di Biasi (GIM, 35). |

### Ofensivos

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 26 | Facundo Lencioni | 66 | 68 | Jugó todo (2724'), 5 goles y 8 asistencias, Sofascore 7,13. A veces capitán. Como Molinas (DYJ, 66) y Salvio (LAN, 66). |
| 30 | Esteban Fernández | 59 | 59 | 1612', 5 goles y asistencias, Sofascore 6,94. Como Gallardo (INS, 59). |
| 8 | Matías Vargas | 57 | 55 | Llegó en agosto: 12 partidos, casi todos desde el banco. Con algo de peso por el talento probado (Selección en 2018, 3,5 M€). Como Vergara (RAC, 57). |
| 7 | Luciano Cingolani | 53 | 52 | 1173', 3 goles y asistencias. Como Bogarín (BAR, 53). |
| 17 | Ignacio Sabatini | 52 | 52 | 1143', 3 goles y asistencias. Un punto debajo de Cingolani (menos partidos). |
| 15 | Ulises Sánchez | 51 | 52 | 1001' sin goles ni asistencias (1,3 M€). Como W. Núñez (NOB, 51). |
| 27 | Blas Armoa | 46 | 47 | 393', 1 gol. Como Arismendi (SAR, 46). |
| 33 | Brian Andrada | 45 | 45 | 468' sin goles. Debajo de Sequeira (INR, 46). |
| 10 | Nicolás Romano | 34 | 36 | 22'. Como Á. Almada (RIE, 34). |

### Delanteros

| N.º | Jugador | OVR | Mod. | Por qué |
|---|---|---|---|---|
| 29 | Agustín Módica | 67 | 66 | Goleador (14 goles en 2109'), Sofascore 6,94, 5,5 M€, en la órbita de la Selección de Italia. Como Caicedo (HUR, 67; 14 goles); arriba de Marabel (SAR, 66). |
| 11 | Santiago Rodríguez | 51 | 51 | 730', 1 gol y 1 asistencia. Como Guerra (INS, 51). |
| 35 | Valentino Simoni | 49 | 47 | 725', 1 gol. Arriba de Fonseca (INS, 48). |

## Retroactivo

- **Nicolás Linares (ALD): 45 → 49.** Con Gimnasia suma 933' en el año
  (8 partidos en GEM y 5 en ALD), sin goles ni asistencias. Un punto debajo
  de Talpone (ERC, 50; 1133').
- Agustín Quiroga (ERC, 48): queda. Con Central Córdoba suma 1540' en el
  año; en ERC ya se lo había valorado por partido.

## Dudas para el usuario

- **Juan Franco (GEM):** lo cargué como "Juan Franco Arrellaga", como lo
  escribiste. ¿Es así?
- **Brian Andrada:** "hizo inferiores en Gimnasia". Como para La Plata usás
  "GELP", puse Gimnasia de Mendoza; con eso queda leal (debutó en 2018). ¿Es
  así?
- **Rigamonti:** 63 contra 55 en tu lista del Apertura. Lo subí por la
  temporada (Sofascore 7,21, el 7.º de los arqueros del archivo).
- **Esteban Fernández:** tiene "pulmón" y "sin aire", que se anulan en los
  ratings. ¿Va uno solo?
- **Lesiones estimadas:**
  - Juárez: 4 partidos. Se rompió el cruzado en febrero, ya pasaron más de 9
    meses y sigue con la cruz roja.
  - Saavedra: 15 partidos, hasta mediados de marzo, a mitad de los 6 a 9
    meses que diste.

## Decisión del usuario (30/11/2026, aplicada en la v2.32.1)

- Juan Franco Arrellaga: así queda ("Franco Arrellaga" es el apellido; el
  nombre, Juan José, queda como Juan).
- Brian Andrada: inferiores en GELP (College: Gimnasia y Esgrima La Plata;
  deja de ser leal).
- Acepta Rigamonti 63 y las lesiones estimadas de Juárez (4) y Saavedra (15).
- Esteban Fernández: sin "sin aire", queda "pulmón".

## Segunda revisión (v2.32.1, pedido del usuario)

Con los dos equipos ya en el archivo, y dos datos nuevos:

- El Sofascore de 8 jugadores más, de tus listas por puesto, todos debajo de
  6,90: L. González 6,79, F. Martínez 6,73, Moyano 6,67, Barrera 6,65
  (CCO); Mondino 6,85, Recalde 6,69, Antonini 6,66, Paredes 6,65 (GEM).
- Cuánto sumó el equipo por partido con cada uno en cancha, contra sin él.

Modelo con los 30 equipos: CCO +0,1 y GEM +0,6. Cambios (7):

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| CCO | Lucas González | 56 → 57 | Sofascore 6,79 (6.º del equipo), el de más valor (1,3 M€). Modelo 57. Como Ojeda (HUR, 57) y Barrios (PLA, 57). |
| CCO | Fernando Juárez | 48 → 46 | De sus 5 partidos, 2 fueron desde el banco: no era titular fijo antes de lesionarse. Modelo 45. Como Sotelo (NOB, 46). |
| CCO | Leonardo Marchi | 44 → 43 | 429', menos que R. Lozano (ERC, 44; 630'). CCO sumó menos con él. Modelo 41. |
| GEM | Facundo Lencioni | 66 → 67 | Jugó todo, 13 goles y asistencias, Sofascore 7,13. Modelo 68. Más números que Oroz (ARG, 67; 6,97, 6 goles y asistencias). |
| GEM | Germán Guiffrey | 47 → 48 | Desde julio, 1 gol, y GEM sumó bastante más con él (+0,19 puntos por partido). Modelo 48,5. |
| GEM | Franco Saavedra | 52 → 51 | GEM sumó menos con él (−0,11). Modelo 50. Como Infante (ATU, 51). |
| GEM | Valentino Simoni | 49 → 48 | 1 gol en 725'. Modelo 47. Como Fonseca (INS, 48; 1 gol en 611'). |

Sin cambios (miré y quedan):

- Cravero (50), Casermeiro (49) y Cardozo (46), de CCO, están arriba del
  modelo, pero CCO sumó más con ellos (+0,18, +0,14, +0,26).
- Barboza (51) y Franco Arrellaga (49), de GEM: lo mismo (+0,11, +0,15).
- Barrera (57): Sofascore 6,65, bajo para un ofensivo, pero queda como
  Nicola (ATU, 57; 6,49).
- Moyano (55) y Martínez (56): el Sofascore (6,67 y 6,73) confirma el orden.
