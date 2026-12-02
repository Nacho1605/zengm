# Jugadores 1932-1966 (02/12/2026)

Planilla del proyecto "Anuarios" del usuario:
`tablas-historicas/fuente/jugadores_1932_1966.xlsx`. Es la segunda parte del
pedido `tablas-historicas/pedido-anuarios-1967-1989.md` ("Después"): los
jugadores de los años cuyas tablas y partidos ya estaban.

## Qué trae

| Hoja | Filas | Qué es |
|---|---|---|
| Goleadores | 1.246 | Por torneo, con goles de penal y partidos |
| Jugadores | 15.479 | Jugador, club y torneo: PJ, titular, entró, goles, de penal, expulsiones, procedencia; 4.569 jugadores |
| Goles | 32.032 | Cada gol: partido, club, jugador, minuto y tipo (jugada, penal, en contra) |
| Formaciones | 202.762 | Cada jugador que actuó en cada partido: titular o suplente, minuto en que entró o salió, expulsión |
| Clubes | 30 | Los de 1932-1966 |

Además, los controles del proyecto y un resumen con los criterios.

## Control propio

Con `tools/argentina/anuarios-jugadores-verificar.py`, contra los partidos de
`partidos-historicos/`, sin mirar los controles del proyecto:

- **Goles de cada partido:** de los 8.753 partidos con goles, 8.746 tienen el
  detalle. Suman el resultado en todos menos 31: el anuario cuenta un autor
  de más o de menos.
- **Formaciones:** 11 titulares en 18.410 de 18.420 equipos-partido.
- **Jugadores:**
  - el PJ coincide con las formaciones salvo en 176 filas, que el proyecto
    marca;
  - los goles de los jugadores dan los del club, salvo 13 club-año con 3 a 5
    de diferencia (goles en contra y errores del anuario).
- **Goleadores:** coinciden con la hoja Jugadores. Las 13 diferencias son
  jugadores con dos clubes en el año.
- **Contra la tabla de goleadores históricos del usuario:**
  - Labruna 294 en 1932-1966 (295 en la carrera);
  - Erico 292 (293);
  - Pelegrina 229 (231);
  - Sarlanga 169 (171);
  - Pizzuti 183 (182).
  - Los demás jugaron antes de 1932 o después de 1966, o tienen homónimos.

## Cuántos jugadores hay (1932-1989)

- **1932-1966:** 4.569. **1967-1989:** 5.880. 536 aparecen en los dos con el
  mismo nombre. **En total, unos 9.900.**
- **Con 300 partidos o más:** 218. **Con 200 o más:** 642. **Con 100 goles o
  más:** 80.
- **De las 64 leyendas del archivo:** 4 tienen temporadas en 1932-1966
  (Pastoriza, Perfumo, Gatti y Juan Ramón Verón). 37 tienen temporadas en
  1932-1989. Labruna, Erico y casi todos los goleadores históricos no están
  en el archivo.

## Decisión del usuario (pendiente)

Qué jugadores históricos se cargan como retirados con su carrera:
1. solo las leyendas;
2. las leyendas y los más importantes (por ejemplo, 200 partidos o 100 goles:
   unos 650);
3. todos (unos 9.900).

A los que no están en el archivo hay que inventarles nacimiento, puesto,
altura y OVR por temporada. Los minutos salen de las formaciones; las de
1967-1989 vienen en la parte 3.
