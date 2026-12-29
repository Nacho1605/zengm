# Revisión general de OVR (29/12/2026)

El usuario: "Ahora hacé una revisión extensiva general de OVR. Te doy total
libertad creativa para cambiar lo que consideres necesario."

Resultado: borrador v.3.11.5.1 y, con las propuestas aceptadas, la
**v3.11.6** (88 OVR: estos 69 y las 19 propuestas de abajo). **69 cambios en 27 equipos**: 49 por los números, 19 escalones de
un punto y Devecchi. De tus valores solo se tocó el de Devecchi, para que
San Lorenzo tenga arquero en el once (si preferís 53, vuelve); los demás van
aparte, como propuestas (19). Los históricos, los juveniles, los prospectos
y los libres de tu planilla quedan como estaban.

## Cómo se miró

- Los 933 jugadores con números de 2026: los 870 de los 30 planteles y 63 de
  Aldosivi y Estudiantes de Río Cuarto (libres desde la v3.10.0).
- Dos miradas por jugador:
  1. **Modelo**: lo que esperan sus números, con toda la liga a la vez
     (minutos, titularidades, goles y asistencias, puntos de su equipo,
     Sofascore, valor, edad, la tabla; desde hoy también si jugó en la
     Primera Nacional, para GOD y MAD: `revision-datos.py` y
     `revision-modelo.py`). Error típico: 2,6 puntos en los de campo, 4,4 en
     los arqueros.
  2. **Pares**: los 10 jugadores de su línea con la temporada más parecida
     (minutos, titularidades, goles y asistencias, Sofascore, valor, edad);
     la mediana de sus OVR (`revision-pares.py`, nuevo).
- Se cambió solo cuando las dos miradas apuntan al mismo lado y el contexto
  no lo explica (capitanía, ídolo, copa, Sofascore de 6,90 o más, el
  comentario del equipo). Cuánto: la mitad de la distancia, como mucho 3
  (Arboleda). Antes de cada cambio se buscó en TRASPASO si era una decisión
  tuya: Salvio (66, v2.15.2) salió de la lista por eso.
- **Escalones**: con la escala abierta (01/12) quedaron pocos jugadores en
  50, 51, 57, 58 y 64 (los .5 se partieron en dos). 19 cambios de un punto,
  solo a jugadores que las dos miradas ya ponían de ese lado.
- Sin simulaciones. Comprobado con la validación del esquema, la auditoría,
  la comparación con la v3.11.5 y el once que arma la máquina (abajo).

En las tablas: minutos de la Liga 2026 (con el otro club si jugó en dos),
titularidades, goles y asistencias; "modelo" y "pares", las dos miradas;
"par", un jugador de la escalera con el OVR nuevo o el más cercano.

## Cambios (69)

### Arqueros

| Equipo | Jugador | OVR | Por qué |
|---|---|---|---|
| SLO | José Devecchi | 53 → 56 | Capitán, 1287' (14 de titular). Con 53 la máquina deja a San Lorenzo sin arquero en el once (antes de cada partido ordena por valor y no sabe qué es un arquero); con 56 entra. Tu valor aceptado en la v2.15.3 era 60 en la escala de entonces (59 hoy); la revisión de la v2.22.2 lo bajó a 55 (53 hoy). Par: Thyago Ayala (SAR) 56, titular de medio año. |

### Centrales

| Equipo | Jugador | OVR | Por qué |
|---|---|---|---|
| BAN | Santiago Daniele | 53 → 51 | 1560' (16 de titular), 1 g y 1 as. Modelo 50, pares 48; par: Santiago Moya (ALD) 49. |
| RAC | Marco Di Césare | 60 → 58 | 1629' (18 de titular), 2 g y 0 as. Modelo 56, pares 56; par: Máximo Palazzo (HUR) 58. |
| SLO | Guzmán Corujo | 52 → 50 | 966' (11 de titular), 2 g y 0 as. Modelo 49, pares 49; par: Bruno Cabrera (NOB) 50. |
| INS | Agustín Massaccesi | 49 → 47 | 776' (7 de titular), 0 g y 0 as. Modelo 47, pares 44; par: Samuel Lucero (DYJ) 45. |
| PLA | Eugenio Raggio | 52 → 50 | 925' (10 de titular), 0 g y 0 as. Modelo 49, pares 48; par: Bruno Cabrera (NOB) 50. |
| BOC | Ayrton Costa | 65 → 64 | 2441' (27 de titular), 0 g y 0 as. Modelo 64, pares 60; par: Leonard Costa (INR) 62. |
| GIM | Renzo Giampaoli | 59 → 58 | 1783' (18 de titular), 1 g y 0 as. Modelo 58, pares 54; par: Alejo Osella (INR) 59. |
| NOB | Bruno Cabrera | 49 → 50 | 1169' (12 de titular), 1 g y 0 as. Modelo 52, pares 52; par: Eugenio Raggio (PLA) 50. |
| CCO | Nicolás Garrido | 39 → 40 | 302' (3 de titular), 0 g y 0 as. Medio año. Modelo 40, pares 45; par: Federico Laurelli (ALD) 39. |
| SLO | Alejo Córdoba | 41 → 43 | 630' (7 de titular), 0 g y 0 as. Modelo 43, pares 46; par: Álvaro Ocampo (BEL) 44. |
| BAN | Nehuén Paz | 41 → 43 | 409' (4 de titular), 0 g y 0 as. Jugó también en HUR. Modelo 43, pares 46; par: Juan Gabriel Rodríguez (ATU) 41. |
| RIE | Ignacio Gariglio | 44 → 46 | 619' (7 de titular), 0 g y 0 as. Medio año. Modelo 48, pares 48; par: Gianluca Ferrari (ATU) 47. |
| SLO | Danilo Arboleda | 60 → 63 | 2725' (31 de titular), 0 g y 2 as. Sofascore 7,03. Jugó también en BAN. Modelo 63, pares 64; par: Ignacio Vázquez (PLA) 63. |
| ERC | Agustín Quiroga | 45 → 47 | 1540' (17 de titular), 0 g y 0 as. Jugó también en CCO. Modelo 48, pares 48; par: Juan Antonini (ERC) 47. |
| TAL | Valentín Fascendini | 52 → 51 | 1076' (12 de titular), 1 g y 0 as. Jugó también en UNI. Modelo 51, pares 50; par: Eugenio Raggio (PLA) 50. |
| BAR | Gastón Campi | 52 → 51 | 953' (10 de titular), 0 g y 1 as. Modelo 50, pares 52; par: Federico Ricca (BEL) 52. |
| RIE | Facundo Miño | 59 → 58 | 2664' (30 de titular), 0 g y 1 as. Sofascore 6,64. Modelo 58, pares 56; par: Nicolás Meriano (BAN) 58. |
| GIM | Enzo Martínez | 63 → 64 | 2935' (33 de titular), 2 g y 0 as. Sofascore 7,03. Modelo 66, pares 65; par: Damián Fernández (DYJ) 63. |

### Laterales

| Equipo | Jugador | OVR | Por qué |
|---|---|---|---|
| HUR | Ignacio Campo | 50 → 48 | 984' (11 de titular), 1 g y 1 as. Modelo 47, pares 46; par: Franco Saavedra (GEM) 48. |
| PLA | Agustín Lagos | 57 → 55 | 1889' (20 de titular), 1 g y 1 as. Modelo 53, pares 54; par: Luciano Paredes (GEM) 55. |
| IND | Santiago Arias | 60 → 58 | 1942' (20 de titular), 0 g y 2 as. Sofascore 6,77. Modelo 59, pares 54; par: Matías Recalde (GEM) 56. |
| BEL | Adrián Spörle | 59 → 58 | 2363' (26 de titular), 0 g y 0 as. Sofascore 6,72. Modelo 58, pares 55; par: Matías Recalde (GEM) 56. |
| NOB | Franco Escobar | 49 → 50 | 598' (7 de titular), 0 g y 0 as. Medio año. Modelo 51, pares 53; par: Juan Infante (ATU) 48. |
| BOC | Malcom Braida | 51 → 53 | 1044' (11 de titular), 0 g y 0 as. Modelo 54, pares 54; par: Ayrton Portillo (DYJ) 54. |
| RAC | Juan Barinaga | 48 → 50 | 849' (10 de titular), 0 g y 0 as. Jugó también en BOC. Modelo 50, pares 53; par: Federico Vera (HUR) 48. |
| RIV | Giovanni González | 49 → 51 | 442' (4 de titular), 0 g y 0 as. Medio año. Modelo 53, pares 53; par: Alex Vigo (INR) 51. |
| BAR | Damián Martínez | 52 → 51 | 1223' (17 de titular), 2 g y 0 as. Modelo 50, pares 51; par: Ezequiel Bonifacio (INR) 53. |
| DYJ | Fernando Román | 56 → 57 | 1807' (20 de titular), 1 g y 1 as. Sofascore 6,9. Jugó también en ALD. Modelo 56, pares 58; par: Lucas Souto (DYJ) 55. |
| PLA | Juan Ignacio Saborido | 59 → 58 | 2397' (27 de titular), 0 g y 1 as. Sofascore 6,6. Modelo 58, pares 56; par: Valentín Moreno (TIG) 58. |

### Mediocampistas

| Equipo | Jugador | OVR | Por qué |
|---|---|---|---|
| GIM | Mateo Seoane | 59 → 57 | 1543' (18 de titular), 1 g y 0 as. Modelo 54, pares 54; par: Leonel Bucca (INR) 56. |
| HUR | Rodrigo Fernández Cedrés | 59 → 58 | 1468' (15 de titular), 0 g y 0 as. Sofascore 6,9. Jugó también en IND. Modelo 55, pares 54; par: Gabriel Neves (EST) 57. |
| UNI | Lucas Menossi | 54 → 52 | 1097' (11 de titular), 4 g y 2 as. Modelo 50, pares 50; par: Matías Kranevitter (RAC) 52. |
| UNI | Joaquín Mosqueira | 52 → 51 | 881' (12 de titular), 1 g y 2 as. Jugó también en TIG. Modelo 49, pares 49; par: Santiago González (TIG) 52. |
| BAN | Santiago Esquivel | 52 → 51 | 1449' (18 de titular), 0 g y 1 as. Modelo 49, pares 50; par: Lautaro Villegas (BAN) 50. |
| EST | Gabriel Neves | 56 → 57 | 1416' (16 de titular), 0 g y 0 as. Sofascore 7,02. Modelo 56, pares 60; par: Juan Sforza (TAL) 57. |
| RAC | Alan Forneris | 40 → 42 | 424' (5 de titular), 0 g y 1 as. Modelo 43, pares 44; par: David Sotelo (NOB) 43. |
| SAR | Elián Giménez | 43 → 45 | 480' (6 de titular), 0 g y 0 as. Medio año. Modelo 47, pares 48; par: Felipe Bussio (PLA) 44. |
| BOC | Williams Alarcón | 47 → 50 | 721' (10 de titular), 0 g y 1 as. Modelo 52, pares 54; par: Federico Navarro (ROS) 52. |
| RIV | Fausto Vera | 63 → 64 | 2485' (30 de titular), 1 g y 0 as. Sofascore 6,95. Modelo 64, pares 66; par: Ignacio Miramón (GIM) 66. |
| IND | Iván Marcone | 63 → 64 | 2892' (33 de titular), 1 g y 0 as. Sofascore 7,04. Modelo 65, pares 64; par: Rodrigo Aliendro (VEL) 64. |
| EST | Alexis Castro | 66 → 65 | 2415' (28 de titular), 8 g y 2 as. Sofascore 6,9. Modelo 63, pares 62; par: Gustavo Abregú (INS) 64. |

### Ofensivos

| Equipo | Jugador | OVR | Por qué |
|---|---|---|---|
| IND | Lautaro Millán | 59 → 57 | 1201' (12 de titular), 3 g y 1 as. Modelo 54, pares 54; par: Ramiro Hernandes (BEL) 56. |
| IND | Luciano Cabral | 52 → 50 | 503' (5 de titular), 2 g y 0 as. Modelo 50, pares 46; par: Rodrigo Bogarín (BAR) 50. |
| VEL | Matías Pellegrini | 66 → 65 | 2035' (24 de titular), 5 g y 7 as. Sofascore 6,88. Modelo 64, pares 62; par: Juan Manuel Gutiérrez (DYJ) 65. |
| SAR | Gastón González | 44 → 46 | 460' (2 de titular), 1 g y 1 as. Modelo 48, pares 46; par: Diego Valoyes (TAL) 46. |
| INR | Matías Reali | 54 → 56 | 1288' (13 de titular), 2 g y 3 as. Jugó también en SLO. Modelo 57, pares 57; par: Gonzalo Maroni (BAR) 56. |
| INR | Diego Crego | 44 → 46 | 450' (4 de titular), 1 g y 0 as. Modelo 46, pares 48; par: Gabriel Florentín (ARG) 46. |
| SAR | Jhon Rentería | 45 → 47 | 658' (7 de titular), 1 g y 2 as. Modelo 48, pares 49; par: Gastón González (SAR) 46. |
| NOB | Walter Núñez | 48 → 50 | 1087' (13 de titular), 2 g y 1 as. Modelo 51, pares 54; par: Agustín Hausch (DYJ) 52. |
| BOC | Carlos Palacios | 46 → 48 | 393' (3 de titular), 0 g y 2 as. Modelo 52, pares 52; par: Miguel Monsalve (EST) 47. |
| ERC | Tomás González | 48 → 50 | 2346' (28 de titular), 0 g y 0 as. Sofascore 6,53. Modelo 53, pares 52; par: Blas Agustín Palavecino (ALD) 48. |
| LAN | Franco Watson | 52 → 51 | 1014' (14 de titular), 1 g y 0 as. Modelo 50, pares 51; par: Agustín Hausch (DYJ) 52. |
| BAN | Lautaro Gómez | 59 → 58 | 1728' (20 de titular), 6 g y 2 as. Sofascore 6,87. Modelo 56, pares 55; par: Esteban Fernández (GEM) 58. |
| BAR | Iván Tapia | 63 → 64 | 3223' (42 de titular), 3 g y 5 as. Sofascore 6,82. Modelo 67, pares 62; par: Juan Manuel Gutiérrez (DYJ) 65. |

### Delanteros

| Equipo | Jugador | OVR | Por qué |
|---|---|---|---|
| ARG | Gastón Verón | 62 → 60 | 1171' (15 de titular), 5 g y 2 as. Modelo 57, pares 56; par: Adam Bareiro (BOC) 58. |
| TAL | Agustín Álvarez | 60 → 58 | 668' (9 de titular), 4 g y 1 as. Medio año. Modelo 58, pares 56; par: Jerónimo Dómina (TIG) 55. |
| SLO | Rodrigo Auzmendi | 65 → 64 | 2557' (28 de titular), 9 g y 2 as. Sofascore 6,72. Jugó también en BAN. Modelo 63, pares 63; par: Alexis Cuello (SLO) 65. |
| BAR | Gonzalo Morales | 49 → 50 | 933' (12 de titular), 3 g y 0 as. Modelo 50, pares 52; par: Tomás Nasif (PLA) 51. |
| PLA | Gonzalo Lencina | 47 → 49 | 1320' (14 de titular), 2 g y 0 as. Modelo 50, pares 50; par: Santiago Rodríguez (GEM) 48. |
| BAN | Adrián Balboa | 51 → 53 | 870' (10 de titular), 2 g y 1 as. Medio año. Modelo 55, pares 58; par: Bruno Sepúlveda (PLA) 55. |
| BAR | Jhonatan Candia | 46 → 47 | 1427' (16 de titular), 1 g y 0 as. Modelo 52, pares 52; par: Gonzalo Lencina (PLA) 49. |
| BAR | Facundo Bruera | 54 → 55 | 1988' (22 de titular), 3 g y 1 as. Jugó también en SLO. Modelo 58, pares 60; par: Iván Morales (IND) 52. |
| ATU | Ramiro Ruiz Rodríguez | 52 → 51 | 1014' (9 de titular), 3 g y 3 as. Modelo 50, pares 50; par: Alexander Machado (BAN) 51. |
| BAN | Alexander Machado | 52 → 51 | 813' (9 de titular), 3 g y 0 as. Medio año. Modelo 52, pares 49; par: Ramiro Ruiz Rodríguez (ATU) 51. |
| PLA | Tomás Nasif | 52 → 51 | 773' (8 de titular), 3 g y 1 as. Modelo 49, pares 52; par: Ramiro Ruiz Rodríguez (ATU) 51. |
| ROS | Tomás Badaloni | 49 → 50 | 300' (3 de titular), 0 g y 1 as. Medio año. Modelo 52, pares 56; par: Milton Giménez (BOC) 52. |
| RAC | Lautaro Díaz | 49 → 50 | 884' (10 de titular), 0 g y 0 as. Medio año. Modelo 53, pares 52; par: Gonzalo Lencina (PLA) 49. |
| GIM | Agustín Auzmendi | 63 → 64 | 2256' (24 de titular), 8 g y 4 as. Sofascore 6,83. Modelo 64, pares 66; par: Marcelo Torres (GIM) 65. |

## Escalones (jugadores por valor, los 870 de los 30 planteles)

| OVR | 48 | 49 | 50 | 51 | 52 | 53 | 54 | 55 | 56 | 57 | 58 | 59 | 60 | 61 | 62 | 63 | 64 | 65 | 66 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v3.11.5 | 25 | 24 | 11 | 12 | 32 | 33 | 29 | 32 | 32 | 12 | 16 | 28 | 29 | 30 | 28 | 28 | 10 | 16 | 25 |
| borrador | 25 | 18 | 21 | 21 | 21 | 33 | 26 | 34 | 32 | 15 | 25 | 20 | 26 | 30 | 27 | 24 | 17 | 16 | 23 |

Quedan algo bajos el 57 y el 65: no había más jugadores que las dos miradas
pusieran de ese lado.

## Comprobación del borrador

- `BBGM_Argentina_2026_v.3.11.5.1_futbol.json` (en el scratchpad de la
  sesión), sha256 `c4a0a8eea6383c2ec6d84137b50adddcf9389421020d4538dbae9c6cf8b6941c`.
- Validación con el esquema oficial: 0 errores.
- Auditoría: 61 controles, 3 con las alertas de siempre (draft 1, edades 4,
  mismo nombre 15), como la v3.11.5.
- Contra la v3.11.5: los mismos 16.276 jugadores. Cambian los 69 OVR, 67
  sueldos iniciales (salen del OVR), el orden de 98 jugadores en sus
  planteles, el número de pick de 4 (sigue el orden por OVR: Devecchi,
  Barrios, Lautaro Díaz y Barinaga) y la Liga 2026 estimada: sus columnas
  salen de los ratings, así que cambian las de los 69 y, por los totales de
  cada equipo, décimas en las avanzadas de 2026 de 856 jugadores. La
  configuración, la historia, los premios y los retirados, iguales.
- El once que arma la máquina (`titulares.py`, como lo hace el juego antes
  de cada partido): los 30 equipos con un arquero. En la v3.11.5, San
  Lorenzo jugaba sin arquero. Vélez sigue con Sanguinetti (60, tu valor)
  cerca de entrar como segundo arquero (56,0 contra 56,7 del 11.º).

## Lo que quedó igual a propósito

- **Tus valores** (listas de la escalera, decisiones, lo que corregiste en el
  juego): abajo, como propuestas.
- **Decisiones tuyas de antes**: Carrillo 68 (ídolo, v2.14.2), Marcelino
  Moreno 66 y Salvio 66 (v2.15.2).
- **El contexto a favor**, aunque los números den menos: Porcel (ARG 57,
  "asumió protagonismo ofensivo"), Valdés (VEL 67, 7 asistencias en
  1128'), Aliendro (VEL 64), Franco Vázquez (BEL 67, Sofascore 7,04),
  Robertone (VEL 66, 7,03), Miramón (GIM 66, 7,13), Mosevich (INS 66),
  Nicolás Fernández (BEL 66), Érik Godoy (ARG 59, 6,98), Adoryán (BAN 59, el
  mejor Sofascore de Banfield), José Sosa (EST 49, capitán de 41 años: la
  edad no se castiga) y Franco Torres (GIM 55, 5 goles en 869').
- **Arqueros**: salen de tu lista y el modelo es menos preciso con ellos. Por
  encima de sus números: Marchiori (VEL 63), Cozzani (PLA 62), Marchesín
  (BOC 59) y Ayala (SAR 56), los cuatro de tu lista; Miño (BAR 66) y
  Reinatti (NOB 63) también, pero con Sofascore 7,41 y 7,29. Sin cambios.
- **GOD y MAD**: tus valores del 24/12 ("un poco debajo de Aldosivi"). Aun
  con la Primera Nacional en el modelo, los ve más arriba, sobre todo a
  Madryn: Solís 56 (modelo 65), Pino 63 (69), Recalde 52 (59), Giacopuzzi
  55 (61) y Bonnín 53 (68 como arquero). No los toco.
- **La punta** (Paredes 79, Di María 77, Montiel 75, Almada 75, Correa 74):
  tuya. El modelo no mide la Selección ni un valor de 20 M€ como vos.

## Propuestas sobre tus valores (aplicadas en la v3.11.6)

El usuario, después del borrador: "Aplicá las propuestas y armá la versión
nueva." Las 19, tal cual esta tabla (TRASPASO, bitácora del 29/12/2026 (5)).

Donde las dos miradas se apartan 3,5 puntos o más, sin capitanía ni
Sofascore de 6,90 o más que lo explique. La mitad de la distancia, como en
los cambios.

| Equipo | Jugador | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| EST | Lucas Alario | 55 | 51 | 460' (4 de titular), 1 g y 1 as. Modelo 47, pares 48; par: Nicolás Orsini (BAR) 52, Santiago Rodríguez (GEM) 48. |
| HUR | Ignacio Pussetto | 59 | 55 | 915' (9 de titular), 3 g y 0 as. También en IND. Modelo 52, pares 52; par: Ezequiel Ávila (IND) 56, Adolfo Gaich (EST) 53. |
| EST | Edwuin Cetré | 68 | 64 | 1771' (16 de titular), 3 g y 4 as. Modelo 60, pares 60; par: Marcelino Moreno (LAN) 66, Matías Zaracho (RAC) 62. |
| RAC | Matko Miljevic | 65 | 62 | 1550' (20 de titular), 4 g y 1 as. Modelo 57, pares 61; par: Matías Zaracho (RAC) 62, Santiago Solari (NOB) 61. |
| RAC | Adrián Martínez | 70 | 67 | 2855' (34 de titular), 13 g y 2 as. Sofascore 6,25. Modelo 63, pares 62; par: Lucas Passerini (BEL) 63, Tomás Molina (ARG) 62. |
| ARG | Hernán López Muñoz | 70 | 67 | 1881' (24 de titular), 4 g y 3 as. Sofascore 6,66. Modelo 63, pares 62; par: Matías Abaldo (IND) 64, Gonzalo Ríos (INR) 62. |
| IND | Santiago Montiel | 69 | 67 | 2211' (26 de titular), 5 g y 5 as. Sofascore 6,9. Modelo 64, pares 63; par: Franco Zapiola (PLA) 66, Matías Pellegrini (VEL) 65. |
| TAL | Valentín Depietri | 60 | 57 | 1552' (16 de titular), 5 g y 1 as. Modelo 54, pares 54; par: Bautista Merlini (PLA) 58, Julián Contrera (SAR) 54. |
| BEL | Santiago Longo | 59 | 56 | 1168' (13 de titular), 0 g y 0 as. Modelo 53, pares 53; par: Tomás Belmonte (BOC) 56, Emmanuel Ojeda (HUR) 55. |
| SLO | Nahuel Barrios | 55 | 52 | 756' (8 de titular), 0 g y 2 as. Modelo 50, pares 49; par: Adrián Fernández (RAC) 53, Luciano Cabral (IND) 50. |
| ARG | Matías Giménez Rojas | 58 | 55 | 402' (4 de titular), 3 g y 1 as. Modelo 54, pares 50; par: Adam Bareiro (BOC) 58, Milton Giménez (BOC) 52. |
| IND | Ezequiel Ávila | 56 | 53 | 542' (7 de titular), 0 g y 0 as. Medio año. Modelo 51, pares 50; par: Iván Morales (IND) 52, Lautaro Díaz (RAC) 50. |
| PLA | Bautista Merlini | 58 | 56 | 1574' (17 de titular), 3 g y 2 as. Modelo 54, pares 52; par: Norberto Briasco (BAR) 56, Marco Iacobellis (CCO) 53. |
| PLA | Juan Carlos Gauto | 60 | 58 | 1843' (19 de titular), 1 g y 5 as. Modelo 55, pares 56; par: Facundo Gulli (SLO) 60, Valentín Depietri (TAL) 60. |
| SLO | Gastón Hernández | 56 | 54 | 799' (9 de titular), 0 g y 0 as. Modelo 52, pares 52; par: Gonzalo Pérez (LAN) 53, Saúl Salcedo (NOB) 56. |
| RAC | Nazareno Colombo | 56 | 54 | 1068' (12 de titular), 1 g y 0 as. Modelo 53, pares 52; par: Saúl Salcedo (NOB) 56, Gastón Hernández (SLO) 56. |
| NOB | Saúl Salcedo | 56 | 54 | 1260' (14 de titular), 0 g y 0 as. Modelo 53, pares 52; par: Nicolás Capraro (BAR) 54, Nazareno Colombo (RAC) 56. |
| RIV | Lucas Beltrán | 56 | 59 | 842' (9 de titular), 1 g y 3 as. Medio año. Modelo 61, pares 62; par: Gastón Verón (ARG) 60, Allan Wlk (LAN) 60. |
| RIE | Braian Sánchez | 38 | 41 | 767' (10 de titular), 1 g y 0 as. Modelo 44, pares 42; par: Ángel Stringa (RIE) 41, Natanael Guzmán (ALD) 40. |

## Juveniles, prospectos y libres

- **Juveniles** (77 de 20 años o menos con minutos en 2026): coherentes con
  el método del punto medio (descuento por edad, valor de mercado, la regla
  de menos de 900' y de 300'); sin cambios. El juego no los hace crecer hasta
  la pretemporada de 2028 (2027 se juega con los ratings del archivo), así
  que el descuento sigue valiendo. Los de GOD (Ramiro Fernández, Guerrero)
  el modelo los ve más arriba por los números del ascenso: son tus valores.
- **Camadas del draft** (prospectos inventados): sin cambios.
- **Libres**: los de tu planilla quedan como están (en pausa). De Aldosivi y
  Estudiantes RC, dos cambios (Tomás González y Quiroga, arriba).

## Históricos (1931-1998)

Sin cambios. Lo que se miró:

| Época | 5 mejores (promedio) | 20 mejores | Titular típico | Titular flojo (10 %) |
|---|---|---|---|---|
| 1931-1945 | 79,5 | 74,4 | 59,2 | 47,8 |
| 1946-1959 | 78,0 | 73,2 | 58,9 | 47 |
| 1960-1969 | 76,3 | 72,2 | 58,2 | 45,6 |
| 1970-1979 | 78,0 | 74,0 | 58,4 | 39,3 |
| 1980-1989 | 78,4 | 73,7 | 59,5 | 40,6 |
| 1990-1998 | 75,3 | 71,7 | 61,1 | 53,6 |
| 2026 (hoy) | 76 | 71,8 | 62 | 54 |

- Coherente: los 90 están a la par de hoy y las épocas de oro, más arriba en
  la punta. El salto del titular flojo en los 70 y 80 son los clubes del
  interior del Nacional; vuelve en 1986, con la liga única.
- Los picos de carrera, en orden: Maradona 88 (1980), Moreno 86, Francescoli,
  Sanfilippo y Erico 85, Méndez y Labruna 84, Pedernera y Sastre 83. Solo
  Jorge Carlos Domínguez llega a 70 con menos de 40 partidos (39).
- **Una duda**: 14 Balones de Oro no están entre los 3 mejores OVR de su año
  (la regla del 06/12 empuja hasta la mitad). El más lejos, Borello 1954:
  13.º con 71. Los demás, 4.º a 7.º (Baldonedo 1940, Di Stéfano 1947,
  Maschio 1955, Corbatta 1956, Dellacha 1957, Más 1965, Fischer 1968, Bargas
  1972, Raimondo 1974, Márcico 1984, Palma 1987, Medina Bello 1993, Palermo
  1998). Si querés, a Borello se le pone una meta para 1954 (como a los
  reconocidos del 19/12); los premios no cambian.
- Los DPOY fuera de los 2 mejores de su línea (13) están cerca; los Guantes
  van a la valla menos vencida y el FMVP al mejor del campeón, como se
  decidió.
