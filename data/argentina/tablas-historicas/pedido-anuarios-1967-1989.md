# Pedido al proyecto "Anuarios": todo 1967-1989 en un solo archivo

Redactado el 02/12/2026 para que el usuario lo mande a su proyecto. El usuario
tiene anuarios hasta 1989 (desde 1990, no). Sirve para:
- las tablas, los títulos y el cara a cara de 1967-1989;
- las carreras de los jugadores (fase 3): partidos, titularidades, minutos y
  goles por temporada, y los récords de un partido.

---

Necesito armar **un solo archivo de Excel con todo lo que traen los anuarios
de 1967 a 1989**, igual que hiciste con 1932-1966
(`tablas_posiciones_1932_1966.xlsx` y `partidos_1932_1966.xlsx`). Esta vez van
juntos en el mismo archivo los equipos, los partidos y, como novedad, **los
jugadores**. Las hojas de tablas y de partidos llevan las mismas columnas que
antes, más unas pocas al final.

## Hojas

**1. "Torneos"**: una fila por torneo (Metropolitano, Nacional y cualquier
otro que el anuario cuente como Primera División).

| Columna | Qué va |
|---|---|
| Año | El del anuario. En las temporadas que empiezan un año y terminan el siguiente, como figura (por ejemplo "1985/86"). |
| Torneo | El nombre como figura en el anuario. |
| Formato | Corto: "todos contra todos", "dos zonas y fase final", "grupos y eliminación", etc. |
| Equipos | Cantidad de equipos. |
| Partidos | Cantidad de partidos. |
| Campeón | |
| Subcampeón | El perdedor de la final o el segundo de la tabla, según el torneo. |
| Puntos | Cuántos puntos daba ganar y empatar. Si los empates se definían por penales con puntos extra, cómo. |
| Descensos | Quiénes descendieron por ese torneo, si corresponde. |
| Página | |
| Observaciones | |

**2. "Todas"**: las tablas de posiciones. Mismas columnas que la hoja
"Todas" de 1932-1966, de "Año" a "Observaciones" (general, local y
visitante), más una columna final **"Zona"**: el nombre de la zona, grupo o
fase de esa tabla ("Única" si hay una sola). Si el anuario trae una tabla de
una fase final (un octogonal, por ejemplo), también va, con su zona.

**3. "Partidos"**: una fila por partido. Mismas 14 columnas que la hoja
"Partidos" de 1932-1966 (de "Año" a "Observaciones"), más al final:

| Columna | Qué va |
|---|---|
| Zona o fase | Como en la hoja "Todas"; para los cruces: "Cuartos", "Semifinal", "Final", etc. |
| Ida o vuelta | En los cruces de dos partidos. |
| Penales | Si se definió por penales, el resultado ("4-3", primero el local). |
| Público | Si figura. |
| Recaudación | Si figura. |

En "Tipo", además de "Liga", "Desempate" y "Final": "Eliminatoria" para los
cruces que no son la final, y "Promoción" si hubo.

**4. "Goleadores"**: la tabla de goleadores de cada torneo. Columnas: Año,
Torneo, Pos, Jugador, Club, Goles, De penal (si figura), Partidos (si figura),
Página.

**5. "Jugadores"**: todos los jugadores que actuaron, por año, torneo y club,
con su campaña.

| Columna | Qué va |
|---|---|
| Año, Torneo, Club | |
| Jugador | Como figura en el anuario. |
| Nombre completo | Si figura en algún lado. |
| Puesto | Si figura. |
| PJ | Partidos jugados. |
| Titular | Partidos de titular. |
| Entró | Partidos en que entró de suplente. |
| Goles | |
| De penal | |
| Expulsiones | |
| Página, Observaciones | |

**6. "Goles"**: los goles de cada partido. Columnas: Año, Torneo, Fecha, Local,
Visitante, Club (el que hizo el gol), Jugador, Minuto, Tipo ("jugada",
"penal", "en contra"), Página.

**7. "Formaciones"**: los que jugaron cada partido. Una fila por jugador y
partido: Año, Torneo, Fecha, Local, Visitante, Club, Jugador, "Titular" o
"Suplente", Entró (minuto), Salió (minuto), Expulsado (minuto), Página.

**8. "Clubes"**: una fila por club que aparece en 1967-1989.
- Columnas: nombre como lo usás en las otras hojas, nombre completo, ciudad,
  provincia, años en que jugó en Primera en el período, y otros nombres con
  que lo nombre el anuario.

**9. "Ascensos y descensos"**: Año, Club, "Ascendió" o "Descendió", cómo
(último puesto, promedios, promoción…), Página.

**10. "Notas anuario", "Controles" y "Resumen"**: como en 1932-1966.

## Reglas

1. **Nombres de los clubes:** los que ya estaban en 1932-1966, exactamente
   como en la hoja "Todas" de esa planilla (por ejemplo "Estudiantes (LP)" o
   "Gimnasia y Esg. (LP)"). Los nuevos (los del interior que jugaron los
   Nacionales, por ejemplo), siempre con el mismo nombre en todas las hojas y
   con su ciudad en la hoja "Clubes".
2. **Nombres de los jugadores:** el mismo jugador, escrito siempre igual en
   todos los años y en todas las hojas. Así se arma su carrera.
   - Si dos jugadores tienen el mismo apellido, distinguirlos como lo hace el
     anuario (por ejemplo con la inicial) y mantenerlo siempre igual.
   - Si en algún lado figura el nombre completo, ponerlo en "Nombre completo".
3. **Todos los partidos de cada torneo:** zonas, cruces, desempates,
   finales y promociones, cada uno con su "Tipo".
4. **No inventar nada:** si un dato no figura o no se lee, la celda vacía y la
   explicación en "Observaciones".
5. **Controles antes de entregar** (en la hoja "Controles", diciendo si cerró
   o no y por qué):
   - partidos contra tablas, por club: PJ, G, E, P, GF y GC, en general, de
     local y de visitante (como en 1932-1966);
   - goles: en cada partido, la hoja "Goles" suma el resultado (los goles en
     contra cuentan para el rival);
   - jugadores: por club y torneo, los goles de la hoja "Jugadores" suman los
     del club en la tabla (menos los en contra);
   - goleadores: coinciden con la hoja "Jugadores";
   - formaciones: 11 titulares por club en cada partido, y los PJ de cada
     jugador coinciden con la hoja "Jugadores".
6. **Formato:** una fila por dato, sin celdas combinadas, fechas dd/mm/aaaa y
   números como números.
7. **Si es mucho para una vez, por partes, siempre con el mismo formato:**
   - primero las hojas 1, 2, 3, 4, 8 y 9 (torneos, tablas, partidos,
     goleadores, clubes, ascensos y descensos);
   - después la hoja 5 (jugadores);
   - al final las hojas 6 y 7 (goles y formaciones).

   También se puede ir por años (1967-1972, 1973-1978, 1979-1984 y
   1985-1989). Al terminar, todo junto en un solo archivo.
8. **Si una hoja no se puede hacer** porque el anuario no trae esos datos
   (por ejemplo, las formaciones de algún año), dejarla vacía y decir en
   "Resumen" qué años faltan y por qué.

## Después

Si los anuarios de 1932 a 1966 traen datos de jugadores (goleadores,
formaciones, goles de cada partido o la campaña de cada jugador), hacer lo
mismo para esos años, en otro archivo:
- las hojas 4, 5, 6, 7 y 8, con las mismas reglas;
- las tablas y los partidos de esos años ya están: no hace falta repetirlos.

---

Cuando llegue, se carga así (nota para Claude, no va en el mensaje):
- **Tablas, títulos y cara a cara** de 1967-1989: como 1932-1966.
  - Habrá que adaptar `tablas-desde-xlsx.py` y `partidos-desde-xlsx.py`:
    columna "Zona" y las columnas nuevas de partidos.
  - Las tablas de cada año, con "torneos", como en 1936.
  - El recuento de puntos de los años con dos torneos (campeón del año,
    pendiente) sale de las tablas.
- **Carreras de los jugadores:** PJ, titularidades y goles por temporada y
  club (hoja 5, o la 7 si está).
  - Los minutos, de las formaciones (entró y salió).
  - El récord de goles en un partido, de la hoja 6.
  - Con eso, el modelo de la carrera completa (`fase3/modelo-carrera-2026-12-02.md`).
- **Goleadores de cada torneo:** premios de la temporada.
- **Clubes nuevos:** se ubican entre los 169 del archivo; los que no estén,
  hiato.
