# Fase 3: todas las variables históricas que admite el archivo (02/12/2026)

Pedido del usuario: "Vamos a pasar inmediatamente a la fase 3 dejando a los
libres como pendientes a futuro. Analiza en profundidad el archivo v.2.35.0 y
revisa cuáles son TODAS las variables históricas, tanto de equipos como de
jugadores, que se pueden agregar."

**Cómo se hizo:**
- **Lo que se puede cargar:** el esquema oficial de los archivos de liga
  (`tools/argentina/league-schema.json`) y el código del juego (tipos de
  temporada de club, estadísticas de jugador y de equipo, eventos, premios).
- **Lo que hay hoy:** `tools/argentina/fase3/inventario.py` sobre la v2.35.
- No se probó nada en el juego: lo que no esté probado se dice.

## 1. Lo que ya tiene la v2.35

- **Clubes:** 169 (30 activos), con 620 filas de temporadas pasadas
  (1931-2025) en 29 clubes.
  - Las de 1932-1966 tienen ganados, empatados y perdidos, de local y
    visitante.
  - Las demás son de campeones y subcampeones, sin partidos.
- **Títulos:** campeón y subcampeón de 54 temporadas, con su final (3 reales y
  51 inventadas).
- **Cara a cara:** 1932-1966, 9.209 partidos, en puntos.
- **Configuración por época:** zona única y 2 puntos por victoria hasta 1995.
- **Jugadores:** 4.963, de los que 74 son retirados.
  - **10 retirados con carrera** (los de la planilla): partidos, minutos,
    puntos y asistencias por temporada (escala v2.35), progresión de OVR y
    anillos.
  - **64 leyendas que vienen de la base**, de tu liga de 2023: Maradona,
    Bochini, Alonso, Riquelme, Palermo, Kempes, Francescoli, Brindisi,
    Passarella, Fillol, Gatti, Perfumo, Tévez, Verón, Alzamendi y Yazalde,
    entre otros.
    - Tienen nacimiento, puesto, una sola fila de ratings (2022) y unos
      1.200 premios de 1964 a 2023: un Balón de Oro por año, All-Star,
      equipos ideales y goleadores con nombres tuyos ("Goleador Apertura",
      "Once de Oro").
    - 32 están en el Salón de la Fama (inducidos en 2023) y 6 con año de
      muerte.
    - **Ninguna tiene filas de estadísticas.**
- **Camisetas retiradas:** 3 (la 11 de Estudiantes por Verón, la 18 de Godoy
  Cruz por Santiago García, la 18 de Quilmes por Braña).
- **Vacío:**
  - estadísticas de equipo de temporadas pasadas;
  - historial de eventos;
  - partidos con box score;
  - lesiones y salarios históricos;
  - premios en las páginas de cada temporada (las 54 entradas están vacías).

## 2. Equipos

| Variable | Qué se ve en el juego | Hoy | Qué haría falta |
|---|---|---|---|
| **Tabla de cada temporada**: ganados, empatados, perdidos; de local y de visitante | Historia del club, tabla de la temporada, récord de todos los tiempos | 1932-1966 completas; campeones y subcampeones sin partidos en 1931, 1986-1991 y 2013-2024 | Las tablas de 1931 y 1967-2025 (anuarios), como las de 1932-1966 |
| **Campeón y subcampeón** (rondas de playoffs y la final) | Historia de la liga y del club, anillos | 54 temporadas | El recuento de 1967-1985, 1992-2012 y 2025 (pendiente tuyo) |
| **Identidad de época**: nombre, ciudad, sigla, colores, escudo y camiseta de cada temporada | Historia del club, tablas y páginas de cada año | Copiadas del club de hoy | Nombres y escudos de época (por ejemplo Estudiantes en 1953-1954, la fusión Atlanta-Argentinos de 1934); links de escudos viejos |
| **Racha y últimos 10 partidos** | Tabla de la temporada | No | Se calculan de los partidos (1932-1966 ya están) |
| **Estadio y público**: capacidad, asistencia, partidos de local | Página de finanzas y asistencia de la temporada | Capacidad de hoy en todas | Capacidad por época y público; los anuarios traen recaudaciones (la final de 1936: $ 30.742) |
| **Población** de la ciudad por temporada | Tamaño de mercado | La de hoy | Censos; poco visible |
| **Edad media y nivel del plantel** al empezar y al terminar | Historia del club | No | Se calcula solo si se cargan los planteles de época |
| **Estadísticas de equipo por temporada**: partidos, puntos a favor y en contra | Estadísticas de equipo de cada año | No | Ya se pueden hacer para 1932-1966 con los partidos convertidos. Tiros, rebotes y demás quedarían en cero: hay que probar cómo se ve |
| **Cara a cara** | Página Head-to-Head | 1932-1966 | Partidos de 1967-2025; decidir los 15 desempates que no definieron campeón |
| **Camisetas retiradas**: número, año, jugador, texto | Historia del club | 3 | La lista real de cada club |
| **Finanzas**: ingresos, gastos, caja, sueldos | Finanzas del club | Ceros | No conviene: no hay datos y no las mira nada antes de 2026 |
| **Copas** (Libertadores, Sudamericana, Copa Argentina) | El juego no tiene copas | — | Solo como premios en la ficha de los jugadores ("Campeón de América"); en el club, únicamente en la nota de la temporada, y no querés notas |

## 3. Jugadores

| Variable | Qué se ve en el juego | Hoy | Qué haría falta |
|---|---|---|---|
| **Ficha**: nombre, nacimiento (año y lugar), altura, peso, foto, College, draft (club y año de debut), número | Ficha | Todos tienen nacimiento; 4.503 tienen College; 1.396 tienen foto | Peso, fotos de las leyendas |
| **Parientes** (padre, hijo, hermano) | Ficha y página de familias | 80 | Los de las leyendas (Verón padre e hijo ya están: Juan Ramón y Juan Sebastián) |
| **Año de muerte** | Ficha ("murió en") | 6 | El resto de las leyendas fallecidas |
| **Biografía (nota)** | Ficha | 10 | Una nota corta por leyenda |
| **Carrera por temporada**: PJ, titularidades, minutos, puntos, asistencias, club y camiseta de cada año | Ficha, líderes de todos los tiempos, récords, historia del club ("mejores jugadores"), Salón de la Fama | 10 retirados | **Las 64 leyendas de la base**: capturas de Transfermarkt como las de los retirados, o los anuarios (goles y partidos por temporada). Pasan por la escala v2.35 |
| **Progresión de OVR** (una fila de ratings por temporada) | Ficha, evolución | 10 retirados; las leyendas, una sola fila (2022) | Sale de la carrera, como en los retirados, con los mejores años que vos fijes |
| **Partidos de playoffs** (las finales) | Ficha (playoffs) | No | Quién jugó cada final real (1932, 1936, 1951) |
| **Premios en la ficha** | Ficha y premios de la liga | Unos 1.200 de las leyendas (1964-2023); 3 anillos | Con las carreras, los anillos de campeón salen solos; los goleadores de cada año, de los anuarios |
| **Lesiones históricas** (temporada, partidos, tipo) | Ficha (lesiones) | No | El historial de lesiones de Transfermarkt; opcional |
| **Transferencias** (de qué club a cuál, temporada, tipo) | Ficha (transacciones) | 30, viejas (de la base) | El historial de transferencias de Transfermarkt, entre clubes del archivo; opcional |
| **Salarios y contratos viejos** | Ficha | No | No conviene: no hay datos |
| **Hazañas** (por ejemplo 4 goles en un partido) | Récords de partido | No | Necesitan los partidos con box score y los goleadores de cada partido |

## 4. Liga

| Variable | Qué se ve en el juego | Hoy | Qué haría falta |
|---|---|---|---|
| **Página de cada temporada** (entrada de premios) | Historia de la liga; sin ella, "Invalid season" | 54 años: los que tienen campeón o tabla | Una entrada vacía para cada año de 1931 a 2025. Los premios de las leyendas apuntan a años que hoy no tienen página (1967-1985, 1992-2012) |
| **Premios de cada temporada** (mejor jugador, goleador, equipos ideales) | Página de premios del año | Vacíos | Ya se pueden pasar los ~1.200 de las fichas a la página de cada año, para que coincidan. Los ganadores tienen que estar en el archivo |
| **Historial de eventos**: campeones, Salón de la Fama, camisetas retiradas, fundaciones, fusiones, cambios de nombre | Historia de la liga, noticias y transacciones de cada club | Ninguno | Fechas de fundación, fusiones (1934) y cambios de nombre |
| **Partidos con box score** | Calendario y resultados de cada año, récords de partido | Ninguno | Los 9.230 de 1932-1966 ya están (con los goles convertidos). Es pesado y sin probar: el box score espera jugadores; habría que probar con un año |
| **Cantidad de partidos de cada temporada** (34, 30, 38…) | Cálculos de la temporada | 43 en todas | De las tablas; poco visible |
| **Puntos por victoria, empates, zonas** | Tabla de cada año | Hecho | — |
| **Juego de las Estrellas, sorteo del draft, picks viejos** | — | — | No aplican |

## 5. Orden propuesto

1. **Páginas de todas las temporadas (1931-2025)** y los premios de las
   fichas en la página de cada año. Rápido, con lo que ya está en el archivo;
   arregla los años que hoy no abren.
2. **Las 64 leyendas con su carrera** (PJ, minutos, puntos y asistencias por
   temporada, con la escala), progresión de OVR y anillos. Es el cambio que
   más se ve: líderes de todos los tiempos, Salón de la Fama con números,
   "mejores jugadores" de cada club. Hacen falta sus capturas o los datos de
   los anuarios.
3. **Tablas y títulos de 1967-2025**, con su cara a cara, del proyecto de los
   anuarios, como 1932-1966.
4. **Identidad de época de los clubes** (nombres y escudos de cada año).
5. **Camisetas retiradas y eventos** (fundaciones, fusiones, títulos).
6. **Estadísticas de equipo** de 1932-1966 (puntos a favor y en contra), con
   una prueba en el juego.
7. **Opcionales:** lesiones y transferencias de las carreras, y partidos con
   box score (probando antes con una temporada).
