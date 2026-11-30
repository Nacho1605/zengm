# Revisión de libres: los 11 de la planilla, según el nivel de su club (30/11/2026)

Pedido del usuario: "Evalúa a los 11 jugadores cargados [...] que tengas en
cuenta el nivel de la liga en la que juegan en comparación con la liga
argentina para darles más o menos OVR." Por ahora, solo los retirados llevan
carrera (pregunta 5 de `fase3-historia-2026-11-30.md`).

**Tercera vuelta, aceptada por el usuario y aplicada en la v2.32.9** ("me
cierra muy bien cómo ubicaste a los jugadores"; la ubicación de los clubes no
del todo).
Las vueltas anteriores quedan en el historial del repositorio.
- **1.ª vuelta:** un ajuste por liga, con mi lectura de cada liga.
- **2.ª vuelta:** el mismo ajuste, con tu lectura de las ligas.
- **3.ª vuelta (esta):** el nivel de cada club, como pediste. Las ligas no son
  parejas: con los mismos números, el jugador de River va antes que el de
  Riestra, y lo mismo afuera.

Datos:
- la planilla (revisión 191; las 11 filas siguen iguales en la 209):
  `libres-planilla-2026-11-30.json`;
- las carreras de Andujar y Pérez, copiadas de tus capturas:
  `carreras/andujar.json` y `carreras/perez.json`.

## En pocas palabras

| Jugador | Club | Hoy | 2.ª vuelta | **Ahora** |
|---|---|---|---|---|
| Mateo Retegui | Al-Qadsiah | 67 | 75 | **75** |
| Alan Varela | Porto | 59 | 71 | **72** |
| Rodrigo Garro | Corinthians | 53 | 70 | **71** |
| Esequiel Barco | Spartak Moscú | 56 | 67 | **68** |
| Miguel Borja | América | 53 | 66 | **67** |
| Nicolás de la Cruz | Flamengo | 65 | 64 | **65** |
| Pablo Vegetti | Cerro Porteño | 53 | 63 | **63** |
| Juan Ignacio Nardoni | Gremio | 53 | 59 | **59** |
| Augusto Batalla | Rayo Vallecano | 56 | sale | **sale** (cinco grandes ligas) |
| Mariano Andujar | — | 53 | retirado | **retirado, retiro 2023**, con su carrera |
| Rafael Pérez | — | 53 | retirado | **retirado, retiro 2025**, con su carrera |

## El nivel de cada club: ¿como qué club de acá?

En vez de un ajuste por liga, ubico cada club en la tabla de los clubes
argentinos: ¿a qué club de acá se parece por su fuerza? Con eso, el modelo
general hace lo mismo que con los de acá.

**Cuánto pesa el club en el modelo.** Con los mismos números, un jugador de
Boca da casi 6 puntos más que uno de Riestra si no se cuenta el valor de
mercado, y unos 3,5 si se cuenta. Es lo que ya está en la escalera (River
antes que Riestra). Para los clubes que están arriba de los grandes de acá,
el modelo estira un poco más allá de Boca.

| Club | Como qué club de acá | Por qué |
|---|---|---|
| Porto | **Arriba de Boca** | Juega con los grandes del mundo; a los mejores de acá les costaría mucho ganarle (tu lectura). |
| Flamengo | **Arriba de Boca** | De los mejores del continente en los últimos cinco años, con Palmeiras; campeón de América el año pasado, semifinalista este año. |
| América | **Como Boca** | El club más grande de México, una liga al nivel de la nuestra. |
| Corinthians | **Como Lanús** (provisorio) | No sé dónde terminó este año. Un grande de Brasil, donde hasta los de abajo cuestan. |
| Gremio | **Como Lanús** | Pelea el descenso en Brasil, pero a un equipo argentino le costaría ganarle (tu lectura). |
| Spartak Moscú | **Mitad de tabla (como Huracán)** | Un grande de una liga que quedó menor. No sé dónde terminó. |
| Al-Qadsiah | **Mitad de tabla** (provisorio) | No sé su nivel. A Retegui no le cambia: lo fijaste entre 74 y 75. |
| Cerro Porteño | **Como Banfield** | Un grande de una liga más débil. |

**Para los próximos:** si en las Notas de la planilla anotás dónde terminó el
club en su liga (o a qué club de acá se parece), lo ubico mejor.

## Tu pregunta de antes: ¿el modelo realmente le dio 72 o más a Garro y a Barco?

**Sí, pero hay cosas que lo inflan.**

| Jugador | Números | Con valor | Qué lo empuja | Los de la escalera con números parecidos |
|---|---|---|---|---|
| Garro | 71,7 | 73,5 | Los minutos: 3738', más que cualquier mediapunta de acá (el que más tiene es Galván, con 3250'), porque en Brasil se juegan más partidos por año. Contando sus partidos como en el calendario argentino (80-90 %), da 70 a 72,7. También pesan las 13 asistencias, el Sofascore 7,11 y los 12 M€ | Mediana 67 (de 63 a 73): Zelarayán 71, Matías Fernández 70, Nacho Fernández 69, Galván 67, Salvio 66 |
| Barco | 67,8 | 71,1 | El Sofascore 7,45 (con 7,00 daría 65,4 y 68,8) y los 16 M€ | Mediana 66 (de 60 a 74): Tiago Palacios 69, Pellegrini 66, Molinas 66, Moreno 66 |

Estas cifras son con un equipo promedio de acá. Abajo, cada uno va con el
club que le toca.

## Mediocampistas

| Jugador | Puesto | Modelo con su club (números / con valor) | OVR | Por qué |
|---|---|---|---|---|
| Alan Varela | G (pivote) | 57 / 61 | **72** | Es el pivote del Porto. Este semestre rota: 13 PJ, 6 de titular, 596', Sofascore 6,60. El modelo solo ve eso. Pero fue titular el año pasado (45 PJ, 3053'), vale 28 M€ y estuvo en la Selección los últimos tres años, como suplente. Con un club arriba de los grandes de acá, queda claramente arriba de Ibarra (ROS, 70), el mejor pivote después de Paredes. Mismo valor que Arce (INR, 72), en otro puesto. |
| Nicolás de la Cruz | SG (mediocentro) | 55 / 57 | **65** | Suplente este año en el Flamengo (26 PJ, 20 desde el banco, 681'), pero titular del Flamengo campeón de América el año pasado. Vale 7 M€. Entre los suplentes del mejor equipo del continente, no de uno de acá. Como Aliendro (VEL, 65) y Adrián Sánchez (BEL, 65); arriba de Fausto Vera (RIV, 64). Pasa de mediapunta a mediocentro (Transfermarkt). |
| Juan Ignacio Nardoni | G (pivote) | 56 / 59 | **59** | Titular cuando estuvo sano: 28 PJ, 21 de titular, 1560'. Se perdió partidos por dos lesiones en el muslo y una en la rodilla. Sofascore 6,58. Gremio, como un Lanús de acá. 7 M€, y River y Racing lo quieren para 2027. Como Peña Biafore (LAN, 59) y Sforza (TAL, 59). |

## Ofensivos

| Jugador | Puesto | Modelo con su club (números / con valor) | OVR | Por qué |
|---|---|---|---|---|
| Rodrigo Garro | PG (mediapunta) | 71 / 73 (con el calendario argentino) | **71** | Temporada completa en el Corinthians: 54 PJ, 41 de titular, 3738', 3 goles y 13 asistencias. Sofascore 7,11, y cuatro años seguidos arriba de 7. 12 M€. Como Zelarayán (BEL, 71; 5+6, 7,04) y Villa (BOC, 71; 5+17, 7,18); abajo del 72 que te hacía dudar. Si el Corinthians está arriba en Brasil, podría ser 72. Pasa de pivote a mediapunta. |
| Esequiel Barco | PG (mediapunta) | 68 / 71 | **68** | Titular cuando estuvo sano (11 de 12; se perdió partidos por lesión): 2 goles y 5 asistencias en 919', medio año. Sofascore 7,45 en un grande de una liga menor, como un club de mitad de tabla de acá. 16 M€. Como Lanzini (VEL, 68; 6+4, 7,11) y Alex Luna (INS, 68); arriba de Molinas (DYJ, 66; 7,27). Pasa de extremo a mediapunta. |

## Delanteros

| Jugador | Puesto | Modelo con su club (números / con valor) | OVR | Por qué |
|---|---|---|---|---|
| Mateo Retegui | F | 72 / 75 | **75** | 10 goles y 2 asistencias en 1116' (15 PJ, medio año), Sofascore 7,32, el valor más alto (30 M€). Fue capocannoniere en Italia. Lo pusiste entre 74 y 75; el 74 es de Almada, así que va al 75, que está libre: entre Montiel (76) y Almada (74). |
| Miguel Borja | F | 67 / 67 | **67** | En el América (como Boca) desde el 20/08: 12 PJ (5 de titular), 584', 7 goles, Sofascore 6,94. En tres meses, la mitad de los goles de Vegetti en el año (1,08 cada 90 minutos contra 0,34). Del semestre en Emiratos no hay datos. Como Driussi (RIV, 67; 9 goles en 1757', medio año) y Caicedo (HUR, 67). |
| Pablo Vegetti | F | 67 / 66 | **63** | Titular todo el año en el Cerro Porteño: 51 PJ, 47 de titular, 4017', 15 goles y 3 asistencias (8 en los 20 partidos del Clausura). Queda abajo del modelo, que premia el volumen: jugó todo. Pero hizo un gol cada 270 minutos, con Sofascore 6,55, en un grande de una liga más débil. Cuatro puntos abajo de Borja, como dijiste. Como Molina (ARG, 63; 5+3 en 2493', 6,57). La edad (38) no se castiga. |

## Los retirados y su carrera

### Andujar

- Retiro 2023, nacimiento 1983, 196 cm.
- Sale la fila vacía de 2026 con Estudiantes.
- Nota con sus totales.

**La captura cierra con tu nota:**
- La fila "Total" da 754 convocatorias, 664 PJ, 693 goles recibidos, 243
  vallas invictas y 59.664'. Mis sumas, fila por fila, dan lo mismo.
- Por club también cierra: Huracán 9, Palermo 21, Estudiantes 458, Catania
  149 y Napoli 27.
- La captura no muestra los escudos, así que saqué el club por la temporada y
  la competición.

Lo que se cargaría:
- Las temporadas partidas, con el año en que terminan.
- Titular = partidos − entró. Las 664 fueron de titular, salvo una en el
  Palermo.

| Temporada | Club | PJ | Titular | Minutos reales | Recibidos | Vallas |
|---|---|---|---|---|---|---|
| 2003 | HUR | 7 | 7 | 612 | 16 | 1 |
| 2005 | HUR | 2 | 2 | 180 | 3 | 0 |
| 2007 | EST | 37 | 37 | 3330 | 29 | 17 |
| 2008 | EST | 54 | 54 | 4920 | 52 | 18 |
| 2009 | EST | 50 | 50 | 4455 | 42 | 22 |
| 2012 | EST | 18 | 18 | 1620 | 21 | 6 |
| 2016 | EST | 15 | 15 | 1350 | 9 | 8 |
| 2017 | EST | 35 | 35 | 3150 | 32 | 20 |
| 2018 | EST | 37 | 37 | 3330 | 34 | 14 |
| 2019 | EST | 32 | 32 | 2880 | 30 | 11 |
| 2020 | EST | 36 | 36 | 3240 | 37 | 11 |
| 2021 | EST | 38 | 38 | 3420 | 39 | 13 |
| 2022 | EST | 52 | 52 | 4680 | 56 | 18 |
| 2023 | EST | 54 | 54 | 4852 | 39 | 26 |

Hiato:
- 2004;
- 2006 (Palermo);
- 2010-2014 (Catania, más el semestre de 2012);
- 2015 (Napoli; ese año, en Estudiantes, solo fue convocado).

### Rafael Pérez

- Retiro 2025 y nacimiento 1990 (lo confirmaste).
- Nota con sus totales.

**La captura cierra con tu nota, pero con los clubes al revés de como los
describiste.** Las cuatro filas de arriba (todas de 2023, incluida la Liga
Profesional de 2128') suman 52 PJ y 4603': son de **San Lorenzo**. Las de
abajo (2020-2022) suman 112 PJ y 9512': son de **Talleres**. Así dan los
totales de tu nota. Hizo **dos goles en cada club**: eso responde la duda.

La captura no trae el encabezado de las columnas. Saqué el orden por
coherencia con los minutos: tarjetas, después entró y después salió. Es
seguro: con el otro orden, en la Copa Maradona 2020 habría entrado 4 veces
desde el banco en 5 partidos y aun así habría jugado los 450 minutos, que es
imposible.

| Temporada | Club | PJ | Titular | Minutos reales | Goles |
|---|---|---|---|---|---|
| 2020 | TAL | 23 | 23 | 2058 | 0 |
| 2021 | TAL | 42 | 40 | 3596 | 2 |
| 2022 | TAL | 47 | 43 | 3858 | 0 |
| 2023 | SLO | 52 | 52 | 4603 | 2 |

Hiato: todo lo del exterior (313 PJ).

### Cómo entrarían al juego

- **Partidos y titularidades:** tal cual, una fila por temporada y club, con
  todas las competiciones juntas, como el Rendimiento de los planteles de
  2026.
- **Minutos y puntos:** quedan vacíos hasta la escala de la fase 3. El juego
  los muestra en blanco, como en sus ligas históricas. Los minutos reales y
  los goles quedan guardados en los datos.
- **En la nota de cada uno:** los totales de la carrera y los goles recibidos
  y vallas invictas de Andujar.

## Dudas para vos

1. **¿Te cierra cómo ubiqué cada club?** Sobre todo los que no sé cómo les fue
   este año: Corinthians, Spartak y Al-Qadsiah.
2. **¿Aplico ya estos 11 en una versión nueva** (v2.32.9), o espero a que
   cargues más libres? Vi que ya completaste a Roger Martínez y empezaste con
   Romero: los valoro cuando me avises.

## Lo que cambia además del OVR (al aplicar)

- **Puestos:**
  - Garro: pivote → mediapunta.
  - Barco: extremo → mediapunta.
  - De la Cruz: mediapunta → mediocentro.
- **Nacimientos:** Retegui 1999 (el archivo dice 2000), Vegetti 1988 (1989) y
  Andujar 1983 (1984). Pérez sigue en 1990.
- **Draft de Vegetti:** Villa San Carlos 2012 (VSC está en el archivo, como
  club inactivo). Hoy dice 2013, sin club.
- **Alturas** de la planilla:
  - Retegui 186, De la Cruz 167, Varela 177, Barco 166, Nardoni 180;
  - Borja 184, Vegetti 187, Garro 174 (el archivo le tenía 152), Andujar 196
    y Pérez 186.

## Cómo se verificó

- **La planilla** leída con el conector (revisión 191).
- **El modelo general**, ajustado sobre los 870 de los planteles de la
  v2.32.8, con cada club del exterior en el lugar de un club de acá (su
  puntaje por partido en la tabla anual y su peso de copas):
  - error medio de 2,3 puntos con valor de mercado y de 2,7 sin él;
  - para Garro, probado también con el 80, 85 y 90 % de sus partidos;
  - para Barco, con Sofascore 7,00.
- **Los pares de cada uno** (mismo puesto, minutos parecidos ±25 % y goles
  más asistencias por partido parecidos), buscados en la escalera de la
  v2.32.8.
- **Las carreras**, copiadas fila por fila de tus capturas:
  - las sumas de Andujar dan exacto contra la fila "Total" de la captura, en
    todas las columnas;
  - las de Pérez, contra los totales por club de tu nota.
