# Fase 3: cómo guarda el juego la carrera de un jugador (30/11/2026)

Pedido del usuario: "¿Podrías revisar cómo se cargan las estadísticas de los
jugadores retirados y/o cómo se cargan los datos históricos de la carrera de un
jugador? Como ejemplo, te adjunto una liga simulada hasta 2041 en un parche
antiguo. De este modo nos podemos ir preparando para la fase 3." El caso que lo
disparó: Mariano Andujar, retirado, en la planilla de libres.

**Solo análisis: el archivo no cambia** (sigue la v2.32.8).

## Lo que decidiste (30/11)

| # | Tema | Decisión |
|---|---|---|
| 1 | Andujar | Pasa a retirado **con la revisión de libres**, con retiro en 2023, nacimiento 1983, 196 cm, sin la fila vacía de 2026 y una nota con sus totales. El draft de Huracán en 2001 es correcto: queda. |
| 2 | Goles | **Como puntos, mezclados con los del motor.** La escala para pasarlos se arma en la fase 3. Ojo para esa escala: en el motor hasta los arqueros hacen puntos (unos 121 por temporada), así que tendrá que mirar el puesto. |
| 3 | Partidos, titularidades y minutos | Partidos y titularidades, **tal cual**. Los minutos los dejaste a mi criterio: van **en la escala del motor**, con la misma escala de la fase 3. Si no, la tabla de carrera mostraría 90 minutos por partido en los años reales y 46 en los simulados. Los minutos reales quedan guardados en los datos y en la nota. |
| 4 | Clubes que no están en el archivo | **Hiato:** esos años no se cargan y el juego los muestra como un hueco en la tabla, como los de Michael Jordan (1994 y 1999-2001). Ni "DNE" ni club "Exterior". A Andujar se le cargarían Huracán y Estudiantes; Italia queda como hiato, con los totales completos en la nota. |
| 5 | Carrera de los que siguen jugando | **Pendiente:** está explicado de nuevo al final ("La pregunta 5, más simple"). |
| 6 | Temporadas partidas | **El año en que terminan** ("09/10" → 2010). |

## En pocas palabras

- **Sí se puede cargar la carrera de un jugador antes de 2026.** El juego guarda
  una fila por temporada y por club, y acepta filas de cualquier año. Con ellas,
  la página del jugador muestra toda su carrera y el Salón de la Fama muestra
  sus números.
- **Pero los números reales y los del juego no están en la misma escala.** Un
  gol no es un punto del motor: un delantero simulado hace unos 900 puntos por
  temporada. Si se mezclan, los totales de carrera no se pueden leer.
- **Lo más delicado es el Salón de la Fama de los que siguen jugando.** Hoy el
  juego les "rellena" los años antes de 2026. Si se cargan esos años con datos
  reales, el relleno desaparece y casi ninguno entraría.
- **Para Andujar alcanza con algo simple:** pasarlo a retirado, con una nota en
  su página que guarde los totales de su carrera. Las filas por temporada
  pueden esperar a la fase 3.
- Hay 6 decisiones tuyas al final.

## Cómo guarda el juego a un jugador retirado

| Qué | Cómo lo guarda | Dónde se ve |
|---|---|---|
| Retirado | Equipo "retirado" y el año del retiro | Su página; la lista de retirados |
| Salón de la Fama | Una marca y el premio "Inducted into the Hall of Fame" con el año | Página del Salón |
| Carrera | Una fila por temporada y club (otra aparte para los playoffs). Cada fila trae partidos jugados, de titular, minutos, puntos, asistencias y el resto de los números del básquet, más la camiseta de ese año | Su página, el Salón de la Fama, los líderes de carrera, la historia de cada club |
| Ratings | Una fila por temporada jugada | Su página. Para los años viejos no hace falta |
| Premios propios | Una lista libre de año y nombre ("Once de Oro 1986") | Su página |
| Nota | Un texto libre arriba de su página (lo podés editar en el juego) | Su página |
| Muerte | El año (opcional) | Su página |

La historia de la liga y de los clubes va aparte:

- **Las temporadas de cada club:** ganados, empatados y perdidos, y las
  rondas de playoffs que ganó. El campeón es el que ganó las 4 rondas; el
  subcampeón, el que ganó 3.
- **Los premios de la liga** de cada año.
- **Las camisetas retiradas** de cada club.

La página "League History" arranca en el año más viejo que tenga cargado: no
depende del año de inicio de la liga. El código del juego prevé que se carguen
temporadas pasadas a mano.

## Lo que muestra la liga simulada hasta 2041

La miré solo para entender cómo guarda las cosas: no se importa nada, porque
es una liga simulada en un parche antiguo.

- **1946 retirados.** 1277 tienen filas de carrera: sus temporadas de 2026 a
  2040, por club, con playoffs aparte. Los otros 669 nunca jugaron (juveniles
  y libres que se retiraron sin equipo).
- **La carrera más larga** es la de Mateo Mendía (BAN, COL y PLA): 602
  partidos en 14 temporadas, retirado en 2039, con 5 premios.
- **Los 32 del Salón de la Fama** son los hechos a mano del archivo: sin
  filas de carrera, una sola fila de ratings y muchos premios propios
  (Maradona tiene 38). En 15 temporadas no entró ningún jugador simulado. Más
  abajo, en el cuidado 2, está por qué.
- **Andujar en esa liga** se retiró en 2026 después de jugar en Gimnasia:
  quedaron sus filas de ese año y nada de antes.
- **Escala del motor.** En 2035, el que más puntos hizo fue Dómina, con 1001
  en 43 partidos. Un arquero titular hace unos 121 por temporada. Los
  titulares juegan unos 46 minutos por partido (el máximo es 74), porque el
  motor rota como en el básquet: entre los 11 se reparten 990 minutos por
  partido.

## Lo que tiene hoy el archivo (v2.32.8)

- **64 retirados** (32 en el Salón). Ninguno tiene filas de carrera: solo
  premios propios y una fila de ratings.
- **Ningún club tiene temporadas antes de 2026.** No hay premios de la liga
  ni playoffs de años pasados.
- **Andujar** (pid 14) figura como libre con los datos de 2023:
  - nacido en 1984 y de 193 cm;
  - draft de HUR en 2001;
  - OVR 53, camiseta 21.
- **296 libres de 2023 tienen una fila vacía de 2026** con su club de entonces
  (0 partidos). La de Andujar es de Estudiantes. Viene de la v2.0. Al
  retirarlo hay que sacársela, porque si no el juego lo muestra en Estudiantes
  en 2026.

## Los cuatro cuidados

### 1. Escalas distintas

| Dato real | En el juego | ¿Se puede mezclar? |
|---|---|---|
| Partidos jugados | Partidos jugados | **Sí**, son lo mismo |
| Partidos de titular | Partidos de titular | **Sí** |
| Minutos | Minutos (90 por partido) | **A medias.** Un titular real juega unos 90 minutos por partido (Andujar: 59.664 en 664, 89,9) y uno simulado unos 46. Sus años reales se verían con el doble de minutos que los simulados |
| Goles | Puntos | **No.** Un delantero real hace 20 goles y uno simulado 900 puntos. En los totales de carrera los goles reales no pesarían nada y en la tabla por año se verían ridículos al lado |
| Asistencias | Asistencias | **No**, por lo mismo |
| Goles recibidos, vallas invictas, Sofascore, valor de mercado | No existen en el juego | Solo en la nota |

### 2. El Salón de la Fama de los que siguen jugando

Cuando alguien se retira, el juego suma su "valor" de cada temporada para ver
si entra al Salón. El umbral hoy es 39,6.

- **Hoy:** a los que llegaron a la liga antes de 2026, el juego les rellena los
  años que no ve. Supone que desde 5 años después de su draft tuvieron cada año
  una temporada igual a la mejor que jugaron acá.
- **Si se cargan sus años reales:** el relleno desaparece, porque el juego
  pasa a ver esos años, y las filas reales valen 0 (no traen ese "valor").

En la liga simulada hasta 2041, los que más cerca quedaron dependían del
relleno:

| Jugador | Sus años en la liga | Relleno | Total | Con sus años reales cargados |
|---|---|---|---|---|
| Nacho Fernández | −16,1 | 52,2 | **36,1** | −16,1 |
| Ángel Di María | −18,3 | 52,5 | **34,1** | −18,3 |
| Manuel Lanzini | −16,0 | 38,7 | **22,7** | −16,0 |
| Leandro Paredes | −20,3 | 39,3 | **19,0** | −20,3 |

Ese cálculo es de un parche antiguo; con el archivo de hoy los números
cambian. Lo que importa es la idea: **cargar los años reales de un jugador
activo le cierra el Salón**, salvo que las filas lleven un valor estimado. Lo
mismo pasa con las camisetas retiradas que decide la IA, que usan ese mismo
valor.

Si se elige cargar ese valor estimado, se calcularía para que el Salón quede
exactamente como hoy. Se vería como un número más en la tabla avanzada de su
página.

**A los retirados esto no les pasa:** el juego ya no los evalúa, así que su
carrera se puede cargar sin ningún efecto.

### 3. Clubes que no están en el archivo

Andujar jugó en Catania, Napoli y Palermo. Cada fila necesita un club, y hay
tres maneras:

| Opción | Cómo se ve | Contra |
|---|---|---|
| "DNE" (el club no existe) | La fila dice DNE | El Salón de la Fama no cuenta esas filas |
| Un club "Exterior", inactivo | La fila dice EXT (o la sigla que elijas) | Aparece en la lista de clubes para expansión, como los 139 inactivos de hoy |
| Cada club del exterior, inactivo | La fila dice NAP, PAL… | Lo mismo, con muchos clubes más |

El "equipo del exterior" es la misma idea que se habló para los jugadores de
las cinco grandes ligas (TRASPASO §7.3). Ahora sé que el juego lo acepta para
las filas de carrera.

### 4. Las páginas por año arrancan en 2026

- **Desde el primer año cargado:** la carrera de cada jugador, los líderes
  de toda la carrera, el Salón de la Fama y la historia de la liga y de los
  clubes.
- **Desde 2026 (el año de inicio):** los líderes de cada año y las
  estadísticas por temporada de la liga.

Se podría bajar el año de inicio, como hace el juego con sus ligas
históricas. Pero eso también borra el relleno del Salón para todos (cuidado
2). No lo recomiendo.

## El caso Andujar

**Lo que cargaste en la planilla** (convención de retirados que anotaste):

| Dato | Valor |
|---|---|
| Nacimiento | 30/07/1983 (el archivo dice 1984) |
| Altura | 196 cm (el archivo, 193) |
| Valor máximo | 4,5 M€, el 18/06/2013 |
| Carrera | 664 PJ, todos de titular, 59.664' |
| Goles recibidos | 693 (lo cargaste en negativo) |
| Vallas invictas | 243 (en la columna de asistencias) |
| Retiro | Enero de 2024 |
| Clubes | Estudiantes 458 (segundo en la historia del club), Catania 149, Napoli 27, Palermo 21, Huracán 9 |
| Selección | 11 partidos con la Selección Argentina |

**Control:** 458 + 149 + 27 + 21 + 9 = 664, justo el total de partidos. Los
clubes cierran.

### Propuesta en dos pasos

**Paso 1, con la revisión de libres (ahora):**

- Pasa a retirado, con retiro en **2023**. Es su última temporada jugada:
  dejó en enero de 2024, antes de que empezara el torneo.
- Nacimiento 1983 y altura 196 cm (en pantalla, 6'5").
- Sale la fila vacía de 2026 con Estudiantes.
- Su fila de ratings pasa a 2023. Su OVR solo se ve en su página: queda en 53,
  salvo que quieras otro.
- Una **nota** en su página con lo que el juego no tiene: los totales de
  carrera, goles recibidos, vallas invictas, valor máximo, partidos por club y
  Selección.

Así queda bien en el juego y no se toca nada más.

**Paso 2, en la fase 3:**

Una fila por temporada y club con partidos jugados, de titular, minutos (si
decidís que van) y camiseta. Estudiantes y Huracán ya están en el archivo; los
de Italia, según la opción del cuidado 3. Su página mostraría la carrera año
por año. Para eso necesito su Rendimiento por temporada (la captura de
Transfermarkt de toda la carrera), como hacés con los planteles.

### Su draft

En el archivo figura con draft de Huracán en 2001: lo confirmaste (30/11).

## Para la fase 3, lo que necesitaría de vos

- **Para cada jugador con historia** (retirado o activo, cuando decidas
  cargarlos): el Rendimiento por temporada de Transfermarkt, con partidos,
  titular o entró, minutos, goles y asistencias (arqueros: goles recibidos y
  vallas invictas). Por club y por año.
- **Para los campeones de cada año:** la lista de campeón y subcampeón.
  - Argentina tuvo años con dos campeones (Metropolitano y Nacional; Apertura
    y Clausura) y el juego tiene uno por temporada: hay que elegir cómo
    contarlos.
  - Los otros títulos pueden ir como premios de la liga o del jugador, como ya
    tienen los 32 del Salón.
- **Para el Salón de la Fama:** quiénes entran y en qué año. Hoy están los
  32 hechos a mano.

## Las preguntas que te hice (respondidas arriba, salvo la 5)

1. **Andujar:** ¿el paso 1 con la revisión de libres? ¿Retiro en 2023?
2. **Goles en los años reales:** ¿solo en la nota (recomiendo esto) o como
   puntos, mezclados con los del motor?
3. **Minutos en los años reales:** ¿van (son reales, pero el doble que los del
   motor) o solo partidos y titularidades?
4. **Clubes del exterior:** ¿DNE, un club "Exterior" inactivo o cada club
   inactivo?
5. **Historia de los que siguen jugando:**
   - (a) por ahora, carrera solo para los retirados (recomiendo esto);
   - (b) también los activos, con un valor estimado que deja el Salón como
     hoy;
   - (c) los activos sin valor, y el Salón a mano.
6. **Temporadas partidas** (Europa, y Argentina hasta 2014: "09/10"): ¿se
   anotan con el año en que terminan (2010) o con el año en que empiezan
   (2009)? Recomiendo el año en que terminan.

## La pregunta 5, más simple

Supongamos que Di María se retira durante tu partida. El juego decide si
entra al Salón de la Fama: le pone una **nota a cada temporada que jugó** y las
suma. Si llega a 39,6, entra.

- **Esa nota no se carga en el archivo:** la calcula el juego con lo que pasó
  en los partidos simulados.
- **De los años antes de 2026 el juego no sabe nada, y hoy les inventa la
  nota.** Supone que fue tan bueno como en su mejor año en la liga, desde 5
  años después de su draft. A Di María le cuenta 15 años con la nota de su
  mejor temporada.
- **Si cargamos su carrera real, el juego deja de inventar,** porque ya "ve"
  esos años. Pero esas filas llegan sin nota y valen cero. Di María pasaría de
  rozar el Salón a no tener ninguna chance.
- **A los retirados como Andujar no les pasa nada:** el juego ya no los
  evalúa.

Opciones:

- **(a) Por ahora, carrera solo para los retirados (recomiendo esto).** Nadie
  que sigue jugando pierde nada. Las carreras de los activos se cargan cuando
  esté la escala de la fase 3, eligiendo entonces (b) o (c).
- **(b) Carrera también para los activos, con una nota estimada por año.** Se
  calcula para que el Salón quede como hoy, y conviene armarla junto con la
  escala de puntos.
- **(c) Carrera para los activos, sin nota.** El Salón de los que hoy juegan
  queda a mano: en el juego, con God Mode, el editor del jugador tiene la
  casilla del Salón de la Fama.

## Cómo se verificó

- **El código del juego** (la copia de este repositorio; la página oficial
  puede tener cambios menores):
  - cómo arma la página del jugador y la del Salón (`processPlayersHallOfFame.ts`);
  - el Salón de la Fama (`madeHof.basketball.ts`) y las camisetas retiradas
    (`checkJerseyNumberRetirement.ts`);
  - la historia de la liga (`historyAll.ts`) y los líderes (`leaders.ts`,
    `leadersYears.ts`);
  - cómo carga las carreras de sus ligas históricas
    (`realRosters/formatPlayerFactory.ts`);
  - el esquema oficial de archivos de liga: acepta la nota, el año de
    muerte, las filas de carrera de cualquier año y las temporadas de cada
    club.
- **La liga simulada hasta 2041** que mandaste: leída, sin importar nada.
  - Retirados contados por tipo.
  - Escala de puntos y minutos de 2035 y 2039.
  - El cálculo del Salón para cada retirado, con la regla del juego y el
    umbral de hoy (39,6).
- **El archivo v2.32.8:** retirados, filas de carrera, temporadas de los
  clubes y la ficha de Andujar.
- **La planilla de libres** (revisión 131): las filas de Andujar y Nardoni.
  A Nardoni no lo valoré: queda para cuando avises que la planilla está
  lista.
