# Revisión general del archivo (28/12/2026)

Pedido del usuario (28/12/2026): "revises en su totalidad el archivo y corrijas
todos los errores que encuentres: no solo de armado, sino también
metodológicos... Todo lo que analices, que consideres que podría mejorarse".

Sobre la v3.11.4. Borrador armado con los arreglos: v.3.11.4.1 (sin versión
nueva). Todo se arregló en las herramientas, no a mano en el archivo: entra
solo en cada armado.

## Arreglado

1. **Equipo del usuario.** La base traía al usuario como técnico de Rosario
   Central "desde siempre". El juego conserva esa historia al importar y solo
   cambia la temporada en curso, así que la página del GM y la historia de
   Rosario mostraban temporadas dirigidas por el usuario que nunca existieron.
   Ahora queda sin equipo hasta 2026, y desde 2027 con el que elija al crear la
   liga. Lo hace `cierre.ts`, el último paso del armado.
2. **Retirados de 100 años o más, vivos.** 2.406 retirados nacidos hasta 1927
   no tenían año de muerte. En el archivo seguían vivos con 100 a 117 años, y
   el juego los habría matado casi a todos juntos en el draft de 2027. Ahora
   cada uno tiene un año sorteado:
   - Se usa la misma cuenta de muertes del juego que el "?" de la página de
     retirados.
   - El año va entre el siguiente al retiro y 2026, con semilla fija.
   - Lo que anotó el usuario manda.

   Edad al morir de los sorteados: 20-29, 18; 30-39, 30; 40-49, 93; 50-59, 156;
   60-69, 322; 70-79, 554; 80-89, 699; 90-99, 464; 100-109, 70. La página de
   retirados los marca con "sorteo" al lado del año. Lo hacen `cierre.ts` y
   `muertes.ts`.

   Los 28 más conocidos (OVR 70 o más) quedaron con un año sorteado; si se sabe
   el real, conviene anotarlo en la página. Son Lazzatti, Magán, Coletta,
   Zorrilla, Curti, del Giudice, Fassora, Rotman, Spadazzi, Vilariño, Capuano,
   Corcuera, García Pérez, Gilli, Celestino Martínez, Nicolás Moreno,
   Ravaschino, Dañil, Farro, Fazio, Fazioli, Ibáñez, Benjamín Martínez,
   Antonio Oscar Rodríguez, Sangiovanni, Sciarra, Simonetti y Visini.
3. **Libres de la base de 2023 sin la forma de fútbol.** 271 libres que no
   están en `libres-2026.json` seguían con los ratings de la base:
   - la altura salía de otra cuenta (Ciro Rius, 170 cm: 45 en lugar de 32);
   - 21 arqueros tenían tiro.

   La auditoría lo marcaba desde siempre (269 de altura y 21 arqueros). Ahora
   tienen la forma vigente, como los planteles. El OVR y el puesto no cambian.
   Si un equipo los firma, ya juegan como futbolistas. Lo hace `libres.ts`.
4. **Filas vacías de 2026.** La base dejó a cada libre con una fila de 2026 de
   0 partidos en su club de 2023. Para el juego, estuvieron en ese club en
   2026: Rius en Central Córdoba, Martegani dos veces en San Lorenzo y una en
   Racing, y otros en clubes sin temporada 2026 (Arsenal, Colegiales, Godoy
   Cruz). Salen 248 filas de 245 libres. Ninguna era de un plantel real de
   2026. Lo hace `cierre.ts`.
5. **Lesiones de los libres en castellano.** Las demás lesiones del archivo
   están en inglés desde la v2.27.11 (pedido del usuario). Las de los libres
   quedaban en castellano: De la Vega, Mac Allister y Cazares (las de Hezze y
   Romero ya se curan al pasar a 2027). Ahora van en inglés (`libres.ts`, con
   `lesiones.ts`).
6. **Encabezado de la página de retirados.** Decía "todas las planillas de 1932
   a 1989". Ahora dice "los anuarios de 1931 a 1989 y El Gráfico de 1990 a
   1998".

## Para que decida el usuario

- **Temporada inicial del juego (2026).** El juego arma los menús de
  temporada, los líderes por año y las estadísticas de la liga desde la
  temporada inicial. Por eso, aunque la historia de 1931 a 2025 está en el
  archivo, esos años no aparecen en los menús desplegables, en "Yearly
  leaders" ni en "League stats" (sí se llega por los links).

  Pasarla a 1931 los mostraría, pero tiene un costo en el Salón de la Fama
  del juego. Hoy, a los veteranos de hoy (cuya carrera antes de 2026 no está
  cargada) el juego les suma años de carrera "de antes de la liga". Con 1931
  ese crédito desaparece y entrarían menos al Salón de la Fama automático.
  Por eso se dejó en 2026, según TRASPASO. Si se cambia, también hay que
  revisar el `hofFactor`.
- **Muertes del resto de los retirados.** Quedan 8.558 retirados sin año de
  muerte (nacidos de 1928 en adelante). Con la misma cuenta, unos 3.000
  tendrían que haber muerto antes de 2027, y los demás seguirían vivos. Se
  puede sortear igual que a los centenarios o dejarlos vivos, como hasta hoy.

## Revisado y sin problemas

- Configuración: llaves de 2026 y de 2027 en adelante, puntos por victoria por
  época, partidos (43 hasta 2025, 32 desde 2026), 30 equipos activos,
  temporada 2027 en pretemporada.
- Historia: temporadas de los clubes de 1931 a 2027, partidos de cada
  temporada iguales a ganados + perdidos + empatados, campeones con todas las
  rondas de su llave, ningún jugador con más partidos que su club.
- Premios: cada premiado existe, jugó ese año y lleva su nombre. Estrellas:
  todos jugaron ese año en ese club. Eventos: ninguno nombra a un jugador que
  no existe.
- Parientes: todos recíprocos, sin padres de menos de 15 años de diferencia.
  Salón de la Fama: la marca y el premio coinciden. Camisetas retiradas: de
  jugadores que jugaron en ese club.
- Economía: todos los activos con contrato 2027, entre el mínimo y el máximo.
  Selecciones de draft de 2027 a 2031, 30 por año, de equipos activos.
  Camadas de 70. Planteles de 23 a 36.
- Retirados: nadie juega después de su retiro, ni debuta antes de los 15, ni
  muere antes de su última temporada.
- Datos raros que son del usuario o reales: Roberto Martino, 150 cm (lista del
  usuario), y Joel Soñora, nacido en Dallas.

## Avisos que quedan (ya conocidos)

- Auditoría: 3 alertas de siempre (antes 5):
  - draft: 1;
  - edades: 4 (José Sand, 45);
  - mismo nombre: 15.
- Fotos de sitios que no son Imgur, Wikimedia ni Transfermarkt: 42 de jugadores
  en actividad o libres y 3 de retirados (Bermúdez, Córdoba y Milito). Van a
  la planilla de imágenes por origen.
- Boca paga impuesto al lujo (140.820 contra 130.000), y River y Estudiantes
  pasan el tope salarial. Sale de los sueldos por OVR y no se tocó.

## Cómo se verificó

- Validación con el esquema oficial: 0 errores.
- Auditoría: 61 controles, 3 con alertas (antes 5: se fueron las de altura y
  arqueros con tiro).
- Comparación por jugador contra la v3.11.4: 16.276 jugadores, los mismos pid.
  Solo cambian:
  - 2.406 años de muerte;
  - la forma de 271 libres (el mismo OVR y puesto);
  - 248 filas vacías de 245 libres;
  - 3 lesiones;
  - el equipo del usuario.

  Nada más cambia.
