# Progresión de OVR de los retirados, temporada por temporada (01/12/2026)

Pregunta del usuario: "Quisiera que revises, además, en el caso de los
retirados, la progresión de OVR [...] ¿Qué dice el modelo para cada una de
ellas? (Ej: el Rodríguez de Colón en 2021 (MVP) debería tener más valoración
que el Rodríguez de Newell's)".

**Aplicada en la v2.34.6 y ajustada en la v2.34.7**, con lo que respondió el usuario:
- "Cárgala con tope de 70 a los arqueros salvo que se aclare."
- "El OVR del retirado es el de su última temporada en general, no solo de
  Argentina."
- Los Sofascore de Andujar (Estudiantes) y de Romero.
- "El modelo está siendo un poco generoso con los ratings, ¿no te parece? Se
  ven bastante inflados, algunos."

La herramienta es `tools/argentina/progresion-retirados.py` y escribe
`progresion-retirados.json`, que lee `libres.ts`.

## Por qué inflaba y qué se corrigió

Sí, inflaba. La primera vuelta tenía tres cosas generosas:

1. **Las temporadas de antes tienen más partidos que cualquiera de 2026.**
   - Estudiantes 2022-23, San Lorenzo 2023 y Belgrano 2015 jugaban
     Libertadores o Sudamericana: 50 partidos o más.
   - El modelo premia mucho la carga, y ningún jugador de 2026 tiene tanta: un
     central de 52 partidos en San Lorenzo quedaba como Di Lollo.
   - **Ahora** la carga se topea en una temporada completa sin copas: 34
     partidos de titular (3.060').
2. **El Sofascore supuesto.** En 2026 solo tienen Sofascore los que pasan la
   barrera de 6,90 que usás vos. Ponerles 6,90 a todos era suponerlos buenos.
   **Ahora** solo se usa el que se conoce (Andujar, Romero).
3. **Los arqueros:** **ahora** tope de 70.

Sigue igual:
- El club de cada año: el campeón, como Boca hoy; el subcampeón, como Vélez;
  el resto de Primera, mitad de tabla.
- El ascenso, con 3 puntos menos (6 en tercera).
- Los minutos estimados en las tablas que no los traen (\*).

Cambio en el método: en las temporadas en que jugó acá y afuera, cuenta la
temporada entera (por ejemplo, Andujar 2012, Estudiantes y Catania). La última
temporada cuenta aunque haya sido afuera (Aued 2024, en Chile y Uruguay: sus
clubes, como Riestra).

## Ajustes del usuario (v2.34.7)

- **Mejor año:**
  - Boselli 72 (2010);
  - Romero 72 (2023; arquero, pasa el tope porque lo aclaró él);
  - Andujar 70 (2009; "66 en 2022/23 está bien");
  - Rodríguez 70 (2021), "menos OVR en 2025".
- **A las temporadas de al lado** se les sumó la mitad de la diferencia, para
  que no quede un pico aislado. Por ejemplo, Andujar 2008 y 2012, Romero
  2024.
- **Últimas temporadas:**
  - Bou se retiró en un club amateur (2025, sin números): 48;
  - Pérez jugó 6 partidos en Unión Magdalena en 2025: a mitad de camino entre
    su 2023 y lo que dice el modelo con 6 partidos;
  - Rodríguez se retiró el 14/06/2026 en un club de cuarta división de
    Tucumán: retiro 2026, con 50 en 2026 y 57 en 2025.
  - Esos tres valores (48, 57, 50) son míos; aceptados por el usuario el
    01/12 ("Acepto todo lo que propusiste").

## Cómo quedaron

| Jugador | Mejor año | **OVR del retirado** |
|---|---|---|
| Mauro Boselli | **72** (2010) | **64** (2023) |
| Sergio Romero | **72** (2023) | **53** (2025) |
| Mariano Andujar | **70** (2009) | **66** (2023) |
| Luis Miguel Rodríguez | **70** (2021) | **50** (2026) |
| Gustavo Bou | **66** (2015) | **48** (2025) |
| Cristian Lema | **64** (2021) | **63** (2024) |
| Rafael Pérez | **64** (2021) | **53** (2025) |
| Luciano Aued | **61** (2014) | **53** (2024) |
| Carlos Sánchez | **61** (2023) | **57** (2024) |

## Temporada por temporada

### Mauro Boselli (F; retiro 2023; OVR del retirado 64)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2003 | BOC 1 | 1.ª | 18 | 1 | 57 | 0+0 | – | 28 | **28** |
| 2004 | BOC 1 | 1.ª | 19 | 1 | 16 | 0+0 | – | 27 | **28** |
| 2005 | BOC 10 | 1.ª | 20 | 10 | 460 | 2+1 | – | 44 | **44** |
| 2006 | BOC 1 | 1.ª | 21 | 1 | 45 | 0+0 | – | 32 | **44** |
| 2007 | BOC 21 | 1.ª | 22 | 21 | 834 | 5+1 | – | 52 | **52** |
| 2008 | EST 10 + BOC 25 | 1.ª | 23 | 35 | 1.910 | 8+5 | – | 60 | **60** |
| 2009 | EST 40 | 1.ª | 24 | 40 | 3.270 | 18+1 | – | 66 | **67** |
| 2010 | EST 42 | 1.ª | 25 | 42 | 3.594 | 27+7 | – | 70 | **72** (tuyo) |
| 2011 | EST 2 | 1.ª | 26 | 2 | 180 | 0+0 | – | 38 | **67** |
| 2012 | EST 30 | 1.ª | 27 | 30 | 2.629 | 11+0 | – | 63 | **63** |
| 2022 | EST 44 | 1.ª | 37 | 44 | 2.922 | 18+3 | – | 67 | **67** |
| 2023 | EST 43 | 1.ª | 38 | 43 | 2.568 | 15+2 | – | 64 | **64** |

### Sergio Romero (C; retiro 2025; OVR del retirado 53)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2007 | RAC 4 | 1.ª | 20 | 4 | 360 | – | – | 32 | **32** |
| 2023 | BOC 49 | 1.ª | 36 | 49 | 4.440 | – | 7,23 | 67 | **72** (tuyo) |
| 2024 | BOC 39 | 1.ª | 37 | 39 | 3.475 | – | 6,97 | 66 | **68** |
| 2025 | ARG 4 | 1.ª | 38 | 4 | 360 | – | 6,55 | 38 | **53** |

### Mariano Andujar (C; retiro 2023; OVR del retirado 66)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2003 | HUR 7 | 1.ª | 20 | 7 | 612 | – | – | 35 | **35** |
| 2005 | HUR 2 | 1.ª | 22 | 2 | 180 | – | – | 30 | **35** |
| 2007 | EST 37 | 1.ª | 24 | 37 | 3.330 | – | – | 60 | **60** |
| 2008 | EST 54 | 1.ª | 25 | 54 | 4.920 | – | – | 60 | **65** |
| 2009 | EST 50 | 1.ª | 26 | 50 | 4.455 | – | – | 60 | **70** (tuyo) |
| 2012 | EST 18 + Catania 17 | 1.ª | 29 | 35 | 3.150 | – | – | 62 | **66** |
| 2016 | EST 15 | 1.ª | 33 | 15 | 1.350 | – | – | 48 | **65** |
| 2017 | EST 35 | 1.ª | 34 | 35 | 3.150 | – | 6,92 | 65 | **65** |
| 2018 | EST 37 | 1.ª | 35 | 37 | 3.330 | – | 6,81 | 65 | **65** |
| 2019 | EST 32 | 1.ª | 36 | 32 | 2.880 | – | 6,89 | 64 | **64** |
| 2020 | EST 36 | 1.ª | 37 | 36 | 3.240 | – | 6,84 | 65 | **65** |
| 2021 | EST 38 | 1.ª | 38 | 38 | 3.420 | – | 6,86 | 65 | **65** |
| 2022 | EST 52 | 1.ª | 39 | 52 | 4.680 | – | 6,91 | 66 | **66** |
| 2023 | EST 54 | 1.ª | 40 | 54 | 4.852 | – | 6,93 | 66 | **66** |

### Luis Miguel Rodríguez (PG; retiro 2026; OVR del retirado 50)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2008 | ATU 28 | 3.ª | 23 | 28 | 1.509* | 7+0 | – | 45 | **45** |
| 2009 | ATU 33 | 2.ª | 24 | 33 | 1.778* | 20+4 | – | 60 | **60** |
| 2010 | ATU 29 | 1.ª | 25 | 29 | 1.562* | 8+2 | – | 59 | **59** |
| 2011 | ATU 10 + NOB 18 | 1.ª | 26 | 28 | 1.509* | 4+3 | – | 57 | **57** |
| 2012 | ATU 15 | 2.ª | 27 | 15 | 808* | 4+4 | – | 49 | **60** |
| 2013 | ATU 35 | 2.ª | 28 | 35 | 1.886* | 21+7 | – | 63 | **63** |
| 2014 | ATU 45 | 2.ª | 29 | 45 | 2.424* | 19+14 | – | 65 | **65** |
| 2015 | ATU 33 | 2.ª | 30 | 33 | 1.778* | 17+6 | – | 60 | **60** |
| 2016 | ATU 16 | 1.ª | 31 | 16 | 862* | 5+2 | – | 56 | **60** |
| 2017 | ATU 29 | 1.ª | 32 | 29 | 1.562* | 5+5 | – | 60 | **60** |
| 2018 | ATU 34 | 1.ª | 33 | 34 | 1.832* | 15+5 | – | 66 | **66** |
| 2019 | ATU 18 + COL 14 | 1.ª | 34 | 32 | 1.724* | 13+10 | – | 67 | **67** |
| 2020 | COL 37 | 1.ª | 35 | 37 | 1.993* | 12+6 | – | 65 | **65** |
| 2021 | COL 14 + GIM 22 | 1.ª | 36 | 36 | 1.940* | 17+9 | – | 68 | **70** (tuyo) |
| 2022 | COL 35 | 1.ª | 37 | 35 | 1.886* | 13+6 | – | 64 | **65** |
| 2023 | CCO 20 | 1.ª | 38 | 20 | 1.078* | 3+1 | – | 52 | **52** |
| 2024 | GJU 16 | 2.ª | 39 | 16 | 862* | 5+3 | – | 47 | **54** |
| 2025 | ATU 33 + COL 8 | 1.ª | 40 | 41 | 2.209* | 6+7 | – | 61 | **57** (Claude) |
| 2026 | club de cuarta división de Tucumán | sin datos | 41 | – | – | – | – | – | **50** (Claude) |

### Gustavo Bou (F; retiro 2025; OVR del retirado 48)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2008 | RIV 1 | 1.ª | 18 | 1 | 52* | 0+0 | – | 28 | **28** |
| 2009 | RIV 13 | 1.ª | 19 | 13 | 675* | 2+0 | – | 42 | **42** |
| 2010 | RIV 13 | 1.ª | 20 | 13 | 675* | 1+0 | – | 41 | **42** |
| 2012 | RIV 6 | 2.ª | 22 | 6 | 311* | 0+0 | – | 31 | **42** |
| 2013 | OLI 35 | 2.ª | 23 | 35 | 1.817* | 8+0 | – | 50 | **50** |
| 2014 | GIM 13 + RAC 16 | 1.ª (campeón) | 24 | 29 | 1.505* | 11+3 | – | 63 | **63** |
| 2015 | RAC 43 | 1.ª | 25 | 43 | 2.232* | 19+4 | – | 66 | **66** |
| 2016 | RAC 15 | 1.ª | 26 | 15 | 779* | 6+3 | – | 57 | **64** |
| 2017 | RAC 26 | 1.ª | 27 | 26 | 1.350* | 10+6 | – | 63 | **63** |
| 2018 | RAC 10 | 1.ª | 28 | 10 | 519* | 1+4 | – | 53 | **58** |
| 2024 | TAL 12 | 1.ª (subcampeón) | 34 | 12 | 623* | 2+1 | – | 51 | **57** |
| 2025 | Defensores de Barrio Nebel (amateur) | sin datos | 35 | – | – | – | – | – | **48** (Claude) |

### Cristian Lema (FC; retiro 2025; OVR del retirado 63)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2009 | GBR 30 | 3.ª | 19 | 30 | 2.318* | 0+0 | – | 43 | **43** |
| 2011 | NOB 12 | 1.ª | 21 | 12 | 963 | 0+0 | – | 48 | **48** |
| 2012 | TIG 11 | 1.ª | 22 | 11 | 877 | 1+0 | – | 48 | **51** |
| 2013 | QUI 17 | 1.ª | 23 | 17 | 1.423 | 0+1 | – | 52 | **53** |
| 2014 | QUI 23 | 1.ª | 24 | 23 | 1.862 | 2+1 | – | 56 | **56** |
| 2015 | BEL 49 | 1.ª | 25 | 49 | 4.331 | 2+2 | – | 63 | **63** |
| 2016 | BEL 23 | 1.ª | 26 | 23 | 2.058 | 3+0 | – | 58 | **58** |
| 2017 | BEL 23 | 1.ª | 27 | 23 | 1.966 | 3+0 | – | 58 | **58** |
| 2018 | BEL 25 | 1.ª | 28 | 25 | 2.250 | 8+3 | – | 60 | **60** |
| 2020 | NOB 23 | 1.ª | 30 | 23 | 2.035 | 5+0 | – | 58 | **58** |
| 2021 | NOB 32 + Arabia Saudita 11 | 1.ª | 31 | 43 | 3.682 | 1+1 | – | 64 | **64** |
| 2022 | NOB 30 | 1.ª | 32 | 30 | 2.673 | 3+0 | – | 62 | **62** |
| 2023 | LAN 39 | 1.ª | 33 | 39 | 3.326 | 2+1 | – | 63 | **63** |
| 2024 | BOC 34 | 1.ª | 34 | 34 | 2.974 | 1+2 | – | 63 | **63** |

### Rafael Pérez (FC; retiro 2025; OVR del retirado 53)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2020 | TAL 23 | 1.ª | 30 | 23 | 2.058 | 0+0 | – | 58 | **58** |
| 2021 | TAL 42 | 1.ª | 31 | 42 | 3.596 | 2+0 | – | 64 | **64** |
| 2022 | TAL 47 | 1.ª | 32 | 47 | 3.858 | 0+0 | – | 63 | **63** |
| 2023 | SLO 52 | 1.ª | 33 | 52 | 4.603 | 2+0 | – | 63 | **63** |
| 2025 | Unión Magdalena 6 | afuera | 35 | 6 | 464* | 0+0 | – | 42 | **53** |

### Luciano Aued (SG; retiro 2024; OVR del retirado 53)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2007 | GIM 1 | 1.ª | 20 | 1 | 63* | 0+0 | – | 32 | **32** |
| 2008 | GIM 10 | 1.ª | 21 | 10 | 626* | 0+0 | – | 44 | **44** |
| 2009 | GIM 8 | 1.ª | 22 | 8 | 501* | 0+1 | – | 44 | **44** |
| 2010 | GIM 35 | 1.ª | 23 | 35 | 2.191* | 0+9 | – | 58 | **58** |
| 2011 | GIM 24 | 1.ª | 24 | 24 | 1.503* | 0+7 | – | 54 | **54** |
| 2012 | RAC 18 | 1.ª | 25 | 18 | 1.127* | 0+0 | – | 50 | **57** |
| 2013 | RAC 6 | 1.ª | 26 | 6 | 376* | 0+0 | – | 43 | **59** |
| 2014 | RAC 33 | 1.ª (campeón) | 27 | 33 | 2.066* | 0+2 | – | 61 | **61** |
| 2015 | RAC 33 | 1.ª | 28 | 33 | 2.066* | 1+4 | – | 58 | **58** |
| 2016 | RAC 23 | 1.ª | 29 | 23 | 1.440* | 1+0 | – | 54 | **54** |
| 2017 | RAC 35 | 1.ª | 30 | 35 | 2.191* | 0+3 | – | 59 | **59** |
| 2023 | UNI 19 + INS 10 | 1.ª | 36 | 29 | 1.816* | 1+1 | – | 56 | **56** |
| 2024 | Unión La Calera 21 + Liverpool (Uruguay) 12 | afuera | 37 | 33 | 2.066* | 1+0 | – | 53 | **53** |

### Carlos Sánchez (G; retiro 2024; OVR del retirado 57)

| Temporada | Club (partidos) | División | Edad | PJ | Min. | G+A | Sofascore | Modelo | **OVR** |
|---|---|---|---|---|---|---|---|---|---|
| 2023 | SLO 44 | 1.ª | 37 | 44 | 2.883 | 0+0 | – | 61 | **61** |
| 2024 | BAR 11 + SLO 6 | 1.ª | 38 | 17 | 1.471 | 0+0 | – | 52 | **57** |

## Lo que queda por mirar

- **Lema:** en 2025 estuvo en Boca sin jugar; su OVR es el de 2024.
- **El club de cada año** sigue siendo una aproximación: campeón, subcampeón
  o mitad de tabla. Con las tablas de cada año se podría usar su ubicación
  real.

**v2.34.10: Lautaro Acosta** (`carreras/acosta.json`, Boca 12/13 y Lanús).
- 36 en 2006, 51, 58; 59 en Boca (2012-2013) y a la vuelta; pico de 67 en
  2015-2017; 60 a 64 entre 2018 y 2022; 52, 48 y 44 al final (2025: 154').
- **2016 fijado en 67** (Claude, a confirmar): el año del título el torneo
  fue corto (16 fechas) y el modelo, que premia los minutos, daba 62 entre
  dos años de 67.
- OVR del retirado: 44 (su última temporada). Anillo de 2016 (Lanús campeón).
