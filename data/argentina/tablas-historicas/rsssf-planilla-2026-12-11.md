# Planilla de RSSSF 1989/90-2025: partidos y tablas (11/12/2026, v3.7.2)

Herramienta: `python3 -I tools/argentina/rsssf-planilla.py data/argentina/tablas-historicas/fuente/rsssf_1989_2025.xlsx --escribir`.

- Partidos: 14928 en `partidos-historicos/1990.json` a `2025.json`. Por tipo: Liga 14700, Eliminatoria 150, Promoción 53, Final 15, Desempate 10. Por estado: Jugado 14858, Anulado 51, Suspendido 14, Perdido por ambos 4, Resultado distinto para cada club 1.
- Tablas de 1990 a 2025 rehechas con los partidos de liga (tipo "Liga"), ahora con local y visitante.
- Goleadores: 216 filas de las listas de RSSSF; goles con autor: 11311 (`premios/fuente/rsssf-goles-1990-2025.json`).

## Contra las tablas de antes (páginas 'Final Tables' de RSSSF, Wikipedia y las capturas de 2025)

64 de 67 torneos dan exactamente lo mismo, club por club (partidos, ganados, empatados, perdidos, goles y puntos).

- **1998, Apertura 1997:** HUR: gc 33→32; SLO: gc 33→32. San Lorenzo-Huracán (suspendido a los 22'): la página de la temporada de RSSSF (arg98, la de la planilla) dice 'awarded 0-0 loss against both' y su tabla lo cuenta así; la de 'Final Tables' lo daba 0-1 a los dos (un gol en contra más para cada uno). Va 0-0, como la planilla: San Lorenzo y Huracán, 32 goles en contra (antes 33).
- **1999, Apertura 1998:** BOC: gc 18→17; NOB: gf 22→21. Las tablas de RSSSF le dan a Newell's un gol a favor más y a Boca uno en contra más, que los resultados no explican (Boca 2-0 Newell's, en la lista de partidos). Va lo de los partidos: Newell's 21 goles a favor (antes 22) y Boca 17 en contra (antes 18).
- **2014, Transición 2014:** QUI: gc 30→31. La tabla de 'Final Tables' le daba a Quilmes 30 goles en contra y los goles del torneo no cerraban por uno; con los partidos son 31 y cierran.

## Lo que se decidió

- 1991, LAN-PLA: La planilla: 'Lanús 0-0 Platense (suspendido a los 46' y no completado): la tabla de RSSSF se lo da ganado a Platense 1-0'. La tabla de 'Final Tables' de RSSSF también. Se cuenta 0-1, como las dos tablas.
- 1993, Clausura 1993: La página de la temporada de RSSSF (arg93, la de la planilla) le descuenta 2 puntos a Rosario Central ('[-2]', 19 puntos); la de 'Final Tables' no (21).
- 2020, Copa de la Superliga 2020 (torneo nuevo en la tabla): Planilla de RSSSF: se jugó solo la primera fecha (dos grupos de 12) y el torneo no siguió; sin campeón. Las posiciones, por puntos, diferencia de gol y goles a favor.
- 2019: TIG entra en los campeones de torneo del año: Copa de la Superliga 2019 (llaves de ida y vuelta y final; planilla de RSSSF).
- Filas de partidos suspendidos que se terminaron otro día (la continuación está en otra fila): "Anulado", no cuentan. Cada una tiene su continuación (control de la herramienta).
- Partidos dados por perdidos a los dos o con un resultado distinto para cada club (Colón-Unión 1999): "resultadoPorClub", cada uno desde su lado; en la tabla, "perdidoPorAmbos", "desbalance" y "desbalanceLocalVisitante" (lo controla titulos.ts).
