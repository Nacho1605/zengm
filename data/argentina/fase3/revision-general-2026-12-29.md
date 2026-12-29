# Segunda revisión general del archivo (29/12/2026)

Pedido del usuario (28/12/2026): "Hacé una segunda revisión, más profunda, de
todas las cosas que todavía no revisaste... Quiero que uses un poco más la
lógica y el sentido común en TODAS las aristas que pueden ser editadas en el
juego actualmente."

Sobre el borrador v.3.11.4.1 (la primera revisión, del 28/12:
`fase3/revision-general-2026-12-28.md`). Borrador nuevo: v.3.11.4.2 (sin
versión nueva). Los arreglos están en las herramientas: entran solos en cada
armado.

Esta vez miré lo que el juego hace con el archivo una vez que se juega: cómo
arma el once, qué hace con la plata, qué ajustes de la liga usa y cómo. Para
eso leí el código del juego oficial, el que corre en la página, no los
cambios viejos de esta rama. Todos los números salen de cuentas con las
fórmulas del juego y los datos del archivo, sin simular partidos.

## Arreglado

1. **El All-Star, a mitad de temporada.** El juego lo jugaba al 70 % de la
   temporada regular, así que elegía a las Estrellas con lo jugado hasta ahí.
   El usuario, el 25/12: "En la NBA, el All-Star se decide a mitad de la
   temporada regular". Las Estrellas de 1931 a 1998 ya salían de la primera
   mitad, y el cierre de pases también va a mitad de año. Ahora el ajuste es
   0,5. El juego pone el All-Star y el cierre de pases en días seguidos.
2. **El All-Star, por capitanes.** El juego lo armaba Metropolitano contra
   Federal. El 17/12 el usuario vio que por conferencias los equipos quedaban
   disparejos y pidió "hacerlo por capitanes" para las Estrellas de la
   historia. Ahora el juego hace lo mismo desde 2027: los dos mejores son los
   capitanes y eligen por turno. Hoy, de los 36 mejores por OVR, 21 son del
   Metropolitano y 15 del Federal. Por conferencias, que son 18 y 18,
   entrarían 3 del Federal con menos OVR que 3 del Metropolitano que se
   quedarían afuera.
3. **Sin los jugadores "sorpresa" del básquet.** Con el ajuste prendido, una
   vez cada 100.000 camadas el juego mete en el draft a LaVar Ball, un
   personaje del básquet de Estados Unidos. Ahora está apagado.

Los tres van en `cargar-plantel.ts`, en los ajustes de la liga. Para volver
atrás, cada uno se cambia en el juego en Settings: All-Star, "Game
Scheduling" y "Team Assignment"; Events, "Easter Egg Players".

## Para que decidas

### 1. El tamaño de mercado de cada club (lo más importante)

El juego le da a cada club una "población". Es el número que se edita en
Manage Teams y se ve en League Finances. En el archivo es la población de la
ciudad (`equipos.csv`, puesta por el usuario en el juego):

| Club | Población del archivo | Puesto para el juego (de 30) |
|---|---|---|
| Boca, River, Vélez, San Lorenzo, Huracán, Argentinos, Riestra y Barracas | 3,12 (Ciudad de Buenos Aires) | 4,5 (empatados del 1 al 8) |
| Belgrano, Talleres e Instituto | 1,51 (Córdoba) | 10 |
| Central y Newell's | 1,35 (Rosario) | 12,5 |
| Estudiantes y Gimnasia | 0,77 (La Plata) | 14,5 |
| Independiente y Racing | 0,37 (Avellaneda) | 21,5 |
| Sarmiento y Deportivo Madryn | 0,10 | 29 y 30 |

Con ese número, el juego decide cuatro cosas:

- **El presupuesto de la máquina.** Desde la pretemporada de 2028, cada club
  que no maneja el usuario tiene más o menos presupuesto según su puesto.
  Riestra y Barracas quedarían con presupuesto de grande, y Racing e
  Independiente con menos que la media. El presupuesto es:
  - de entrenamiento, que hace progresar más o menos a los jugadores;
  - de médicos, para las lesiones;
  - de instalaciones, para el público y el humor de los jugadores;
  - de captación, para ver mejor el draft.
- **Las ganas de los jugadores de ir a un club.** En el humor de cada
  jugador, el "tamaño de mercado" va de −2 a +2 según el puesto, y pesa 2,5
  veces más en los que tienen el rasgo de fama (F; 437 de los 870 activos lo
  tienen). Para el juego, Riestra y Barracas son un destino tan atractivo como
  Boca y River (+1,5), y Racing e Independiente uno chico (−0,8).
- **El precio de la entrada.** El juego lo pone solo: el que llena el estadio.
  Con una ciudad grande y una cancha chica, la entrada sale cara. Para 2027:
  Barracas, unos $127, la más cara de la liga; Riestra, unos $70; Argentinos,
  $63. Boca sale $44, River $32, Independiente $26 y Racing $25, la más
  barata.
- **La gente en la cancha y los ingresos.** Dependen de la población y del
  entusiasmo (hype) de cada hinchada.

**Propuesta:** que el número sea el tamaño de la hinchada y no el de la
ciudad. Así Boca y River quedan arriba de todo y lejos, Racing, Independiente
y San Lorenzo detrás, y los clubes chicos de cualquier ciudad, abajo. Si te
parece, te armo una lista para que la corrijas. Es un dato tuyo y lo cambio
solo si vos querés.

### 2. San Lorenzo arranca 2027 sin arquero

El juego oficial no sabe qué es un arquero (ver "Límites del juego" más
abajo). Antes de cada partido ordena a los equipos de la máquina por valor (el
OVR y un poco de los números de la última temporada) y pone a los 11 primeros.
Con el archivo de hoy:

- 29 de los 30 equipos arrancan con un arquero entre los 11.
- **San Lorenzo, con ninguno.** Después de la venta de Gill, sus arqueros son
  Devecchi (53), Altamirano (32) y Clemente (21). Devecchi queda 12.º en
  valor, por poco. Con 56 entraría; con 55, no.
- Vélez, al revés: Sanguinetti (60), el suplente de Marchiori (63), queda
  cerca del 11.º. Algunos partidos podría arrancar con los dos.

Si querés que Devecchi ataje, alcanza con subirlo a 56. Si no, San Lorenzo
juega sin arquero fijo hasta que entre en el partido por cansancio de otro.

### 3. Las muertes trágicas, casi nunca

El juego sortea una muerte trágica (un jugador en actividad) una vez por cada
fecha de la temporada regular. El archivo usa 0,0001 por fecha: "la mitad de
frecuentes que en el juego", como se decidió en la fase 2 (v2.8.4). Pero el
juego de básquet tiene unas 88 fechas por año y esta liga unas 37. Conté los
días del calendario con la regla del juego:

| Ajuste | Una muerte trágica cada... |
|---|---|
| Hoy (0,0001) | unas 270 temporadas |
| La mitad que en el juego de básquet, por temporada (0,00024) | unas 115 temporadas |
| Como en la historia cargada: Orte y Mouriño, dos en 68 temporadas (0,0008) | unas 34 temporadas |

No lo cambié: es una cuestión de gusto. Si querés otro, decime cuál.

### 4. Lo que sigue pendiente de la primera revisión

- **El año de inicio de la liga** ("startingSeason", hoy 2026; la otra opción
  es 1931). Está explicado en `fase3/revision-general-2026-12-28.md`.
- **El año de muerte de los otros retirados.** Los 8.558 nacidos desde 1928
  siguen todos vivos. Con la cuenta del juego, unos 3.000 ya habrían muerto.

## Límites del juego (no se arreglan desde el archivo)

**El arquero rota como cualquier jugador.** El juego oficial es de básquet:
- Arma el once por valor.
- Cambia a los jugadores por cansancio, como en el básquet.
- Del puesto solo le importa que haya 2 "G" y 2 "F" o "C" entre los cinco
  primeros. Con 11 en cancha, eso se cumple siempre.

En las cuatro ligas que simuló el usuario, hay 37.007 temporadas de jugador
de 10 partidos o más, guardadas en `conversion/motor-temporadas.json.gz`.
Ahí, cada equipo arrancó cada partido con 0,81 arqueros en promedio, y lo
justo es 1. Hubo arquero en cancha unos 67 de cada 90 minutos. Los
titulares de cualquier puesto jugaron unos 57 de 90. Cuando el
arquero descansa, entra el suplente del banco con más valor, sea arquero o
no. Un equipo sin arquero ataja menos (el juego usa los tapones como
atajadas), pero sigue jugando.

En el equipo del usuario se puede mejorar. En Roster, columna PT (minutos):
- Al arquero titular, "+" o "++": tarda más en salir.
- A los arqueros suplentes, "0": no entran por un jugador de campo, solo por
  una lesión.

A los equipos de la máquina, el juego les vuelve a poner los minutos
normales antes de cada partido.

## Otras cosas que vi (sin cambios)

- **Godoy Cruz y Madryn, sin dorsales.** Sus capturas no los traían. Al
  importar, el juego les pone uno al azar. Usa los números por puesto del
  archivo, así que el arquero tiene más chances de llevar el 1 y el delantero
  el 9. Si tenés los reales, pasámelos.
- **641 de los 870 contratos vencen al final de 2027.** Son los de fin de 2026
  que el paso a 2027 alargó un año, más los que vencían en 2027. En el primer
  receso la máquina va a renovar a los mejores y el resto va a la agencia
  libre: va a haber muchos movimientos. Es como está pensado.
- **Boca, sobre el impuesto al lujo.** Sus sueldos de 2027 suman $140,8 M, con
  la línea del impuesto en $130 M. Al final de la temporada paga 1,5 × 10,8 =
  $16,2 M. River ($124,6 M) y Estudiantes ($117,3 M) pasan el tope blando
  ($115 M), pero no la línea. Con God Mode prendido, el dueño nunca echa al
  usuario por la plata.
- **Equipos inactivos en los menús.** Hay 171 clubes inactivos en las listas
  de equipos de arriba de cada página. Si molestan, en Settings, UI, "Hide
  Inactive Teams" los esconde. Ojo: tampoco aparecen en la lista de la
  historia de cada club. Es un ajuste del navegador y no lo toqué.
- **Las temporadas viejas no tienen estadísticas de equipo** (Team Stats y
  League Stats salen vacías antes de 2027). Se podrían armar sumando las de
  los jugadores, pero las del rival habría que inventarlas. Queda como idea.

## Revisado y bien

- **Ajustes de la liga, uno por uno:**
  - partido: 11 en cancha, 2 × 45', empate en la liga, alargue y penales en
    los playoffs;
  - tabla: 3 puntos por victoria (2 hasta 1995, salvo en 1989) y desempates
    por diferencia de gol y después cara a cara; el juego no tiene "goles a
    favor";
  - temporada: 32 partidos, 28 de zona; playoffs de 16 al mejor de 3 desde
    2027 (hasta 2026, de 8);
  - draft: una ronda, edades de 18 a 21;
  - economía: contratos de $1 M a $10 M, de 1 a 6 años, tope blando $115 M,
    lujo $130 M, mínimo $55 M, sin inflación;
  - lesiones y parientes generados;
  - God Mode;
  - expansión y mudanzas automáticas, apagadas.
- **La plata.** El juego le paga a cada club, por partido, según el público
  del local, y cobran los dos equipos. Gastos de 2027:
  - los sueldos;
  - el presupuesto, $22,85 M por rubro en el nivel 34, $91,4 M en total;
  - el impuesto al lujo.

  Con las fórmulas del juego y sin contar los playoffs, 25 de los 30 clubes
  ganan plata en 2027. Pierden cinco, todos con sueldos altos para el tamaño
  de su ciudad: Estudiantes, unos $18 M; Platense, $12 M; Independiente
  Rivadavia, $12 M; Tigre, $5 M; y Gimnasia de Mendoza, $2 M. Con God Mode,
  el dueño no echa a nadie por la plata, y a la máquina la caja no le cambia
  nada. Con el mercado por hinchas (punto 1), Estudiantes dejaría de
  perder.
- **Jugadores activos y libres:**
  - peso para la altura: ninguno raro entre los activos (2 libres con un poco
    de más);
  - edades de 18 a 43;
  - ningún dorsal repetido dentro de un club;
  - contratos entre $1 M y $8,8 M, y ningún jugador bueno muy barato ni flojo
    muy caro;
  - 14 lesionados, todos con lesión de fútbol y en inglés (el de Luján es su
    linfoma, dato del usuario);
  - todos con rasgos de personalidad;
  - ratings de 2027;
  - minutos normales;
  - los números retirados (EST 11, GOD 18) no los lleva ningún jugador de hoy.
- **El juego recalcula al importar** el valor, el POT y las habilidades de
  cada jugador, y ordena los planteles de la máquina. Por eso no hacía falta
  guardarlos (los 271 libres de la primera revisión quedan bien).

## Cómo lo comprobé

- Leí el código del juego oficial de cada tema (lo que quedó de la página
  oficial en esta rama, sin los cambios viejos de fútbol):
  - el orden de los planteles y el once;
  - los cambios y el cansancio;
  - el valor;
  - el público, las entradas y los ingresos;
  - el presupuesto, el humor y el dueño;
  - la agencia libre;
  - el calendario;
  - las muertes trágicas;
  - el All-Star.
- Hice las cuentas con esas fórmulas sobre el borrador v.3.11.4.1: el once de
  cada equipo, los precios, el presupuesto y los días del calendario.
- Para los minutos del arquero, usé los números de las cuatro ligas simuladas
  por el usuario.
- Armé el borrador v.3.11.4.2 desde cero (67 segundos).
  - Validación contra el esquema oficial: 0 errores.
  - Auditoría: 61 controles, 3 con las alertas de siempre (un draft, cuatro
    edades y quince nombres repetidos). El de las Estrellas dice ahora "al 0.5,
    draft".
- Lo comparé con el v.3.11.4.1: los mismos 16.276 jugadores con los mismos
  pid y nada cambiado. En toda la liga cambian solo los tres ajustes.
- Huella del borrador: `61559315f77a3792562e3300e936f6f80390b615f1d4a1894986fbe1267b1244`.
