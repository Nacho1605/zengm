# Pedido al proyecto "Anuarios": parte 3 (goles y formaciones de 1967-1989) y 1931

Redactado el 02/12/2026 para que el usuario lo mande a su proyecto. La parte 2
(torneos, tablas, partidos, goleadores, jugadores, clubes y ascensos de
1967-1989) llegó y está cargada desde la v3.1. Faltan las hojas 6 y 7 del
pedido anterior (`pedido-anuarios-1967-1989.md`). Sirven para:
- los puestos de los jugadores de 1967-1989 (salen del orden de las
  formaciones, como en 1932-1966): sin ellos no se puede calcular el OVR por
  temporada de los jugadores de campo (Maradona, Bochini, Passarella, Kempes…);
- los goles de cada partido.

El usuario sumó dos documentos de 1931 a los que no puede entrar (Scribd).
Desde la sesión de Claude tampoco: la red no llega a ese sitio.

---

Recibí la parte 2 de 1967-1989 (torneos, tablas, partidos, goleadores,
jugadores, clubes y ascensos): la controlé entera y ya está cargada. Gracias.

Ahora necesito **la parte 3: los goles y las formaciones de cada partido de
1967 a 1989**, igual que las hiciste para 1932-1966. Va en un archivo aparte,
con los mismos nombres de jugadores, clubes y torneos que la parte 2.

## Hojas

**1. "Goles"**: una fila por gol, con las mismas columnas que en 1932-1966:

| Columna | Qué va |
|---|---|
| Año, Torneo, Fecha | Como en la hoja "Partidos" de la parte 2. |
| Local, Visitante | Como en la hoja "Partidos" de la parte 2. |
| Club | El que hizo el gol. |
| Jugador | Como en la hoja "Jugadores" de la parte 2. |
| Minuto | Si figura. |
| Tipo | "jugada", "penal" o "en contra". |
| Página, Observaciones | |
| Como figura en el anuario | El nombre tal cual lo escribe el anuario. |

**2. "Formaciones"**: una fila por jugador y partido, con las mismas columnas
que en 1932-1966 (Año, Torneo, Fecha, Local, Visitante, Club, Jugador,
"Titular" o "Suplente", Entró, Salió, Expulsado, Página, Observaciones).
Además, al final:

| Columna | Qué va |
|---|---|
| Orden | El lugar del jugador en la formación tal como la escribe el anuario: 1 a 11 los titulares, 12 en adelante los suplentes que entraron. **Sin reordenar nada.** |
| Puesto | Solo si el anuario lo dice (arquero, marcador de punta, zaguero central, volante, puntero, centrodelantero…). Si no lo dice, vacía. |
| Esquema | Solo si el anuario da el esquema del equipo en ese partido (por ejemplo 4-3-3). |

El orden es lo más importante: de ahí salen los puestos de cada jugador.

**3. "Jugadores"**: solo si el anuario dice el puesto de los jugadores en
algún lado. La misma hoja "Jugadores" de la parte 2, con la columna "Puesto"
completa. Hoy solo trae "Arquero". Si no lo dice, esta hoja no hace falta.

## Reglas

1. **Los mismos nombres que en la parte 2:** jugadores, clubes y torneos
   escritos exactamente igual que en las hojas "Jugadores" y "Partidos" de la
   parte 2. Así cada gol y cada formación se cruzan con su partido y con su
   jugador.
2. **Todos los partidos:** los de los campeonatos (zonas, cruces,
   desempates y finales) y también los de los otros torneos que trae la parte
   2 (Reclasificatorio, Petit Torneo, liguillas, clasificatorios).
3. **No inventar nada:** si un dato no figura o no se lee, la celda vacía y la
   explicación en "Observaciones".
4. **Controles antes de entregar** (en una hoja "Controles", diciendo si
   cerró o no y por qué):
   - en cada partido, los goles de la hoja "Goles" suman el resultado de la
     hoja "Partidos" de la parte 2 (los en contra cuentan para el rival);
   - 11 titulares por club en cada partido;
   - los partidos de cada jugador (PJ, Titular y Entró) coinciden con la hoja
     "Jugadores" de la parte 2;
   - los goles de cada jugador coinciden con la hoja "Jugadores" de la parte 2.
5. **Formato:** una fila por dato, sin celdas combinadas, números como
   números.
6. **Si es mucho para una vez:** por años (1967-1972, 1973-1978, 1979-1984 y
   1985-1989), siempre con el mismo formato. Al terminar, todo junto en un
   solo archivo, con una hoja "Resumen": por año y torneo, cuántos partidos
   tienen formación y goles, y cuáles faltan y por qué.

## Si los anuarios lo traen (no es obligatorio)

**4. "Fichas"**: datos personales de los jugadores de cualquier año de 1932 a
1989.
- Columnas: Jugador (como en las otras hojas), Nacimiento (dd/mm/aaaa o solo
  el año), Lugar de nacimiento, Altura, Peso, Página.
- Sirve para la edad y la altura de cada jugador. Hoy las estimamos.

**5. "Selección"**: los que jugaron para la Selección argentina, por año.
- Columnas: Año, Jugador (como en las otras hojas), Club, Partidos, Goles,
  Torneo (Sudamericano, Mundial, amistosos…), Página.
- Sirve para ubicar a los grandes defensores y mediocampistas, que no se
  distinguen por los goles.

## 1931

La temporada 1931 (la primera del profesionalismo) no la tengo. Encontré estos
dos documentos, pero no puedo abrirlos:
- https://es.scribd.com/document/71052868/Argentina-1931
- https://es.scribd.com/doc/252379137/Estadisticas

Si podés entrar, o si tenés el anuario de 1931 por otro lado, armá un archivo
aparte con 1931 completo:
- las hojas de 1932-1966: tablas, partidos, goleadores, jugadores, goles,
  formaciones, clubes y controles;
- con las mismas reglas y los mismos nombres de clubes.

Si no podés entrar a ninguno de los dos, avisame y lo dejamos.

---

Cuando llegue, se carga así (nota para Claude, no va en el mensaje):
- **Control propio**, como `anuarios-jugadores-verificar.py`: goles contra
  partidos, 11 titulares y PJ contra la hoja "Jugadores" de la parte 2.
- **Puestos de 1967-1989 por el orden** de las formaciones. El orden de los
  anuarios de esa época no es el 2-3-5 de 1932-1966: hay que mirar cómo lo
  escriben antes de mapearlo (arquero, marcadores, zagueros, volantes,
  delanteros). Si trae "Puesto", manda el puesto.
- **Con los puestos:** el OVR por temporada de 1967-1989 con
  `historicos-ovr-temporada.py` (la base de Maradona y los demás de campo).
- **1931:** tablas, partidos y cara a cara como 1932 (`tablas-desde-xlsx.py`,
  `partidos-desde-xlsx.py`); campeón de 1931 en `campeones.json`, si el
  usuario lo confirma.
