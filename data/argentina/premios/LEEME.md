# Premios a mano (desde la v3.5.2, 04/12/2026)

Pedido del usuario (04/12): "borra todos los Awards de los jugadores. Es
momento de ponerlos a mano. Necesito que me digas los Awards que tenemos
disponibles para darle a cada jugador y qué tengo que decirte, temporada por
temporada. Si quieres, haz un artefacto."

## Qué se borró y qué quedó

- **Borrados:** los 1.180 premios que traía la base v2.0 (de 90 jugadores:
  62 retirados y 28 libres): All-Star, MVP, All-League, All-Defensive, ROY,
  "Equipo Ideal de América", los "Goleador ..." y los "Mejor ...". Copia
  completa, jugador por jugador: `borrados-v3.5.1.json`.
- **Quedan:** los anillos ("Won Championship", que salen de los campeones y
  las carreras: `titulos.ts` e `historicos.ts`) y el Salón de la Fama
  ("Inducted into the Hall of Fame", va con `hof`). Si el usuario quiere
  sacarlos también, es un cambio de una línea en `premios-a-mano.ts`
  (`QUEDAN`).
- Las páginas de temporada del juego (`awards` de la liga, de `titulos.ts`)
  quedan, sin premios.

## Qué premios hay

Los de la gala (`tools/argentina/premios.ts`, explicados en `../premios.md`;
desde el 30/12/2026 (4), con fórmulas nuevas desde cero y las votaciones con un
solo orden por temporada: `formulas-desde-cero-2026-12-30.md`; los lugares que
fija el usuario, en `lugares-usuario.json`), los mismos que el juego da desde 2026:

| Corto | En el juego | Qué es |
|---|---|---|
| BDO | Ballon d'Or | el mejor del año (para el juego, el MVP) |
| Golden Boot | Golden Boot | el goleador |
| PMK (antes Playmaker Award) | Playmaker of the Year | el asistidor |
| Golden Glove | Golden Glove | el mejor arquero |
| DPOY | Defender of the Year | el mejor defensor |
| ROY | Breakthrough of the Year | la revelación (para el juego, el ROY) |
| SUB | Super Sub of the Year | el mejor suplente |
| MIP | Most Improved Player | el que más mejoró |
| STR | Striker of the Year | el mejor delantero centro |
| WNG | Winger of the Year | el mejor extremo |
| N10 | Number 10 of the Year | el mejor enganche |
| MID | Midfielder of the Year | el mejor volante |
| FB | Full-Back of the Year | el mejor lateral |
| CB | Center-Back of the Year | el mejor central |
| LMVP | Liguilla MVP | la figura de la liguilla (solo 1967-1985, con llave); desde la v3.5.19 ya no se usa: el juego no lo muestra en la historia y los 19 de 1967-1985 pasaron a FMVP (el usuario, 07/12) |
| FMVP | Finals MVP | la figura de la final |
| TOTS-D | All-Defense | equipo ideal: 5 de la defensa |
| TOTS-M | All-Midfield | equipo ideal: 5 del medio |
| TOTS-A | All-Attack | equipo ideal: 5 del ataque |
| TOTS-R (antes All-Rookie) | All-Rookie | las 5 revelaciones |

**Nombres cortos en el juego (desde la v3.5.14,** pedido del usuario: "reemplazando
los guiones o espacios por caracteres legibles para el juego"): el lector de
fórmulas del juego (GOAT) no lee nombres con espacio o guion, así que en el
archivo van GoldenBoot, PlaymakerAward, GoldenGlove, TOTSD, TOTSM, TOTSA y
AllRookie (`tools/argentina/premios-cortos.ts`; los cambia
`premios-a-mano.ts` al armar). En las listas, en `a-mano.json` y en las
herramientas se sigue usando la forma de la tabla; valen las dos. En la
fórmula del GOAT: `awards.GoldenGlove`, `awards.TOTSD`...
(`goat-2026-12-06.md`). **Desde el 31/12/2026** (pedido del usuario),
PlaymakerAward es PMK y AllRookie es TOTSR (TOTS-R en las páginas y las
listas; el juego corta los nombres en el guion): `awards.PMK`, `awards.TOTSR`.
En las listas siguen valiendo los nombres de antes.

El de cada zona (ZPOY, "Metropolitano/Federal Player of the Year") existe
desde 2026: antes había una sola zona. Los equipos ideales no tienen arquero
(el arquero del año es el Golden Glove; el usuario, 06/12: "recuerda que los
arqueros no forman parte del TOTS-D"). Desde la v3.5.15 el armado se frena si
un arquero queda en un TOTS (`premios-a-mano.ts`): en la v3.5.12 habían
entrado los 6 arqueros DPOY (Bello 1938 y Carrizo 1953, 1954, 1956, 1960 y
1963), con la regla "el DPOY va en el TOTS-D".

**Premios libres:** cualquier otro nombre ("Goleador Metropolitano", "Once
de Oro", "Olimpia de Oro"...). Se ven solo en la ficha del jugador (el juego
no los muestra en la página de la temporada).

Dónde se ven:

- en la ficha del jugador, sumados con los que da el juego ("3x Ballon d'Or");
- en la página de la temporada del juego, si la tiene. Hoy la tienen 1931-1991
  y 2013-2024; 1992-2012 y 2025 esperan los campeones (recuento del usuario).

## Cómo se cargan

1. El usuario los anota en la página de premios por temporada
   (`index.html` + `premios.json`, de `tools/argentina/premios-web.ts`). Al
   tipear un nombre aparecen primero los que jugaron ese año, con club, PJ y
   goles reales. Copia la lista y la pega en el chat:

   ```
   PREMIOS 1975
   BDO: Héctor Scotta (SLO)
   TOTS-A: Héctor Scotta (SLO); Mario Alberto Kempes (ROS)
   Otro · Goleador Metropolitano: Héctor Scotta (SLO)
   Quitar · BDO
   ```

   También vale escrita a mano: la temporada, y una línea por premio con
   "Nombre (CLUB)". Si hay dos con el mismo nombre, va el año de nacimiento:
   "Bernabé Ferreyra (1912) (RIV)".
2. La lista se guarda tal cual en `listas/FECHA.txt` y se pasa con
   `node tools/argentina/premios-lista.ts listas/FECHA.txt`, que escribe
   `a-mano.json`.
3. `premios-a-mano.ts` (último paso de `armar-v2.sh` desde la v3.5.4, después
   de que todos los jugadores tienen su pid; antes, después de `cara-a-cara.ts`) los
   carga al armar. Frena si un nombre no está en el archivo (con sugerencias
   de nombres parecidos), si hay dos con ese nombre sin el año, si el club no
   coincide con su carrera de ese año, o si falta el club de un premio de la
   gala.
4. La auditoría lo controla: "Premios: antes de la temporada, solo anillos,
   Salón de la Fama y los de a mano".
5. Desde la v3.5.5, los valores siguen a los premios (el usuario, 06/12:
   "los valores (tanto de OVR como internos y estadísticas) tendrán que
   seguir una cierta lógica con lo que estamos evaluando en los awards"):
   `tools/argentina/premios-valores.ts`, desde `historicos.ts`, antes de
   armar los ratings. Desde la v3.5.6, empujones y frenos, no pisos (el
   usuario: "no debe ser una cuestión tan rígida como 'TOTS-D = cinco
   mejores defensores'... Los premios son ayudas para dar buffs y nerfs, no
   una lista de reglas talladas en cemento"). Todo con los OVR de la tanda:
   - **empujón:** cada premio marca dónde "debería" estar el ganador y sube
     la mitad de lo que le falta, sin tope:
     - BDO: entre los 3 mejores OVR de la temporada;
     - Golden Glove, DPOY, CB, FB, MID, N10, WNG, STR: entre los 2 mejores de
       su puesto (DPOY: centrales, laterales y volantes centrales; MID:
       volantes centrales y mediocampistas, y hasta 1961 también los medios
       GF);
     - TOTS-D, TOTS-M, TOTS-A: entre los 5 mejores de su línea;
     - ROY: entre los 3 mejores de los que debutaron; All-Rookie, entre los 8;
     - MIP: 3 más que el año anterior (y nunca menos de uno más: el premio
       dice que mejoró);
     - "entre los N mejores" = un punto arriba del que ocupa ese lugar entre
       los no premiados; con varios premios el mismo año, cuenta el que más
       pide;
   - **freno:** el titular (al menos la mitad de los partidos del que más
     jugó) sin ningún premio ese año que estaba por encima de los premiados
     de su línea en los equipos ideales (arqueros: del Golden Glove) baja la
     mitad de lo que se pasaba, como mucho 4; las leyendas (tandas 1 y 2 y
     las de `historicos/jerarquia.json`), nunca (desde la v3.5.7; el usuario:
     "Sin frenos para las leyendas", Moreno no ganó en 1938 "solo porque
     existió Arsenio Erico");
   - las temporadas de al lado se mueven la mitad (sin "montaña rusa"); un
     año con premio no baja por estar al lado de un freno (desde la v3.5.7).
   Desde la v3.5.8 cada temporada tiene su puesto (archivo de puestos del
   proyecto "Anuarios", `../fase3/puestos-por-temporada-2026-12-06.md`) y
   cada premiado se mide con los de su puesto o su línea de ese año; un
   premio de un puesto (N10, WNG, STR, CB, FB, MID) manda sobre el puesto de
   ese año ("Puesto por premio" en el armado). Un All-Rookie a uno que ya
   había jugado no mueve nada: sale como aviso en el armado ("Premios → OVR
   (aviso)"). SUB, Golden Boot, Playmaker, FMVP y LMVP no mueven el OVR (sí
   cuentan como premio para el freno).
6. Desde la v3.5.6, las asistencias de 1932-1966 son los pases de gol reales
   (`conversion/asistencias-historicas.ts`; 1967-1989, estimadas por puesto y
   goles). El Playmaker no se acomoda: el armado avisa si el ganador no es el
   que más asistencias tiene ese año ("Premios → asistencias (aviso)"). En la
   v3.5.5 se le subían a mano.
7. La página avisa, en el ROY y los All-Rookie, si el elegido ya había jugado
   antes (columna "Debut" en la tabla de los que jugaron), y muestra los
   pases de gol de 1932-1966.

## Cargados

| Lista | Temporadas | Versión | Premios |
|---|---|---|---|
| `listas/2026-12-06.txt` | 1932 a 1954 (23) | v3.5.4 | 413 líneas de la gala (781 premios contando cada jugador de los equipos ideales); ningún premio libre |
| `listas/2026-12-06-2.txt` | 1943 | v3.5.5 | sin FB (en 1943 no había laterales de ese tipo: desde 1962) y FMVP Jaime Sarlanga (BOC) |
| `listas/2026-12-06-3-correcciones.txt` | 1932-1953 | v3.5.6 | correcciones de Claude pedidas por el usuario: 8 Playmaker al que más pases de gol dio, DPOY 1943 Luis Antonio Ferreyra (RIV) y TOTS-A 1953 con Raúl Francisco Gutiérrez (GIM) en lugar de Ernesto Gutiérrez (RAC) |
| `listas/2026-12-06-4.txt` | 1955 a 1966 (12) | v3.5.7 | 221 líneas de la gala (413 premios contando cada jugador de los equipos ideales); FB desde 1962; ningún premio libre |
| `listas/2026-12-06-5-correcciones.txt` | 1938-1966 | v3.5.8 | correcciones de Claude ("Libertad creativa para corregir los errores"): Reynoso 1959 sale del TOTS-A (entra Facundo), 4 cambios de reparto por club en los equipos ideales y 3 All-Rookie que ya habían jugado temporadas enteras (1940, 1943 y 1948) |
| `listas/2026-12-06-6-objetiva.txt` | 1933-1966 | v3.5.9 | revisión objetiva de Claude (el usuario: "es mucho más probable que YO cometa un error que lo cometas vos... acá debería premiar la objetividad"), con `tools/argentina/premios-objetivos.py`: 122 de 1.048 premios cambian (BDO 11, ROY 12, All-Rookie 37, TOTS-M 21, TOTS-A 12...) |
| `listas/2026-12-07-15-1967-1989.txt` | 1967 a 1989 (23) | v3.5.16 | la lista del usuario, armada sobre la propuesta por algoritmo (`propuesta-1967-1989-2026-12-07.md`): LMVP en 1967-1985 (la llave) y FMVP en 1986-1989; casi todos los BDO, del Olimpia de Plata; sin premios libres |
| `listas/2026-12-07-16-huecos-leyendas.txt` | 1974-1989 | v3.5.16 | los 59 lugares que el usuario dejó vacíos para las leyendas que no estaban cargadas ("cárgalos"), como estaban en la propuesta (Maradona, Kempes, Bochini, Burruchaga, Francescoli, Ruggeri, Batista...) |
| `listas/2026-12-07-17-correcciones.txt` | 1937-1989 | v3.5.17 | correcciones del usuario sobre la revisión (07/12): todo DPOY mediocampista al TOTS-M (7 años: 1937, 1939, 1943, 1944, 1947, 1949 y 1957, con el que estaba antes en el TOTS-D de vuelta); reparto por club de 1974 TOTS-D (ROS), 1981 TOTS-M (FCO) y 1984 All-Rookie (CHA); Francescoli enganche en 1986 (N10 y STR Perazzo); los 26 premios que el usuario había puesto en la página y no llegaron ("eso no sucedió, aparentemente hubo un problema en la carga del artefacto"). 45 cambios; revisión en `revision-correcciones-2026-12-07.md` |
| `listas/2026-12-07-18-francescoli.txt` | 1985 | v3.5.18 | Francescoli (BDO 1985) al TOTS-M 1985 en lugar de Gallego (RIV), la propuesta de la revisión de la v3.5.17 que aceptó el usuario ("acepto a Francescoli en 1985 TOTS-M"). En la misma versión, los nombres corregidos de la lista de retirados (Norberto Méndez, Carlos Alfaro Moreno, Ermindo Onega, Rodolfo Fischer, Humberto Maschio, Rodolfo Micheli y Francisco Varallo) y el nacimiento de Bernabé Ferreyra (1909) y Antonio Sastre (1911), cambiados en `a-mano.json` |
| `listas/2026-12-29-46-premios-2026.txt` | 2026 | borrador v.3.11.6.1 | los premios de 2026, el último año sin gala del juego (arranca en 2027): lo del usuario (MVP Paredes, FMVP Correa, Golden Boot Tarragona, Guante Montero, FB Lozano, MID Paredes, N10 Correa, WNG Di María) y lo que pidió elegir (CB Ávila, STR Tarragona, Playmaker Villa); el resto con las reglas de siempre (DPOY Paredes, ROY Ovando, SUB Valdés, equipos ideales con los del Apertura y el Clausura del usuario, All-Rookie), sin MIP. Las listas 19 a 45, en la bitácora de TRASPASO; los datos de 1999-2025, guardados en `fuente/olimpia-fmvp-reconocimientos-1999-2026-2026-12-29.txt` |
| `listas/2026-12-30-48-zpoy.txt` | 1967-1998 y 2026 | borrador v.3.11.8.1 | el ZPOY de cada zona en la historia (el usuario, 30/12: "Tenemos que calcular el ZPOY histórico tanto para Metropolitano como para Federal del mismo modo que calculamos todos los premios"): 66 premios, "ZPOY Metropolitano: X (CLUB)" y "ZPOY Federal: X (CLUB)". En la zona del MVP, el MVP; en la otra, el primero de su zona en el orden de la temporada, salvo que otro le gane en las dos miradas (cambió uno: 1969, Eduardo Flores); 2026, Paredes y Di María. Informe, con lo abierto a discusión: `zpoy-1967-2026-2026-12-30.md` |
| `listas/2026-12-30-49-zpoy-federal-usuario.txt` | 1977-1997 | v3.11.9 | la decisión del usuario sobre el ZPOY Federal (tal cual en `fuente/zpoy-federal-usuario-2026-12-30.txt`): 12 años, cambian 1977 Arico, 1980 Bauza, 1986 Martino, 1992 Guerra y 1996 Saralegui; el ROY de 1992 pasa a Guerra por la regla del ROY sin otro debutante arriba (Sodero sigue en el All-Rookie); los lugares 2 a 5 del ZPOY de 2026, de `premios-lugares.ts` (informe `zpoy-1967-2026-2026-12-30.md`, al final) |
| `listas/2026-12-31-54-mvp-1988-2000.txt` | 1988 a 1998 (7) | borrador v.3.12.0.3 | los MVP de 1987/88 a 1999/00 que confirmó el usuario (`fuente/mvp-1988-2000-usuario-2026-12-31.txt`) y lo que va con cada uno: ZPOY, FMVP 1989 y STR 1996 y 1998 |
| `listas/2026-12-31-55-revision-1988-2000.txt` | 1998 | borrador v.3.12.0.3 | la revisión de coherencia con esos MVP: TOTS-A (Salas por Palermo) y MIP (Guglielminpietro por Vespa) |
| `listas/2026-12-31-56-roy-sub-mip-regla-unica.txt` | 1932 a 2000 | borrador v.3.12.0.4 | ROY, SUB y MIP con una sola regla para todos los años (el usuario: "Solo busco que sigan un criterio linear e idéntico para cada uno de los años" y "Recalculá ROY, SUB y MIP de 1931 a 2000"): cambian 29 ROY, 49 SUB y 52 MIP, y 5 TOTS-R para que entre el ROY. La escribe `premios-elegibles.py --lista`; año por año, con los que siguen y por qué: `roy-sub-mip-regla-unica-2026-12-31.md` |
| `listas/2027-01-01-57-mip-tres-temporadas-sin-top5-draft.txt` | 1937 a 1996 | borrador v.3.12.0.5 | dos condiciones más para el MIP, del usuario: tres temporadas en la liga antes de la del premio (en 1932 y 1933, las que hubo) y no ser de los cinco mejores de su draft ("crecimiento esperado"): cambian 43 MIP; ROY y SUB, iguales. Tabla con cada cambio y el porqué, en `roy-sub-mip-regla-unica-2026-12-31.md` |

Revisión de las 23 temporadas (06/12): `revision-1932-1954-2026-12-06.md`.
Revisión de 1955-1966 y reparto por club de los equipos ideales (06/12):
`revision-1955-1966-2026-12-06.md` (con las correcciones de la v3.5.8 al
final).
Revisión objetiva de 1932-1966 (06/12, v3.5.9): `revision-objetiva-2026-12-06.md`
(la regla y cada cambio). Cada lista nueva del usuario se pasa también por
`premios-objetivos.py` (con 1967-1989 habrá que sumar esos años: hoy mide
1932-1966).

Revisión de la lista de 1967-1989 (07/12, v3.5.16):
`revision-lista-1967-1989-2026-12-07.md` (`premios-1967-1989.py --revisar`):
el lugar de cada elegido en el ranking del algoritmo, las reglas de
1932-1966 que no se cumplen, los huecos y el Olimpia de Plata (año
calendario contra las temporadas europeas desde 1985/86).
