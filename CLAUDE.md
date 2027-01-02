# Proyecto: Liga Profesional Argentina 2026 en Basketball GM

Rama de trabajo: `liga-profesional-ar-2026-json` (fork `Nacho1605/zengm`).
Detalle completo, estado, pendientes y bitácora: **`data/argentina/TRASPASO.md`**.

Al empezar una sesión nueva: primero traer la rama de GitHub (`git fetch
origin liga-profesional-ar-2026-json` y `git merge --ff-only FETCH_HEAD`): la
copia local puede venir atrasada. Después leer este archivo y TRASPASO.md,
correr la auditoría (y la validación) sobre la última versión y confirmarle al usuario
el estado en pocas líneas antes de seguir. Si manda su liga exportada,
compararla con la del repositorio (huella sha256) e importar sus cambios con
`desde-juego.ts`, dándole como base la versión sobre la que jugó el usuario
(si hay una más nueva, sin esa base los OVR cambiados después volverían al
valor viejo).

## Qué es

Un **archivo de liga** (JSON) para jugar en la página oficial
https://play.basketball-gm.com/ **sin modificar el motor**: fútbol argentino
simulado con el motor de básquet (11 en cancha, 2 tiempos de 45', empates, 3
puntos por victoria). Todo se logra con ajustes del archivo. Los cambios al
código del motor que hay en esta rama son viejos y NO sirven para la página
oficial.

## El usuario

- Habla español rioplatense; responderle en español, claro, sin jerga técnica
  (no programa). Pide brevedad cuando lo dice. El 03/12 se abrumó ("el
  proyecto avanzó más rápido de lo que puedo comprender"): mensajes cortos,
  una decisión por vez, sin cuadros largos salvo que los pida.
- **Cada mensaje termina con los links** (pedido del usuario, 03/12): la
  planilla de libres (https://claude.ai/artifact/FjBhUbTKH3inXnvN22VWCX) y la
  escalera por puesto (https://claude.ai/artifact/QBmdQXyJf4kKCSxMxTAa3U);
  desde el 04/12, también la página de retirados e históricos
  (https://claude.ai/artifact/SmkqSYD7QYiJ6iPDzXSpT4: el usuario la pidió "al
  mismo nivel" que las otras dos). Desde la v3.5.2 (04/12), mientras carga
  los premios, también la de premios por temporada
  (https://claude.ai/artifact/7AFFt69HJGe7FQUSk4Cf7g; propuesta de Claude,
  el usuario no lo pidió: si no la quiere ahí, sacarla). Desde el 10/12,
  mientras carga los escudos, también la de escudos por época
  (https://claude.ai/artifact/1Vs24CswijwvTtWUZaZBeb; la pidió el usuario).
- **Nunca borrar información de jugadores** (el usuario, 03/12: "en el
  traspaso se borró información valiosa de jugadores ya cargados"; no dijo
  cuál, y la planilla coincidía con las copias de las tandas). Al rehacer
  TRASPASO.md, CLAUDE.md o la planilla, lo viejo se mueve a la historia, no se
  borra; de cada lectura de la planilla se guarda una copia tal cual en el
  repositorio (`libres-planilla-tanda-N-FECHA.json`); en la planilla, Claude
  solo escribe en sus columnas (D, E, F, G y las que el usuario le pida).
- Armar y comprobar cada versión dentro del mismo mensaje (06/12: no le
  gustó que el mensaje se cerrara con el armado "en segundo plano"): los dos
  armados corren a la vez, pero se espera a que terminen antes de responder.
- No confía en pruebas que no puede ver: no correr simulaciones ni pruebas
  ocultas; decir siempre qué se verificó y cómo (validación de esquema,
  auditoría, comparación con la versión anterior, y contarlas).
- Le gusta tener todo a mano: cada versión va al repositorio y se le manda el
  `.json.gz`. Datos que manda (tablas, estadísticas) se guardan en archivos.
- Edita cosas dentro del juego (fotos, ratings, equipos) y manda su liga
  exportada: SIEMPRE importar esos cambios con `desde-juego.ts` antes de armar
  una versión nueva, o se pierden. De lo que cambia en el juego se trae solo
  el OVR (`desde-juego.ts`, desde el 28/11): todos los jugadores quedan con la
  forma del archivo, autogenerada. El usuario: no darles mucho valor a sus
  retoques chicos de forma ("a veces no sé bien lo que hago"). Si una forma
  que dejó parece querer decir algo, proponerle un rasgo.
  `RATINGS_A_MANO=si` guarda ratings exactos solo si él lo pide.
- **Avisarle siempre los datos que faltan en las fichas** (el usuario,
  10/12: "Te pedí que me avises siempre si falta cargarles datos a los
  jugadores"): con cada lista y cada versión, `python3
  tools/argentina/fichas-premiados.py ARCHIVO.json SALIDA.md` (ganadores de
  los premios ya trabajados: BDO, FMVP, DPOY, Golden Boot, Playmaker y
  Guante, y desde el 30/12/2026 el ZPOY; el usuario: los ROY, SUB, MIP... "no tienen nada cargado. Es
  lógico"; `--todos` para todos; desde el 29/12/2026, hasta 2026 y también
  los de hoy) y decírselo en el mensaje. **Obligatorios,
  solo foto y dorsal** (el usuario, 10/12: "Sobre la altura, nacimiento,
  peso, etcétera: vamos a dejar de contarlo como algo 'obligatorio' para
  remarcar... Si no cambié el estimado, no pasa nada"). El dorsal tiene que estar también
  en las temporadas (el juego lo toma de ahí; `historicos.ts` lo copia de la
  ficha desde el 10/12). Desde el 01/01/2027, en la página de retirados, "Para
  cargar ahora" (lista de premios) junta a los premiados sin foto y a los de la
  última temporada sin nombre de pila; los retirados sin número por las reglas
  de los dorsales ya no cuentan como faltantes.
- Cuando pide una revisión o un análisis, todo se abre a discusión (el
  usuario, 26/12: "no hay nada pétreo"): lo fijo (sus decisiones, los
  reconocimientos, los MVP) se respeta, pero el informe muestra dónde la
  revisión elegiría otra cosa, para que él decida.
- Decide él. Quiere que Claude analice por su cuenta (no por reglas escritas
  ni fórmulas) y le devuelva sus dudas; él corrige.
- Usa esfuerzo alto (xHigh) mientras se afinan los procedimientos.
- **Modo lote desde el 07/12** (la sesión anterior consumió demasiado tiempo
  y uso; donde choque con lo de arriba, manda esto):
  1. Al empezar, sin auditoría, validación ni armado: confirmar la última
     versión en dos líneas y esperar sus listas.
  2. Cada lista (retirados, premios, escalera): guardarla tal cual en su
     carpeta (`retirados/listas`, `premios/listas`, `escalera/listas`) y
     aplicarla con su herramienta (`retirados-lista.ts`, `premios-lista.ts`,
     `aplicar-listas.ts`), sin armar versión. Respuesta corta: qué se aplicó
     y avisos. **Desde el 07/12 (el usuario: "Estaría bueno que el OVR y/o
     los datos se actualizaran en el artefacto a medida que los vamos
     cambiando"), después de aplicar una lista de retirados o de premios:**
     rehacer las tandas si cambió una jerarquía o un nombre, armar un
     borrador en el scratchpad (`..._v.3.6.2.1_futbol.json`: sin versión
     nueva ni archivo en la carpeta), regenerar las páginas con él
     (`retirados-web.ts BORRADOR ULTIMA_VERSION`, `escalera-web.ts`,
     `premios-web.ts`), rotular su "version" como "vX + tu lista ...
     (borrador, sin versión nueva)" y republicarlas en los mismos links.
     Si la lista trae algo prohibido (un draft antes de 1931: lo viejo que
     vuelve a aparecer), se saca y se guarda la lista tal cual en
     `retirados/listas-tal-cual/` (no en `listas/`, que lee el aplicador).
  3. Nota que las herramientas no hacen (temporadas nuevas, nombres,
     parientes, cosas raras): preguntar antes de construir nada. Ya resuelto:
     `historicos/temporadas-usuario.json`, `NOMBRE_CORREGIDO` (y
     `premios/a-mano.json`), "parientes" en `historicos/desde-juego.json`; si
     cambia una jerarquía o un nombre, rehacer las tandas.
  4. Solo con "armá": UN armado, validación, control de las listas
     (`retirados-lista-control.py`); commit, push, las páginas en los mismos
     links, el `.json.gz` y un resumen corto. Los dos armados con la misma
     huella, solo si los pide. **Salón de la Fama en pausa desde la v3.5.19**
     (el usuario, 07/12: "para que no de más errores"): no correr
     `salon-de-la-fama.py`; el armado usa la lista guardada y no frena.
     Antes decía: "y `salon-de-la-fama.py` (si cambia, `--escribir` y
     rearmar solo si hace falta)". El usuario, 08/12: "lo rearmaremos en
     otro momento, no hay problema si desaparecen jugadores de él. No
     gastemos tokens en eso todavía a no ser que sean errores muy graves".
     Se descongeló solo para la v3.6.10 (el usuario, 11/12: "descongeles el
     Salón de la Fama solo por este mensaje"): reglas nuevas y otra vez en
     pausa. Otra vez el 19/12 (el usuario: "descongela el HOF y actualizalo"): con
     1990-1997, 131 lugares (la misma proporción por temporada), 134
     miembros; y otra vez en pausa. Otra vez el 26/12 (el usuario: "descongela el
     Salón de la Fama. Harás el recálculo, ahora que actualizamos All-Leagues
     y All-Stars"): con 1998, 133 lugares, 136 miembros; y otra vez en pausa.
     Otra vez el 29/12 (el usuario: "descongelá y rearmá momentáneamente el
     HOF"): los mismos 136, sin cambios; y otra vez en pausa. Otra vez el
     02/01/2027 (el usuario: "actualizá el Salón de la Fama"): con 1999 y 2000,
     136 lugares, 138 miembros; y otra vez en pausa. Y en la v3.13.1 (el usuario:
     "Con el Salón de la Fama actualizado de vuelta"): 140 miembros; otra vez en pausa.
  5. Nada de controles, informes ni herramientas extra sin pedido; el armado
     se espera en un solo paso. Esfuerzo medio para las listas de rutina.
  6. **Un error no rehace la carga** (desde la v3.5.19; la v3.5.19 tardó más
     de una hora por cuatro errores al final del armado, 9 minutos cada uno;
     el usuario: "Es una LO-CU-RA"): `armar-v2.sh` corre primero
     `control-previo.ts` (segundos: premios, puestos por temporada,
     parientes y lo anotado contra las tandas; si falla, no arma) y guarda
     los intermedios: si un paso falla, se arregla y se sigue con
     `DESDE=paso` (ver el encabezado de `armar-v2.sh`). Antes de armar,
     correr `node tools/argentina/control-previo.ts` sirve para ver los
     problemas sin esperar. Desde el 07/12 el armado completo tarda unos 42
     segundos (eran 9 minutos; 8 eran los históricos: `carrera.ts` busca los
     gemelos más rápido, con la misma huella).

## Cómo se arma el archivo

```bash
export PATH=/opt/node24/bin:$PATH   # Node 24 (los .ts corren directo)
node tools/argentina/control-previo.ts             # segundos: lo que frenaría el armado (lo corre armar-v2.sh primero)
tools/argentina/armar-v2.sh data/argentina/BBGM_Argentina_2026_v.X.Y.Z_futbol.json   # si un paso falla: DESDE=paso (encabezado del script)
node tools/argentina/validar.ts ARCHIVO.json     # esquema oficial: 0 errores
node tools/argentina/auditar.ts ARCHIVO.json     # 61 controles (desde el 08/12, también las Estrellas)
node tools/argentina/escalera.ts ARCHIVO.json 52 EQUIPO   # OVR por posición
node tools/argentina/ver-equipo.ts EQUIPO [...]  # plantel por línea con datos
node tools/argentina/cruces.ts                   # jugadores con números en dos clubes
node tools/argentina/vecinos.ts ARCHIVO.json EQUIPO  # cada jugador contra sus vecinos de la escalera
node tools/argentina/pares-minutos.mjs ARCHIVO.json EQUIPO  # segunda revisión: contra los de su puesto con minutos parecidos
python3 tools/argentina/revision-datos.py ARCHIVO.json D.json && python3 tools/argentina/revision-modelo.py D.json M.json  # revisión general: OVR esperado de todos (necesita numpy)
python3 tools/argentina/revision-datos2.py ARCHIVO.json D2.json  # + revision-juveniles.py y revision-defensores.py
python3 tools/argentina/revision-modelo-sin.py D.json EQUIPO M.json  # OVR esperado de un equipo nuevo, con el modelo ajustado sin él
python3 tools/argentina/sofascore-listas.py S.json  # cruza las listas de Sofascore por puesto del usuario con los planteles
node tools/argentina/techo-esperado.mjs EQUIPO APELLIDO OVR "rasgo1,rasgo2" ...  # techo esperado con distintas formas (reglas de crecimiento del juego, sin azar)
node tools/argentina/arqueros.ts ARCHIVO.json > data/argentina/arqueros/valores-actuales.md  # lista de arqueros vs hoy
node tools/argentina/ajustar-ovr.ts EQUIPO APELLIDO OVR  # cambia un OVR (y sus ratings a mano)
node tools/argentina/desde-juego.ts LIGA_DEL_USUARIO.json VERSION_QUE_USÓ.json # importa fotos, OVR, parientes y equipos (a equipos.csv); las camisetas del juego no
node tools/argentina/equipos-csv.ts ARCHIVO.json # regenera equipos.csv desde una versión (conserva "club" y "revisar")
python3 -I tools/argentina/simulacion/sim-nivel.py LIGA_SIMULADA.json VERSION.json data/argentina/planteles  # (29/12/2026) liga simulada del usuario (solo se lee, no se importa): nivel por temporada; las otras sim-*.py (origen, picos, suba del draft, premios, Estrellas y Salón, GOAT por partes y con topes, +/-, puestos, PER, retiros, empates y lesiones) y las sim-*.mjs; informe de la liga 2027 → 2040: data/argentina/simulacion-2040-analisis.md; de la 2027 → 2068, con las correcciones para la v3.11.8: data/argentina/simulacion-2068-analisis.md (también sim-suba-exacta.py LIGA VERSION planteles [--escalonada], el nivel con otra suba del draft con la cuenta del OVR del juego; sim-salon-umbral.py, el Salón de la Fama del juego; y premios-calibracion/sim-calibrar-puestos.ts, sim-gala.ts y sim-premios-reales.py, la gala recalculada y sus factores por puesto)
node tools/argentina/completar-rendimiento.mjs EQUIPO  # Rendimiento completo de un plantel ya cargado (datos en data/argentina/rendimiento/)
node tools/argentina/escalera-web.ts ARCHIVO.json ANTERIOR.json  # datos de la escalera del usuario
node tools/argentina/retirados-web.ts ARCHIVO.json ANTERIOR.json  # datos de la página de retirados e históricos
node tools/argentina/retirados-lista.ts data/argentina/retirados/listas/FECHA.txt  # aplica la lista de la página de retirados (v3.5.18): datos, jerarquía, puesto y rasgos; las notas, a mano; después rehacer las tandas
python3 tools/argentina/retirados-lista-control.py LISTA.txt ARCHIVO.json data/argentina/retirados/retirados.json SALIDA.md  # control: cada cambio de la lista contra el archivo armado (correrlo después de retirados-web.ts: lee alturas y rasgos de la página rehecha)
node tools/argentina/secundarias.ts data/argentina/secundarias/TANDA.txt  # posiciones secundarias: controla la fila "Total" y las pasa a los planteles
node tools/argentina/aplicar-listas.ts data/argentina/escalera/listas/FECHA.txt  # aplica las listas de OVR y rasgos que el usuario copia de la escalera
node tools/argentina/eventos-programados.ts ENTRADA.json SALIDA.json  # ascensos y descensos programados (lo corre armar-v2.sh al final)
node tools/argentina/lideres.ts ENTRADA.json SALIDA.json  # (12/12) títulos de líder de rebotes, quites y tapones 1931-1989 (desde la v3.8.0, 1931-1997 sin 1992) con la regla del juego (la negrita); dos el mismo año sí, los tres no (el usuario, 12/12) (lo corre armar-v2.sh, entre en-pausa.ts y avanzadas.ts)
node tools/argentina/premios-lugares.ts ENTRADA.json SALIDA.json  # (12/12) lugares 2 a 5 de cada premio individual 1931-1989 (rank 2-5; el juego cuenta solo el 1; desde la v3.7.3.5, el FMVP sin lugares: uno solo), como mucho 2 del mismo club entre los cinco (FMVP 3; Golden Boot y Playmaker sin tope); desde la v3.7.3.3, primero los de premios/lugares-revision2.json (la segunda revisión, aceptada; si cambia un ganador, rehacerlo con premios-revision2.py sobre el archivo armado); con un tercer argumento, el informe (en armar-v2.sh: LUGARES_INFORME=ARCHIVO.md; el del 12/12: premios/lugares-1931-1989-2026-12-12.md); desde el 30/12/2026, también el ZPOY de cada zona: el ganador arriba de los de su zona (la de su club de más partidos); sin ZPOY cargado, ZPOY_PROPUESTA=LISTA.txt escribe el primero de cada zona, ZPOY_DETALLE=ARCHIVO.json los diez primeros y ZPOY_LIBRES=ARCHIVO.json los que ningún premiado de su zona tapa; ZPOY=no, sin él; desde la v3.11.9, también los lugares 2 a 5 del ZPOY de 2026 (el usuario: "Otorgar, además, como corresponde, los #2 al #5 del ZPOY en 2026"; sin medida, el orden es el OVR y las titularidades, con los ganadores y equipos ideales de 2026; los demás premios de 2026, solo el ganador; ZPOY_2026=no, sin ellos); desde el 30/12/2026 (4), las reglas con el menor cambio (el orden más cercano a la medida que las cumple; LUGARES_METODO=subir, como antes), en el MVP y el ZPOY la ventaja de cada puesto (K_VOTO_MVP, con los MVP del usuario; VOTO_MVP_PUESTOS=no, sin ella), los lugares que fija el usuario (premios/lugares-usuario.json: el ZPOY de 2026), MEDIDA_ARCHIVO=ARCHIVO.json con otra medida y ORDEN_SALIDA=ARCHIVO.json escribe el orden de cada temporada (lo corre armar-v2.sh, después de estrellas.ts)
python3 -I tools/argentina/premios-revision2-datos.py DATOS.json && python3 -I tools/argentina/premios-revision2.py ARCHIVO.json DATOS.json INFORME.md PROPUESTA.json  # (13/12) segunda revisión de los premiados 1931-1989 con los números de los partidos (no solo el OVR), la lista mundial y mis listas anteriores; no toca el archivo (premios/revision2-1931-1989-2026-12-13.md y lugares-propuesta-2026-12-13.json; aceptada en la v3.7.3.3: lista 35 y premios/lugares-revision2.json, que lee premios-lugares.ts)
node tools/argentina/conversion/avanzadas.ts ENTRADA.json SALIDA.json  # (10/12) PER, EWA, WS, BPM, VORP, ORtg, DRtg, %, +/- y On/Off de 1931-1989 (desde la v3.8.0, 1931-1997 sin 1992) como los calcula el juego (lo corre armar-v2.sh antes de estrellas.ts); desde la v3.11.8 (29/12/2026 (11)), el PER con la cuenta de hoy del juego oficial (normalizado con los minutos de todos, media 15; antes 6,82 y EWA negativo; PER_VIEJO=si, la de antes); desde el 29/12/2026 (8), el DWS de 1931-1998 es el del fútbol: la defensa real del club (puntos recibidos en el cara a cara contra la liga) repartida por el peso de cada puesto (`PESO_DWS`, la mediana de los titulares del motor), los minutos y las paradas, sin negativos (2026, con la cuenta del juego; el juego lo usa en su Salón de la Fama desde 2027, en los retiros y para retirar camisetas; nosotros, en nada); diagnóstico contra el motor: python3 tools/argentina/conversion/avanzadas-diagnostico/diag.py ARCHIVO.json (y diag2, diag3, diag4)
node tools/argentina/premios-lista.ts data/argentina/premios/listas/FECHA.txt  # pasa la lista de premios del usuario a premios/a-mano.json
node tools/argentina/visualizador-tarjetas.cjs ARCHIVO.json.gz SALIDA.json  # (14/12) abre el visualizador del usuario (bbgm-league-explorer) en un navegador sin pantalla y lista con sus funciones las tarjetas de premios ("Photo finish", "Robbed"), las carreras y la lista "Most robbed"; informe del 14/12: premios/visualizador-tarjetas-2026-12-14.md
python3 tools/argentina/imagenes-por-origen.py ARCHIVO.json SALIDA.xlsx [CARPETA] [--retirados]  # (14/12; con --retirados, solo las fotos de los jugadores clásicos: fotos/imagenes-clasicos-por-origen-2026-12-14.xlsx) todas las imágenes del archivo (fotos, escudos de hoy y de cada temporada, banderas), una fila por link, ordenadas por origen, con una columna para el link nuevo de Imgur; la foto metida en el archivo (data:image) va a CARPETA; la del 14/12: data/argentina/fotos/imagenes-por-origen-2026-12-14.xlsx
node tools/argentina/visualizador-montana-rusa.cjs ARCHIVO.json.gz  # (14/12) cuenta las "Roller-coaster" con las funciones del visualizador del usuario (tiene que dar 0; la corrección la hace tools/argentina/montana-rusa.ts dentro de historicos.ts: con todo el OVR puesto, ningún retirado con 4 cambios de dirección de 3 o más puntos, con el menor cambio; lo puesto a mano no se mueve)
node tools/argentina/premios-web.ts ARCHIVO.json  # datos de la página de premios por temporada (desde el 30/12/2026, el ZPOY de cada zona aparte y sin LMVP)
node tools/argentina/premios-formula.ts ARCHIVO.json INFORME.md [SALIDA.json]  # (17/12; desde el 25/12/2026 (2), 1931-1998, HASTA=año para otro tope; el SUB con la regla de premios-coherencia.py; desde el 30/12/2026 (4), con la gala nueva y pm100) ganadores de 1931-1989 con la cuenta del juego y la gala de los partidos de cada año, contra los guardados (informe por premio; SUB antes de 1967: entre un sexto y el 60 % de los partidos); no toca el archivo (premios/formulas-por-anio-2026-12-17.md)
python3 -I tools/argentina/premios-revision2.py ARCHIVO D.json R.md R.json LECTURAS.json && python3 -I tools/argentina/premios-combinada.py ARCHIVO FORMULA.json LECTURAS.json INFORME.md PROPUESTA.json LISTA.txt [DECISION.json]  # (17/12) segunda revisión combinada: fórmula del juego + lectura de los partidos, cambia solo si otro gana en las dos; por premio; no toca el archivo (premios/revision-combinada-2026-12-17.md y la lista propuesta-2026-12-17-revision-combinada.txt); con DECISION.json (lo que el usuario mantiene y cambia, por premio y año; premios/revision-combinada-decision-2026-12-17.json), aplica su decisión con las reglas (DPOY, FMVP, equipos con tope de 2 por club) y escribe el informe y la lista para premios-lista.ts (premios/revision-combinada-aplicada-2026-12-17.md y listas/2026-12-17-39-revision-combinada-aceptada.txt)
node tools/argentina/escudos-web.ts ARCHIVO.json [VERSION]  # (10/12) datos de la página de escudos por época (slug 0407a67e-78c8-466b-84b0-0ff7d53ac83c; desde el 21/12, con "Borrar todo" como las otras)
node tools/argentina/escudos-lista.ts data/argentina/escudos/listas/FECHA.txt  # (v3.6.5) pasa la lista de escudos a escudos/escudos.json (lo nuevo manda sobre los años que pisa; lo demás queda); escudos.ts la aplica al armar
node tools/argentina/trayectoria.ts ENTRADA.json SALIDA.json  # (v3.7.3.6; el usuario, 14/12: "Cargá la trayectoria real de los históricos (draft, pases como 'firmó como libre', retiro y Salón de la Fama)") a cada retirado: evento y transacción "draft", "freeAgent" por cada cambio de club (entre temporadas, en la pretemporada de la nueva; en la misma temporada, en la temporada regular; sin contrato), "retired" y "hallOfFame"; eid desde el más alto que ya hubiera; los links con /l/1/ (el juego los corrige); llena "Career path" y "Transactions and events" del visualizador y las transacciones del juego; desde el 17/12, también las muertes trágicas de `historicos/tragedias.json` (Orte y Mouriño, relato del usuario en `historicos/tragedias/`): el evento "tragedy", el que lee la página Tragic Deaths, en el año de muerte del archivo; desde la v3.7.3.10, muertos en actividad (el usuario: "nunca se retiraron oficialmente"): muerte = retiro = última temporada, con su último club y sin evento de retiro (lo corre armar-v2.sh al final)
node tools/argentina/colleges.ts ENTRADA.json SALIDA.json  # College con los nombres de equipos.csv (lo corre armar-v2.sh; equivalencias en colleges.json)
node tools/argentina/conversion/control-carrera.ts ARCHIVO.json ANTERIOR.json  # carrera completa de los retirados: cuadra todo y contra los récords del motor
python3 tools/argentina/historicos-ovr-temporada.py D.json PLANILLA_1932_1966.xlsx CUADROS.md --anuarios PLANILLA_1967_1989.xlsx [--formaciones PARTE3.xlsx]  # OVR por temporada de los históricos (cuadros; con la parte 3, también los de campo de 1967-1989; con --1990, los de El Gráfico 1990-1997, desde el borrador v.3.8.0.1 con su promedio de puntajes pesado como el Sofascore en 2026: PROMEDIO_EG=no, sin él)
python3 -I tools/argentina/anuarios-parte3-verificar.py PARTE3.xlsx PARTE2.xlsx  # control de goles y formaciones 1967-1989 contra la parte 2
python3 -I tools/argentina/asistencias-verificar.py tablas-historicas/fuente/maximos_asistentes_1932_1989.xlsx [data/argentina/historicos/pases-de-gol-1932-1966.json] --1931 tablas-historicas/fuente/anuario_1931.xlsx  # (desde la v3.6.0, con 1931) control de los pases de gol 1932-1966 (hojas entre sí y contra las tandas); con la salida, el archivo que usa historicos.ts
python3 -I tools/argentina/puestos-temporada.py data/argentina/tablas-historicas/fuente/puestos_1932_1989.xlsx data/argentina/tablas-historicas/fuente/anuario_1931.xlsx data/argentina/historicos/puestos-por-temporada.json  # (con 1931 desde la v3.6.0) puesto de cada histórico en cada temporada (archivo del proyecto "Anuarios"; v3.5.8)
python3 tools/argentina/premios-objetivos.py D.json data/argentina/tablas-historicas/fuente/jugadores_1932_1966.xlsx LISTA.txt INFORME.md [--nominados]  # revisión objetiva de los premios a mano 1932-1966 (v3.5.9): la lista de cambios, para premios-lista.ts; con --nominados, también la lista mundial de BigSoccer (premios/fuente/lista-mundial-1920-1994.json)
python3 tools/argentina/premios-1967-1989.py D.json SALIDA.md [LISTA.txt] [--revisar LISTA_USUARIO.txt REVISION.md]  # propuesta de premios 1967-1989 por algoritmo (07/12): cinco candidatos y menciones, dos quintetos, contra los anuarios y la lista mundial; no toca el archivo (premios/propuesta-1967-1989-2026-12-07.md); con --revisar, revisa una lista del usuario: lugar de cada elegido, reglas, huecos y el Olimpia (premios/revision-lista-1967-1989-2026-12-07.md)
# (26/12) jugadores que El Gráfico escribe de dos formas en las filas de 1991-92 y 1997-98 (Burella/Burela, Acebal/Aceval...): data/argentina/historicos/eg-mismo-jugador.json (año → forma → "es", y "linea"/"puestosEntro" si la revista los da mal; desde el 28/12, "fichas": dos fichas de la misma persona que anuario_eg.py no junta solo, Arruabarrena y Fornero); anuario_eg.py junta sus filas, la vara de cada año va sin juntar (anuario_eg.PARTES en historicos-ovr-temporada.py), desde el 28/12 la forma juntada no da el puesto de la carrera salvo que sin ella quede estimado (anuario_eg.ORIGEN), y la forma que se va deja un hueco en la tanda 6 (unir.json, "tanda": 6; si el que queda cambia de draft, "sinPick" o un hueco con "pid": false para su pick viejo). Aplicar la lista RET con las tandas de antes (si no, los premios no pasan al nombre nuevo). Después: anuarios-eg-enlaces.py, las seis tandas, primera-mitad.py y premios-estadia.py; comparar las tandas con las de antes (solo cambian los tocados)
# (10/12) jugadores que la planilla escribe de dos formas (los 11 brasileños; Vicente de la Mata II, con CORTES en historicos-tanda.py y SEPARAR_CALCULO_DESDE en historicos-ovr-temporada.py porque el padre tiene el mismo nombre): data/argentina/historicos/unir.json + tools/argentina/anuario_unir.py (lo usan las 4 herramientas que leen las planillas); la vara de cada año, sin juntar; "huecos": el pid y el pick que dejan (así no se corre el pid de nadie: la página de retirados sigue a cada uno por su pid). Después de juntar: rehacer las tandas (ahora 2 minutos), puestos-temporada.py y asistencias-verificar.py, y comparar por pid
python3 tools/argentina/playmaker-candidatos.py  # (09/12) candidatos y menciones del Playmaker 1967-1989 de la propuesta → premios/playmaker-candidatos-1967-1989.json; historicos.ts les da los totales de asistencias más altos de su año, en orden, con el Playmaker a mano primero (asistencias estimadas: "no los uses como regla de oro", el usuario)
node tools/argentina/estrellas.ts ENTRADA.json SALIDA.json  # (08/12) All-Star de 1931-1989: los de los premios y el resto hasta 36 (desde la v3.6.10, por el OVR del año: los 12 mejores siempre y el resto por línea, 4 arqueros; ESTRELLAS=cuenta, con la cuenta del juego como antes; desde la v3.7.4, también los dos equipos de cada año por capitanes, la tienda allStars que lee la página All-Star del juego: los dos de más OVR eligen por turno, "Team Apellido", sin partido; desde el 29/12/2026, el que cambió de club en el año juega ese partido con el club de la primera mitad, no con el de más partidos del año; desde el 30/12/2026, también 2026, con el Apertura como primera mitad: forma por su equipo ideal, club por su tabla contra la anual, sin los que llegaron de afuera a mitad de año; ESTRELLAS_2026=no, sin 2026; desde el 02/01/2027, hasta 2000, suma la Selección, `seleccion/lista.json`: medio punto por partido por año, hasta 2,5, y 1 más el año de un Mundial o una Copa América ganada con él en el plantel; al que faltó por ese torneo no se le descuenta, y en 1967-1984 el que jugó solo el Nacional se mide con ese torneo; ESTRELLAS_SELECCION=no, sin eso) (lo corre armar-v2.sh, antes de puesto-oficial.ts)
python3 tools/argentina/estrellas-historicas.py PRE.json ARCHIVO.json SALIDA.json [INFORME.md]  # (08/12) Estrellas que el juego elegiría en 1931-1989 (2,5 × EWA + WS, los 36 mejores); PRE = colleges.json del armado (antes de puesto-oficial.ts)
python3 -I tools/argentina/dorsales-lugares.py tablas-historicas/fuente/puestos_1932_1989.xlsx tablas-historicas/fuente/anuario_1931.xlsx data/argentina/historicos/lugares-por-temporada.json  # (21/12) veces que cada histórico fue titular con cada número, por temporada y club, del lugar en las formaciones (cada línea de derecha a izquierda; numeración del usuario en su encabezado); la lee historicos.ts con dorsales-historicos.ts (dorsal de cada temporada de los retirados, desde cero: lugar, banco 12-16 desde 1968 y el 12 del arquero desde 1959, sin formación el de su puesto; la ficha, el que más temporadas usó; "numero" y "numeroTemporadas" de desde-juego.json quedan sin usar)
python3 tools/argentina/camisetas.py ARCHIVO.json  # pesos de los números de camiseta por puesto (data/argentina/camisetas.json; v3.5.17; cargar-plantel.ts los pone en jerseyNumbers)
node tools/argentina/puesto-oficial.ts ENTRADA.json SALIDA.json  # puesto oficial de los retirados = el de su carrera (lo corre armar-v2.sh; v3.5.17)
python3 tools/argentina/fichas-premiados.py ARCHIVO.json SALIDA.md [--todos|--puesto|--equipos|--individuales]  # (10/12; --individuales desde el 19/12: todos los premios individuales, sin equipos ideales; --todos --por-premio desde el 26/12: una sección por premio, el All-Rookie al final) foto y dorsal (también en cada temporada) de los ganadores de BDO, ZPOY (desde el 30/12/2026), FMVP, DPOY, Golden Boot, Playmaker y Guante: avisarle al usuario lo que falte; con --puesto, los de los premios por puesto (STR, WNG, N10, MID, FB, CB), agrupados por premio; con --equipos (11/12), los de los equipos ideales (TOTS-A, TOTS-M, TOTS-D)
python3 tools/argentina/salon-de-la-fama.py ARCHIVO.json [--escribir]  # Salón de la Fama propio: elige los miembros (salon-de-la-fama/miembros.json); sin --escribir, compara con la lista guardada (v3.5.17; reglas nuevas desde la v3.6.10; en pausa: no correrlo sin pedido)
node tools/argentina/en-pausa.ts ENTRADA.json SALIDA.json  # (11/12, v3.6.10) saca del archivo a los retirados en pausa (retirados/en-pausa.json: las 30 leyendas sin anuario y los 12 de la planilla; copia exacta en en-pausa-2026-12-11.json), los parientes que los nombraban, y pasa sus números retirados (EST #11 a Juan Ramón Verón) (lo corre armar-v2.sh después de premios-a-mano.ts)
python3 tools/argentina/historicos-tanda.py D.json PLANILLA_1932_1966.xlsx PLANILLA_1967_1989.xlsx data/argentina/historicos/tanda-N.json [--formaciones PARTE3.xlsx] [--metodo-02-12] [--tanda 2|3|4|5|6] --1931 tablas-historicas/fuente/anuario_1931.xlsx [--1990 tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx]  # una tanda de históricos para cargar (método del 04/12: sin montaña rusa y con el peso de la carrera; --metodo-02-12, como la tanda 1 del 02/12; --tanda 2, las leyendas retiradas hasta 1990; --tanda 3, todos los demás de las planillas; --tanda 4, las leyendas que siguieron después de 1990 (v3.5.16); --tanda 5, los que solo jugaron en 1931 (v3.6.0); desde la v3.8.0, con --1990 (El Gráfico 1989-90 a 1996-97, sin 1991-92) las cinco suman las temporadas 1990-1997 de los que siguieron y --tanda 6 son los nuevos de El Gráfico (después de las otras cinco: lee de ellas los homónimos); todas con --formaciones y, desde la v3.6.0, con --1931; tarda 1 minuto (desde la v3.8.0, unos 4 con las seis a la vez); en paralelo)
python3 -I tools/argentina/anuarios-eg-verificar.py data/argentina/tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx .  # (18/12) control propio de los anuarios de El Gráfico 1989-90 a 1996-97 (sin 1991-92) contra nuestras tablas: partidos, goles y goles recibidos por club y torneo
python3 -I tools/argentina/eg-1992.py [CARPETA] [--informe SALIDA.md] [--json SALIDA.json]  # (18/12) 1991-92 desde las páginas de El Gráfico de cada fecha (el usuario las manda; Claude las pasa tal cual a tablas-historicas/fuente/1991-92/TORNEO-fecha-NN.txt): controla resultados contra 1992.json, goles, titulares y cambios, y une cada jugador a un histórico de las tandas (informe: control.md en esa carpeta); no toca el archivo
python3 -I tools/argentina/eg-1992-filas.py LEIDO.json  # (19/12; con eg-1992.py, correrlos con las tandas y eg-enlaces.json de antes de la cruza: ver su encabezado; desde el 19/12 (2), también el puesto de cada lugar de la formación, que usa historicos-ovr-temporada.py en 1990-1997) 1991-92 como un anuario más: de lo que escribe eg-1992.py --json, una fila por jugador y club (titulares y cambios reales, promedio de las fichas) → historicos/eg-1992-filas.json (lo suma anuario_eg.py) e informe tablas-historicas/fuente/1991-92/cruza.md; casos a mano en A_MANO; después, anuarios-eg-enlaces.py y las seis tandas
python3 -I tools/argentina/eg-1998-filas.py  # (25/12; desde el 25/12/2026 (2), el puesto de cada lugar: con 3 adelante, el centrodelantero es el de más goles por partido y los otros dos "Y" (PG si es enganche, si no SF); con 3 en el medio sin pivote, el último SG es "X", enganche: Palermo F, Riquelme PG; historicos-ovr-temporada.py filtra 1998 por la línea de El Gráfico, salvo el arquero) 1997-98 desde las hojas "Sem." de la planilla de El Gráfico (Apertura 1997 y Clausura 1998): una fila por jugador y club → historicos/eg-1998-filas.json (lo suma anuario_eg.py, con_1998) e informe tablas-historicas/fuente/1997-98/cruza.md; casos a mano en A_MANO y CORREGIR; después, anuarios-eg-enlaces.py y las seis tandas (último año: 1998; los nuevos de la tanda 6 desde el lugar 1288 llevan el pid después de todos, historicos.ts)
python3 -I tools/argentina/eg-1999.py ARCHIVO.json [FECHA.txt ...] [--informe SALIDA.md] [--json SALIDA.json]  # (30/12/2026) temporada 1999 de El Gráfico fecha por fecha, como la transcribe el usuario (tablas-historicas/fuente/1998-99/TORNEO-AÑO-fecha-NN.txt; las líneas las elige él, el orden es el de la revista; formato y método de los puestos en su encabezado): controla contra 1999.json, goles y minutos, enlaza cada nombre con el archivo y da puesto, minutos, puntaje, goles y +/- de cada jugador; no toca el archivo (control-fecha-NN.md y leido-fecha-NN.json)
python3 -I tools/argentina/eg-1999-filas.py [SALIDA.json] [INFORME.md]  # (31/12/2026) temporada 1999 (Apertura 1998 + Clausura 1999) desde el anuario de El Gráfico del usuario (tablas-historicas/fuente/el_grafico_desde_apertura_1998.xlsx): una fila por jugador y club como eg-1998-filas.py → historicos/eg-1999-filas.json (la lee anuario_eg.py, `con_1999`) e informe tablas-historicas/fuente/1998-99/cruza.md (quién es quién, uniones de 1998 propuestas, controles contra 1999.json y la fecha 1 a mano); ID hasta 1811 = ficha del anuario 1989-97, los otros por el nombre; casos a mano en A_MANO y EN_PARTIDO
# (31/12/2026, v3.12.0) con 1999 en el archivo, la historia va de 1931 a 1999: los archivos con "1931-1998" en el nombre también traen 1999; las uniones de 1998, en eg-mismo-jugador.json; una leyenda en pausa que El Gráfico escribe con otro apellido, en ALIAS_PAUSA de anuarios-eg-enlaces.py (Abbondanzieri); si una unión nueva saca al jugador que era "antesDe" de un hueco viejo de unir.json, pasar ese hueco al siguiente (el armado frena)
python3 -I tools/argentina/premios-candidatos-1999.py ARCHIVO.json MEDIDA.json ELEGIBLES.json SALIDA.md  # (31/12/2026) candidatos a cada premio de 1999 con los números reales del anuario, partido por partido (minutos, goles, +/- en cancha, promedio de El Gráfico, vallas invictas): premios/propuesta-1999-2026-12-31.md; no toca el archivo
python3 -I tools/argentina/eg-anio-filas.py AÑO  # (31/12/2026) lo mismo que eg-1999-filas.py para cualquier temporada desde 2000 (la 1999/00 es 2000), con la planilla del usuario de fuente/ → historicos/eg-AÑO-filas.json (los lee solos anuario_eg.py) e informe tablas-historicas/fuente/1999-00/cruza.md; la última temporada histórica se cambia en un solo lugar, historicos/ultima-temporada.json (las .ts, con ultima-temporada.ts); después: anuarios-eg-enlaces.py, las seis tandas, primera-mitad.py, premios-estadia.py y el borrador; una temporada que el usuario había dado a mano y ahora trae el anuario pasa a "reemplazadasPorElGrafico" en temporadas-usuario.json (si no, el armado frena)
python3 -I tools/argentina/premios-candidatos-anio.py AÑO ARCHIVO.json MEDIDA.json ELEGIBLES.json SALIDA.md  # (31/12/2026) candidatos a cada premio de esa temporada, como el de 1999, y el top 10 de promedios de El Gráfico por posición (pedido del usuario): premios/propuesta-2000-2026-12-31.md; torneos, planilla y campeón de cada año en CONF; no toca el archivo
python3 -I tools/argentina/premios-estadia.py  # (26/12) partidos de su club mientras estuvo, de los que no estuvieron todo el año, 1931-1998 → premios/estadia-1931-1998.json (lo lee premios-elegibles.py); rehacerlo si cambian las tandas
python3 -I tools/argentina/premios-elegibles.py BASE.json [SALIDA.json] [--lista LISTA.txt] [--detalle INFORME.md]  # (31/12/2026 (9)) **ROY, SUB y MIP de 1931-2000 con una sola regla, igual todos los años** (el usuario: "Solo busco que sigan un criterio linear e idéntico para cada uno de los años, sin variaciones de metodología innecesarias"; sus elecciones a mano de esos tres ya no mandan: "sinEfecto" en decisiones-usuario.json y lugares-usuario.json). Escribe candidatos, orden de cada votación y ganadores en premios/elegibles-1931-1998.json; premios-coherencia.py los toma como fijos y premios-lugares.ts saca de ahí los lugares 2 a 5 (ROY: los otros cuatro del TOTS-R) y frena el armado si a-mano.json tiene a otro. BASE se arma sin esos premios ni el TOTS-R, para que el empujón de OVR no favorezca al que ya lo tiene; tres pasos: `premios-elegibles.py --sin-tres SIN.json`; `PREMIOS_A_MANO=SIN.json HASTA_PASO=estrellas tools/argentina/armar-v2.sh BASE.json` (1 minuto); `premios-elegibles.py BASE.json --lista LISTA.txt --detalle INFORME.md`; después, premios-lista.ts con la LISTA. Rehacerlo si cambian las tandas, un equipo ideal o un premio grande (o entra una temporada nueva). Reglas en su encabezado; informe: premios/roy-sub-mip-regla-unica-2026-12-31.md. Lo de antes, para la historia: (26/12) candidatos de ROY, SUB y MIP de cada año 1931-1998 → premios/elegibles-1931-1998.json, que leen premios-formula.ts, premios-revision2.py, premios-coherencia.py y premios-lugares.ts (ELEGIBLES=no, sin él): debutantes con premios/fuente/debutantes-1931.json; los fijos de premios/decisiones-usuario.json (en 1931, los candidatos a ROY son los cinco del All-Rookie); SUB con la regla del usuario del 26/12 (titular en menos de 2/5 de los partidos de su club mientras estuvo, o la mitad desde el banco) y sin el titular que se perdió partidos ni el que llegó de afuera a mitad de año; MIP, jugador en ascenso (mejor OVR de su carrera y 2 puntos sobre sus últimas tres temporadas); reglas en su encabezado; rehacerlo con cada vuelta de la revisión; desde el 30/12/2026, un All-Rookie fijo en decisiones-usuario.json da los candidatos del ROY solo en 1931; desde el 31/12/2026 (7), el MIP con regla más dura (sin menos goles que el año anterior en los de ataque, hasta 29 años, la mitad de los partidos y el nivel de un titular típico) y "mejora", el orden de su votación (premios-lugares.ts); avisa los ganadores que no la cumplen, sin cambiarlos
python3 -I tools/argentina/premios-coherencia.py ARCHIVO.json INFORME.md LISTA.txt FORMULA.json LECTURAS.json [MEDIDA.json]  # (desde el 30/12/2026 (4), la medida es un solo orden por temporada: todos los titulares juntos con la medida del MVP y los demás abajo; ORDEN=lineas, por líneas como antes; la de antes, en premios/medida-1931-1998-hasta-2026-12-30.json) (desde el 26/12: los MVP no cambian, 1998 Palermo; los de premios/reconocidos.json, fijos: Equipo Ideal de América en su equipo ideal, Guantes de Pumpido 1986 y Chilavert 1995-1998, MID de Astrada 1997; ROY, SUB y MIP con premios/elegibles-1931-1998.json; informe del 26/12: premios/revision-reglas-2026-12-26.md, desde los premios de la v3.11.0, 135, 1, 0 y 0 cambios) (25/12; desde el 25/12/2026 (2), con la medida del 17/12: FORMULA de premios-formula.ts y LECTURAS de premios-revision2.py, las dos sobre ARCHIVO; un ganador cambia si otro le gana en las dos miradas; SUB con la regla del juego donde hay titularidades reales, 1970-1989, 1992 y 1998; el suplente no va a un equipo ideal; MEDIDA = premios/medida-1931-1998.json, el orden de las votaciones) (desde el 26/12/2026 (3): "fuera" en decisiones-usuario.json (sale de ese equipo ideal sin tocar su premio: Guaita 1931 y Ortega 1997), el WNG no va solo al TOTS-A desde 1990, el TOTS-D con tres centrales y dos laterales desde 1962 (también premios-lugares.ts), los titulares de la mitad de los partidos primero al arreglar un quinteto, sección "Lo fijo, abierto a discusión" y, con REFERENCIA=premios/a-mano-antes-cuatro-clubes-2026-12-26.json, las opciones de los cuatro clubes en MEDIDA-opciones.json; con REFERENCIA_LATERALES=premios/a-mano-antes-tres-centrales-2026-12-26.json, las del 3+2 en MEDIDA-laterales.json; informe: premios/revision-reglas-2026-12-26-2.md, tercera vuelta) (desde el 26/12/2026 (2): fijos también los de premios/decisiones-usuario.json; TOTS-D y TOTS-M con cuatro clubes distintos, como mucho un club con 2, también en premios-lugares.ts; equipos ideales de 1990-1998 por el promedio de El Gráfico, "eg" de las lecturas; premios/revision-reglas-2026-12-26-2.md) revisión de coherencia de los premios 1931-1998 (reglas en su encabezado: MVP defensivo = DPOY, premiados en su equipo ideal, ROY sin otro debutante arriba...); la lista, para premios-lista.ts; como los premios mueven el OVR, aplicar, armar y repetir hasta 0 cambios (premios/revision-coherencia-2026-12-25.md; con la medida, premios/revision-medida-2026-12-25.md: cinco vueltas, 125 premios-año cambian contra la v3.11.0)
python3 -I tools/argentina/premios-reglas-equipos.py ARCHIVO.json INFORME.md  # (26/12/2026 (5)) control de las reglas de los equipos ideales 1931-1998 en el archivo armado: tope de 2, cuatro clubes (salvo "sinCuatroClubes" de premios/decisiones-usuario.json), 3+2 desde 1962, línea, un solo equipo, mitad de los partidos, suplentes, premiados en su quinteto y coherencia del puesto (si el ganador de un premio de puesto no está en ningún equipo ideal, ningún otro de su puesto; el usuario, 1931); los quintetos que fija el usuario van en "equipos" de decisiones-usuario.json (premios-coherencia.py no los cambia); premios/reglas-equipos-2026-12-26.md; desde la v3.11.3, "sinMitad": 1985, temporada de lockout, sin la regla de la mitad de los partidos (el usuario: "Francescoli se queda porque 1985 es una lockout season")
python3 -I tools/argentina/primera-mitad.py  # (25/12) primera mitad de cada temporada 1931-1998 para el All-Star (corte, clubes y jugadores) → historicos/primera-mitad.json, que lee estrellas.ts; rehacerlo si cambian las tandas
python3 tools/argentina/premios-nombres-control.py ARCHIVO.json data/argentina/premios/a-mano.json  # (21/12) cada ganador de los premios a mano lleva al jugador que jugó esa temporada en ese club (el armado no frena si un nombre viejo cae en un pariente que no jugó): correrlo con cada lista de premios
python3 -I tools/argentina/premios-puestos-1990-1997.py ARCHIVO.json SALIDA.md  # (19/12) premios de puesto 1990-1997 con el puesto de cada temporada: los ganadores con el puesto mal, los efectos en el premio de su puesto real y los que cambiaron de puesto y superan al ganador (premios/puestos-1990-1997-2026-12-19.md); no toca el archivo
python3 -I tools/argentina/premios-1990-1997.py ARCHIVO.json SALIDA.md [--anios 1997]  # (19/12; --anios: solo esos años, premios/propuesta-1997-2026-12-19.md) candidatos a los premios de 1990-1997 (cinco y menciones; FMVP tres; equipos ideales, dos quintetos) por el OVR del año, campeón, lista mundial y rankings de El Gráfico (desde el 19/12 (2), el promedio de El Gráfico suma aparte y el SUB sale de los partidos sin calificación); no toca el archivo (premios/propuesta-1990-1997-2026-12-19.md)
python3 -I tools/argentina/premios-reglas-1990-1997.py ARCHIVO.json INFORME.md LISTA.txt  # (19/12) premios 1990-1997 con las reglas de 1931-1989 (MVP y DPOY con su premio de puesto y en su equipo ideal, FMVP, tope de 2 por club, ningún premio vacío...; decisiones en DECISIONES); lee premios/a-mano.json de antes de aplicar (premios/reglas-1990-1997-2026-12-19.md y listas/2026-12-19-42-reglas-1990-1997.txt)
python3 -I tools/argentina/premios-lugares-1990-1997.py ARCHIVO.json data/argentina/premios/lugares-1990-1997.json  # (19/12) votaciones de 1990-1997 con el puntaje de la propuesta; las lee premios-lugares.ts (desde el 19/12, hasta 1997); rehacerlo si cambian las tandas o un ganador
python3 -I tools/argentina/anuarios-eg-enlaces.py data/argentina/tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx data/argentina/historicos/eg-enlaces.json INFORME.md  # (v3.8.0) qué jugador de El Gráfico es cuál de las tandas → historicos/eg-enlaces.json (enlaces, nuevos de la tanda 6 en orden fijo, en pausa, sin partidos) e informe tablas-historicas/eg-enlaces-2026-12-18.md (casos para mirar); lee la planilla con tools/argentina/anuario_eg.py (CORRECCIONES: Reinoso, Clausura 1993, 0 goles); después, rehacer las seis tandas con --1990
python3 -I tools/argentina/rsssf-planilla.py data/argentina/tablas-historicas/fuente/rsssf_1989_2025.xlsx [--escribir]  # (v3.7.2) partidos 1989/90-2025 y tablas de 1990-2025 con local y visitante, controladas contra tablas-rsssf.py (páginas de RSSSF, Wikipedia y las capturas de 2025)
python3 tools/argentina/semifinales.py [--escribir]  # (v3.7.3.0) semifinales de 1986-2025 → semifinales-historicas.json (reglas en su encabezado; desde la v3.7.3.1, llave natural #1-#4 y #2-#3 cuando se puede, aunque se pierda un cruce real, salvo 2025); desde la v3.7.3.4 el armado ya no la lee (la reemplaza llaves-de-8.py, que toma de ahí las semifinales que se repiten)
python3 -I tools/argentina/llaves-de-8.py [--escribir]  # (v3.7.3.4; desde la v3.7.3.5, 1931-2025 al mejor de 3) llaves de 8 de 1931-2025 → llaves-de-8-historicas.json (cuartos, semifinales y final, cada cruce con sus partidos; reglas en su encabezado; la de la v3.7.3.4, tal cual, en llaves-de-8-historicas-v3.7.3.4.json); la leen titulos.ts, cara-a-cara.ts y conversion/playoffs.ts (con conversion/series.ts); volver a correrlo si cambia un campeón, una final o una tabla
python3 tools/argentina/analisis-ovr.py [INFORME.md]  # (11/12) análisis del OVR de los históricos, en lugar de la jerarquía: pases de gol 1931-1966, lista mundial y la revisión de Claude (historicos/analisis-ovr-revision.json, con el porqué) → historicos/analisis-ovr.json, que historicos-tanda.py suma a cada temporada antes del suavizado; después, rehacer las tandas (control-previo.ts frena si no); informe: fase3/analisis-ovr-2026-12-11.md; desde el 19/12, la revisión acepta "temporadas" (años sueltos) y "sinFreno" (Chilavert, Gustavo López y Nelson Gutiérrez, con las notas del usuario "para que las utilices contextualmente para calcular el OVR"), y se sumaron solo esas tres entradas a analisis-ovr.json (la herramienta entera movía a otros 47); desde el 19/12 (3), también "objetivo": la temporada a la que tiene que llegar, para los reconocimientos de afuera del usuario (Equipo Ideal de América, votaciones al mejor de Sudamérica, Olimpia, Konex: premios/fuente/reconocimientos-2026-12-19.txt; 46 jugadores, sumados solos; desde el 21/12, también Jorge Da Silva 1988 y 17 de los partidos de estrellas de 1940-1964, como guía: premios/revision-reconocimientos-2026-12-19.md §7)
```

En una máquina nueva, `validar.ts` necesita la librería `ajv` (no instalar
todo el proyecto):

```bash
mkdir -p /tmp/ajv && npm install --prefix /tmp/ajv ajv --no-audit --no-fund
mkdir -p node_modules && ln -sfn /tmp/ajv/node_modules/* node_modules/
```

`armar-v2.sh` parte siempre de la v2.0 y aplica, en orden:
`equipos-interior.ts` (equipos, datos del usuario, pid, logos),
`camadas-futuras.ts agregar` (camadas de draft 2056-2076, sin pid),
`cargar-plantel.ts` con los planteles de `data/argentina/planteles/*.json` en
el orden de carga (de ese orden dependen los picks), `libres.ts` (los libres
de `libres-2026.json`: OVR, puesto y forma; los "fuera" salen del archivo),
`historicos.ts` (los jugadores históricos de `historicos/tanda-*.json`, como
retirados con su carrera; desde la v3.3; desde la v3.5.5, con los OVR
acomodados a los premios a mano por `premios-valores.ts`; desde el 10/12,
también las filas de playoffs de 1931-1989 (desde la v3.8.0, 1931-1997 sin 1992), `conversion/playoffs.ts`: cada
partido de las finales y llaves con los jugadores del club ese año; el
puesto oficial no las cuenta),
`titulos.ts` (títulos históricos de `campeones.json` y anillos; desde la
v2.34.3), `cara-a-cara.ts` (desde la v2.34.12), `colleges.ts` (College con
los nombres de `equipos.csv`; desde la v3.5.3), y al final
`eventos-programados.ts` (ascensos y descensos; desde la v3.10.0, ninguno), `camadas-futuras.ts pid`
(el pid de las camadas futuras y de los históricos, después de todos),
`premios-a-mano.ts` (borra los premios de la base y carga los de
`premios/a-mano.json`; desde la v3.5.2; al final desde la v3.5.4, porque la
página de cada temporada guarda el pid de los ganadores y los históricos lo
reciben en el paso anterior; desde el 30/12/2026, también el ZPOY de cada
zona, "ZPOY Metropolitano" y "ZPOY Federal" en las listas, y frena si el club
no es de esa zona), `en-pausa.ts` (desde la v3.6.10: saca a los
42 retirados en pausa; antes de las avanzadas y las Estrellas, que así no los
cuentan), `lideres.ts` (desde el 12/12/2026: títulos de líder de rebotes,
quites y tapones de 1931-1989; antes de las avanzadas), `avanzadas.ts` (desde el 10/12, borrador v.3.6.5.12: las estadísticas
avanzadas de 1931-1989 calculadas como el juego, con el club entero, los
rivales del cara a cara y la diferencia real del club; informe al final de
`fase3/estadisticas-avanzadas-retirados-2026-12-10.md`), `estrellas.ts` (desde el 08/12: All-Star de
1931-1989 a los ganadores de BDO, FMVP, TOTS-A, TOTS-M, TOTS-D, Golden Boot,
Golden Glove y Playmaker (hasta el 10/12, salvo Veiga 1948), y el resto hasta 36 por año con
la cuenta del juego, 2,5 × EWA + WS; desde la v3.6.10, por el OVR del año: los
12 mejores con un tercio de los partidos entran siempre y el resto se reparte
por línea, con 4 arqueros; `ESTRELLAS=cuenta` arma como antes), `puesto-oficial.ts` (desde la v3.5.17:
el puesto que el juego muestra a un retirado es el de las temporadas que más
EWA suman, y en fútbol el EWA es casi siempre negativo; sube lo justo el EWA
de las temporadas de su puesto de carrera, que el EWA no se usa en nada más;
iba después de `colleges.ts` y desde el 08/12 va después de las Estrellas,
que usan el EWA sin ese retoque; el archivo, sin las Estrellas, dio igual;
desde el 12/12/2026, antes va `premios-lugares.ts`: lugares 2 a 5 de cada
premio individual de 1931-1989) y
(desde el 25/12/2026, el All-Star es de mitad de temporada: sin Estrella
automática por los premios, OVR + ajuste de la primera mitad de
`historicos/primera-mitad.json`, líneas de cada época y 4 arqueros;
`ESTRELLAS=fin` arma como antes; y las votaciones de 1931-1998 salen de un
solo orden por temporada, `premios-lugares.ts`; desde el 25/12/2026 (2), la
medida de `premios/medida-1931-1998.json`, que escribe `premios-coherencia.py`;
`LUGARES_TOLERANTE=si` avisa en lugar de frenar si dos premios se contradicen) y
`salon-de-la-fama.ts` (desde la v3.5.17:
borra el Salón de la Fama de la base y pone el propio,
`salon-de-la-fama/miembros.json`), `escudos.ts` (desde la v3.6.5: el
escudo de cada temporada guardada de los clubes, de `escudos/escudos.json`;
un período sin "hasta" cambia también el escudo de hoy) y `trayectoria.ts`
(desde la v3.7.3.6: la trayectoria real de los retirados como eventos del
juego y transacciones) y, desde el 28/12/2026, `cierre.ts` (último paso:
equipo del usuario sin historia falsa, año de muerte sorteado con
`muertes.ts` a los retirados de 100 años o más sin año, fuera las filas
vacías de 2026 de los libres; revisión general,
`fase3/revision-general-2026-12-28.md`; desde el 29/12/2026, también la
mitad de Fama en los libres y juveniles, con `personalidad.ts` (a los activos
se la da `cargar-plantel.ts`), y el año de inicio de la liga en 1931. El
usuario: "pasá el año de inicio de liga a 1931. (Recordá que tenemos que
arrancar en 2027)". Con eso, los menús de temporadas y los líderes van desde
1931 y la negrita de las fichas sale también en las temporadas viejas; el
Salón de la Fama del juego ya no les suma a los de hoy los años antes de 2021,
y el visualizador del usuario toma el archivo como otra liga la primera vez.
Informe: `fase3/revision-general-2026-12-29.md`; desde el 01/01/2027, también el
OVR y el POT del draft de cada jugador, a la edad del draft: planteles, libres y
leyendas salían 0/0). Al cargar un equipo nuevo:
agregar su abreviatura al final de la lista en `armar-v2.sh`. **Desde la
v3.10.0 (24/12/2026)**, después de `cargar-plantel.ts` va `ascensos.ts`:
suben GOD y MAD (sus planteles, con "pidAlFinal": el pid después de todos,
así no se corre ninguno), bajan ALD y ERC (sus planteles, con
"agenciaLibre", se cargan en el mismo lugar del orden y sus jugadores quedan
libres; sus selecciones de draft pasan a GOD y MAD). **Desde la v3.10.1 (24/12/2026), pretemporada
2027 con 2026 en la historia:** después de `historicos.ts` va
`paso-2027.ts` (temporada 2027; ratings de 2027 iguales a los de 2026,
contratos de fin de 2026 un año más, lesiones al 24/01/2027, juveniles a la
camada 2027, selecciones de draft 2027-2031, anillo de River 2026); 2026 es
un año más para `titulos.ts` y el cara a cara (tabla y partidos de
`rsssf-2026.py`, de la página de RSSSF; River campeón y Belgrano subcampeón;
llave de 8 con la final real). Las herramientas de antes del paso
(`cargar-plantel.ts`, `libres.ts`, `historicos.ts`) siguen en 2026. **Desde la v3.10.2**, después del cara a cara va
`actuales-2026.ts`: la Liga 2026 de los jugadores de hoy, estimada sin las
copas (el usuario: "Estimalo restando copas"; el Rendimiento de las capturas
suma Liga y copas): por club, × 32 / partidos en las capturas, goles anclados
a los de la fase de zonas de RSSSF menos un 3 % en contra; la llave de 8 con
`playoffsDeClub(..., moderno)`; avanzadas de 2026 (`avanzadas.ts`, TAMBIEN);
detalle en `rendimiento/liga-2026-estimada.md` (`ACTUALES_INFORME`). Armar la versión
anterior desde cero tiene que dar el mismo archivo (misma huella): sirve para
comprobar que la base está sana.

Entregar: `gzip -c` al scratchpad y mandar con SendUserFile (`.json.gz`); el
juego lo acepta. Commit + push de cada versión
(`git -c push.negotiate=true push`).

Versiones en la carpeta (desde el 28/11, pedido del usuario): solo la v2.0
(base) y las tres últimas. Al armar una nueva, la más vieja de las tres sale de
la carpeta (`git rm`) y se anota en `data/argentina/versiones.md` (versión,
fecha, huella, commit, qué cambió). Ahí están todas (168 fuera de la carpeta
desde la v2.32.2), recuperables con `git show COMMIT:data/argentina/ARCHIVO.json > ARCHIVO.json`
(si el clon de la sesión es corto, antes `git fetch --deepen=1500 origin
liga-profesional-ar-2026-json`).

**1931, la primera temporada de la liga (desde la v3.6.0;** el usuario,
07/12: "Este es, oficialmente, el COMIENZO de la historia de la liga... no
tiene que haber ningún jugador real ni nada por el estilo que esté fuera del
rango 1931–2026"): `tablas-historicas/fuente/anuario_1931.xlsx` (tabla,
partidos, jugadores, formaciones, puestos y pases de gol) → `1931.json` de
tablas y partidos, `--1931` en `historicos-tanda.py` (los que siguieron
conservan nacimiento y puesto de carrera; los 199 que solo jugaron en 1931,
tanda 5), puestos y pases de gol. Ningún draft ni temporada antes de 1931
(`control-previo.ts` frena; los 12 drafts anteriores del usuario pasaron a
1931, con "draftAnioAntes"). Detalle: TRASPASO, bitácora de la v3.6.0.

**Fase 3 desde el 02/12/2026** (historia; los libres quedan pendientes, en
pausa): versiones v3.x. Inventario de lo que se puede agregar y orden
propuesto: `data/argentina/fase3/inventario-2026-12-02.md`. Los anuarios del
usuario llegan hasta 1989; pedido a su proyecto (1967-1989, un solo archivo,
con jugadores): `tablas-historicas/pedido-anuarios-1967-1989.md`. Carrera
completa de retirados y leyendas (todas las columnas del juego, inventadas
pero coherentes, con "gemelos" de las ligas simuladas):
`fase3/modelo-carrera-2026-12-02.md` (propuesta; `fase3/columnas-motor.py` y
`columnas-analisis.py`). Las 64 leyendas de la base, en
`data/argentina/leyendas.json` (por ahora, sus rasgos). **Desde la v3.6.10,
42 retirados fuera del archivo, en pausa** (32 desde el 19/12/2026: volvieron
los 10 de El Gráfico 1990-1997, Riquelme, J. S. Verón, Palermo, Salas,
Ibarra..., al final de la tanda 6 con su pid; "volvieron" en
`en-pausa.json`, "leyendas" en `eg-enlaces.json`; el #11 de EST, para los dos
Verón; desde el 25/12/2026, 29: el usuario, "cuando aparezca la primera ficha
de un congelado... se descongelará automáticamente", lo hace
`anuarios-eg-enlaces.py`: Bermúdez, Córdoba y Milito, por 1998) (el usuario, 11/12: "No los pases
a la misma escala; es más, borralos. (Guardándolos en alguna parte del
repositorio para luego volver sobre ellos)"): las 30 leyendas de la base sin
anuario (Riquelme, Juan Sebastián Verón, Tévez...) y los 12 retirados de la
planilla de libres; lista en `retirados/en-pausa.json` (la aplica
`en-pausa.ts`), copia exacta en `retirados/en-pausa-2026-12-11.json`; para
volver a cargarlos, TRASPASO §7, 18. Planilla de los
anuarios 1967-1989 (parte 2, sin goles por partido ni formaciones, que vienen
en la parte 3): `tablas-historicas/fuente/anuarios_1967_1989_parte2.xlsx`;
control propio con `tools/argentina/anuarios-verificar.py`, recuento de
puntos 1967-1985 con `anuarios-recuento.py`; informe en
`fase3/anuarios-1967-1989-parte2.md`. Desde la v3.1, cargada con
`tools/argentina/anuarios-cargar.py PLANILLA` (escribe las tablas y los
partidos de 1967-1989, `playoffs-historicos.json` y los campeones de 1967-1985):
- temporada = solo los campeonatos;
- llaves de 8 clubes en 1967-1985, con la final entre el campeón del
  Metropolitano y el del Nacional, que gana el de más puntos en el año
  (decisión del usuario);
- 1989 con 3 puntos;
- los 29 clubes del interior que faltaban los creó el usuario en el juego
  (02/12; desde la v3.2: tid 169-197, en `equipos-interior.ts` y
  `equipos.csv`, con sus abreviaturas en `clubes-anuarios.json`); desde la
  v3.7.1, también los tres de las tablas de 1990-2025 (HTA, TIR y CDN,
  tid 198-200, `HISTORICOS_1990`; los creó el usuario en el juego);
- cruces de varios partidos (ida y vuelta): muestran el promedio de sus
  partidos, en la escala de un partido (desde la v3.2; sumados quedaban
  inflados, el usuario). Planilla de jugadores 1932-1966:
  `tablas-historicas/fuente/jugadores_1932_1966.xlsx`, control con
  `anuarios-jugadores-verificar.py`, informe en `fase3/jugadores-1932-1966.md`
  (qué jugadores se cargan: pendiente del usuario). OVR de los históricos
  (propuesta del 02/12, aceptada por el usuario ese día; sin cargar):
  - cada temporada contra los de su línea ese año, a la escala de hoy y sin
    tope ("acorde a su año"; los grandes pasan el 81);
  - más una jerarquía por jugador (Zárate −4; Carrizo y Fillol, los dos
    mejores arqueros, 81);
  - detalle en `fase3/historicos-ovr-propuesta-2026-12-02.md`, con
    `historicos-ovr-temporada.py` y `historicos/jerarquia.json`.
  - **En el archivo desde la v3.3, de a tandas** (`historicos-tanda.py` →
    `historicos/tanda-N.json` → `historicos.ts`): retirados con su carrera
    completa (una fila por temporada y club, en la escala del motor), un OVR
    por temporada (las de menos de 15 partidos, suavizadas con sus vecinas) y
    los anillos. Tanda 1: los 14 grandes (13 nuevos y Fillol, que ya era
    leyenda). Tanda 2 (v3.4, `--tanda 2`; el usuario: "Sí, carga solo a los
    que se retiraron hasta 1990"): las 10 leyendas de la base retiradas
    hasta 1990, con su puesto de la base y el retiro de la base (o su
    última temporada en los anuarios, si es después: Gatti 1989). Las que
    siguieron después de 1990 (Bochini, Maradona...) esperaron hasta la
    **tanda 4 (v3.5.16, `--tanda 4`; el usuario, 07/12: "hay jugadores que no
    están cargados en el archivo (cárgalos)")**: 23 leyendas con su carrera
    de los anuarios hasta 1989 y el retiro de la base (los años de después,
    sin filas; Rubén Da Silva no jugó en Primera hasta 1989: queda como
    estaba). **Tanda 3 (v3.5.0, `--tanda 3`; el usuario: "carguemos
    en la v3.5.0 los 9.000+ jugadores... Para los históricos NO hay ni piso
    ni techo"):** los otros 9.666 de las planillas, sin techo; sin piso en
    la v3.5.0 (solo el 0 del juego; hasta la v3.4, piso de 25: quedaban 577
    de 0 a 9, casi todos de uno o dos partidos) y, desde la v3.5.1 (el
    usuario: "arreglaremos el piso"), piso suave: igual de 20 para arriba;
    abajo se acerca a 10 sin llegar, conservando el orden ("sinPiso" en la
    tanda guarda el valor de antes; el usuario, 04/12: "Dejalo en 10"); nombres con las tildes de los
    nombres que ya hay ("Angel" → "Ángel"); el mismo nombre con un hueco de
    10 años o más = dos jugadores (169, con el año de nacimiento en la
    página) y, desde la v3.5.9, los que el usuario separa por club
    (`SEPARAR` en `historicos-tanda.py`: los cuatro Miguel Ángel Rodríguez,
    "uno con carrera en RIV, BOC, FCO y PLA, otro solo en INS, otro solo en
    AJA, y el último en GEM, INR y CAE"; CAR 1978 va con el de INS; desde
    la v3.5.10, por clubes o por años y con otro nombre de pila si hace
    falta: Raúl Martínez, Antonio Ángel Martínez, Francisco Rodríguez y
    Miguel Ángel López son dos, Jorge Domínguez tres, con Jorge Antonio EBA
    y Jorge Carlos BOC, y Roberto Rodríguez cuatro, QUI, CHA, FCO/GIM y
    EST/HUR/RAC; Oscar Más y Juan José Negri son uno; los nuevos van al
    final de la tanda, en el orden de `SEPARAR`, para no mover ningún pid; desde
    el 08/12, los separados después de la tanda 5 (Comas, José Luis
    Rodríguez; desde el 16/12, Carlos Alberto Vidal, Rodolfo Domínguez y
    Carlos Alberto García, con `SEPARAR_CALCULO` en
    `historicos-ovr-temporada.py`) llevan "alFinal" y se crean después de
    todas las tandas; si un
    id de la página de retirados pasa a otro jugador, "reasignados");
    errores de los anuarios que confirma el usuario, en `CORRECCIONES_JA`
    (`historicos-ovr-temporada.py`, desde el 08/12: los goles de 1984 de
    Hernández y Fernández, VEL; la vara del año sigue con la planilla tal
    cual, así no se mueve nadie más);
    nombres mal escritos en la planilla, en `NOMBRE_CORREGIDO` (desde la
    v3.5.16: Pedro Alexis González, el usuario), con el de antes como
    "semilla" (el azar no cambia); College = la "Procedencia" (club del archivo o el texto); país
    por la procedencia (en el archivo, con el nombre en inglés del juego, o
    no hay bandera: `PAIS_JUEGO` en `historicos.ts`, desde la v3.5.9;
    "Brasil" → "Brazil", el usuario); los del exterior, sin draft. Van solo a la página de
    retirados (en la escalera, RET sigue con los de antes). Con ellos el
    archivo pesa 38,6 MB (6,3 comprimido) y el armado tardaba unos 7 minutos
    (desde el 07/12, menos de un minuto: `carrera.ts` busca los gemelos más
    rápido, mismo resultado).
    Informe: `fase3/historicos-tanda-3-2026-12-04.md`.
  - **POT de los retirados** (desde la v3.5.1; el analizador del usuario veía
    0 porque el archivo no lo traía): `historicos.ts` se lo escribe a cada
    temporada de todos los retirados, con la estimación del juego para las
    temporadas pasadas sin el azar (OVR desde los 29; antes, 72,31 − 2,33 ×
    edad + 0,83 × OVR, nunca menos que el OVR). A los activos NO: el juego les
    calcula el suyo al importar.
  - **Más azar a lo largo de la carrera** (desde la v3.5.5; el usuario,
    06/12: "muchos números quedan estáticos a lo largo de todas sus
    carreras"): la forma de los ratings se mueve de temporada a temporada
    (`variacionPorTemporada` en `historicos.ts`, semilla fija por jugador;
    el OVR no cambia), los minutos por partido no quedan clavados en el tope
    del puesto y los tiros libres no van todos al 100 % (`carrera.ts`).
  - Altura y nacimiento estimados (el usuario, 02/12: las alturas "no las
    podré conseguir"): la altura de hoy de su puesto, −5 cm hasta 1966 y −3
    después, ±3 cm fijos por nombre; nacimiento, debut a los 20.
  - Lo que el usuario corrige en el juego (04/12: nacimiento, muerte, College,
    draft, foto y personalidad de los 14) va a `historicos/desde-juego.json`
    (por nombre; manda sobre la tanda en `historicos.ts` y `escalera-web.ts`).
    Draft: el año anterior al debut (así los puso él; `historicos-tanda.py`
    desde el 04/12), nunca antes de 1931 (desde la v3.6.0). Desde la v3.5.18 también altura (cm), peso (kg), país,
    club de draft y muerte vacía, para todos (leyendas incluidas); si el
    nombre se repite en las tandas ("homonimo": Bernabé Ferreyra y Antonio
    Sastre), la clave lleva el nacimiento de la tanda: "Bernabé Ferreyra
    (1912)" (`claveHistorico` en `historicos-usuario.ts`; lo mismo en
    `rasgos.json`). Desde el 14/12, también "mismoNombre": dos que quedan
    con el mismo nombre después de corregir uno ("Alfredo Pérez (1929)",
    "Carlos Alberto Vidal (1963)"; `historicos-tanda.py` lo marca y
    `control-previo.ts` frena si dos tienen la misma clave). Desde el borrador
    v.3.7.3.3.3 (14/12) las tandas llevan también el 1985 del 13/12 (527
    temporadas de OVR de 326 jugadores; el usuario: "Acepto el arreglo de OVR
    de 1985"; hasta entonces eran del 11/12). Temporadas que faltan en los anuarios, retiro, OVR de una
    temporada y piso de asistencias que pide el usuario:
    `historicos/temporadas-usuario.json` (por anuario y nacimiento de la
    tanda; OVR de las temporadas nuevas estimado por Claude; las de 0
    partidos, el promedio de las de al lado: el juego no muestra filas de 0
    partidos en las estadísticas, solo en los ratings). Nombres corregidos:
    `NOMBRE_CORREGIDO` en `historicos-tanda.py` (y en `premios/a-mano.json`;
    desde la v3.5.19 también el apellido, y las claves de `desde-juego.json`,
    `rasgos.json` y `puestos.json` pasan al nombre nuevo). En
    `temporadas-usuario.json`, "suma" en lugar de "ovr" suma a la tanda (Da
    Guia +3); "tope" (desde el 10/12) es el OVR más alto de cualquier
    temporada, después de los premios y la jerarquía (Vidallé 71, el
    usuario: "mantener a Vidallé en 71 OVR").
    Hermanos entre históricos: "parientes" en `desde-juego.json` (desde el
    19/12, también un hijo en actividad: "equipo" con la abreviatura de su
    club, Nicolás Barros Schelotto GIM e Ignacio Russo TIG). Los nombres de
    `nombres.json` también en la tanda 6 (desde el 19/12; antes no los leía).
  - El usuario usa la jerarquía como corrector de OVR, no como jerarquía real
    (08/12). Fuera del OVR solo pesa en el Salón de la Fama (jerarquía
    positiva = una puerta; decidir al rearmarlo).
  - **Jerarquía exacta (desde el 07/12; el usuario: "bajo o subo la
    jerarquía y no me devuelve el OVR esperado... No podemos estar subiendo
    o bajando la jerarquía de los jugadores ad infinitum")**: los premios a
    mano (`premios-valores.ts`) acomodan el OVR mirando la jerarquía de
    `historicos/jerarquia-referencia.json` (la de los OVR que vio el
    usuario el 07/12) y `historicos.ts` suma al final lo que
    `jerarquia.json` se aparta de ella, igual en todas las temporadas: un
    punto de jerarquía = un punto de OVR, sin mover a nadie más. Las
    leyendas sin freno también salen de la referencia. No tocar la
    referencia (movería los OVR de muchos). Antes, el empujón de un premio
    devolvía la mitad de lo que se le bajaba y cambiar a uno movía a otros
    (Colman).
  - **Sin jerarquías desde el 11/12** (borrador v.3.6.9.1; el usuario: "me
    gustaría que les quitaras las jerarquías a todos los jugadores retirados
    y volvieras a hacer un análisis extensivo en profundidad de los OVR que
    merece cada uno de ellos"): las 120 jerarquías, en 0, y la referencia,
    vacía (copias exactas: `historicos/jerarquia-hasta-2026-12-11.json` y
    `jerarquia-referencia-hasta-2026-12-11.json`). Lo que hacía la
    jerarquía lo hace el análisis (`analisis-ovr.py`), sumado en la tanda
    antes del suavizado:
    - pases de gol de 1931-1966, con la medida de 2026: 9,08 por asistencia
      cada 90' en los atacantes y 4,91 en los medios y laterales;
    - lista mundial: solo sube; 83 jugadores, sin frenos de los premios
      ("sinFreno");
    - revisión de Claude jugador por jugador: 11 jugadores.

    La jerarquía que anote el usuario se suma encima: un punto = un punto,
    sin mover a nadie, porque la referencia está vacía. Sin freno: las
    tandas 1 y 2, las leyendas de la base y los de la lista mundial
    (`CON_JERARQUIA` en `historicos.ts`). Si cambian la revisión, la lista
    mundial o los pases: `analisis-ovr.py` y rehacer las tandas. Lo de
    arriba ("No tocar la referencia") valía hasta el 11/12.
  - En la escalera, en RET; sus rasgos van a `historicos/rasgos.json`.
  - Puestos que corrige el usuario (desde la v3.5.6): `historicos/puestos.json`,
    por nombre y año de nacimiento (Seoane PG, Sastre SG "caso particular y
    único", Di Stéfano PG, Villa G; Malbernat GF desde la v3.5.17, "hubo un
    error en el anuario"); mandan sobre la tanda en `historicos.ts`
    y `escalera-web.ts`. El OVR de cada temporada no cambia. **Puesto por
    temporada desde la v3.5.8** (archivo del proyecto "Anuarios", pedido en
    `tablas-historicas/pedido-puestos-por-temporada-2026-12-06.md`; el
    usuario: "Libertad creativa para corregir los errores"):
    `tablas-historicas/fuente/puestos_1932_1989.xlsx` →
    `puestos-temporada.py` → `historicos/puestos-por-temporada.json` (lugar
    en cada formación publicada: 2-3-5 hasta 1961, 4-2-4 en 1962-1966, 4-3-3
    después, sin líneas desde 1985/86). Cada fila de ratings lleva su puesto
    (y el segundo, como secundaria); el de la carrera es el que más jugó (las
    leyendas de la base, el suyo). `puestos.json` manda en todas las
    temporadas, salvo "temporadas" (Pedernera F/PG de falso nueve 1942-1948,
    carrera F; Di Stéfano F en River y Huracán); un premio de un puesto
    manda sobre el puesto de ese año (`puestosPorPremios`). Informe:
    `fase3/puestos-por-temporada-2026-12-06.md`.
  - Pedido de la parte 3 (goles y formaciones de 1967-1989, para los puestos)
    y de 1931: `tablas-historicas/pedido-anuarios-parte3-1967-1989.md`.
    Llegó el 04/12 (sin 1931): `tablas-historicas/fuente/goles_formaciones_1967_1989.xlsx`,
    control con `anuarios-parte3-verificar.py`. Puesto y Esquema vienen
    vacíos: el puesto sale del Orden de la formación (numeración clásica: 1
    arquero, 2 y 5 laterales, 3 y 4 centrales, 6 volante derecho, 7 volante
    central, 8 enganche, 9 y 11 punteros, 10 centrodelantero); informe en
    `fase3/anuarios-1967-1989-parte3.md`. OVR por temporada de los de
    campo de 1967-1989 (04/12, propuesta sin cargar, con la jerarquía de las
    leyendas de esos años): `fase3/historicos-ovr-1967-1989-propuesta-2026-12-04.md`;
    ahí la edad no cuenta (todos con 27). Sin "montaña rusa" y con el peso
    de los partidos de la carrera (pedido del usuario del 04/12; aceptado,
    en la tanda 1 desde la v3.3.5, con las jerarquías de 1967-1989):
    `fase3/historicos-suavizado-carrera-2026-12-04.md`.
  - Pases de gol 1932-1966 (planilla del usuario del 06/12, sacada del texto
    de cada gol; cobertura del 43 al 65 %; 1967-1989 sin datos):
    `tablas-historicas/fuente/maximos_asistentes_1932_1989.xlsx`, control
    con `asistencias-verificar.py` (0 problemas; con un segundo argumento
    escribe `historicos/pases-de-gol-1932-1966.json`). Informe:
    `fase3/asistencias-1932-1966-2026-12-06.md`. **Desde la v3.5.6** (el
    usuario: "Armalas con los pases de gol reales"), las asistencias de los
    históricos salen de ahí (`conversion/asistencias-historicas.ts`): los
    pases por partido relativos al promedio de su año, por el promedio de
    campo del motor (1,35), con un freno sin pasar el récord (13,3); en
    1967-1989, estimadas por puesto y goles con lo que dicen 1932-1966, más
    azar de semilla fija (pedido del usuario). Los Playmaker 1932-1954 van al
    que más pases dio (8 corregidos). **Desde el 29/12/2026 (8)** (el
    usuario: "Las asistencias de 1931-1966 tienen que valer un poquito
    más... hacia finales de los años 90, el noventa por ciento de los equipos
    jugaban sin extremos"; reglas en el encabezado de
    `asistencias-historicas.ts`): la parte del pase que los anuarios no
    anotan (anotan del 63 al 76 % de los goles, en 2026 el 70 %) se completa
    con lo que da en 2026 un jugador de su puesto con sus goles; los años de
    más goles dan más, (goles por partido / los de 1967-1998)^0,3; en
    1967-1998 el reparto por puesto se mezcla con el de 2026 según los
    extremos que juegan ese año (en los 90, casi el de 2026); arqueros con
    lo típico del motor y el rasgo "pies", con tope (ninguno entre los 10 de
    su año); 2026 con esta misma cuenta (`actuales-2026.ts`; antes, cada uno
    contra su puesto); Playmaker de 1990-1998 que no es el primero: cambia
    su total con el del primero; las asistencias de los playoffs, con su
    propio azar (`playoffs.ts`: cambiarlas ya no cambia quién juega).
    **Desde el 31/12/2026 (7)** (el usuario: "hay una temporada de Riquelme que
    no tiene asistencias"), en 1967-2000 el azar no puede dejar a nadie en cero:
    enganches y extremos, como mínimo la mitad de lo esperado; los de rasgo
    pase, cerebro o centrador y los ganadores del PMK o el N10, lo esperado; los
    demás, el piso del motor; si el usuario ordena los cinco del PMK
    (`premios/lugares-usuario.json`), llevan los totales más altos de su año.

**Versiones:** vX.Y.Z = Fase.Versión.Parche. Cada equipo nuevo es una versión
(v2.13 → v2.14); las correcciones sin equipo nuevo son parches (v2.14 →
v2.14.1 → v2.14.2).

## Normas de los jugadores (resumen; detalle en TRASPASO.md)

- Posición fija (`pos`): C arquero · FC central #2 (pie derecho) · PF central #6
  (pie izquierdo, ambidiestro o sin dato: faltan zurdos en el juego) · GF
  lateral · G pivote · SG mediocentro/interior · PG mediapunta/MCO · SF extremo
  · F delantero.
- `hgt` = round((cm − 156) × 100 / 44). Ancla fija: nunca se usa para compensar.
  El rating sale de los centímetros exactos; la altura que muestra el juego
  (`p.hgt`, en pulgadas) va redondeada a la pulgada entera desde la v2.32.8
  (con decimales se veía 5'11.65"; pedido del usuario).
- Arqueros: ins, dnk, fg, tp en 0.
- Forma de los ratings (`tools/argentina/ratings-futbol.ts`; forma 2 desde la
  v2.15.4, forma 3 desde la v2.17.2: delanteros con ins y dnk sin inflar;
  forma 4 desde la v2.23.6: laterales y pivotes con más marca 1 contra 1,
  extremos con más pase y arquetipo del capitán según el puesto; forma 5
  desde la v2.23.9: posiciones secundarias y defectos nuevos;
  `FORMA=4` (o 3, o 2) en el entorno arma con una anterior, para comprobar): el OVR siempre da exacto con la fórmula oficial (nunca se pisa a
  mano); lo que cambia es cómo se reparte. Los atacantes defienden menos y los
  defensores atacan menos (nunca a cero: todo es relativo), la experiencia va
  más a la inteligencia de su línea y la fuerza acompaña a la altura (con
  margen: hay altos débiles y bajos fuertes). Ningún rating llega a 100: techo
  suave desde 93 (cada punto cuenta la mitad), tope 95, en todo el archivo.
- Rasgos de juego (arquetipos) en el plantel (`"rasgos"`), según el usuario:
  goleador, larga distancia (antes "pegador"), aereo, gambeta, veloz, pelota parada, habilidoso, pase,
  cerebro, centrador, recuperador, potente, pulmon, tactico, llegada (desde
  la v2.27.5: lateral, carrilero o volante que pisa el área desde atrás; más
  definición, cabezazo y media distancia, un poco menos de marca; Sosa,
  Cerato y los 14 de la lista del 25/11); arqueros:
  reflejos, achique, pies; defectos (forma 5, libertad creativa que dio el
  usuario): lento, erratico, patadura, morfon, liviano, flojo de arriba, sin
  aire, desordenado, faltero; de arqueros: estatico, inseguro (lento,
  patadura, liviano y flojo de arriba valen para los dos). Con "+" (ej. `gambeta+`) el efecto
  es 1,5 veces. Dan forma; el OVR no cambia. Efectos en `ratings-futbol.ts`;
  la lista del usuario, en `tools/argentina/rasgos-usuario.ts`. Pedirlos con
  cada equipo nuevo. Revisión general de los 28 planteles el 29/11 (v2.30.2,
  libertad creativa del usuario): 146 rasgos nuevos en 134 jugadores, solo
  agregados (`revision-rasgos-2026-11-29.md`). A un jugador con ratings a mano, `aplicar-listas.ts` le
  suma el corrimiento del rasgo (el usuario prefiere la consistencia).
- **Escala abierta desde la v2.34.0** (aceptada por el usuario el 01/12):
  - va de 17 a 81 (`tools/argentina/escala-abierta.ts`);
  - de 50 a 80 se estiró ×7/6, anclada en 82; de 20 a 50 bajó 3;
  - punta del usuario: Paredes 79, Di María 77, Montiel 75 (desde la
    v3.5.4, lista del 06/12; 80, 78 y 76 hasta la v3.5.3; Paredes 81 y Di
    María 79 hasta la v3.2), Almada y Retegui 75, Correa 74, Varela 73, Arce
    y los cinco de 71 en 71;
  - arriba de 81 y abajo de 20, solo casos excepcionales;
  - prospectos y retirados no pasaron por la curva;
  - los sueldos iniciales salen del OVR de antes (`deEscalaAbierta`;
    "ovrSueldo" en los 4 que el usuario movió encima de la curva);
  - migración: `migrar-escala-abierta.py`; valores en
    `escala-abierta-valores-2026-12-01.md`.

  Lo que sigue describe la escala anterior, para la historia.
- OVR: valor a mano en el plantel (`ovr`), escala amplia, top sin repetir
  (Paredes 80, Di María 78, Montiel 76, Almada 74, Correa 73; +1 a los tres
  primeros en la v2.27.5 y otro +1 a Paredes en la v2.30, pedidos del usuario). Desde la v2.23.1 la escala va
  de 20 a 78 (79 desde la v2.27.5, 80 desde la v2.30): el techo queda arriba (Paredes y Di María
  bien separados del resto) y se abre hacia abajo (piso 20: arqueros y
  juveniles que no jugaron), sin montones: unos 30 jugadores por valor con
  los 30 equipos, uno por equipo (desde la v2.32.2, pedido del usuario; eran
  20 con 21 equipos), y sin picos al lado de huecos
  (`montones-2026-11-30.md`). Correspondencia con la escala vieja en
  `data/argentina/revision-escala-2026-11-23.md`. Desde la v2.23.2 todo el
  archivo está en la escala nueva (libres, equipos sin cargar y prospectos
  generados: `cargar-plantel.ts` los baja con esa correspondencia) y el
  sueldo inicial se calcula con el OVR equivalente de la escala vieja (la
  economía queda como antes). `ESCALA=1` arma como la v2.23.1.
  Draft generado (los 3570 prospectos ficticios de 2026-2076; los de
  2056-2076, desde la v2.32.5, en `prospectos-2056-2076.json`, hechos con el
  mismo generador y las mismas reglas, pedido del usuario): +12 de OVR
  parejo después de la escala nueva desde la v2.27.9 (+8 en la v2.27.8; el
  usuario, con sus dos ligas simuladas: no llegaban al nivel de la Primera y la
  liga se desinflaba; ver `simulacion-2042-analisis.md`). `SUBA_DRAFT=N` arma
  con otra suba (0 = como la v2.27.7, 8 = como la v2.27.8). **Desde el
  29/12/2026 (11), escalonada, en el archivo desde la v3.11.8**
  (liga simulada 2027 → 2068: con +12 la liga quedaba en 51 a 52, diez
  puntos debajo de 2026): 38 − 0,75 × el OVR sin suba, entre +12 y +38 (los
  mejores prospectos, +12 como antes); estimada en 61,7 con el mejor de cada
  año en 83 (`simulacion-2068-analisis.md` §1); `SUBA_DRAFT=12` arma como la
  v3.11.7. Los recortes de la camada 2027 ordenan por el OVR sin la suba.
  Retiro obligatorio a los 42 (`forceRetireAge`): propuesto el mismo día; el
  usuario no lo quiso (30/12: "Armá la v3.11.8 pero sin el retiro obligatorio
  a los 42"): sin tope, como siempre; `RETIRO=42` arma con él.
- **Premios a mano** (desde la v3.5.2; el usuario, 04/12: "borra todos los
  Awards de los jugadores. Es momento de ponerlos a mano"): se borraron los
  1.180 de la base (copia en `premios/borrados-v3.5.1.json`); quedan los
  anillos y el Salón de la Fama. Hasta 2026 se dan a mano, temporada por
  temporada (2026 desde el 29/12/2026, lista 46: el juego arranca en 2027 y
  no da los de 2026; los premios de 1999-2025 del usuario esperan esas
  temporadas, `premios/fuente/olimpia-fmvp-reconocimientos-1999-2026-2026-12-29.txt`):
  los de la gala (BDO, Golden Boot, TOTS-A...; sin el de cada
  zona, que existe desde 2026) o premios libres con cualquier nombre (solo en
  la ficha). Página para anotarlos:
  https://claude.ai/artifact/7AFFt69HJGe7FQUSk4Cf7g (slug `31e14fd2-d8d0-40e5-89b8-5c5401e4c863`; copia en `data/argentina/premios/`;
  republicar en el mismo link con `premios-web.ts` en cada versión). El
  usuario pega la lista ("PREMIOS 1975 / BDO: Héctor Scotta (SLO)"): se guarda
  tal cual en `premios/listas/FECHA.txt` y se pasa con `premios-lista.ts`.
  Detalle: `data/argentina/premios/LEEME.md`. Desde la v3.5.5 (el usuario,
  06/12: "los valores... tendrán que seguir una cierta lógica con lo que
  estamos evaluando en los awards"), `premios-valores.ts` mueve el OVR de
  los históricos según los premios; desde la v3.5.6, como empujones y
  frenos, no pisos (el usuario: "Los premios son ayudas para dar buffs y
  nerfs, no una lista de reglas talladas en cemento"): el premiado sube la
  mitad de lo que le falta para estar donde dice su premio (BDO entre los 3
  mejores del año, los de puesto entre los 2 de su puesto, equipos ideales
  entre los 5 de su línea, MIP +3); el titular sin ningún premio que estaba
  por encima de los premiados de su línea baja la mitad de lo que se pasaba
  (como mucho 4); las temporadas de al lado, la mitad. Desde la v3.5.7, las
  leyendas no tienen frenos (el usuario: "Sin frenos para las leyendas";
  Moreno no ganó en 1938 "solo porque existió Arsenio Erico") y un año con
  premio no baja por estar al lado de un freno. Los premios con
  puesto distinto o All-Rookie que ya había jugado quedan como avisos.
  Revisión con cada lista nueva (como
  `premios/revision-1932-1954-2026-12-06.md` y `revision-1955-1966-2026-12-06.md`;
  cargados 1932-1966 desde la v3.5.7; **1967-1989 desde la v3.5.16**, lista
  del usuario armada sobre la propuesta por algoritmo, con LMVP en 1967-1985
  y FMVP en 1986-1989; sus BDO salen casi todos del Olimpia de Plata, del
  año calendario: desde 1985/86 cubre media temporada de cada lado;
  revisión con `premios-1967-1989.py --revisar`). Equipos ideales más repartidos por
  club (pedido del usuario, 06/12; desde la v3.5.8, con su "libertad
  creativa"): 3 del mismo club solo si fue campeón con la mejor línea, 4
  nunca (`premios/revision-1955-1966-2026-12-06.md`, con las correcciones de
  la v3.5.8: Reynoso 1959, el reparto y los All-Rookie que ya habían jugado
  temporadas enteras). **Desde el 17/12 (borrador v3.7.4.1), como mucho 2
  del mismo club en cada selección** (TOTS-D, TOTS-M, TOTS-A y All-Rookie),
  también el campeón (el usuario: "siempre y cuando se cumplan nuestras
  reglas previas de máximo dos jugadores de cada equipo por selección").
  **Revisión objetiva desde la v3.5.9** (el usuario,
  06/12: "es mucho más probable que YO cometa un error que lo cometas vos...
  acá debería premiar la objetividad"): `premios-objetivos.py` mide cada
  premio con el puntaje de esa temporada (el del OVR, sin jerarquía,
  suavizado ni edad) y lo pasa al mejor si el elegido estaba 4 puntos o más
  atrás (arqueros: la valla menos vencida; defensores: además, su club
  recibió menos goles; MIP: solo si no mejoró; un jugador en un solo equipo
  ideal por año); 122 de 1.048 cambiaron (`premios/revision-objetiva-2026-12-06.md`).
  Pasar por ahí cada lista nueva del usuario. Desde el 06/12, con
  `--nominados` también cuenta la lista mundial de los 23 mejores de cada
  año que mandó el usuario (BigSoccer; la lista N cubre la segunda mitad de
  la temporada N−1 y la primera de la N): empujón al puntaje, equipo ideal
  al que está en las dos listas de su temporada, BDO al podio de las dos y
  DPOY al defensor de las dos; el FMVP no se toca
  (`premios/propuesta-lista-mundial-2026-12-06.md`). ROY y All-Rookie, solo
  debutantes estrictos (primera temporada en la liga; pedido del usuario,
  v3.5.11). Desde la v3.5.11, la lista del usuario manda: lo que la revisión
  no comparte se le muestra como dudas, sin aplicar
  (`premios/revision-lista-9-2026-12-06.md`). Coherencia desde la v3.5.12
  (el usuario): el DPOY es el mejor de su puesto ese año (arquero: Golden
  Glove; central: CB; medio, y lateral antes de 1962 (GF/G "cuentan como
  MID", v3.5.13): MID, salvo los años del MID de Sastre; lateral: FB desde
  1962) y va en el TOTS-D (salvo Rattin 1964 y 1965, en el TOTS-M: el
  usuario, v3.5.13; **desde la v3.5.17, todo DPOY mediocampista va al
  TOTS-M**, el usuario: "Si el DPOY es mediocampista, va a TOTS-M, no a
  TOTS-D... Corregir todos los errores entre 1932 y 1989", y
  `premios-a-mano.ts` frena el armado si no; y salvo los arqueros: "los arqueros no forman parte del
  TOTS-D", el usuario después de la v3.5.14; desde la v3.5.15,
  `premios-a-mano.ts` frena el armado si un arquero queda en un equipo
  ideal); el FMVP es el mejor del equipo campeón, y si el BDO es
  del campeón, el FMVP es el BDO (aparte: 1936 Bernabé Ferreyra, pedido del
  usuario; hasta el 10/12 también 1948 Veiga: desde entonces Cerviño, el
  usuario: "considero necesario realizar un cambio en el FMVP de 1948"). **GOAT** (desde la v3.5.13; el usuario: "paritaria
  entre posiciones"; desde la v3.5.14, "más avanzada y compleja. Mientras
  más variables y funciones utilices, mejor"): fórmula propia en
  `cargar-plantel.ts`, con 38 variables (21 premios, títulos y "nivel ×
  titularidades": el nivel de la carrera estimado con 13 estadísticas, la
  misma cuenta para todos los puestos, freno a los arqueros con
  `max(drbp − 11, 0)`; sin WS) y `max`, `min` y `^`
  (`premios/goat-2026-12-06.md`; `GOAT=v3.5.13` arma con la anterior).
  **Desde la v3.6.3 (08/12; el usuario: "la representatividad por posición
  es buena, pero se vuelve contraproducente cuando es masiva"), otra:** diez
  partes, premios de puesto y equipos ideales con rendimiento decreciente,
  títulos según el VORP, pico, producción, más/menos; sin WS ni EWA; 9 de
  los 10 del top 10 del usuario (`premios/goat-2026-12-08.md`;
  `GOAT=v3.5.14` arma con la anterior; **desde el 10/12 (borrador
v.3.6.5.2), otra:** las Estrellas con término propio, finales (FMVP y
títulos × FMVP), premios de puesto defensivos más pesados que los de ataque,
pico ×2; Labruna, Erico, Moreno; 9 de los 10 del usuario (Fillol 13.º),
`premios/goat-2026-12-10.md`, `GOAT=v3.6.3` arma con la anterior; **desde
el borrador v.3.6.5.12, retocada** por las avanzadas del juego (Bochini
caía al 5.º; el usuario: "Bochini debería estar arriba de Erico siempre"):
Playmaker 6, asistencias 4 por mil, pico ×1, títulos ×2,5; Labruna,
Bochini, Moreno, Erico; 9 de los 10 del usuario (Fillol 21.º),
`premios/goat-2026-12-10-b.md`, `GOAT=v3.6.5.2` arma con la anterior; **desde el 21/12, otra (`v3.9.1`)**
con el top 12 del usuario (Labruna, Moreno/Bochini, Erico, Maradona, Sanfilippo
6.º, bloque River + Pedernera; Pedernera 6.º no sale): MVP y equipos ideales
por temporada jugada, titularidades, +/- y finales, sin goles ni pico;
márgenes chicos; también los deslizadores del visualizador (playoffs desde 15
partidos, como el juego); `premios/goat-2026-12-21.md`,
`tools/argentina/goat-busqueda/`, `GOAT=v3.6.6` arma con la anterior; **desde el 26/12, otra (`v3.11.2`)**, el mismo top con los premios de la v3.11.1 y el doble de margen (3 puntos entre escalones; el usuario: "que no estuviera tan apretada"): Guante y premios de puesto defensivos por temporada jugada, pases; `premios/goat-2026-12-26.md`, visualizador con `goat-visualizador/propios-4.json`, `GOAT=v3.9.1` arma con la anterior; **desde el 29/12/2026 (9), otra (`v3.11.7`)**, el mismo top con las estadísticas nuevas (asistencias, rebotes, tapones, robos y DWS), con el orden libre dentro de cada escalón (Bochini y Moreno; el bloque del 7 al 12): 2,2 puntos entre escalones, lo más que da; pesan más las finales (FMVP y +/- de los playoffs), el Botín, los equipos ideales y los pases; `premios/goat-2026-12-29.md`, `goat-busqueda/lp6.py` y `redondo6.py`, visualizador con `goat-visualizador/propios-5.json` (29/15/4/24/5/23), `GOAT=v3.11.2` arma con la anterior; **desde la v3.11.8 (29/12/2026 (11)), otra (`v3.11.8`)**: la misma sin el LMVP (en la historia no hay) y con topes en los máximos de la historia (+/- 4.200, +/- de playoffs 570, VORP de playoffs 8,5), por la liga simulada 2027 → 2068 (Alonso 454 → 413,9); la historia no cambia (0 puntajes distintos); `GOAT=v3.11.7` arma con la anterior; **desde el 30/12/2026, otra (`v3.11.9`)**: la misma con 4 por cada ZPOY que no es también MVP (la `v3.11.8` contaba todos; con los ZPOY de la historia, Maradona pasaba al 3.º); los 26 primeros, iguales; `GOAT=v3.11.8` arma con la anterior; ranking como lo calcula el juego:
  `python3 tools/argentina/goat-ranking.py ARCHIVO.json [FORMULA.txt] [N]`). El
  lector de fórmulas del juego no lee nombres cortos con espacio o guion:
  desde la v3.5.14 van GoldenBoot, PlaymakerAward, GoldenGlove, TOTSD,
  TOTSM, TOTSA y AllRookie (pedido del usuario; `premios-cortos.ts`, los
  cambia `premios-a-mano.ts` al armar; en las listas y en `a-mano.json`
  siguen los de antes). **Desde el 31/12/2026 (el usuario: "A partir de ahora
  le cambiamos la abreviatura del Playmaker Award a PMK y la del All-Rookie a
  TOTS-R")**, PlaymakerAward es PMK y AllRookie es TOTSR en el archivo (el
  guion corta el nombre en las fórmulas; en las páginas y las listas, TOTS-R;
  `cortoVista`): `awards.PMK`, `awards.TOTSR`; en las listas valen también los
  de antes. **El BDO va como "MVP" desde el 12/12/2026** (el
  usuario: "Cambiale el nombre corto 'BDO' por 'MVP', corregí los premios,
  las herramientas y la fórmula del GOAT"; en el visualizador salía en rojo,
  como premio inventado): el nombre largo sigue "Ballon d'Or", en las listas
  valen BDO y MVP, `cargar-plantel.ts` cambia `awards.BDO` por `awards.MVP`
  en la fórmula del GOAT y las dos páginas muestran MVP. El D.json de estas revisiones y de
  `historicos-tanda.py` sale de la v3.3.4: con el de una versión nueva los
  puntajes se mueven ±0,1 (TRASPASO, bitácora de la v3.5.12). SUB antes de 1950 = "mejor
  jugador de rotación" (el usuario, 06/12); FMVP 1948 Veiga = la huelga de
  1948 (las últimas cinco fechas, con suplentes), hasta el 10/12: desde
  entonces, Cerviño (el mejor del campeón).
- **Selección Argentina** (02/01/2027; el usuario mandó el anexo de Wikipedia: "deberás
  utilizar de contexto"): `data/argentina/seleccion/lista.json` (partidos, años y títulos
  de los 1.374, con su jugador del archivo), de `python3 -I
  tools/argentina/seleccion-argentina.py ARCHIVO.json INFORME.md [ANTES.json]`. Mirarla al
  valorar a un histórico, sobre todo defensores y mediocampistas; ojo con los que jugaron
  en la Selección desde afuera. Los OVR que subieron por esto,
  `seleccion/ovr-seleccion.json`. Planteles campeones de la Copa América (capturas del
  usuario): tal cual en `seleccion/copas-america-campeones.txt` (los 16, de 1921 a 2024),
  que la herramienta pasa a "copasAmerica" de
  `lista.json`. Un nacimiento estimado que no cierre con su primer partido en la Selección
  se estima de nuevo con 20 años ahí ("nacimientoSeleccion" en `desde-juego.json`).
- **Lista de Glavisted** (02/01/2027; 147 argentinos por puesto, hasta 2012; "son gustos de
  autor", el usuario): alarma por tramos, no orden. Enlazada en `historicos/glavisted.json`;
  tal cual en `premios/fuente/glavisted-mejores-argentinos-2012.txt`; informe
  `premios/glavisted-contra-el-archivo-2027-01-02.md`. Los que no están no pueden quedar
  "desproporcionadamente sobrevalorados": un premio les suma como mucho 4 de OVR
  (`EMPUJON_TOPE` en `premios-valores.ts`; con respaldo no hay tope: la lista, 10 partidos en
  la Selección o la jerarquía vieja; `EMPUJON=libre`, sin él). En un equipo ideal, parejos en el
  rendimiento del año, entra el de la lista si su OVR es 4 mayor (`premios-coherencia.py`; no
  toca los quintetos que eligió el usuario). Una temporada de menos de 10 partidos no puede ser
  la mejor de una carrera (`historicos-tanda.py`).
- **Olimpia de Plata y MVP:** los MVP de 1988 a 2000 son los que eligió el
  usuario el 31/12/2026 (`premios/decisiones-usuario.json`, "BDO"; tal cual en
  `premios/fuente/mvp-1988-2000-usuario-2026-12-31.txt`): Alfaro, Bochini (1989
  y 1990), Ruggeri, Ramón Díaz, Medina Bello, Manteca Martínez, Chilavert,
  Francescoli, Chilavert, Salas, Palermo y Saviola. No siguen una sola regla (de
  1996 a 2000, el Olimpia del año en que empieza la temporada): no cambiarlos
  por el Olimpia. Los Olimpia, en `premios/olimpia-de-plata.json` (solo para las
  votaciones). Votaciones que fija el usuario: `premios/lugares-usuario.json`;
  si una mejora mueve votaciones de otros años, se aplica (el usuario: "Cada
  input es una retroalimentación constante a la historia de la liga").
- **ROY, SUB y MIP** (31/12/2026): "no son tan importantes para mí", dijo el
  usuario; no pedirle que los elija ni defender elecciones viejas: los da la
  regla única (`premios-elegibles.py`), también los de una temporada nueva.
  El resto de los cambios, aceptado (01/01/2027). **MIP** (01/01/2027): tres
  temporadas en la liga antes de la del premio (en 1932 y 1933, las que hubo) y
  nadie del "Top 5 del draft" (el usuario: "crecimiento esperado"), que se mide
  con los cinco mejores de cada draft por sus tres mejores OVR, porque el número
  de pick del archivo sale del orden de carga (las leyendas primero y el resto
  alfabético). **Los picks quedan así** (el usuario, 01/01/2027: "Yo los
  dejaría así como están"): no reordenarlos. Al cargar temporadas nuevas, el top 5 de los drafts recientes puede
  cambiar y con él algún MIP de los últimos años.
- **Página de retirados e históricos** (desde el 04/12, pedido del usuario:
  "solo será sobre jugadores retirados/históricos", con el formato de la
  escalera): https://claude.ai/artifact/SmkqSYD7QYiJ6iPDzXSpT4 (slug
  `d0b434ee-bd48-4d35-b10b-3e9c56caceeb`; copia en `data/argentina/retirados/`).
  Todos los retirados del archivo por su mejor OVR; el usuario anota foto,
  puesto, país, nacimiento, muerte, altura, peso, College, draft (club y año),
  personalidad, jerarquía (desde el 04/12, pedido suyo: va a
  `historicos/jerarquia.json`), rasgos y una nota, y pega la lista en el chat
  ("RET Nombre (nacimiento): campo viejo → nuevo; + rasgo, − rasgo; foto →
  link; nota: ..."). Las listas se guardan tal cual en
  `retirados/listas/FECHA.txt` y se aplican con `retirados-lista.ts` (desde
  la v3.5.18, primera lista: 42 jugadores; controla cada valor viejo contra
  la página): leyendas e históricos → `historicos/desde-juego.json`, que
  `historicos.ts` aplica por nombre (con altura, peso y club de draft también
  a las leyendas), la jerarquía a `historicos/jerarquia.json` (rehacer las
  tandas), el puesto a `historicos/puestos.json` y los rasgos a
  `leyendas.json` o `historicos/rasgos.json`; las notas, a mano (nombres,
  temporadas, parientes). Los libres retirados (`libres-2026.json`) todavía
  no: el aplicador frena. Después de armar, `retirados-lista-control.py`
  mira cada cambio en el archivo (`retirados/aplicado-FECHA.md`). La página
  borra sola lo ya aplicado: los valores que ya coinciden y, desde la
  v3.5.18, las notas de las listas guardadas y lo anotado con un nombre que
  se corrigió ("aplicadas" en `retirados.json`, de `retirados/listas/`). Desde
  el 10/12, cada línea va al jugador al que se aplicó
  (`retirados/resueltas.json`, que escribe `retirados-lista.ts`), no al
  que coincide por nombre y año (la nota de J.J. López iba al de Banfield). Antes
  decía: "el aplicador se escribe con la primera lista (libres retirados →
  `libres-2026.json`...; lo que hoy no se aplique —altura, peso, puesto o
  club de draft de las leyendas— hay que sumarlo a `aplicarDesdeJuego`)". Con cada versión: `retirados-web.ts` y
  republicar en el MISMO link (publish_files con slug y base_version; si no,
  el usuario pierde lo que anotó, que queda en su navegador). La página no
  puede mostrar las fotos (no abre imágenes de afuera): da el link. Los rasgos
  de los retirados también se pueden anotar en la escalera (RET): las dos
  listas se aplican igual. Desde la v3.5.17 (el usuario: "un filtro por
  award, para que pueda editar en conjunto todos los MVP, todos los DPOY,
  etcétera"), filtro por premio (cada premio de la gala, el Salón de la Fama
  y los campeones; desde el 21/12, también el All-Star, para cargar sus fichas):
  muestra a todos sus ganadores, por año, con una columna
  de años; la ficha de cada uno lista sus premios. Desde la v3.5.19 (el
  usuario, 07/12): dorsal ("numero" en `desde-juego.json`; va al jugador y a
  todas sus temporadas), parientes entre retirados ("parientes" y
  "parientesQuitar") y, con una foto nueva, los dos links (la que se
  reemplaza y la nueva). También nombre y apellido (solo los de los
  anuarios; `historicos/nombres.json`, rehacer las tandas) y personalidad al
  azar para todo jugador de las listas que no tenga (el usuario: "si no le
  fue asignada una manualmente, se hará lo propio de manera aleatoria").
  Altura y peso: avisarle solo si no anotó ninguno de los dos. Muerte (desde
  el 10/12, el usuario): vacío = sigue vivo; "?" = no se sabe: Claude sortea
  el año con la cuenta de muertes del juego (por edad, después del retiro y
  hasta 2026; si "sobrevive", vivo), semilla fija por jugador, y la marca
  ("muerteSorteo") hace que la página deje de mostrarlo pendiente. El sorteo
  lo hace `retirados-lista.ts` (desde la lista de arqueros del 10/12; hasta
  2025: de 2026 en adelante lo sortea el juego). Desde el 02/01/2027, la página
  muestra "?" a los de año sorteado (el usuario: "es confuso tener que modificar
  fechas de fallecimiento que parecen ya haber sido cargadas"); el archivo
  lleva el año. Si una lista cambia nombres, pasarlos también a mano a
  `premios/decisiones-usuario.json`, `premios/lugares-usuario.json` y
  `historicos/analisis-ovr.json` (el aplicador no lo hace). LMVP: desde la
  v3.5.19 no hay (el juego no lo muestra): los de 1967-1985 son FMVP.
- **Escalera por puesto del usuario** (página con todos los jugadores, sus
  números y una columna "Tu OVR" para anotar cambios):
  https://claude.ai/artifact/QBmdQXyJf4kKCSxMxTAa3U (copia en
  `data/argentina/escalera/`). Con cada versión nueva: `node
  tools/argentina/escalera-web.ts ARCHIVO.json VERSION_ANTERIOR.json` (escribe
  `escalera/escalera.json`) y republicar en ESE MISMO link (Artifact:
  primero `action: "read"` con esa url, después publish con `url` y
  `files: {"escalera.json": ...}`). Si se publica en otro link, el usuario
  pierde lo que anotó (queda guardado en su navegador, por link). Lo que
  anota no lo ve Claude: el usuario copia la lista y la pega en el chat
  ("EQUIPO Jugador: viejo → nuevo"). También anota rasgos (desde la
  v2.23.8), con su propia lista: "EQUIPO Jugador: + gambeta+, + pase, −
  gambeta" (+ agrega, − quita; van a `"rasgos"` del plantel). Las listas se
  guardan tal cual en `escalera/listas/FECHA.txt` y se aplican con
  `aplicar-listas.ts` (a los de ratings a mano les suma el corrimiento del
  rasgo, como a los demás); la página borra sola de sus listas lo que ya está
  aplicado. **Desde el 24/12/2026, sin RET** (el usuario: "Se eliminarán los
  retirados, porque estos ya tienen su propio artefacto") **y con la ficha de
  cada jugador editable** (tocar el nombre: foto, camiseta, nacimiento, país,
  altura, peso, pie, College, debut y nota; "Solo sin foto"; lista "Cambios de
  fichas", "EQUIPO Jugador: foto → LINK; altura 175 → 177", que también aplica
  `aplicar-listas.ts`). Desde la v2.34.2 (pedido del usuario) también están los libres
  valorados, como un equipo más ("LIB", con su club de hoy y "½" si su liga
  es bianual), para anotarles OVR y rasgos: `aplicar-listas.ts` pasa esas
  líneas a `libres-2026.json` ("ovr" con "ovrUsuario", y "rasgos", que
  `libres.ts` usa). Desde el 02/12 (pedido del usuario), también los
  retirados ("RET": los 10 de la planilla y las 64 leyendas de la base), solo
  para anotarles rasgos: `aplicar-listas.ts` los pasa a `libres-2026.json` o a
  `leyendas.json` (la página muestra su mejor OVR, sin "Tu OVR"). Los que jugaron en dos clubes cargados
  (salidas-2026.json, mismo nombre y edad ±1) aparecen con el año completo. Arqueros: la
  lista del usuario en `data/argentina/arqueros/lista-apertura-2026.md`
  (hecha en el Apertura, antes del Mundial 2026: DESACTUALIZADA, es una base
  de comparación no estricta; ajustar con la temporada y avisar). La lista
  queda intacta, sin convertir a la escala nueva: para valorar un arquero
  nuevo, compararlo con la escalera de arqueros de hoy (no convertir
  mecánicamente); los valores
  de hoy, en `arqueros/valores-actuales.md` (regenerarlo con cada equipo).
  Método:
  - Análisis propio de cada jugador; los rangos de TRASPASO §4 orientan, no
    son reglas. Escalonar el plantel según la jerarquía real; no amontonar a
    los titulares en el mismo valor ni dejar huecos sin razón.
  - Antes de dar cada valor, compararlo en la escalera con los de ese número y
    los de arriba y abajo: ¿es mejor, igual o peor que ellos? (`vecinos.ts`).
    Cada OVR tiene que estar justificado con un par concreto de la escalera.
  - Leer más allá de los números: rol (titular fijo, rotación, revulsivo, el que
    entra a cerrar partidos), jerarquía en el club, ídolos, minutos decisivos.
    Los defensores no viven del gol; hay ofensivos que tampoco.
  - Cada equipo tiene lo que se merece: no hay descuento por ser "mediano"
    (el usuario, 23/11). Las tablas no son la única medida de la fuerza:
    también el plantel, el valor y las copas (River 2026: año flojo pero
    plagado de estrellas; Racing: año malo y sin estrellas). El recién llegado
    se valora por lo que jugó, no por el nombre (con algo de peso para el
    talento probado).
  - Juveniles y prospectos (20 años o menos): método de punto medio,
    aceptado por el usuario el 25/11 (v2.27.5) con concesiones. (1)
    Rendimiento como los adultos (minutos, rol, producción, Sofascore); (2)
    descuento parejo por edad: 4 a los 20, 6 a los 19, 8 a los 18, 12 a los 17
    (10 hasta la v2.27.7: en la simulación del usuario los de 17 crecieron más);
    (3) plus por valor de mercado (+1 desde 1 M€, +2 desde 2 M€, +3 desde 3,5
    M€); (4) con menos de 900', a mitad de camino entre el valor que tenía y el
    del método; con menos de 300', la regla vieja: +1 si su reserva quedó entre
    las 5 primeras de la anual, −1 del 21.º para abajo
    (`tablas-reserva-2026.json`); (5) el POT tiene que caber en la escala de la
    liga (ninguno muy por encima del mejor POT de los de 21 a 23). Por qué: el
    POT lo calcula el juego con el OVR y la edad (72,3 − 2,33 × edad + 0,83 ×
    OVR) y lo recalcula cada temporada (no se puede fijar aparte); el descuento
    compensa lo que el juego hace crecer a los chicos. El método orienta, no
    manda: el usuario sostuvo valores más altos por factores que no están en
    los números (Flores 69 y Aranda 64, convocatoria a la Selección de Flores;
    Ovando 69, Barros Schelotto y Andrada 66, Herrera 58; Flores 68 desde la
    v2.27.6). Ver `revision-ratings-mano-y-juveniles.md`.
    La forma de los ratings NO cambia el potencial: el juego suma a cada rating
    lo mismo sin importar cuánto vale (solo frena el tope de 100), así que con
    el mismo OVR y la misma edad el techo es el mismo (`techo-esperado.mjs`;
    Flores, 25/11: todas las formas a 68 dan lo mismo). El POT que muestra el
    juego tiene azar: simula 20 carreras y toma una de las mejores (la 15.ª de
    20), así que se mueve unos 2 puntos cada vez que lo recalcula (al importar,
    al editar ratings, en cada pretemporada). La única palanca es el OVR.
  - Más allá de las estadísticas (el usuario, 25/11): hay factores que pesan
    en el OVR y hay que ser muy cuidadoso, por ejemplo una convocatoria a la
    Selección (`"seleccion"` en el plantel, como Flores). No decir que un OVR
    está "por encima de lo que rinde" solo por los números.
  - NO castigar la edad; los de media temporada, por partido; las tablas
    (`tablas-2026.json`) y Sofascore son guías, no verdad absoluta.
    Sofascore: el usuario usa 6,90 como barrera (da solo los que la superan;
    si completa el top 5 del equipo con valores más bajos, se guardan igual);
    es el promedio del jugador solo en el club que se evalúa (el criterio del
    50% de los minutos no es seguro, 23/11). El Rendimiento de Transfermarkt
    suma todas las competencias (Liga, Copa Argentina y copas
    internacionales); la tabla de goleadores (`tablas-2026.json`) es solo de
    la Liga.
  - Mirar también las copas: hay equipos que priorizan la copa sobre la liga
    (Estudiantes 2026: 11.º en la tabla y finalista de la Libertadores).
  - Los valores que fijó el usuario se proponen aparte antes de cambiarlos.
    Los jugadores con `ratings` a mano SÍ se pueden cambiar (OVR o forma),
    justificando el cambio (el usuario, 23/11): `ajustar-ovr.ts` los mueve
    parejo y conserva su forma. Las revisiones los reconocen por las listas
    de la escalera y por `MANUAL` en `revision-datos.py`: sumar ahí los que
    fije en el juego o en una decisión. Revisión general de OVR de los 28
    (29/11, v2.30.3): `revision-ovr-2026-11-29.md`; la de los 30 (29/12/2026,
    v3.11.6, con GOD y MAD y los pares de `revision-pares.py`):
    `revision-ovr-2026-12-29.md`. `ajustar-ovr.ts`
    reescribe el formato de los planteles con listas en una línea: en esos,
    cambiar solo la línea del `ovr` (revisar `git diff`).
  - Mostrarlos en cuadros (N.º, jugador, OVR, por qué), uno por sección:
    Arqueros, Centrales, Laterales, Mediocampistas, Ofensivos y Delanteros.
- Draft = club y año en que fue promovido al primer equipo (el usuario lo anota
  "debutó en"; si fue en 2026, draft 2025). Un juvenil que ya jugó pero no fue
  promovido sigue como prospecto (ej.: Satas). College = club de inferiores; si
  el usuario no lo indica, el mismo club del draft, con el nombre oficial
  completo (`NOMBRE_COMPLETO` en `cargar-plantel.ts`; ej.: Club Sportivo
  Independiente Rivadavia). Debut fuera de la base o en el exterior: sin draft
  y ese club como College, con el nombre que da el usuario. Ante la duda con
  un nombre, buscar si otro jugador ya tiene ese College y usar el mismo.
  Históricos extranjeros que debutaron afuera (el usuario, 10/12, Delém:
  "como Pablo Prigioni... Undrafted en 1999, College en Obras Sanitarias"):
  sin draft en su año de elegible (el anterior a su debut real) y College =
  su club de debut real, aunque debuten en la liga años después.
  **Desde la v3.5.3** (el usuario, 05/12: "que los nombres de los equipos
  sean iguales para todos, retirados y no retirados, siguiendo las normas de
  equipos.csv"), `colleges.ts` lo hace al armar, para todos: club del
  archivo → su nombre oficial (columna "club"); clubes de afuera, ligas y
  lugares con varias formas → una sola (la que ya había escrito el usuario
  completa, o con las abreviaturas escritas: "Andes Talleres (Mendoza)"); con
  dos clubes ("Boca / Vélez"), cada uno con el suyo; College vacío con club
  de draft → el de ese club (desde la v3.7.3.6, salvo el retirado que el
  usuario deja vacío a propósito en la página de retirados, "college → –":
  Hugo Osvaldo González, "No hizo inferiores"). Las equivalencias, en
  `data/argentina/colleges.json` (el usuario, 02/01/2027: "Hay que homogeneizar
  todos los College de los jugadores"; sumar ahí cada forma nueva; la auditoría
  avisa si queda una vieja). Los planteles y las tandas no se tocan. El
  draft ya iba por club (el juego muestra la abreviatura): no cambia.
- Club sin localidad: el más importante (Estudiantes = La Plata, Talleres =
  Córdoba, Gimnasia = La Plata), salvo que el usuario diga otra cosa.
  Abreviaturas y nombres completos de los clubes: en `data/argentina/equipos.csv`
  (fuente única de los equipos desde la v2.23.3, al día con el juego; columna
  "club" = nombre oficial para el College; "revisar" marca los dudosos).
  Independiente Rivadavia es INR (antes IRM).
- Usar solo las capturas y los datos del usuario: NO buscar fuentes externas
  sobre los jugadores (le quita la gracia; si algo falta, preguntar).
- Rendimiento: guardar en el plantel todas las columnas (convocado, PJ,
  goles, asistencias, tarjetas, entró, salió, puntos por partido, minutos).
  Las capturas no tienen huecos (el usuario las parte en 2 de plantel y 3 de
  Rendimiento solo porque no entran en pantalla, y es muy cuidadoso): NO
  buscar filas perdidas entre imágenes.
  El comentario del usuario también se guarda: `"contexto"` del equipo y
  `"sofascore"` de cada jugador en el plantel (el de la Liga; si da el de
  una copa, aparte: `"sofascoreLibertadores"` o `"sofascoreSudamericana"`); `"peso"`
  (kg) si lo da.
- Posiciones secundarias (captura "Composición de la plantilla según
  posiciones" de Transfermarkt): `"secundarias"` en el plantel, con los
  nombres en español. Desde la v2.23.9 (forma 5) dan forma: la norma del
  puesto se mezcla con la de las secundarias (20% con una, 25% con dos o
  más, mismo peso cada una); el OVR no cambia. A un jugador con ratings a
  mano se le suma el mismo corrimiento (el usuario: la consistencia del
  archivo pesa más que sus retoques). Desde la v2.23.11, en todos los
  planteles cargados; las de los equipos sin cargar, en secundarias-2026.json.
  Se transcriben a
  `data/argentina/secundarias/tanda-N.txt` (formato en `secundarias.ts`) y
  se pasan con esa herramienta. Las tandas se guardan en los planteles sin
  armar versión; se arma una sola al final (superparche, pedido del
  usuario). Las de los equipos sin cargar
  van a `data/argentina/secundarias-2026.json` (control: la fila "Total" de
  la captura) y pasan al plantel al cargar el equipo.
- Un solo nombre (Rick, TAL): el nombre en `nombre` y `apellido` vacío (así
  no queda un espacio al principio). Las herramientas lo buscan por ese nombre.
- Nombre corregido después de cargado (Thaiel Peralta, Walter Mazzantti):
  `"semilla"` con el nombre viejo en el plantel, así el azar del jugador
  (ratings y personalidad) no cambia. En `reemplaza` va el nombre que tiene
  el jugador viejo en el archivo.
- Títulos históricos (desde la v2.34.3, lista del usuario del 01/12):
  `data/argentina/campeones.json` (campeón y subcampeón por temporada, con el
  año en que termina, como las carreras) y `tools/argentina/titulos.ts`: una
  fila de temporada por club (campeón con las 4 rondas de playoff ganadas,
  subcampeón con 3; sin partidos ni puntos) y el anillo ("Won Championship")
  a los que jugaron el torneo de liga con el campeón según su carrera
  cargada (las copas no cuentan). Un campeón por temporada (el juego no
  admite dos): 1967-1985, con la llave de `playoffs-historicos.json` desde
  la v3.1; 1992-2012 desde el 11/12 (el usuario: "Cargá los campeones de
  1992 a 2012"), con la regla de 1967-1985 (de los dos campeones del año, el
  de más puntos en la temporada; empate, diferencia de gol) y las tablas de
  RSSSF (`tablas-historicas/fuente/rsssf/`,
  `rsssf-campeones-y-goleadores-2026-12-11.md`) y 2025 con las tablas del
  usuario (`tablas-historicas/fuente/2025-capturas-usuario.json`:
  Estudiantes, con Platense subcampeón; Rosario Central fue "Campeón de
  Liga" por la tabla anual) (2013/14: Racing, con 2014). **Tablas de
  1990-2025 desde el 11/12** (el usuario: "Hacé la carga con todos los
  campeones y las tablas desde 1988 hasta 2025"; 1988 y 1989 ya estaban):
  `python3 -I tools/argentina/tablas-rsssf.py` las escribía (hasta la
  v3.7.1) de las páginas de RSSSF y de las capturas de 2025; sin local y
  visitante ("sinLocalVisitante", hasta la v3.7.1), con los
  puntos descontados, los partidos perdidos por ambos y los "desbalance"
  que explica cada nota de la página; "campeonesDeTorneo" (el campeón del
  año tiene que ser uno de ellos) y las finales reales de 1991, 2013 y 2016
  (en `finales-historicas.json`, reales 2013 y 2016; 1991 inventada: se
  definió por penales). Las Copas de la Liga 2020-2024, desde el 11/12
  (borrador v.3.7.1.2), de Wikipedia (páginas que mandó el usuario; copia
  del texto en `tablas-historicas/fuente/wikipedia/`, red: es.wikipedia.org
  permitido por el usuario): la fase de zonas, como un torneo más del año
  (la Copa Maradona, en 2020, con sus dos fases sumadas), sin la fase
  final; su campeón entra en "campeonesDeTorneo". La auditoría lo controla.
  **Desde la v3.7.2, partidos de 1989/90-2025** (planilla de RSSSF del
  usuario, `tablas-historicas/fuente/rsssf_1989_2025.xlsx`; el usuario:
  "Quiero que cargues toda la información"): `python3 -I
  tools/argentina/rsssf-planilla.py PLANILLA [--escribir]` escribe
  `partidos-historicos/1990.json` a `2025.json` (14.928; el cara a cara llega
  a 2025) y rehace con ellos las tablas de 1990-2025, con local y visitante
  (`tablas-rsssf.py` ya no escribe: le da los torneos, campeones, finales y
  descuentos, y es el control; cada diferencia con sus tablas va explicada
  en "DIFERENCIAS"); goleadores y goles con autor en
  `premios/fuente/rsssf-goles-1990-2025.json` (no en tablas-historicas/:
  titulos.ts lee todo .json de esa carpeta); informe
  `tablas-historicas/rsssf-planilla-2026-12-11.md`. Subcampeones de 2021,
  2023 y 2024 = campeones de la Copa de la Liga (el usuario, v3.7.2: "los
  subcampeones de 2021, 2023 y 2024 pasan a ser los campeones de la Copa");
  2019 = Tigre, campeón de la Copa de la Superliga (el usuario, después de
  la v3.7.2: "Sí, en 2019 el subcampeón sería Tigre").
  **Semillas de las llaves por la tabla del año (desde el 12/12/2026**; el
  usuario: "No hay nunca un upset... Las semillas no coinciden con las
  tablas anuales"): `titulos.ts` las ordena por los puntos del año que
  muestra el juego (empate: el mejor récord, después diferencia de gol); los
  cruces no cambian. Final de 1991, la real con penales ("penales" en
  `finales-historicas.json`). El proyecto "Anuarios" del usuario terminó: no
  pedirle más datos.
  **Semifinales de 1986 a 2025 (desde la v3.7.3.0**; el usuario: "A partir
  de 1986 hagamos semifinales, para evitar los casos como Boca, Lanús y
  Rosario"): `python3 tools/argentina/semifinales.py --escribir` →
  `semifinales-historicas.json` (el mejor de la tabla fuera de la final
  entra siempre; cruces reales donde un finalista eliminó de verdad a
  alguien: 2025, Copas de la Liga, Copa de la Superliga 2019...; los demás,
  inventados); `titulos.ts` las pone como primera ronda y `playoffs.ts` les
  da estadísticas a los jugadores de 1986-1989. Desde la v3.7.3.1 (el
  usuario: "Hay años en los cuales los emparejamientos dan para que sean
  anotados de manera natural (#1 vs. #4; #2 vs. #3) pero no logran
  hacerlo"), con los mismos cuatro clubes, la llave queda #1-#4 y #2-#3
  siempre que se pueda (la final no es #1-#4 ni #2-#3), aunque se pierda un
  cruce real (2009, 2022 y 2023); 2025 conserva sus dos cruces reales. Si cambia un campeón, una
  final o una tabla de 1986-2025: volver a correrlo.
  **Llaves de 8 en 1931-2025 desde la v3.7.3.4** (el usuario: "¿Podemos
  ampliar TODOS los playoffs de 1931 hasta 2025 a ocho equipos por
  postemporada?" y "Total libertad creativa"): `python3 -I
  tools/argentina/llaves-de-8.py --escribir` → `llaves-de-8-historicas.json`
  (cuartos y semifinales de 1931-1966 y 1986-2025; reemplaza a las
  semifinales): los de la final y los campeones de cada torneo del año
  siempre, el resto por la tabla; semillas como el juego; llave fija 1-8,
  4-5, 3-6 y 2-7 (si los de la final caen del mismo lado, el peor ubicado
  cambia de lugar con su espejo: 10 años); los de la final ganan; cruces
  reales donde caben; 2025, la llave de más cruces reales. 1967-1984 (ya de
  8) y 1985 (la llave real de 16) quedan como estaban. Rondas ganadas:
  campeón 3, subcampeón 2, semifinales 1, cuartos 0. Las estadísticas de
  playoffs de los jugadores cubren a los 8 clubes (1931-1989).
  **Desde la v3.7.3.5, todas las llaves de 1931 a 2025 naturales y al mejor
  de 3** (el usuario: "siguen habiendo cosas raras (como #3 vs. #7 en
  octavos de final en vez de #2 vs. #7 o #3 vs. #6)" y "cambiar todos los
  playoffs a 'mejor de 3' en vez de a un solo partido"): también 1967-1984
  (antes, los lados Metropolitano y Nacional) y 1985 (antes, la llave real de
  16); cuartos siempre 1-8, 4-5, 3-6 y 2-7; los campeones de un torneo del
  año van entre los 4 primeros (como los campeones de división de la NBA);
  si los dos de la final caen del mismo lado, se cruzan las semifinales
  (1-8 contra 3-6 y 4-5 contra 2-7: 20 años); series al mejor de 3 con los
  partidos reales primero (un empate real sin penales conocidos se lo
  lleva el que pasó: "penalesInventados"), después el partido de antes y el
  resto inventado; `numGamesPlayoffSeries` 3 en todas las rondas, también
  desde 2026 (`titulos.ts`, `conHistoria`; antes 1). Cara a cara de
  playoffs con los partidos de cada serie. **Tope de 61 puntos por partido
  de playoffs** (el usuario: "asegurarse que ningún jugador pase los 61
  puntos en un solo partido de play-offs"): `conversion/playoffs.ts` reparte
  los puntos por partido y corta en 61 (`TOPE_PARTIDO`); `historicos.ts`
  frena el armado si una fila pasa 61 × partidos. **El FMVP, uno solo** (el
  usuario: "eliminar por completo las votaciones del FMVP, tiene que haber
  uno solo"): `premios-lugares.ts` no le da lugares 2 a 5 (los de
  `lugares-revision2.json` quedan sin usar); en las temporadas que juegue
  el juego (2026 en adelante) él guarda los suyos.
  **Conferencias Metropolitano y Federal de 1967 a 2025 (desde la v3.7.3.2**;
  el usuario: "divide los equipos en dos conferencias (Metropolitano/Federal)
  para las temporadas 1967–2025"): `titulos.ts` les da a las filas de
  temporada de esos años la conferencia de hoy de cada club (una división
  por conferencia; las regiones, solo en 2026), "confs" y "divs" con
  historia (zona única hasta 1966), la conferencia en los cruces de las
  llaves y el mejor récord de cada conferencia en los premios del año.
  **Divisiones desde la v3.7.4** (el usuario: "las temporadas previas a 2026
  no están divididas por divisiones"): cada fila de 1967-2025 lleva la
  división (región) de hoy del club y cada año lista solo las divisiones con
  clubes (la tabla del juego muestra las vacías); mejor récord por división.
  **32 partidos desde 2026** (v3.7.4; el usuario: "la realidad activa de la
  Liga Argentina en 2026/27... es de 32"): `numGames` con historia, 43 hasta
  2025 (así la historia no cambia) y 32 desde 2026 (28 de zona, 4 contra la
  otra); la gala del juego, con los umbrales de minutos × 32/43
  (`premios.ts`); la copia de cada temporada vieja, con los de 43
  (`PREMIOS_HISTORIA`).
  Ver `titulos-historicos-2026-12-01.md`. Desde la
  v2.34.4: entrada de premios (vacía) por temporada con campeón (si no, la
  página de la temporada da "Invalid season"); tablas de posiciones en
  `data/argentina/tablas-historicas/AÑO.json` (general, local y visitante,
  controladas contra los totales de la captura; la de 1932, primera; desde la
  v2.34.7, varios torneos en un año con "torneos", que se suman, y "final":
  1936, campeón River por la final entre campeones); antes
  de 2026, zona única "Primera División" y 2 puntos por victoria hasta 1995
  (configuración con historia, sin tocar 2026). Desde la v2.34.8: las 35
  tablas de 1932 a 1966, de la planilla del usuario
  (`tablas-historicas/fuente/`, `tools/argentina/tablas-desde-xlsx.py`, que
  controla cada fila y cada tabla); puntos descontados como "descuento" (el
  juego no los muestra: calcula los puntos con ganados y empatados); fusiones
  de 1934 al primer club del nombre. **Sin notas en las filas de temporada**
  (el usuario, 01/12: "se ve extraño en el display"). Desde la v2.34.11, una
  final a un partido por temporada con campeón (antes de 2026 los playoffs
  tienen una ronda: campeón 1, subcampeón 0), en
  `data/argentina/finales-historicas.json`. Los resultados son inventados
  ("inventado": true, pedido del usuario), salvo los reales (1936). El
  analizador del usuario (bbgm-league-explorer) toma el campeón de esa llave.
  Partidos reales 1932-1966 (desde la v2.34.12, del proyecto "Anuarios" del
  usuario): `tools/argentina/partidos-desde-xlsx.py` (control contra las
  tablas, general, local y visitante) escribe `partidos-historicos/AÑO.json`,
  y `cara-a-cara.ts` (en `armar-v2.sh`, después de `titulos.ts`) arma el
  `headToHeads` del archivo: los partidos de liga y la final de cada
  temporada. Finales reales: 1932, 1936 y 1951. Los desempates que no
  definieron campeón quedan fuera del cara a cara.
- **Conversión de goles a puntos (desde la v2.35, fase 3; decisión de Claude
  con la libertad creativa que dio el usuario el 02/12, opción C):**
  - `data/argentina/conversion/escala.json`, que calcula
    `tools/argentina/conversion/calibrar.py` con las ligas simuladas por el
    usuario (resúmenes de `resumen-simulacion.py`), los planteles 2026 y la
    tabla de goleadores de Primera (`goleadores-historicos.json`, los 98 de
    100 goles o más).
  - `escala.ts` la aplica al cara a cara, las finales y las carreras de los
    retirados.
  - **Partidos:** franjas de total y diferencia, con azar de semilla fija; el
    empate queda empate y la época se ve.
  - **Jugadores:**
    - **desde el 13/12/2026, partidos reales, gol −15 % y techo suave
      desde 45** (el usuario, después de probar cuatro borradores: "Sigamos
      con gol -15% y techo 45"), por defecto en `conversion/escala.ts`:
      - partidos de los anuarios, sin ×43/34 ni tope;
      - las eliminatorias, finales y desempates de 1967-1989 salen de la
        temporada regular (`python3 -I tools/argentina/fuera-de-tabla.py
        PARTE2.xlsx PARTE3.xlsx data/argentina/historicos/fuera-de-tabla.json`,
        con las formaciones; los playoffs los juegan los mismos), así ningún
        jugador pasa los partidos de la tabla de su club; 1985 (opción 1, el
        usuario): la ronda de perdedores del Nacional es temporada regular
        (tabla y partidos con "temporadaRegular") y la llave es la real de
        la ronda de ganadores, de 16 (`anuarios-cargar.py`);
      - cada gol vale un 15 % menos (×0,85, también en playoffs);
      - de 45 puntos por partido para arriba cuenta la mitad (temporada y
        cada fila de playoffs).

      Con variables, otra cosa: `PARTIDOS=43`, `GOL=N`, `TECHO_PPG=N` o
      `no`; `PARTIDOS=43 GOL=1 TECHO_PPG=no` arma como el borrador
      v.3.7.3.2.2. Lo que sigue (×43/34 y el tope de 43) valía hasta
      entonces. Los cuatro borradores y sus números, en la bitácora del
      13/12;
    - partidos ×43/34 (hasta 43; el usuario lo confirmó el 03/12: "mantenemos
      los partidos y titulares multiplicados por 1,26"); desde la v3.4, si
      llegan al tope, los goles bajan en la misma proporción (el promedio
      por partido queda real; Héctor Scotta 1975 daba 77,6); desde el 10/12
      (el usuario: "Aplica el tope de 43 para el año entero"), el tope es
      del año: con dos clubes, los 43 se reparten en proporción a sus
      partidos reales (`repartoTopeAnual` en `escala.ts`);
    - cada gol vale 53,96 desde la v3.5.5 (un 3 % menos, pedido del usuario
      del 06/12; `REBAJA_GOLES` = 0,93 × 0,97);
    - cada gol vale 55,63 desde la v3.3.3: un 7 % menos que los 59,82 de la
      v3.2 (pedido del usuario del 03/12, por promedios irreales como Erico,
      67 puntos por partido en 1938; `REBAJA_GOLES` en `calibrar.py`, que con
      `--desde-escala` recalcula sin las ligas simuladas). 59,82 = Labruna 10 %
      arriba del techo de carrera del motor, 15.727 + 2 % (v3.2, pedido del
      usuario; 58,64 hasta la v3.1). Más una base por partido según el puesto
      (sin cambios en la v3.3.3: los que casi no hacen goles quedan igual);
    - **desde la v3.5.14** (el usuario: con "1 gol = ~50 puntos" quedaban
      "estadísticas por partido totalmente irrisorias", 110 puntos en un
      partido; y Carrizo con 2,7 en 22 de 23 temporadas): goles "efectivos"
      (`conversion/goles-efectivos.ts`: en pocos partidos se acercan a lo
      normal de su puesto, época y largo de carrera; las carreras largas no
      cambian; sin azar) y base por partido variable
      (`conversion/puntos-base.ts`: OVR del año, titular o suplente, lo del
      jugador, lo del año y el azar de los partidos, con semilla fija; el
      titular típico queda en la base de su puesto). En `historicos.ts` y
      `libres.ts`. Temporadas de 1 partido: máximo 162 → 42 puntos
      (`fase3/puntos-por-partido-2026-12-06.md`);
    - el ascenso vale menos;
    - **defensores y volantes de marca (FC, PF, GF y G) desde el 12/12/2026,
      y mediocentros (SG) desde la v3.7.3.2** (el usuario: "Dales el mismo
      empujón a los mediocentros")
      (el usuario: "Los defensores centrales quedan con menos PPG que los
      arqueros... hay algo errado en la lógica comparativa"; "aumentá
      levemente los minutos, goles y asistencias"): base de puntos = la del
      arquero (o la suya, si es más) +10 % (`puntos-base.ts`), titular con 5 %
      más de minutos y más quites y despejes (`DEFENSA_HISTORICA` y
      `MIN_TITULAR_HISTORICO` en `carrera.ts`), asistencias +20 % con el piso
      del motor (`asistencias-historicas.ts`); solo los retirados;
    - minutos como en el motor; asistencias por ranking desde la v3.0;
    - desde la v3.0, carrera completa de los retirados
      (`conversion/carrera.ts`; desde el 08/12, en los históricos: minutos por titularidades como en el motor, rebotes y tapones al nivel del motor de cada puesto con el aéreo ×1,2, robos +10 %, asistencias +15 % y freno al récord del puesto; desde el 29/12/2026 (8), rebotes ofensivos y defensivos por separado, tapones y robos según las cualidades del jugador ese año (salto, altura, fuerza, rebote, lectura, velocidad: `CUALIDADES`, contra `MEDIANA_CUALIDADES` de su puesto) y sus rasgos (`RASGOS_DEFENSA`; arqueros: reflejos, achique, pies, estático, inseguro...), el arquero sin rebote ofensivo y el "5" con robos ×2,2): todas las columnas del juego menos los
      récords de un partido (el usuario, 02/12: sin Game Highs), con lo
      típico del motor más el desvío de un "gemelo" (base: las 37.007
      temporadas de las 4 ligas simuladas, `motor-temporadas.json.gz`, de
      `pool-motor.py`). Control: `control-carrera.ts ARCHIVO [ANTERIOR]`.
  - Control: `control-escala.ts`.
  - Explicación: `conversion/escala-v2.35.md`.
- Premios: gala propia desde la v2.24.3 (`tools/argentina/premios.ts`, en
  inglés por ahora, explicada en `data/argentina/premios.md`). **Desde el 30/12/2026 (4), fórmulas
  nuevas desde cero** (borrador v.3.11.9.1; el usuario: "Quiero que corrijas las
  fórmulas de los Awards que tenemos en el archivo desde cero"): cada premio sale
  del nivel de la temporada del jugador en la escala del OVR (`NIVEL` en
  `premios.ts`: goles, asistencias, quites, tapones, rebotes y pérdidas cada 90' y
  la diferencia de gol con él en cancha, con los pesos de las dos ligas simuladas
  del usuario, con su signo y sin WS), la parte de la temporada que jugó (1450' con
  32 partidos), el equipo (20 × (% de victorias − 0,5)) y la ventaja de cada puesto
  (`VENTAJAS`, para que cada premio se reparta como los del usuario de 1967-2026);
  Botín, los goles; Playmaker, las asistencias; FMVP, el nivel de la serie. Pasos y
  herramientas: `tools/argentina/premios-calibracion/formulas-desde-cero/LEEME.md`;
  informe: `premios/formulas-desde-cero-2026-12-30.md`. `PREMIOS_FORMULAS=v3.11.9`
  arma con la gala de antes (los factores que siguen son de ella). **Desde la
  v3.11.8 (29/12/2026 (11)), factores por puesto nuevos** (`FACTORES` en `premios.ts`), calibrados con las dos ligas
  simuladas del usuario para que cada premio se reparta por puesto como los
  suyos de 1967-2026 (`premios-calibracion/sim-calibrar-puestos.ts`; el
  arquero sigue fuera del DPOY); `PREMIOS_FACTORES=v3.11.7` arma con los de
  antes; `premios-para-importar.json`, rehecho con la v3.11.8. **Sin LMVP desde
  el 30/12/2026** (el usuario: "Eliminaremos por completo el LMVP"): fuera de
  la gala, de las páginas y de `premios-para-importar.json`; `LMVP=si` arma
  con él. **ZPOY de las dos zonas en la historia desde el 30/12/2026** (lista
  48: 1967-1998 y 2026; el usuario: "Tenemos que calcular el ZPOY histórico
  tanto para Metropolitano como para Federal del mismo modo que calculamos
  todos los premios"): el MVP es el de su zona (el juego da el ZPOY con su
  fórmula); en la otra, el primero de su zona en el orden de la temporada,
  salvo que otro le gane en las dos miradas; informe, con lo abierto a
  discusión, `premios/zpoy-1967-2026-2026-12-30.md`. Desde la v3.11.9, el
  ZPOY Federal de la decisión del usuario (lista 49: 1977 Arico, 1980 Bauza,
  1986 Martino, 1992 Guerra y 1996 Saralegui; el ROY de 1992, Guerra, por la
  regla del ROY sin otro debutante arriba) y los lugares 2 a 5 del ZPOY de
  2026. Nunca usar WS en una
  fórmula (el motor las dispara con 11 en cancha). Calibrarlos con una
  liga exportada por el usuario con temporadas jugadas (no con simulaciones
  propias): `tools/argentina/premios-calibracion/` (extraer.mjs, comparar.ts,
  calibrar.ts). Una liga simulada NO se importa con desde-juego.ts (sus
  ratings cambiaron por la simulación): solo se miran fotos o cambios del
  usuario. Para una liga ya empezada: `premios-para-importar.json` (Award
  Settings → Import settings; rehacerlo con la configuración del armado si
  cambia un premio). La fórmula "por defecto" (`formula`) de los premios por
  puesto es la de su puesto principal (`conPrincipal` en `premios.ts`, desde
  el 13/12/2026): el juego usa `formulaByPos`, pero el visualizador del
  usuario lee solo `formula` (con `-1000` veía todas las carreras empatadas,
  "Photo finish 0.0%"). Salón de la Fama: `hofFactor` 0,46 desde la
  v2.30.8 (umbral 39,6; lo puso el usuario en el juego). Antes 0,5 desde la
  v2.27.10 (con el 1,2 de la base no entraba nadie en 20 temporadas
  simuladas); `HOF_FACTOR=N` arma con otro. **Salón de la Fama propio
  desde la v3.5.17** (el usuario, 07/12: "Borrar el Hall of Fame de todos
  los jugadores que lo tienen... armar tu propio Hall of Fame... Te doy
  libertad creativa"): los 32 de la base, en
  `salon-de-la-fama/salon-de-la-base-2023.md` (`SALON=base` arma con ese);
  130 miembros por cuatro puertas (100 por carrera con lugares por línea
  según las titularidades, jerarquía positiva, leyendas de la base con 62
  o más, y después de 1989 por nivel por titularidades), inducidos cinco
  años después del retiro; reglas y dudas en `salon-de-la-fama/LEEME.md`.
  Con cada versión: `salon-de-la-fama.py ARCHIVO` tiene que dar 0 cambios.
  **Desde la v3.6.10** (el usuario, 11/12: "No hay reglas estrictas para el
  HOF – te doy total libertad creativa"), reglas nuevas: puntaje de carrera
  = 3 por Estrella + premios (BDO 10, DPOY 6, los de puesto y el Guante 5,
  FMVP, Golden Boot y Playmaker 3, equipos ideales 2...) + 1 por título + 4
  por lista mundial y 2 por podio + 1,5 por punto de nivel (sus 5 mejores
  OVR) arriba de 60; 115 lugares, el 75 % por línea según las titularidades
  y el resto a los mejores de cualquier línea, más los de dos listas
  mundiales o un podio: 117 miembros (el de la v3.6.9, 139, en
  `salon-de-la-fama/miembros-hasta-v3.6.9.json`). Cada miembro lleva su pid
  (el armado lo busca por pid si el nombre o el nacimiento coinciden; si no,
  por nombre y nacimiento). Sin puertas de jerarquía ni de leyendas. Después
  de la v3.6.10, otra vez en pausa (modo lote, punto 4).
- Configuración de la liga que el usuario cambia en el juego (Salón de la
  Fama, traspasos de la IA, expansión, etc.): `desde-juego.ts` la muestra al
  final ("configuración") y NO la escribe: pasarla a mano a
  `cargar-plantel.ts`. Traspasos IA ×1,15 desde la v2.30.8 (el usuario lo
  dejó al análisis de Claude: se mantiene). Expansión automática apagada
  desde la v2.30.9: el juego la arma con ciudades de su propia lista, no con
  los clubes inactivos del archivo; esos se suman a mano (God Mode,
  Expansion Draft, que los ofrece) o con eventos programados en el archivo
  (`scheduledEvents`, temporada fija). Equipo del usuario: el archivo no
  puede sortearlo; en "Pick your team" está el botón "Random".
- **Desde la v3.10.0 (24/12/2026), GOD y MAD en Primera y ALD y ERC fuera, ya
  en el archivo** (el usuario: "se confirmó el ascenso de MAD, por lo que
  actualizaremos el archivo al año 2027, sin ALD/ERC y con GOD/MAD en Primera
  División" y "Todos los jugadores de ALD y ERC pasan a Agencia Libre"):
  `ascensos.ts`, sin eventos programados. La temporada sigue en 2026 hasta
  cargar su historia. Lo que sigue es como era antes.
- Ascensos y descensos (desde la v2.30.10, aceptado por el usuario):
  eventos programados en `eventos-programados.ts`, al terminar cada
  temporada (fase del sorteo del draft, 4: el juego solo procesa los eventos
  en la pretemporada, el sorteo o la agencia libre; en la v2.30.10 estaban en
  otra fase y no pasaron). El que desciende deja de jugar y sus
  jugadores quedan libres; el que asciende es un equipo inactivo del archivo
  que el juego reactiva y arma con un draft de expansión (cada club protege
  20 y puede perder hasta 2) y la agencia libre. Al terminar 2026: bajan ERC
  y ALD, suben GOD y COL. COL es provisorio (el club del usuario, pedido
  suyo) hasta que se confirme el segundo ascenso (MAD, COL, TSU o ATL). La auditoría controla que queden 30 activos. Solo lo confirmado: lo
  demás es especulación (el usuario). En el archivo no conviene programarlos
  más allá de lo confirmado: los equipos quedan fijos de antemano (no salen de
  la tabla) y si baja el equipo del usuario se le termina la partida. En el
  juego, con God Mode, Tools > Scheduled Events deja agregar descensos
  ("Contraction") y ascensos ("Expansion draft") de la temporada en curso
  mirando la tabla, antes del sorteo del draft (respuesta del 30/11).
- Imágenes válidas (el usuario, 14/12): Imgur, Wikimedia y Transfermarkt; las
  de otros sitios se pasan a Imgur (planillas de `data/argentina/fotos/`,
  `imagenes-por-origen.py`; el usuario completa la columna del link nuevo).
- Fotos: el usuario las pone en el juego cuando le conviene (a veces de
  varios equipos juntos) y manda la liga exportada; recién ahí se importan.
  En los planteles, completas desde la v2.32.11 (870 de 870). Faltan los 41
  juveniles reales (el usuario las carga cuando terminen los libres). Las de
  los libres y retirados de la planilla van en `libres-2026.json` ("foto";
  `desde-juego.ts` solo trae las de los planteles).
  Revisión: sin fotos repetidas ni el mismo número de Transfermarkt en dos
  jugadores, y la misma persona que en 2023 (salvo Moyano, ALD: a confirmar).
  La red de la sesión no llega a los sitios de las fotos (no se pueden abrir).
- Libres: `data/argentina/libres-2026.json` y `tools/argentina/libres.ts`
  (desde la v2.32.6, los 44 de salidas con números de 2026). Los de las
  cinco grandes ligas salen del archivo ("fuera"; Lomónaco). Revisión de los
  demás (419): el usuario los carga de a poco en una planilla (Sheets,
  https://claude.ai/artifact/FjBhUbTKH3inXnvN22VWCX; hoja "Libres", una fila
  por libre con su `pid`; se lee con el conector Claude Docs, proyecto
  `7743c5b9-fa04-43f8-a229-d6db5604a380`). Desde el 01/12, hasta terminar los
  libres: **cada respuesta de Claude termina con el link de la planilla**
  (desde el 03/12, con el de la escalera también), para que el usuario la
  tenga siempre a mano.
  Desde el 01/12 (pedido del usuario), cada libre ya aplicado queda **en
  verde** con "OVR modelo", "OVR oficial" y "Aplicado en" (columnas E, F y
  G; detalle de las columnas en TRASPASO): llenarlas con cada versión.
  Cuando avise, se lee, se valoran
  como los 44 y se pasan a `libres-2026.json` (desde la v2.32.9, los 11
  primeros de la planilla: `libres.ts` toma de cada entrada "planilla", "altura",
  "draft", "college" y "retirado" con su "carrera" y su "nota"; desde la
  v2.32.10, también "lesion" y filas de carrera "sinTitularidades"; desde la
  v2.33.0, a los que no tienen College les pone el de su club de draft; desde la
  v2.34.1, "secundarias" con "pie", "capitan" y "draft" con club null = sin
  draft; desde la v2.34.9, "nombreArchivo": el nombre de pila que tenía en el
  archivo, si el usuario lo corrige, como Javier Báez; desde la v2.34.10,
  "numero": la camiseta, columna "Número" de la planilla, que el juego le
  deja al firmar si está libre; desde la v3.3.4, "pais" (la bandera que puso
  el usuario en el juego) y "apellidoArchivo" (Kaku, "Kaku Romero Gamarra" en
  el archivo: un solo nombre, como Rick)). Planilla desde el 01/12: L "Número" y el
  draft antes que el College (AB club de debut, AC inferiores, AD año).
  Desde el 03/12 (revisión 1971, pedido del usuario): AI "Temp. pasada: club
  (2025)", el club del año anterior, primera columna del grupo de la
  temporada pasada (AI a AO); Claude la llenó en las filas 2 a 75 con las
  notas y la fecha de llegada, solo donde estaba claro. Selección AP, Notas
  AQ, pid AR.
  Tabla de la Primera Nacional 2026 (para ubicar a los del ascenso):
  `tablas-primera-nacional-2026.json`. Retirados en la planilla
  (convención del usuario, 30/11; ej.: Andujar): valor de mercado más alto
  con su fecha, números totales de la carrera, sin Sofascore; arqueros:
  goles = goles recibidos (en negativo) y asistencias = vallas invictas.
  Cómo cargarlos y la historia de la carrera (fase 3):
  `fase3-historia-2026-11-30.md`. Decisiones del usuario (30/11):
  - Andujar pasa a retirado con la revisión de libres (retiro 2023; draft
    HUR 2001 correcto).
  - Goles como puntos del motor, con una escala a armar en la fase 3.
  - Partidos y titularidades, tal cual; minutos en la escala del motor.
  - Clubes que no están en el archivo: hiato (esos años no se cargan).
  - Partidos de segunda división o menos: no se cargan (el usuario, 10/12;
    `esAscenso` en `libres.ts`; quedan en `carreras/*.json`).
  - Las copas (Copa Argentina, Libertadores, Sudamericana...) todavía se
    suman (`libres.ts` toma todas las competiciones de un club del
    archivo); el usuario, 11/12: "creo que sigue contando cosas como
    partidos de copas nacionales e internacionales" (Andujar: 478 en el
    archivo, 394 solo con la liga). Arreglarlo al volver los 12 de la pausa
    (TRASPASO §7, 18). La Copa de la Liga cuenta como liga (el usuario,
    11/12: "hubo un momento en que era el único torneo que se podía jugar
    en Argentina"): quedan liga y Copa de la Liga (Andujar, 446).
  - Temporadas partidas: el año en que terminan (09/10 → 2010).
  - Por ahora, carrera solo para los retirados (cargar los años reales de
    un activo le cierra el Salón de la Fama). Una fila puede ir solo con
    partidos y titularidades; las columnas que faltan se ven vacías. Si las
    filas no traen titularidades pero se sabe el total de la carrera,
    `"titularidadesTotal": {valor, partidos}` en la carrera: `libres.ts` lo
    reparte en la misma proporción (desde la v3.3.2; el Pulga, 510 de 542).

  Valoración de los libres del exterior (el usuario, 30/11): **por el nivel
  del club, no de la liga**. Las ligas no son parejas: con los mismos
  números, el de River va antes que el de Riestra, y lo mismo afuera.
  - Cada club se ubica como un club de acá: Palmeiras y Flamengo a la par de
    Boca y River (no encima; el usuario, 30/11); Porto arriba; Gremio e
    Internacional, que pelean el descenso en Brasil, como Lanús.
  - En el modelo general, el club entra con el puntaje por partido y el peso
    de copas de ese club de acá.
  - Lectura del usuario sobre las ligas, para ubicarlos:
    - México y Brasil, las mejores del continente junto con la Argentina;
      detrás, la MLS.
    - Orden sudamericano (30/11): Brasil > Argentina > Ecuador (concentrada
      arriba) / Colombia (pareja) > Paraguay (concentrada arriba) / Chile >
      Uruguay (salvo Peñarol y Nacional) > Perú / Bolivia > Venezuela.
    - Portugal, la sexta del mundo. Rusia, menor desde la exclusión de la
      UEFA. En Brasil, los de abajo son mejores que muchos de acá.
    - Brasil 2026 (el usuario, 03/12): descendieron Botafogo, Internacional,
      Remo y Chapecoense; Gremio, Mirassol y Vitória se salvaron por un punto
      (`ligas-exterior-2026.json`).
    - "Estamos sobrevalorando a los de ligas chicas": sus números valen menos.
      Comparar también con los pares de la liga argentina, más allá de la liga
      (Vegetti 63 → 60 en la v2.32.10).
    - Al suplente de un club grande no se lo infla por el club (Sosa 68).
  - Ver `libres-planilla-11-2026-11-30.md` (tres vueltas).

  Carreras de los retirados: copia de las capturas en
  `data/argentina/carreras/*.json` (desde la v2.34.5 también tablas por club
  y temporada, sin minutos: "division" y "sinTitularidades"; temporadas
  "2009-10" o "2009/10"). Progresión de OVR por temporada (desde la
  v2.34.6, pedido del usuario): `tools/argentina/progresion-retirados.py
  D.json` (D.json de `revision-datos.py`) escribe
  `progresion-retirados.json`, que `libres.ts` carga como una fila de ratings
  por temporada. Reglas:
  - el OVR del retirado es el de su última temporada "en general, no solo de
    Argentina" (la última, aunque haya sido afuera; "ubicacionAfuera" en la
    carrera), y el "ovr" de la entrada tiene que coincidir;
  - arqueros con tope de 70 "salvo que se aclare";
  - contra el inflado: carga topeada en 34 partidos de titular y solo el
    Sofascore que se conoce ("sofascore" en la carrera).
  Hay que volver a correrlo cuando se agregan carreras o campeones. Desde la
  v2.34.7, "ovrFijado" en la carrera: el mejor año que da el usuario (manda
  aunque pase el tope de arqueros; a las temporadas de al lado, la mitad) y
  temporadas sin números (retiro en un club amateur o del ascenso). Ver
  `progresion-retirados-2026-12-01.md`. El club se deduce por la temporada y la
  competición (la vista ampliada no muestra los escudos). Se controlan
  contra la fila "Total" y los totales por club.
- Selección Sub-17 (Mundial Sub-17 2026): `data/argentina/seleccion-sub17-2026.json`
  (nómina y números del torneo). Los 4 de los planteles (Escobar y Policella,
  VEL; Baroni, TAL; Alcaraz, ARG) tienen la nota en `"seleccion"` (solo
  informativa: no cambia el archivo).
- **Dorsales de los retirados históricos, por temporada, desde el 21/12/2026** (el
  usuario: "los números deben calcularse desde cero"): el número de su lugar en las
  formaciones de los anuarios con la numeración clásica (1-11 en todos los años, también antes
  de 1949; 12 del arquero suplente desde 1959; 12-16 desde 1968), sin formación el de su
  puesto; `dorsales-lugares.py` y `dorsales-historicos.ts`; el dorsal anotado en la página de
  retirados ya no cambia nada (TRASPASO, 21/12/2026 (3)). **Desde el 21/12/2026 (5)** (el
  usuario: "Los dorsales NO se deben repetir en ningún jugador de ningún equipo"): un número
  por jugador en cada club y temporada; 1-11 los titulares (con formación, el que más jugó en
  cada lugar; en 1990-1997, el arquero, los 4 defensores y los 6 volantes y delanteros de más
  partidos de titular, con el número por el puesto), 12 el segundo arquero desde 1959, 13-16
  los 4 de campo de más partidos fuera del once desde 1968 (de la defensa al ataque), los
  demás sin dorsal; en 1962-1966, 5 el volante derecho y 8 el izquierdo; un premio de puesto
  manda sobre el lugar de ese año.
- Camisetas: sin número en Transfermarkt = `"n": null` en el plantel; el
  juego le da uno al azar en cada carga. Los números que pone el juego NO se
  guardan (el usuario, 30/11). Solo se guardan los de las capturas o los que
  pida el usuario (ej.: Mendoza #23 y López Muñoz #10, ARG). **Números por
  puesto desde la v3.5.17** (ajuste "Jersey Numbers" del juego,
  `gameAttributes.jerseyNumbers`; el usuario, 07/12: arqueros #1, laterales
  #3 y #4, centrales #2 y #6, pivotes #5, mediocentros #8, mediapuntas #10,
  extremos #7 y #11, delanteros #9; "prohibidos el #0 y el #00"; "limitar
  los números mayores a cincuenta"; "la lógica de la numeración del fútbol
  argentino tradicional"): pesos en `data/argentina/camisetas.json` (los
  arma `camisetas.py`: el número de su puesto, si está libre, 2 de cada 3
  veces; el resto como los usan hoy los 847 reales con número en ese
  puesto; del 51 al 99, casi nunca; el 0 y el 00 no están). Solo cuenta
  cuando el juego tiene que dar un número (el que ya tiene uno libre lo
  conserva). `CAMISETAS=no` arma sin el ajuste. El esquema oficial
  (`league-schema.json`) se actualizó con este ajuste.
- Dos equipos a la vez (cada uno es su versión: v2.16 HUR y v2.17 TAL, se
  arman y comprueban por separado y se manda la última): el usuario manda las capturas de cada equipo por
  separado (límite de 5 imágenes por mensaje) y el comentario después.
  Transcribir apenas llegan a `planteles/preparacion/` (sin OVR; solo lo lee
  `cruces.ts`); al tener todo, pasarlo a `planteles/` y a `armar-v2.sh`.
- Los que figuran en Rendimiento y no en el plantel se fueron del club: sus
  números van a `data/argentina/salidas-2026.json`, por si aparecen en otro
  equipo. Jugadores con números en dos clubes en el año: al cargar cada
  equipo, correr `cruces.ts` y valorarlos con la temporada completa (también
  hacia atrás: si uno que se fue ya está en un equipo cargado, revisar su OVR).
- Capitán: anotarlo en el plantel (`"capitan": true`; si no hay capitán fijo,
  `"capitanias": N` con las veces que lo fue). El juego no tiene capitán; es
  contexto positivo (liderazgo, jerarquía en el club) que se tiene en cuenta
  al valorar. En el archivo (desde la v2.23.4/v2.23.6): rasgo de
  personalidad W (ganador) y arquetipo de capitán según el puesto (más
  lectura de juego; `capitan` en la forma 4 de `ratings-futbol.ts`). El
  ajuste según el motivo de la capitanía no se aplicó. Lista en TRASPASO §4.
- Solo entran al equipo los jugadores de las capturas del plantel; los
  juveniles que figuran solo en Rendimiento no se agregan (van a salidas).
- Juveniles del plantel que siguen en reserva (el usuario lo aclara):
  prospectos del draft 2026 (`prospecto: true`, College = el club). Desde la
  v2.32.7 también los 17 de la Sub-17 que no estaban en las capturas (pedido
  del usuario; `"origen"` en el plantel): 44 juveniles reales, todos en la
  camada 2026 hasta que haya más.
- Camadas del draft: el juego exige 70 por camada aunque el draft tenga una
  ronda (toma las 2 rondas de fábrica del básquet; si faltan, agrega
  jugadores de básquet al azar). El usuario quería 30; quedan en 70 y la de
  2026 se recorta a 70 sacando a los inventados más flojos
  (`recortar-camadas.ts`, nunca a un real). Con más juveniles reales, van
  reemplazando a los inventados.
- Lealtad (rasgo L): debut en 2021 o antes y juega en su club de draft o College;
  o a mano, si el usuario lo pide (`"leal": true` en el plantel; ej.: Arce).
- Lesiones: 1 partido ≈ 1 semana desde la fecha actual. Sin fecha de vuelta:
  estimar por el tipo y el tiempo que ya pasó, y avisarle.
- Contrato "-" en Transfermarkt: vence en 2027.
- Flecha roja con el escudo de "sin club" en el plantel de Transfermarkt: el
  jugador deja el club en enero de 2027 (`"saleEnEnero": true`; se carga igual).
  Sirve para el paso a 2027 (TRASPASO §7.9).
- Jugadores que ya existen en el archivo con datos de 2023: van en
  `reemplaza` (se borran y se crean de nuevo, sin historial). Buscarlos por
  apellido y año ±2 (ojo con los nombres de pila compuestos) y revisar
  "Mismo nombre en dos jugadores" de la auditoría después de armar.
- Jugadores de élite de las cinco grandes ligas (ej. Giovani Lo Celso): por
  ahora quedan afuera del archivo (decisión del usuario, se retoma más
  adelante); sus parientes en la liga se anotan en TRASPASO.
- Si falta la altura en Transfermarkt, pedirla: el cargador se frena.
- El juego solo vincula padre, hijo y hermano (no primos). Si el pariente
  tiene homónimos en el archivo, anotarlo con su equipo (`"equipo": "BEL"`
  en el pariente; ej.: Leandro y Nicolás Fernández) o el lazo no se arma.
