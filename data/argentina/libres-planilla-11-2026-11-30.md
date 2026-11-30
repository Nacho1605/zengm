# Revisión de libres: los 11 de la planilla, con el nivel de cada liga (30/11/2026)

Pedido del usuario: "Evalúa a los 11 jugadores cargados [...] que tengas en
cuenta el nivel de la liga en la que juegan en comparación con la liga
argentina para darles más o menos OVR." Por ahora, solo los retirados llevan
carrera (pregunta 5 de `fase3-historia-2026-11-30.md`).

**Segunda vuelta, con tu devolución. Solo propuesta: el archivo no cambia**
(sigue la v2.32.8). Las cifras de la primera vuelta quedan en el historial del
repositorio.

Datos:
- la planilla (revisión 191): `libres-planilla-2026-11-30.json`;
- las carreras de Andujar y Pérez, copiadas de tus capturas:
  `carreras/andujar.json` y `carreras/perez.json`.

## En pocas palabras

| Jugador | Liga | Hoy | 1.ª vuelta | **Ahora** |
|---|---|---|---|---|
| Mateo Retegui | Arabia Saudita | 67 | 73 | **75** |
| Alan Varela | Portugal | 59 | 70 | **71** |
| Rodrigo Garro | Brasil | 53 | 73 | **70** |
| Esequiel Barco | Rusia | 56 | 72 | **67** |
| Miguel Borja | México | 53 | 63 | **66** |
| Nicolás de la Cruz | Brasil | 65 | 62 | **64** |
| Pablo Vegetti | Paraguay | 53 | 64 | **63** |
| Juan Ignacio Nardoni | Brasil | 53 | 59 | **59** |
| Augusto Batalla | España | 56 | sale | **sale** (cinco grandes ligas) |
| Mariano Andujar | — | 53 | retirado | **retirado, retiro 2023**, con su carrera |
| Rafael Pérez | — | 53 | retirado | **retirado, retiro 2025**, con su carrera |

## El nivel de cada liga (corregido con tu lectura)

| Liga | Comparada con la argentina | Ajuste |
|---|---|---|
| Portugal | Sexta liga de Europa: mejor | **+3** |
| Brasil | Al mismo nivel (las tres mejores del continente). Pero sus equipos de abajo son bastante mejores que muchos de acá: a un jugador de un equipo que pelea el descenso no se le resta nada | **0** |
| México | Al mismo nivel | **0** |
| MLS | Apenas detrás de esas tres (para cuando aparezca alguno) | **−1** |
| Arabia Saudita | No la comentaste: la dejo como estaba | **−1** |
| Rusia | Liga menor desde que la UEFA la excluyó | **−2** |
| Paraguay | Más débil | **−3** |

El ajuste va sobre lo que dicen los números de este año. El valor de mercado,
el año pasado, la Selección y el talento probado se pesan aparte.

## Tu pregunta: ¿el modelo realmente le dio 72 o más a Garro y a Barco?

**Sí, pero hay cosas que lo inflan.** Sin el ajuste de la liga:

| Jugador | Números | Con valor | Qué lo empuja | Los de la escalera con números parecidos |
|---|---|---|---|---|
| Garro | 71,7 | 73,5 | Los minutos: 3738', más que cualquier mediapunta de acá (el que más tiene es Galván, con 3250'), porque en Brasil se juegan más partidos por año. Contando sus partidos como en el calendario argentino (80-90 %), da 70 a 72,7. También pesan las 13 asistencias, el Sofascore 7,11 y los 12 M€ | Mediana 67 (de 63 a 73): Zelarayán 71, Matías Fernández 70, Nacho Fernández 69, Galván 67, Salvio 66 |
| Barco | 67,8 | 71,1 | El Sofascore 7,45 (con 7,00 daría 65,4 y 68,8) y los 16 M€ | Mediana 66 (de 60 a 74): Tiago Palacios 69, Pellegrini 66, Molinas 66, Moreno 66 |

En la primera vuelta les había sumado la liga (+2 a Brasil, +1 a Rusia): de
ahí el 73 y el 72. Con Brasil igual a la Argentina y Rusia como liga menor,
bajan.

## Mediocampistas

| Jugador | Puesto | OVR | Por qué |
|---|---|---|---|
| Alan Varela | G (pivote) | **71** | Este semestre rota en el Porto: 13 PJ, 6 de titular, 596', Sofascore 6,60. Pero es la sexta liga de Europa (+3) en uno de sus grandes. Fue titular el año pasado (45 PJ, 3053'), vale 28 M€ y estuvo en la Selección los últimos tres años, como suplente. Sube de 70 a 71: queda arriba de Ibarra (ROS, 70), el mejor pivote después de Paredes. Mismo valor que Zelarayán, Villa, Merentiel y Campaz. |
| Nicolás de la Cruz | SG (mediocentro) | **64** | Este año, suplente en el Flamengo: 26 PJ, 20 desde el banco, 681'. El año pasado fue titular del Flamengo campeón de América, y eso pesa más que en la primera vuelta. Vale 7 M€. Como Fausto Vera (RIV, 64), titular en River, y Waller (HUR, 64). Pasa de mediapunta a mediocentro (Transfermarkt). |
| Juan Ignacio Nardoni | G (pivote) | **59** | Titular cuando estuvo sano: 28 PJ, 21 de titular, 1560'. Se perdió partidos por dos lesiones en el muslo y una en la rodilla. Sofascore 6,58. Gremio pelea el descenso, pero en Brasil eso no resta. 7 M€, y River y Racing lo quieren para 2027. El modelo da 55 y 58; los de minutos parecidos, 55. Como Peña Biafore (LAN, 59) y Sforza (TAL, 59). |

## Ofensivos

| Jugador | Puesto | OVR | Por qué |
|---|---|---|---|
| Rodrigo Garro | PG (mediapunta) | **70** | Temporada completa en el Corinthians: 54 PJ, 41 de titular, 3738', 3 goles y 13 asistencias. Sofascore 7,11, y cuatro años seguidos arriba de 7. 12 M€. Con el calendario argentino, el modelo da 70 a 72; los de números parecidos, 67. Como Matías Fernández (INR, 70; 3086', 4+11, 6,81), con mejor Sofascore. Pasa de pivote a mediapunta. |
| Esequiel Barco | PG (mediapunta) | **67** | Titular cuando estuvo sano (11 de 12; se perdió partidos por lesión): 2 goles y 5 asistencias en 919', medio año. Sofascore 7,45, pero en una liga menor (−2). 16 M€. Como Valdés (VEL, 67; 4+7 en 1128') y Galván (RIV, 67). Arriba de Molinas (DYJ, 66; 7,27). Pasa de extremo a mediapunta. |

## Delanteros

| Jugador | Puesto | OVR | Por qué |
|---|---|---|---|
| Mateo Retegui | F | **75** | 10 goles y 2 asistencias en 1116' (15 PJ, medio año), Sofascore 7,32, el valor más alto (30 M€). Fue capocannoniere en Italia. Lo pusiste entre 74 y 75; el 74 es de Almada, así que va al 75, que está libre: entre Montiel (76) y Almada (74). |
| Miguel Borja | F | **66** | En el América desde el 20/08: 12 PJ (5 de titular), 584', 7 goles, Sofascore 6,94. En tres meses, la mitad de los goles de Vegetti en el año (1,08 cada 90 minutos contra 0,34), en una liga más difícil. Del semestre en Emiratos no hay datos. Como Copetti (ROS, 66) y Nicolás Fernández (BEL, 66; 7+5 en 1763'); arriba de Valencia (BOC, 64; 6+2 en 623'). |
| Pablo Vegetti | F | **63** | Titular todo el año en el Cerro Porteño: 51 PJ, 47 de titular, 4017', 15 goles y 3 asistencias (8 en los 20 partidos del Clausura). Sofascore 6,55. Liga más débil (−3). Tres puntos abajo de Borja. Como Molina (ARG, 63; 5+3 en 2493', 6,57). La edad (38) no se castiga. |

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

1. **El cuadro de ligas corregido:** ¿estás de acuerdo con Portugal +3,
   Rusia −2 y Arabia −1?
2. **¿Aplico ya estos 11 en una versión nueva** (v2.32.9), o espero a que
   cargues más libres en la planilla?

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
  v2.32.8:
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
