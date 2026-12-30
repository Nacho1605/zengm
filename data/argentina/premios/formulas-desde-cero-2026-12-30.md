# Fórmulas de los premios desde cero y votaciones del MVP (30/12/2026 (4))

Pedido del usuario (30/12/2026):

1. "No entiendo el cambio en las votaciones de MVP 1992. No me parece necesario que el #2 del MVP sea el #1 ZPOY Federal en los años en los que genuinamente no lo merezca. El MVP no es un trofeo de participación y se entiende que la Confederación Metropolitana es históricamente más fuerte."
2. "El nombre de Aricó será modificado a "Daniel Aricó"."
3. "En el ZPOY-M 2026 le estás dando los primeros tres lugares a jugadores del mismo equipo (BOC). Hagamos: Paredes, Lozano, Montiel, Correa, Ávalos; y en el ZPOY-F 2026 reemplacemos a Nicolás Fernández por Matías Fernández o Álex Arce."
4. "Quiero que corrijas las fórmulas de los Awards que tenemos en el archivo desde cero."

Borrador: `BBGM_Argentina_2026_v.3.11.9.1_futbol.json` (sin versión nueva). Los ganadores no cambian: cambian las votaciones (lugares 2 a 5), las fórmulas del juego, el nombre de Aricó y los lugares del ZPOY de 2026.

## 1. Por qué cambió el MVP de 1992

No fue por ser el ZPOY Federal. Pasaron dos cosas:

- El orden de cada temporada medía a cada jugador contra los de su línea: los atacantes contra los atacantes y los defensores contra los defensores. Así, Guerra (GIM) valía 4,50 entre los atacantes y Ruggeri (VEL, 80 de OVR, DPOY) 2,50 entre los defensores, aunque Ruggeri fuera mejor jugador.
- Una regla pone a los de un equipo ideal arriba de los que podrían reemplazarlos. E. F. González (VEL, 19 goles) no está en ningún equipo ideal y era segundo en la medida. Para cumplir la regla, los cuatro del TOTS-A (Guerra, Scotto, J. L. Rodríguez y Acosta) subieron arriba de él, y con eso pasaron también a Latorre y a Ruggeri, a los que ninguna regla les pedía pasar. Guerra quedó segundo por el desempate.

Ahora:

- **Un solo orden con todos los titulares medidos juntos**: la medida del MVP, en `premios-coherencia.py` (lectura de los partidos de todos los titulares, con el freno del arquero, y la fórmula del MVP contra los de su puesto). Los que no son titulares van abajo de todos, en el orden de antes. Con `ORDEN=lineas` se escribe el orden de antes.
- **Las reglas, con el menor cambio posible** (`premios-lugares.ts`): se busca el orden más cercano a la medida que cumple todas las reglas (mínimos cuadrados, con el algoritmo de Hildreth). Cuando una regla no se cumple, los dos se acercan lo justo, la mitad cada uno. En 1992, González baja y los del TOTS-A suben, y nadie pasa a otro que ninguna regla le pide pasar. Los empates se rompen por la medida. Con `LUGARES_METODO=subir` se arma como antes.
- **En el MVP y el ZPOY, la ventaja de cada puesto** (`K_VOTO_MVP`, calibrada con `premios-calibracion/formulas-desde-cero/votos-mvp-puestos.py`). La medida es pareja entre puestos, así que un lateral del campeón podía quedar segundo en el MVP (1996, Raúl Cardozo). Con la ventaja, los lugares 2 a 5 se reparten por puesto como los MVP del usuario de 1931-1998, suavizados.

| Lugares 2 a 5 del MVP, 1931-1998 | Arqueros | Centrales | Laterales | Pivotes | Mediocentros | Enganches | Extremos | Delanteros |
|---|---|---|---|---|---|---|---|---|
| Los MVP del usuario (los ganadores) | 7 % | 7 % | 0 % | 4 % | 3 % | 38 % | 10 % | 30 % |
| v3.11.9 | 5 % | 10 % | 3 % | 5 % | 6 % | 12 % | 33 % | 25 % |
| Orden nuevo sin la ventaja | 4 % | 17 % | 7 % | 6 % | 5 % | 17 % | 29 % | 15 % |
| Orden nuevo con la ventaja | 8 % | 8 % | 2 % | 4 % | 4 % | 34 % | 11 % | 28 % |

La ventaja, en desvíos de la medida: enganches +1,03, delanteros +0,53, arqueros +0,47, mediocentros −0,03, pivotes −0,16, centrales −0,41, laterales −0,47 y extremos −0,97.

Resultado:

| Año | v3.11.9 | Borrador |
|---|---|---|
| 1992 | Díaz · Guerra · Scotto · J. L. Rodríguez · Acosta | Díaz · Latorre · Ruggeri · Guerra · Islas |
| 1996 | Chilavert · Morales · Maradona · Ibagaza · Acuña | Chilavert · Morales · Cardozo · Maradona · Ibagaza |
| 1977 | Fillol · Bertoni · Houseman · Aricó · J. J. González | Fillol · Marchetti · Bochini · Outes · Alfaro |

- **ZPOY Federal entre los cinco del MVP:** antes en 23 de 33 años, ahora en 12. Los que siguen son los que la medida pone ahí: Obberti 1971, Marchetti 1976, Gasparini 1982 y Alfaro 1988, segundos; Andrada 1968, Kempes 1975, Pizzi 1990 y Sosa 1998, terceros; Guerra 1992, cuarto; Kempes 1974, Trama 1979 y Martino 1986, quintos.
- **Jugadores de la zona Federal en los lugares 2 a 5 del MVP desde 1967:** 37 de 128 antes, 26 ahora.
- **OVR medio de los lugares 2 a 5:** de 73,0 a 73,7.

### Qué cambia en todas las votaciones

De los 3.944 lugares 2 a 5 de 1931-1998 y del ZPOY de 2026, quedan iguales 1.684 (43 %). Por partes:

- Con el orden de antes, pero con las reglas de menor cambio y la ventaja en el MVP, quedarían iguales 2.746 (70 %).
- Con el orden nuevo y las fórmulas de antes, quedarían iguales 1.940.
- Con el orden nuevo, las fórmulas nuevas contra las de antes dejan iguales 2.196.

## 2. Las fórmulas nuevas

Con la gala de antes, en las dos ligas simuladas del usuario:

- El MVP fue al de más OVR de la liga en el 37 % de las temporadas.
- El MVP fue a un jugador de un club de los tres primeros en el 38 % (en la historia del usuario, el 82 %).
- En la historia, la fórmula dejaba a los MVP del usuario en el puesto 3 (mediana) y a sus DPOY en el 52. Paredes, MVP 2026, quedaba 63.º.

Ahora todos los premios salen de una sola medida, **el nivel de la temporada de cada jugador en la escala del OVR**. Detalle: `data/argentina/premios.md`.

- **El nivel:** goles, asistencias, quites, tapones, rebotes y pérdidas cada 90', y la diferencia de gol con él en cancha. Los pesos se aprendieron de las 54 temporadas de las ligas simuladas, solo con su signo lógico (lo bueno suma y las pérdidas restan) y sin las WS.
- **La parte de la temporada que jugó:** 1450' con 32 partidos para sumar completo (en el motor los mejores juegan unos 60' por partido); los novatos, 1000'; el suplente, 670' y 15 partidos.
- **El equipo:** 20 × (% de victorias − 0,5); en los premios de novatos y en el del suplente, 10; en el MIP, nada.
- **La ventaja de cada puesto:** hace que cada premio se reparta como los premios del usuario de 1967-2026, como se hizo el 29/12/2026 con los factores.
- **El Botín de Oro:** los goles de la temporada.
- **El Playmaker:** las asistencias.
- **La final (FMVP):** el mismo nivel con los números de la serie, × 1,5 el que ganó.

Comprobaciones:

- `gala.py` reproduce la cuenta del juego: con la gala de antes da los mismos ganadores que dio el juego en los 968 premios-año de las dos ligas.
- Las 364 fórmulas se leen con el lector de fórmulas y las variables del juego (`comprobar-juego.mjs`).
- La gala de `premios.ts` es idéntica a la que se midió (`gala-nueva.json`).

| Ligas simuladas: el ganador es el de más OVR de los que jugaron la mitad / está entre los 3 / entre los 10 | Antes | Ahora |
|---|---|---|
| MVP | 37 % / 56 % / 81 % | 61 % / 74 % / 85 % |
| DPOY | 35 / 52 / 76 | 46 / 72 / 96 |
| CB | 28 / 63 / 83 | 41 / 80 / 93 |
| N10 | 52 / 74 / 98 | 63 / 85 / 98 |
| WNG | 43 / 72 / 96 | 50 / 81 / 98 |
| STR | 41 / 80 / 96 | 44 / 80 / 96 |
| FB | 63 / 74 / 96 | 57 / 80 / 96 |
| MID | 50 / 67 / 91 | 41 / 76 / 96 |
| Guante | 31 / 56 / 93 | 26 / 56 / 81 |
| ROY | 30 / 65 / 93 | 31 / 48 / 80 |

| Historia 1931-1998 (`premios-formula.ts`): premios-año con el mismo ganador que el usuario | Antes | Ahora |
|---|---|---|
| MVP | 21 de 68 | 26 |
| DPOY | 4 | 11 |
| Guante | 14 | 34 |
| Botín de Oro | 52 | 56 |
| Playmaker | 60 | 68 |
| ROY | 33 | 36 |
| SUB | 31 | 30 |
| MIP | 19 | 18 |
| STR | 37 | 43 |
| WNG | 31 | 39 |
| N10 | 43 | 48 |
| MID | 15 | 26 |
| FB | 7 de 37 | 8 |
| CB | 10 | 18 |
| Todos los individuales | 377 de 920 | 461 |
| Equipos ideales (lugares) | 562 de 1360 | 635 |

En 2026, el lugar del ganador del usuario en la fórmula, antes → ahora:

- Paredes: MVP 63 → 28 y DPOY 59 → 15.
- Ovando: ROY 258 → 55.
- Ávila: CB 17 → 1.
- Montero: Guante 2 → 5.

Además, en las ligas simuladas:

- El MVP de un club de los tres primeros pasa del 38 % al 61 %.
- Los ganadores del MIP mejoraron +6,0 de OVR (antes, +4,9).

### La revisión de coherencia con las fórmulas nuevas (sin aplicar)

`premios-coherencia.py` sobre la v3.11.9 propone 27 cambios en 21 temporadas:

- All-Rookie: 9
- CB: 5
- FB: 4
- MIP: 3
- TOTS-D: 2
- SUB, TOTS-A, DPOY y MID: 1 cada uno

Con las fórmulas de antes, sobre el mismo archivo, propone 8 en 7 temporadas. No se aplicó ninguno. Informe: `premios/revision-formulas-nuevas-2026-12-30.md`; lista: `premios/listas/propuesta-2026-12-30-formulas-nuevas.txt`.

## 3. Aricó y el ZPOY de 2026

- **"Daniel Aricó":**
  - Lista `retirados/listas/2026-12-30-arico.txt`, aplicada con `retirados-lista.ts` (→ `historicos/nombres.json`, con el nombre de antes como semilla).
  - Rehechas las seis tandas: solo cambió él (nombre, apellido y semilla).
  - Sus dos premios de `a-mano.json` y su Playmaker de `lugares-revision2.json` pasaron al nombre nuevo.
  - Personalidad al azar: W (la regla del 07/12 para todo jugador de las listas que no tenía una).
  - En el All-Star de 1977 cambió de equipo con Larraquy, por el desempate de la elección; son los mismos 36.
- **ZPOY 2026:** los cinco de cada zona, en `premios/lugares-usuario.json` (los lee `premios-lugares.ts`; frena si un nombre no está en ese club ese año).
  - Metropolitano: Paredes, Lozano, Montiel, Correa, Ávalos.
  - Federal: Di María, Zelarayán, Tarragona, Ronaldo Martínez, Matías Fernández.
  - Entre Matías Fernández y Álex Arce, Matías Fernández: INR, del TOTS-M, 30 partidos (Arce, 24, sin equipo ideal).

## 4. Abierto a discusión

- **Guerra, 4.º en el MVP de 1992**, por la medida: 15 goles, ROY y TOTS-A. Le saca 0,02 al 5.º (Islas). Sin la ventaja de los delanteros quedaría 6.º.
- **Los arqueros, 8 % de los lugares 2 a 5 del MVP** (antes 5 %): es lo que reparten los MVP del usuario (5 de 68 son arqueros). En 1992 entra Islas, el del Guante.
- **Fórmulas, en las ligas simuladas:** el Guante y el ROY dan un poco peor que antes (las ventajas de los puestos empujan a los extremos y a los nueves en el ROY).
- **Paredes en 2026:** sigue 28.º en la fórmula del MVP. Jugó 1236' y en 2026 los puntos de los delanteros están inflados.
- **El DPOY sigue sin arqueros** (tienen el Guante).
- **En la historia**, la parte de la fórmula de la medida va contra los de su puesto: los números de la historia no son los del motor (los nueves hacen 25 a 40 puntos cada 90' contra 15 del motor), así que entre puestos manda la lectura de los partidos.

## 5. Qué se verificó y cómo

- **Validación de esquema** (`validar.ts`): 0 errores.
- **Auditoría** (`auditar.ts`): 61 controles; 3 con las alertas de siempre (Draft 1, Edades 4, Mismo nombre 15).
- **Control previo:** sin problemas.
- **Premios** (`premios-nombres-control.py`): 2.448 ganadores, 0 avisos.
- **Fichas de los premiados** (`fichas-premiados.py`): 247 premiados, faltan 7 fotos (las mismas de la v3.11.9) y ningún dorsal.
- **Control de la lista de Aricó** (`retirados-lista-control.py`): 4 cambios, 0 sin aplicar.
- **Comparación con la v3.11.9:**
  - mismos 16.276 jugadores con los mismos pid;
  - cambian los premios (las votaciones), las fórmulas de la gala, el nombre y la personalidad de Aricó, y el equipo de dos jugadores en el All-Star de 1977;
  - estadísticas, puestos y camadas, iguales;
  - top 30 del GOAT, igual.
- **Votaciones:** se comparó cada una con la v3.11.9 (`votos-dif.py`). El único cambio del Playmaker es el nombre de Aricó (1977). Los ZPOY de 2026 son los de la lista del usuario.

## 6. Para volver atrás

- `PREMIOS_FORMULAS=v3.11.9`: la gala de antes.
- `LUGARES_METODO=subir`: las reglas como antes.
- `VOTO_MVP_PUESTOS=no`: sin la ventaja de los puestos en el MVP y el ZPOY.
- `MEDIDA_ARCHIVO=data/argentina/premios/medida-1931-1998-hasta-2026-12-30.json`: el orden de antes.
- `ORDEN=lineas` en `premios-coherencia.py`: escribe el orden por líneas.
