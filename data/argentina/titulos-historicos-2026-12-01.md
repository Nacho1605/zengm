# Títulos históricos y anillos: cómo se harían (01/12/2026)

Pregunta del usuario: "Estudiantes ganó los Apertura 2006 y 2010, y si no me
equivoco, Andújar y/o Boselli formaron parte de alguno de los dos. […]
Suponiendo que Estudiantes ganó una de esas dos temporadas: ¿cómo se haría
para que Boselli/Andújar aparezcan con un anillo? En el caso de poder
hacerse, te enviaré una lista con los campeones desde 1931."

**Se puede, desde el archivo, sin tocar el juego.**

**Aplicado en la v2.34.3** con la lista del usuario ("por el momento tenemos
esto asegurado al 100%"), copiada en `campeones.json`:
- **53 temporadas** con campeón y subcampeón: 1931-1935, 1937-1966, 1986-1991
  (1985/86 a 1990/91) y 2013-2024. En 1939, dos subcampeones (River y
  Huracán): en la historia de la liga el juego muestra uno solo; en la de cada
  club, los dos.
- **Títulos:** Boca 15, River 15, Racing 8, Independiente 6, San Lorenzo 3,
  Newell's 2, Vélez 2, Rosario Central 1 y Lanús 1.
- **Anillos:** ninguno todavía. De los 5 retirados con carrera, ninguno jugó
  el torneo de liga con el campeón de una de esas temporadas (las de
  Andujar y Boselli con Estudiantes están entre las pendientes).
- **Pendientes** (recuento del usuario): 1936, 1967-1985, 1992-2012, 2013/14 y
  2025.
- **Duda: 2013/14.** Con la regla del año en que termina cae en 2014, que ya
  es el Torneo de Transición (Racing). 2013 es de Vélez (2012/13). Hay que
  decidir dónde va.

**v2.34.4 (01/12):**
- **"Invalid season" arreglado:** la página de cada temporada pide una entrada
  de premios de ese año. Ahora la tienen las 53 temporadas con campeón, sin
  premios. El mejor récord es el de más puntos de la tabla, y en las
  temporadas sin tabla, ninguno.
- **Tabla de 1932** (captura del usuario): `tablas-historicas/1932.json`.
  - Los 18 clubes cargados con ganados, empatados y perdidos, de local y de
    visitante.
  - El armado controla cada fila (ganados + empatados + perdidos = jugados;
    local + visitante = total; puntos = 2 por victoria + empates) y los
    totales de la captura. El control encontró un error de copia mío en Ferro
    (goles recibidos de local y de visitante), corregido.
- **Antes de 2026:**
  - una sola zona, "Primera División";
  - 2 puntos por victoria hasta 1995, 3 desde 1995/96 (temporada 1996).
  - Es configuración con historia: desde 2026, las mismas zonas y los mismos
    puntos de siempre.
- **Lo que no se ve:** los goles a favor y en contra. El juego los guarda en
  las estadísticas de equipo de cada temporada. Quedan en las tablas para
  más adelante.

**v2.34.7 (01/12): 1936, la primera temporada con varios torneos.**
- **Tres torneos:** la Copa de Honor (campeón San Lorenzo, 28 puntos), la Copa
  Campeonato (River, 28) y la Copa de Oro, el partido entre los dos
  campeones: River 4-2 San Lorenzo, el 20/12/1936.
- **En el juego, un campeón por temporada:**
  - la temporada suma los dos torneos: 34 partidos por club, con local y
    visitante;
  - campeón: River, ganador de la final entre campeones;
  - subcampeón: San Lorenzo, que en la suma tiene más puntos (52 contra 49) y
    queda como "mejor récord";
  - es lo que el juego muestra cuando el que ganó la final no es el de más
    puntos.
- **Controles:** las dos tablas cierran contra sus totales, y cada campeón de
  torneo es el de más puntos del suyo.
- **La nota** de la temporada nombraba los tres torneos; sale en la v2.34.8
  (el usuario no quiere notas en las temporadas). Quedan en
  `tablas-historicas/1936.json`.
- **Otra forma posible:** campeón por puntos en la suma (San Lorenzo), sin
  contar la final. El usuario aceptó la propuesta (River, por la final) el
  01/12.

**v2.34.8 (01/12): tablas de 1932 a 1966; sin notas.**
- **Pedido del usuario:** "No me gusta que le pongas notas a las temporadas
  porque se ve extraño en el display", con la planilla de las tablas
  1932-1966.
- **Sin notas:** ninguna fila de temporada lleva "note".
- **35 tablas**, de la planilla (`tools/argentina/tablas-desde-xlsx.py`):
  general, local y visitante de cada club.
  - Cada fila y cada tabla cierran (ver la bitácora de TRASPASO).
  - 1932 y 1936 coinciden con lo copiado de las capturas.
- **Puntos descontados:** Banfield 1941 (16), Racing 1948 (4), River 1958
  (2). Quedan en las tablas; el juego no los puede mostrar (calcula los
  puntos con ganados y empatados), así que esos tres clubes figuran con más
  puntos que en el anuario.
- **Fusiones de 1934:** "Atlanta-Arg. Juniors" a Atlanta, con Argentinos
  aparte por sus 14 partidos; "Talleres (R.E.)-Lanús" a Talleres de
  Escalada. Aceptado por el usuario (01/12).
- **Campeones:** en las 35 el campeón de la lista es el de más puntos (o
  empatado arriba: 1932 River e Independiente, 1951 Racing y Banfield),
  salvo 1936 (la final).

**v2.34.11 (01/12): una final por temporada.**
- **Pedido del usuario:** "simular unos playoffs, aunque sea con resultados
  inventados". Su analizador toma el campeón solo de la llave de playoffs.
- **Antes de 2026:** playoffs de una ronda, la final a un partido entre el
  campeón y el subcampeón (1939: River, el primero de los dos). El campeón
  queda con 1 ronda ganada y el subcampeón con 0.
- **Resultados** en `finales-historicas.json`: el de 1936 es el real; los
  otros 53 son inventados y se reemplazan cuando lleguen los reales (pedido
  al proyecto: `tablas-historicas/pedido-partidos-1932-1966.md`).

**v2.34.12 (01/12): cara a cara y finales reales.**
- **Partidos 1932-1966** del proyecto del usuario: 9230. Cada club da su
  fila de la tabla (en general, de local y de visitante), salvo el reparto
  local/visitante de un partido de 1936 que ya trae el anuario.
- **Cara a cara en el juego** (página "Head-to-Head"): los partidos de liga
  de cada temporada y las finales.
- **Finales reales:** 1932 (River 3-0 Independiente, desempate), 1936 (Copa
  de Oro) y 1951 (Racing 0-0 y 1-0 Banfield). Las otras 51 siguen
  inventadas.

Abajo, la explicación tal como se dio.

## Cómo lo cuenta el juego (código de la página oficial)

- **Título de un club:** el juego lo lee de la fila de esa temporada del club
  (`teams[].seasons`). Es campeón si "ganó todas las rondas de playoffs".
  - La liga tiene 4 rondas de playoff, así que en esa fila va
    `playoffRoundsWon` = 4.
  - Así lo cuentan la historia del club ("N Championships") y la historia de
    la liga (columna del campeón). Se lee en `teamHistory.ts` y
    `historyAll.ts`.
  - El subcampeón, si se quiere, va con 3.
- **Hoy el archivo no tiene ninguna temporada anterior a 2026:** por eso
  Estudiantes figura con "0 Championships". Las únicas filas por club son las
  de 2026.
- **Anillo de un jugador:** es un premio en su ficha ("Won Championship",
  con la temporada).
  - En la historia del club, el anillo se cuenta solo si ese club fue
    campeón esa temporada.
  - El jugador aparece en esa lista solo si tiene partidos con el club; hoy
    lo tienen solo los retirados con carrera cargada.

## Lo que haría con la lista

1. **Una fila de temporada para cada campeón,** con 4 rondas ganadas y, si los
   das, sus puntos (ganados, empatados y perdidos). Si das el subcampeón, va
   con 3.
2. **El anillo a cada jugador que jugó el torneo de liga** con ese club esa
   temporada, según su carrera cargada.
   - Hoy eso alcanza solo a los 5 retirados con carrera.
   - Para los jugadores en actividad, si querés, con una lista aparte (no
     tienen carrera cargada, por la decisión del 30/11).
3. **Temporadas partidas:** el año en que terminan, igual que en las
   carreras.
   - El Apertura 2006 es la temporada 06/07, es decir, **2007**.
   - El Apertura 2010 es la 10/11, es decir, **2011**.
4. **Clubes que no están en el archivo:** esa temporada queda sin campeón
   (como el hiato de las carreras).

## Andujar y Boselli, con esa regla

- **Andujar:** jugó el Apertura y el Clausura 06/07 con Estudiantes (sus
  capturas). Si Estudiantes es el campeón de 2007, tiene anillo. En 10/11
  estaba en el Catania: el de 2011 no le toca.
- **Boselli:** no estuvo en ninguno de los dos.
  - En 06/07 jugaba en Boca.
  - En 10/11 sus capturas de Estudiantes no tienen torneo de liga. Solo
    tienen la Sudamericana 2011, que con la regla del año calendario cae en
    2011, pero se jugó en la segunda mitad del año.
  - Por eso el anillo va **solo a los que jugaron el torneo de liga** (Apertura,
    Clausura o el campeonato del año), no por partidos de copa.
- Boselli sí jugó con Estudiantes en 08/09 y 09/10. Si en tu recuento alguna
  de esas sale para Estudiantes, tendría anillo.

## La lista que necesito

Una línea por temporada, con el club por su abreviatura del archivo o por su
nombre. Por ejemplo:

```
1931 BOC
...
2007 EST (Apertura 2006; puntos: 45)
```

Si podés, sumá el subcampeón y los puntos. Con la lista armo los títulos en
una versión nueva y te muestro, club por club, cuántos quedan y qué jugadores
reciben anillo.
