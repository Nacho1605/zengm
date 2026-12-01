# Pedido al proyecto "Anuarios": resultados partido por partido, 1932-1966

Redactado el 01/12/2026 para que el usuario lo mande a su proyecto. Sirve para
cargar en el archivo el cara a cara (head to head) de cada temporada y las
finales y desempates reales, y para controlar las tablas ya cargadas.

---

Necesito armar un archivo con **todos los partidos de Primera División de 1932
a 1966**, tal como figuran en los anuarios. Es para cargar el historial de
enfrentamientos entre clubes (cara a cara) en un juego. Las tablas de
posiciones de esos años ya están cargadas (las de la planilla
`tablas_posiciones_1932_1966.xlsx`), así que los partidos se van a controlar
contra ellas.

**Formato:** una planilla de Excel con una hoja "Partidos" y **una fila por
partido**, con estas columnas, en este orden:

| Columna | Qué va |
|---|---|
| Año | La temporada (1932, 1933…). |
| Torneo | El mismo nombre que en la planilla de tablas (por ejemplo "Campeonato L.A.F. (profesional)", "Copa de Honor", "Copa Campeonato"). |
| Fecha | El número de fecha o rueda. |
| Día | El día del partido (dd/mm/aaaa), si figura. |
| Local | El club local. |
| Visitante | El club visitante. |
| Goles local | |
| Goles visitante | |
| Tipo | "Liga", "Desempate" o "Final". |
| Estado | "Jugado", "Suspendido", "No jugado (puntos asignados)" o "Anulado". |
| Resultado oficial | Solo si no es el de la cancha: el que se dio por válido (por ejemplo, un 2-0 por no presentación) y a favor de quién. |
| Cancha | Solo si fue en cancha neutral, cuál. |
| Página | La página del anuario. |
| Observaciones | Lo que haga falta aclarar. |

**Reglas:**

1. **Nombres de los clubes:** exactamente como en la hoja "Todas" de la
   planilla de tablas, por ejemplo "Estudiantes (LP)", "Gimnasia y Esg. (LP)",
   "Atlanta-Arg. Juniors" o "Talleres (R.E.)-Lanús". Hay que tener en cuenta
   que en 1953 y 1954 La Plata figura como Eva Perón: "(EP)".
2. **Todos los partidos de cada torneo**, también:
   - los desempates, como los de 1932 (River e Independiente, empatados
     arriba) y 1951 (Racing y Banfield);
   - las finales, como la Copa de Oro de 1936 (River 4-2 San Lorenzo);
   - cualquier otro desempate o final de esos años.
3. **No inventar nada:** si un resultado no se lee o falta, dejar los goles
   vacíos y explicarlo en Observaciones.
4. **Control antes de entregar:** para cada torneo y cada club, los partidos
   tienen que dar su fila de la tabla:
   - partidos jugados, ganados, empatados y perdidos;
   - goles a favor y en contra;
   - lo mismo de local y de visitante.

   Si algo no cierra (por puntos descontados, partidos dados por ganados,
   etc.), anotarlo en Observaciones en vez de forzar el número.
5. **Una hoja "Resumen"** con una fila por año y torneo: cantidad de
   partidos, goles totales y si el control del punto 4 cerró o no.
6. **Si es mucho para una sola vez**, se puede entregar por tandas (por
   ejemplo 1932-1940, 1941-1950, 1951-1960 y 1961-1966), siempre con el mismo
   formato.

---

Cuando llegue, se carga así:
- **Cara a cara:** por temporada y por par de clubes, ganados, empatados,
  perdidos y goles (`headToHeads` del archivo de liga).
- **Finales reales** en `finales-historicas.json`: la de 1936 y los
  desempates de 1932 y 1951 reemplazan a los inventados (el desempate como
  final).
- **Control:** cada partido contra las tablas ya cargadas, como con la
  planilla de tablas.
