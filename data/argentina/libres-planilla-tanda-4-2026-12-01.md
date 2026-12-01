# Revisión de libres: cuarta tanda de la planilla (01/12/2026)

Pedido del usuario: "Tengo algunos jugadores nuevos." Son las filas 23 a 32
de la planilla (revisión 640):
- 8 en actividad;
- 1 a las cinco grandes ligas (Ezequiel Fernández);
- 1 retirado (Boselli).

Además, en la fila 15 cargó las inferiores de Alemán: Defensor Sporting Club.

**Aplicada en la v2.34.1** con las respuestas del usuario (abajo, la propuesta
tal como se presentó). Los datos, tal cual:
`libres-planilla-tanda-4-2026-12-01.json` (con Chaves y Pratto).

## Lo que respondiste y cómo quedó

- **Andrada:** los números están bien → 62. La sanción no se cargó (no
  quedó dicho si sigue).
- **Pavón:** extremo, con lateral derecho de puesto secundario; "un −1" → **67**.
- **Lencioni (GEM):** "un −1" → **66** (pasa a la lista de tus valores).
- **Mac Allister:** vuelve en abril o mayo de 2027 → **22 partidos** de
  lesión.
- **Benavídez:** debutó en Tiro Federal de Morteros → sin draft (2013) y
  College "Club Tiro Federal y Deportivo Morteros", el nombre que ya tenían
  Hesar (INS) y Orsini (BAR).
- **Boselli:** capturas de Estudiantes y de Boca. Cierran exactas contra la
  fila Total de cada una (`carreras/boselli.json`). **Retiro en 2023, a
  confirmar:** es el último año de las capturas.
- **Chaves (fila 33), 55:** sin partidos en 2026 (el Sofascore de 2026 no
  vale, como avisaste); la mitad de la temporada pasada en el Panetolikos
  (16 PJ, 7,40) da 63 en el modelo. A mitad de camino: entre Mele (IND, 54)
  y Ayala (SAR, 56). "Sin autorización para jugar": 4 partidos, como lesión.
- **Pratto (fila 34), 50:** Coquimbo, arriba en Chile → como Riestra.
  Suplente que entra (31 de 45 partidos), 7 goles en 1463'. El modelo da 52;
  dos menos por la liga, como Valdez. Entre Cordero (ALD) y Canelo (ATU), 49,
  y Balboa (BAN, 51). College Boca (sus inferiores); el draft sigue TIG 2007.

Arreglo de la planilla, a pedido del usuario: las columnas de la temporada
pasada estaban en otro orden que las de 2026. Ahora van igual (PJ, goles,
asist., entró, minutos, Sofascore), con una columna nueva, "entró". Sus
datos se movieron con cada encabezado (revisión 641).

## Cómo se valoró

- **Modelo general**, ajustado sobre los 870 de los planteles (v2.34.0, escala
  abierta). Es el promedio del modelo con valor de mercado y el modelo sin él.
- **Cada club, como un club de acá:**

| Club | Como | Por qué |
|---|---|---|
| Gremio (peleó el descenso) | Lanús | Lo dijiste vos: Gremio e Internacional, como Lanús. |
| Athletico Paranaense (arriba) | River | Brasil, arriba en la tabla, sin ser de los gigantes (Palmeiras y Flamengo, como Boca). |
| Monterrey (arriba) | River | México, de los fuertes, un escalón abajo del América (como Boca). |
| Union Saint-Gilloise (campeón) | Boca | Campeón de Bélgica, juega la Champions. |
| Ascoli (Serie B de Italia, arriba) | Mitad de tabla | La segunda de Italia. Igual casi no jugó: el club pesa poco. |
| New England (MLS, arriba) | Mitad de tabla | La MLS va detrás de México y Brasil, como el Seattle de De la Vega. |
| Sportivo Trinidense (Paraguay, arriba) | Riestra | Paraguay está concentrada arriba y Trinidense no es de los grandes. Además, "estamos sobrevalorando a los de ligas chicas". |
| Temperley (Primera Nacional, arriba) | Estudiantes de Río Cuarto | El de arriba del ascenso, al nivel del último de Primera. |

- **Pares en la escalera** de su puesto, como siempre.
- **Temporada:**
  - México es bianual, como en Borja y Barreto: lo de Andrada es medio año.
  - La MLS es anual (de febrero a diciembre), como en De la Vega.

## En pocas palabras

| Fila | Jugador | Club → como | Hoy | Modelo | **Propuesta** |
|---|---|---|---|---|---|
| 31 | Kevin Mac Allister | Union SG → Boca | 46 | 68 (este medio año) · 77 (la temporada pasada) | **69**, lesionado |
| 26 | Cristian Pavón | Gremio → Lanús | 46 | 72 | **68** |
| 30 | Gastón Benavídez | Athletico → River | 46 | 66 | **65** |
| 27 | Esteban Andrada | Monterrey → River | 46 | 62 (la temporada pasada) | **62** (a confirmar) |
| 32 | Luca Langoni | New England → mitad | 46 | 61 | **60** |
| 23 | Bruno Valdez | Trinidense → Riestra | 48 | 57 | **55** |
| 29 | Gabriel Hauche | Temperley → ERC | 46 | 57 | **54** |
| 28 | Federico Gattoni | Ascoli → mitad | 46 | 48 | **48** |
| 24 | Ezequiel Fernández | Bayer Leverkusen | 48 | — | **Fuera** (cinco grandes ligas) |
| 25 | Mauro Boselli | — | 48 | — | **Retirado** (faltan datos) |

## Uno por uno

### Arqueros

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 27 | Esteban Andrada | **62** | Este medio año no sirve: 9 partidos y la sanción. La temporada pasada da 62. Como Rigamonti (GEM, 62) y Mansilla (UNI, 62), abajo de Reinatti y Marchiori (63). **Dos dudas** (abajo). |

### Centrales

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 31 | Kevin Mac Allister | **69** | Capitán del campeón de Bélgica, 12 M€ (más que cualquier central de acá) y Sofascore 7,51 en este medio año. La temporada pasada, 48 partidos y 7,09: el modelo da 77, pero lo bajo por la liga. Como Francisco Álvarez (ARG, 69) y Tomás Palacios (EST, 69), abajo de Di Lollo y Otamendi (70). |
| 23 | Bruno Valdez | **55** | Capitán, titular y 7,02, pero en un club del medio de Paraguay. Lo bajo dos del modelo por la liga, como con Vegetti y Cauteruccio. Como Conti (GIM, 55), otro central veterano; abajo de Zalazar (ALD, 57). |
| 28 | Federico Gattoni | **48** | Casi no juega desde 2023: 9' en el Sevilla y 277' de suplente en la Serie B. Lo que jugó en San Lorenzo pesa un poco (talento probado). Como Salomón (NOB, 48), central que juega poco en su club. |

### Laterales

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 30 | Gastón Benavídez | **65** | Titular en un Athletico que está arriba en Brasil, 5 asistencias y 6,98, 3,5 M€. Como Coronel (ROS, 65) y Cerato (INS, 65), abajo de Marcich (LAN, 66). |

### Ofensivos

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 26 | Cristian Pavón | **68** | Un año muy completo: 50 partidos, 3802' y 7,12, querido por la hinchada. El modelo da 72, pero 5 goles y 5 asistencias en 50 partidos es poco para un extremo, y el modelo premia mucho los minutos. Lo trato como a Villagra (Internacional, 65) y Garro (Corinthians, 70): arriba de Lencioni (GEM, 67), que tiene números parecidos en un club más flojo; como Sosa (68) y Cetré (EST, 68); abajo de Garro, que hizo 13 asistencias. |
| 32 | Luca Langoni | **60** | Rotación (12 veces desde el banco) y 3 goles con 7 asistencias en 1432'. Como Velasco (BOC, 60), que tiene un papel muy parecido; abajo de De la Vega (61), que fue titular en la MLS. |

### Delanteros

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 29 | Gabriel Hauche | **54** | Capitán, ídolo y de los mejores del ascenso: 9 goles y 4 asistencias en 1852', 6,98. Con Temperley al nivel del último de Primera, el modelo da 57, lo mismo que Antony Alonso (RIE, 54). Hauche tiene mejores números, pero en la segunda división. Como Alonso y Bruera (BAR, 54). La edad (40) no se castiga. |

## Los demás cambios

- **Puesto (el de Transfermarkt):**
  - Hauche pasa de extremo a delantero;
  - Langoni pasa de delantero a extremo;
  - Gattoni y Mac Allister quedan de central #2 (pie derecho).
- **Nacimiento corregido:**
  - Valdez, 1993 → 1992;
  - Hauche, 1987 → 1986;
  - Benavídez, 1996 → 1995;
  - Mac Allister, 1999 → 1997;
  - Boselli, 1986 → 1985.
- **Altura, la de la planilla:** Valdez 181, Pavón 174, Andrada 194,
  Gattoni 183, Hauche 169, Benavídez 175, Mac Allister 175, Langoni 175 y
  Boselli 181.
- **College:**
  - el de su club de draft, como siempre;
  - Alemán: Defensor Sporting Club;
  - Valdez ya tenía el Sol de América.
- **Capitanes** (Valdez, Mac Allister y Hauche): rasgo ganador y arquetipo de
  capitán, como en los planteles. Para eso hay que sumarlo a la carga de los
  libres.
- **Mac Allister:** el padre (Carlos) y el hermano (Francis) ya están
  vinculados en el archivo. Alexis está en la Premier: queda afuera.

## Lo que necesito de vos

1. **Andrada, dos datos para confirmar:**
   - Sus números de la temporada pasada (31 partidos, 2790' y 7,21) son
     idénticos a los de Rigamonti (GEM) este año.
   - Su valor (150 mil €) es el mismo que el de Valdez.
   - ¿La sanción sigue? Si sigue, la cargo como lesión, con los partidos
     que le falten.
2. **Pavón:**
   - Opción A, la recomendada: extremo, que es el puesto de Transfermarkt, con
     lateral derecho de puesto secundario.
   - Opción B: lateral.
   - El OVR es el mismo en las dos.
3. **Mac Allister:** ¿cuándo se rompió los ligamentos?
   - Sin el dato, calculo unos 7 meses desde octubre: vuelve en mayo de 2027.
   - Eso son 24 partidos.
4. **Benavídez:** ¿en qué club debutó en 2013?
   - Si fue en Tiro Federal de Morteros: sin draft y College Tiro Federal.
   - Si fue en Talleres: draft TAL 2013.
5. **Boselli:**
   - el año del retiro;
   - las capturas de su carrera, como con Lema y Romero, si querés que tenga
     su historia en los clubes de acá.
