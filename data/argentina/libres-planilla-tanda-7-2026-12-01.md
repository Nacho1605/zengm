# Revisión de libres: séptima tanda de la planilla (01/12/2026)

Pedido del usuario: "Quisiera que revises la planilla – creo que los
jugadores agregados son bastante interesantes." Son las filas 49 a 61
(revisión 1475):
- 11 en actividad;
- 1 a las cinco grandes ligas (Facundo Garcés, Alavés);
- 1 retirado (Lautaro Acosta).

**Aplicada en la v2.34.9** con los valores de Claude (como la tanda 6); el
usuario corrige. Los datos, tal cual: `libres-planilla-tanda-7-2026-12-01.json`.

## Cómo se valoró

- **Modelo general**, ajustado sobre los 870 de los planteles (v2.34.8, escala
  abierta): promedio del modelo con valor de mercado y sin él.
- **Carga topeada** en una temporada de acá (3060', 34 de titular), como en la
  progresión de los retirados: en Brasil y Ecuador se juegan muchos más
  partidos por año y el modelo premia los minutos. Sin el tope, López daba
  82, Báez 70 y Calleri 73.
- **Cada club, como un club de acá:**

| Club | Como | Por qué |
|---|---|---|
| Palmeiras (arriba, campeón de la Libertadores) | Boca | Lo dijiste vos: a la par de Boca, no encima. |
| Athletico Paranaense (arriba, sin copas) | River | Como con Benavídez. Sin copas este año: con o sin ellas da lo mismo (56). |
| São Paulo (mitad de tabla) | Lanús | Un grande de Brasil en la mitad; en Brasil los de abajo cuestan. |
| Internacional (peleó el descenso) | Lanús | Lo dijiste vos (como Villagra). |
| Inter Miami (MLS, arriba) | Mitad de tabla | La MLS va detrás de México y Brasil (como New England y Seattle). |
| Barcelona (Ecuador, arriba) | Banfield | Ecuador está concentrada arriba; uno de sus grandes, como Cerro Porteño. Y "estamos sobrevalorando a los de ligas chicas". |
| Independiente del Valle (Ecuador, campeón) | Lanús | El mejor de Ecuador, un escalón abajo de los nuestros de arriba. |
| San Martín de San Juan (Primera Nacional, mitad) | Estudiantes de Río Cuarto | Como el Racing de Córdoba de Centurión. |
| Berazategui (Primera C, campeón) | Más abajo que el ascenso | Cuarta división, sin datos: se lo mira por su temporada pasada. |

## En pocas palabras

| Fila | Jugador | Club → como | Antes | Modelo | **OVR** |
|---|---|---|---|---|---|
| 58 | José Manuel López | Palmeiras → Boca | 44 | 76 | **74** |
| 57 | Jonathan Calleri | São Paulo → Lanús | 44 | 70 | **70** |
| 56 | Johan Carbonero | Internacional → Lanús | 44 | 68 | **68** |
| 50 | Javier Báez | Barcelona (Ecuador) → Banfield | 44 | 63 | **61** |
| 49 | Bruno Zapelli | Athletico → River | 44 | 56 (67 la temporada pasada) | **59** |
| 51 | Enzo Díaz | São Paulo → Lanús | 44 | 57 | **57** |
| 54 | Gonzalo Luján | Inter Miami → mitad | 44 | 57 | **57** |
| 53 | Facundo Mura | Inter Miami → mitad | 44 | 55 | **56** |
| 59 | Juan Cazares | Independiente del Valle → Lanús | 44 | 63 (la temporada pasada) | **54**, lesionado |
| 55 | Guillermo Acosta | San Martín (SJ) → ERC | 44 | 49 | **49** |
| 61 | Leonel Miranda | Berazategui (Primera C) | 44 | 43 (la temporada pasada) | **42** |
| 52 | Facundo Garcés | Alavés | 44 | — | **Fuera** (cinco grandes ligas) |
| 60 | Lautaro Acosta | — | 44 | — | **Retirado** (faltan las capturas de su carrera) |

## Uno por uno

### Centrales

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 50 | Javier Báez | **61** | Titular todo el año en el Barcelona (48 partidos, 4295', 7,02) y campeón con Junior en 2025. El modelo da 63 con Barcelona como Banfield. Su 7,02 vale menos que el de Laso (TIG, 63, también de 36 años y 7,02), que lo hace en la Argentina. Como Muñoz (GEM, 61) y Galván (INS, 61), centrales veteranos y titulares. Pasa a llamarse **Javier** (tu nota). |
| 54 | Gonzalo Luján | **57** | Rotación en el Inter Miami, de central (en el archivo era lateral): 29 partidos, 2002', 6,59, 2 M€. El modelo da 57. Como Zalazar (ALD, 57) y Suárez (SAR, 57). FC (pie derecho). |

### Laterales

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 51 | Enzo Díaz | **57** | Rotación en el São Paulo: 24 partidos, 1839', 6,54, 3 M€. El modelo da 57. Lateral izquierdo, como De Ritis (SLO, 57) y Maidana (TAL, 57). |
| 53 | Facundo Mura | **56** | Rotación en el Inter Miami: 34 partidos (18 entrando), 1727', sin goles ni asistencias, 6,52. El modelo da 55; uno más por lo que dijiste ("un muy buen lateral derecho de rotación, siempre cumplidor") y su 2025 en Racing (59 en el modelo). Como Godoy (IND, 56) y Román (DYJ, 56). |

### Mediocampistas

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 55 | Guillermo Acosta | **49** | Titular en San Martín de San Juan, del medio de la Primera Nacional: 27 partidos, 1507', 6,82. El modelo da 49. Como Céliz (RIE, 49), otro veterano titular. Pasa a mediocentro (SG), con lateral derecho y pivote de secundarias (tu nota: "polivalente"). El récord de partidos en Atlético Tucumán no se pierde: va en la valoración, pero el modelo ya lo deja donde rinde hoy. |
| 61 | Leonel Miranda | **42** | Capitán y campeón en la Primera C, sin datos. La temporada pasada, 13 partidos y 432' entre Banfield y San Telmo: el modelo da 43. Como Bochi (ALD, 42) y Augusto Solari (UNI, 42), veteranos que casi no juegan en Primera. Pasa a mediocentro (SG). |

### Ofensivos

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 56 | Johan Carbonero | **68** | Titular en el Internacional: 42 partidos, 7 goles y 6 asistencias, 2772', 6,90, 7 M€; internacional con Colombia. El modelo da 68. Arriba de Pavón (Gremio, 67), con más goles y asistencias en menos minutos; como Cetré (EST, 68) y Luna (INS, 68). |
| 49 | Bruno Zapelli | **59** | Rotación en el Athletico: 33 partidos (20 entrando), 1336', 1 gol y 2 asistencias, 6,73, 4,5 M€. El modelo da 56 este año y 67 la temporada pasada (titular en el ascenso, 7,19). Como Millán (IND, 59), rotación de un grande; abajo de Langoni (60), que produjo más. Pasa a mediapunta (PG). |
| 59 | Juan Cazares | **54** | No jugó en 2026 (ligamentos). La temporada pasada, 36 partidos, 4 goles y 6 asistencias en 1892', 7,04: el modelo da 63. A mitad de camino, como Chaves y Cano. Como Lucas Castro (ALD, 54). **Lesionado 8 partidos** (estimado: no hay fecha). |

### Delanteros

| Fila | Jugador | OVR | Por qué |
|---|---|---|---|
| 58 | José Manuel López | **74** | Titular del campeón de la Libertadores: 64 partidos, 24 goles y 14 asistencias, 7,08, 30 M€; jugó el Mundial 2026. El modelo da 76 con el Palmeiras como Boca. El mejor centrodelantero de acá es de 71 (Merentiel, Arce); López está claramente arriba. Como Correa (RIV, 74), abajo de Retegui (75, valor tuyo). |
| 57 | Jonathan Calleri | **70** | Capitán e ídolo del São Paulo: 48 partidos, 18 goles, 3584', 6,82; vuelve de una rotura de ligamentos. El modelo da 70. Como Adrián Martínez (RAC, 70); abajo de Merentiel (BOC, 71), con números parecidos en un club más fuerte. Capitán: rasgo de ganador y arquetipo de capitán. |

## Otros cambios en el archivo

- **Año de nacimiento** según la planilla: Zapelli 2002, Báez 1990, Díaz 1995,
  G. Acosta 1988, Calleri 1993, López 2000, Cazares 1992.
- **Draft:** Báez IND 2010 (era 2012), Miranda IND 2013 (era 2015), Guillermo
  Acosta Juventud Unida de Gualeguaychú 2007 (era sin draft, 2008).
- **College:** Guillermo Acosta "Club Atlético Concepción (Tucumán)"; López
  Independiente (sus inferiores; debutó en Lanús); Cazares "Club Sport Norte
  América" (el nombre que ya tenía otro jugador). Los demás, el de su club de
  draft.
- **Alturas** de la planilla (Zapelli 183, Díaz 177, Luján 182, Carbonero 170,
  Calleri 181, López 190, Cazares 171).
- **Capitanes:** Calleri y Miranda.
- **Nombre:** Cristian Báez → Javier Báez (`nombreArchivo` en `libres-2026.json`,
  nuevo en `libres.ts`: con el nombre viejo se lo encuentra y se arma su forma).

## Lo que respondiste (v2.34.10)

- Báez +1 → **62**; Carbonero −1 → **67**; López, 74 está bien.
- Luján: los cuatro partidos son con la Selección mayor → **58** (+1 mío).
- Enzo Díaz: en 2025 fueron 52 partidos (no 27), 1 gol, 7 asistencias, 11
  entradas y 3811'. El modelo da 67 para ese año en River → **59** (como
  Zapelli: manda 2026, el año anterior empuja).
- Cazares: lesionado el 17/10/2025, operado; la recuperación se extendió y
  quizás empeoró → **16 partidos** (estimado).
- "Javier" Báez también en la planilla.
- Lautaro Acosta, con sus capturas de Boca y Lanús: retiro 2025, OVR 44,
  pico 67 (ver la bitácora de TRASPASO).

## Lo que quedaba (v2.34.9)

- **Lautaro Acosta:** retirado el 01/01/2026 (en el juego, retiro 2025, como
  Carlos Sánchez). Faltan las capturas de su carrera año por año para
  cargarlo con su progresión. Su hermano Rodrigo (1986) no está en el
  archivo: el lazo no se puede armar.
- **Dudas:**
  - Enzo Díaz, temporada pasada: 27 partidos y 3811 minutos no pueden ser
    (serían 141 minutos por partido). No cambia su valor (se usó 2026).
  - Cazares: ¿cuándo vuelve? Puse 8 partidos (fines de enero de 2027).
  - Luján, Selección: "Cuatro partidos desde 2024": ¿con la mayor?
  - López en 74 o a la par de Retegui (75).
