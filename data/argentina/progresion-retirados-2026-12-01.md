# Progresión de OVR de los retirados, temporada por temporada (01/12/2026)

Pregunta del usuario: "Quisiera que revises, además, en el caso de los
retirados, la progresión de OVR, teniendo en cuenta que cargamos los datos de
todas sus temporadas. ¿Qué dice el modelo para cada una de ellas? (Ej: el
Rodríguez de Colón en 2021 (MVP) debería tener más valoración que el
Rodríguez de Newell's)".

**Solo análisis: el archivo no cambia.** Hoy cada retirado tiene un solo OVR,
el de los datos de 2023 (48 a 53), sin progresión.

## Cómo se calculó

- **El modelo general de siempre** (ajustado sobre los 870 de los planteles,
  v2.34.5), en su versión sin valor de mercado: no hay valor de cada año.
- **Una temporada** = lo que jugó en clubes de acá en esa temporada, con la
  regla del año en que termina (todas las competiciones). Los años afuera no
  están: son el hiato de las carreras.
- **El club, como un club de acá:** no tengo la tabla de cada año.
  - Campeón de esa temporada (de tu lista) → como Boca hoy.
  - Subcampeón → como Vélez hoy.
  - El resto de Primera → mitad de tabla.
  - Segunda división → como ERC, 3 menos (como Hauche y Servetto).
  - Tercera → 6 menos.
- **Sofascore:** no hay de esos años. A los que jugaron 10 partidos o más les
  puse un 6,90 neutro, para no castigarlos por no tenerlo.
- **Sin extrapolar:** los minutos y las titularidades se topean en el máximo
  de un jugador de su puesto en 2026. Si no, las temporadas de 50 partidos con
  copas inflaban mucho, sobre todo a los arqueros.
- **Minutos estimados (\*):** las tablas de Bou, Aued y Rodríguez no traen
  minutos ni entradas desde el banco. Usé el promedio de 2026 de su puesto:
  minutos por partido y titularidades por partido.
- **La propuesta** sale del modelo, con tres retoques:
  - en las temporadas con menos de 20 partidos el modelo no es
    representativo (lesión, medio año afuera, suplencia): van interpoladas
    entre la temporada buena anterior y la siguiente;
  - si es la última, a mitad de camino entre la anterior y lo que dice el
    modelo;
  - antes de su primera temporada con 20 partidos (juvenil), lo del modelo,
    sin bajar de un año al otro.

## En pocas palabras

| Jugador | Hoy | Pico (modelo) | Última temporada |
|---|---|---|---|
| Luis Miguel Rodríguez | 48 | **70** (2021) | 62 (2025) |
| Mauro Boselli | 51 | **74** (2010) | 66 (2023) |
| Gustavo Bou | 48 | **68** (2015) | 58 (2024) |
| Luciano Aued | 48 | **62** (2014) | 57 (2023) |
| Cristian Lema | 52 | **68** (2015) | 65 (2024) |
| Rafael Pérez | 53 | **68** (2021) | 68 (2023) |
| Carlos Sánchez | 48 | **63** (2023) | 58 (2024) |
| Mariano Andujar | 53 | **74** (2022) | 74 (2023) |
| Sergio Romero | 53 | **73** (2023) | 53 (2025) |

**Tu ejemplo:**
- El Rodríguez de 2021 (Colón, figura de la Copa de la Liga, y Gimnasia; 17
  goles y 9 asistencias en 36 partidos) da **70**, su pico.
- El de Newell's (2010/11, con 10 partidos en Atlético Tucumán) da **59**.
- Otro pico: 2019, entre Atlético Tucumán y Colón, **69**.

## Temporada por temporada

### Luis Miguel Rodríguez (PG, hoy 48)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2008 | ATU 28 | 3.ª | 23 | 28 | 1.509* | 7+0 | 47 | **47** |
| 2009 | ATU 33 | 2.ª | 24 | 33 | 1.778* | 20+4 | 61 | **61** |
| 2010 | ATU 29 | 1.ª | 25 | 29 | 1.562* | 8+2 | 61 | **61** |
| 2011 | ATU 10+NOB 18 | 1.ª | 26 | 28 | 1.509* | 4+3 | 59 | **59** |
| 2012 | ATU 15 | 2.ª | 27 | 15 | 808* | 4+4 | 51 | **62** |
| 2013 | ATU 35 | 2.ª | 28 | 35 | 1.886* | 21+7 | 64 | **64** |
| 2014 | ATU 45 | 2.ª | 29 | 45 | 2.424* | 19+14 | 66 | **66** |
| 2015 | ATU 33 | 2.ª | 30 | 33 | 1.778* | 17+6 | 62 | **62** |
| 2016 | ATU 16 | 1.ª | 31 | 16 | 862* | 5+2 | 58 | **62** |
| 2017 | ATU 29 | 1.ª | 32 | 29 | 1.562* | 5+5 | 61 | **61** |
| 2018 | ATU 34 | 1.ª | 33 | 34 | 1.832* | 15+5 | 68 | **68** |
| 2019 | ATU 18+COL 14 | 1.ª | 34 | 32 | 1.724* | 13+10 | 69 | **69** |
| 2020 | COL 37 | 1.ª | 35 | 37 | 1.993* | 12+6 | 66 | **66** |
| 2021 | COL 14+GIM 22 | 1.ª | 36 | 36 | 1.940* | 17+9 | 70 | **70** |
| 2022 | COL 35 | 1.ª | 37 | 35 | 1.886* | 13+6 | 66 | **66** |
| 2023 | CCO 20 | 1.ª | 38 | 20 | 1.078* | 3+1 | 53 | **53** |
| 2024 | GJU 16 | 2.ª | 39 | 16 | 862* | 5+3 | 49 | **58** |
| 2025 | ATU 33+COL 8 | 1.ª | 40 | 41 | 2.209* | 6+7 | 62 | **62** |

### Mauro Boselli (F, hoy 51)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2003 | BOC 1 | 1.ª | 18 | 1 | 57 | 0+0 | 28 | **28** |
| 2004 | BOC 1 | 1.ª | 19 | 1 | 16 | 0+0 | 27 | **28** |
| 2005 | BOC 10 | 1.ª | 20 | 10 | 460 | 2+1 | 45 | **45** |
| 2006 | BOC 1 | 1.ª | 21 | 1 | 45 | 0+0 | 32 | **45** |
| 2007 | BOC 21 | 1.ª | 22 | 21 | 834 | 5+1 | 54 | **54** |
| 2008 | EST 10+BOC 25 | 1.ª | 23 | 35 | 1.910 | 8+5 | 62 | **62** |
| 2009 | EST 40 | 1.ª | 24 | 40 | 3.270 | 18+1 | 69 | **69** |
| 2010 | EST 42 | 1.ª | 25 | 42 | 3.594 | 27+7 | 74 | **74** |
| 2011 | EST 2 | 1.ª | 26 | 2 | 180 | 0+0 | 38 | **69** |
| 2012 | EST 30 | 1.ª | 27 | 30 | 2.629 | 11+0 | 65 | **65** |
| 2022 | EST 44 | 1.ª | 37 | 44 | 2.922 | 18+3 | 68 | **68** |
| 2023 | EST 43 | 1.ª | 38 | 43 | 2.568 | 15+2 | 66 | **66** |

### Gustavo Bou (F, hoy 48)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2008 | RIV 1 | 1.ª | 18 | 1 | 52* | 0+0 | 28 | **28** |
| 2009 | RIV 13 | 1.ª | 19 | 13 | 675* | 2+0 | 44 | **44** |
| 2010 | RIV 13 | 1.ª | 20 | 13 | 675* | 1+0 | 43 | **44** |
| 2012 | RIV 6 | 2.ª | 22 | 6 | 311* | 0+0 | 31 | **44** |
| 2013 | OLI 35 | 2.ª | 23 | 35 | 1.817* | 8+0 | 51 | **51** |
| 2014 | GIM 13+RAC 16 | 1.ª (campeón) | 24 | 29 | 1.505* | 11+3 | 65 | **65** |
| 2015 | RAC 43 | 1.ª | 25 | 43 | 2.232* | 19+4 | 68 | **68** |
| 2016 | RAC 15 | 1.ª | 26 | 15 | 779* | 6+3 | 59 | **66** |
| 2017 | RAC 26 | 1.ª | 27 | 26 | 1.350* | 10+6 | 64 | **64** |
| 2018 | RAC 10 | 1.ª | 28 | 10 | 519* | 1+4 | 55 | **60** |
| 2024 | TAL 12 | 1.ª (subcampeón) | 34 | 12 | 623* | 2+1 | 53 | **58** |

### Luciano Aued (SG, hoy 48)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2007 | GIM 1 | 1.ª | 20 | 1 | 63* | 0+0 | 32 | **32** |
| 2008 | GIM 10 | 1.ª | 21 | 10 | 626* | 0+0 | 46 | **46** |
| 2009 | GIM 8 | 1.ª | 22 | 8 | 501* | 0+1 | 44 | **46** |
| 2010 | GIM 35 | 1.ª | 23 | 35 | 2.191* | 0+9 | 60 | **60** |
| 2011 | GIM 24 | 1.ª | 24 | 24 | 1.503* | 0+7 | 56 | **56** |
| 2012 | RAC 18 | 1.ª | 25 | 18 | 1.127* | 0+0 | 52 | **58** |
| 2013 | RAC 6 | 1.ª | 26 | 6 | 376* | 0+0 | 43 | **60** |
| 2014 | RAC 33 | 1.ª (campeón) | 27 | 33 | 2.066* | 0+2 | 62 | **62** |
| 2015 | RAC 33 | 1.ª | 28 | 33 | 2.066* | 1+4 | 60 | **60** |
| 2016 | RAC 23 | 1.ª | 29 | 23 | 1.440* | 1+0 | 56 | **56** |
| 2017 | RAC 35 | 1.ª | 30 | 35 | 2.191* | 0+3 | 61 | **61** |
| 2023 | UNI 19+INS 10 | 1.ª | 36 | 29 | 1.816* | 1+1 | 57 | **57** |

### Cristian Lema (FC, hoy 52)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2009 | GBR 30 | 3.ª | 19 | 30 | 2.318* | 0+0 | 44 | **44** |
| 2011 | NOB 12 | 1.ª | 21 | 12 | 963 | 0+0 | 49 | **50** |
| 2012 | TIG 11 | 1.ª | 22 | 11 | 877 | 1+0 | 49 | **52** |
| 2013 | QUI 17 | 1.ª | 23 | 17 | 1.423 | 0+1 | 54 | **55** |
| 2014 | QUI 23 | 1.ª | 24 | 23 | 1.862 | 2+1 | 58 | **58** |
| 2015 | BEL 49 | 1.ª | 25 | 49 | 4.331 | 2+2 | 68 | **68** |
| 2016 | BEL 23 | 1.ª | 26 | 23 | 2.058 | 3+0 | 60 | **60** |
| 2017 | BEL 23 | 1.ª | 27 | 23 | 1.966 | 3+0 | 59 | **59** |
| 2018 | BEL 25 | 1.ª | 28 | 25 | 2.250 | 8+3 | 62 | **62** |
| 2020 | NOB 23 | 1.ª | 30 | 23 | 2.035 | 5+0 | 60 | **60** |
| 2021 | NOB 32 | 1.ª | 31 | 32 | 2.759 | 1+1 | 64 | **64** |
| 2022 | NOB 30 | 1.ª | 32 | 30 | 2.673 | 3+0 | 63 | **63** |
| 2023 | LAN 39 | 1.ª | 33 | 39 | 3.326 | 2+1 | 66 | **66** |
| 2024 | BOC 34 | 1.ª | 34 | 34 | 2.974 | 1+2 | 65 | **65** |

### Rafael Pérez (FC, hoy 53)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2020 | TAL 23 | 1.ª | 30 | 23 | 2.058 | 0+0 | 60 | **60** |
| 2021 | TAL 42 | 1.ª | 31 | 42 | 3.596 | 2+0 | 68 | **68** |
| 2022 | TAL 47 | 1.ª | 32 | 47 | 3.858 | 0+0 | 68 | **68** |
| 2023 | SLO 52 | 1.ª | 33 | 52 | 4.603 | 2+0 | 68 | **68** |

### Carlos Sánchez (G, hoy 48)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2023 | SLO 44 | 1.ª | 37 | 44 | 2.883 | 0+0 | 63 | **63** |
| 2024 | BAR 11+SLO 6 | 1.ª | 38 | 17 | 1.471 | 0+0 | 54 | **58** |

### Mariano Andujar (C, hoy 53)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2003 | HUR 7 | 1.ª | 20 | 7 | 612 | – | 35 | **35** |
| 2005 | HUR 2 | 1.ª | 22 | 2 | 180 | – | 30 | **35** |
| 2007 | EST 37 | 1.ª | 24 | 37 | 3.330 | – | 64 | **64** |
| 2008 | EST 54 | 1.ª | 25 | 54 | 4.920 | – | 70 | **70** |
| 2009 | EST 50 | 1.ª | 26 | 50 | 4.455 | – | 71 | **71** |
| 2012 | EST 18 | 1.ª | 29 | 18 | 1.620 | – | 51 | **69** |
| 2016 | EST 15 | 1.ª | 33 | 15 | 1.350 | – | 50 | **66** |
| 2017 | EST 35 | 1.ª | 34 | 35 | 3.150 | – | 66 | **66** |
| 2018 | EST 37 | 1.ª | 35 | 37 | 3.330 | – | 67 | **67** |
| 2019 | EST 32 | 1.ª | 36 | 32 | 2.880 | – | 64 | **64** |
| 2020 | EST 36 | 1.ª | 37 | 36 | 3.240 | – | 67 | **67** |
| 2021 | EST 38 | 1.ª | 38 | 38 | 3.420 | – | 68 | **68** |
| 2022 | EST 52 | 1.ª | 39 | 52 | 4.680 | – | 74 | **74** |
| 2023 | EST 54 | 1.ª | 40 | 54 | 4.852 | – | 74 | **74** |

### Sergio Romero (C, hoy 53)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Modelo | **Propuesta** |
|---|---|---|---|---|---|---|---|---|
| 2007 | RAC 4 | 1.ª | 20 | 4 | 360 | – | 32 | **32** |
| 2023 | BOC 49 | 1.ª | 36 | 49 | 4.440 | – | 73 | **73** |
| 2024 | BOC 39 | 1.ª | 37 | 39 | 3.475 | – | 69 | **69** |
| 2025 | ARG 4 | 1.ª | 38 | 4 | 360 | – | 38 | **53** |

## Lo que hay que mirar

1. **Arqueros: el modelo casi solo mira los minutos.**
   - Andujar en 2022-23 (todos los partidos de un Estudiantes con copas, a los
     39 y 40 años) da **74**, arriba de Muslera hoy (70).
   - Romero en Boca 2023 da **73**.
   - Hay que decidir si se topean (por ejemplo, en el nivel de los mejores
     arqueros de hoy, 70).
2. **El club de cada año es una aproximación:** campeón, subcampeón o mitad de
   tabla.
   - Cuando estén los campeones que faltan (1992-2012), esas temporadas suben
     solas. Por ejemplo, Estudiantes 2007 (Apertura 2006) para Andujar, o
     Boca para Boselli.
   - Con las tablas de cada año se podría usar el puntaje real del club.
3. **Las tablas sin minutos** (Bou, Aued, Rodríguez) usan el promedio de su
   puesto: un titular que jugaba los 90 queda algo abajo, y uno que entraba
   desde el banco, algo arriba.
4. **Los años afuera no cuentan** (Andujar en Italia, Boselli en México, Bou
   en Ecuador, México y Estados Unidos, Aued en Chile). La progresión salta
   esos años.

## Cómo se cargaría

- **Una fila de ratings por temporada** con el OVR de la propuesta. El juego
  muestra la progresión en la página del jugador (la tabla de ratings por
  año).
- **El OVR del retirado** sería el de su última temporada; hoy es el de los
  datos de 2023.
- **La forma de cada año** sale del generador de siempre, con la edad de esa
  temporada.
