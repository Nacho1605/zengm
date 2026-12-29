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

**Lo que decidiste (29/12):** "No armes la lista de hinchas, pero bajá la
proporción de 'F' (Fama)". La población queda como está y hay menos jugadores
con F, el rasgo que más pesa el tamaño de mercado. Detalle al final, en "Lo que
decidiste después".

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
  es 1931). Está explicado en la bitácora del 28/12/2026 (2) de `TRASPASO.md`
  y en el mensaje de ese día. (Acá decía, por error, que estaba en
  `fase3/revision-general-2026-12-28.md`.) **Decidiste 1931** (29/12): ver
  "Lo que decidiste después".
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

## Lo que decidiste después (29/12)

El usuario: "No armes la lista de hinchas, pero bajá la proporción de 'F'
(Fama) en los arquetipos y pasá el año de inicio de liga a 1931. (Recordá que
tenemos que arrancar en 2027)". Va en el borrador v.3.11.4.3, sin versión
nueva.

### Menos Fama

Con F, el tamaño de mercado del club, el bombo y los minutos pesan 2,5 veces
en el ánimo del jugador. Como la población quedó como está, un jugador con F
quería ir a un club porteño antes que a Racing, a Independiente o a uno del
interior.

- **Regla:** cada jugador con F la conserva con probabilidad 1/2. El sorteo es
  fijo por jugador, así da lo mismo en cada armado. Si F era su único rasgo,
  le toca otro. Los demás rasgos no cambian (`personalidad.ts`).
- **Activos:** la regla está en `cargar-plantel.ts`, con el azar de cada
  jugador del plantel. El sorteo nuevo va después de los de antes, así sus
  otros rasgos quedan iguales. Siguen los leales con L y los capitanes con W.
- **Libres y juveniles:** la regla está en `cierre.ts`. Los 44 juveniles
  reales y un libre (Abel Bustos) no tenían ningún rasgo: el juego les sorteaba
  uno distinto en cada importación. Ahora llevan uno fijo, sorteado como lo
  hace el juego y con la misma regla.
- **Retirados:** sin cambios. Los rasgos no les hacen nada y muchos los
  anotaste vos en la página de retirados.

| Con F | Antes | Ahora |
|---|---|---|
| Activos | 437 de 870 (50 %) | 197 (23 %) |
| Libres | 209 de 499 (42 %) | 91 (18 %) |
| Juveniles | 1.315 de 3.500 (38 %) | 666 (19 %) |

Para comparar: el juego, solo, sortea F al 38 % de sus jugadores.

### El año de inicio, 1931

Lo pone `cierre.ts` al final del armado. La temporada sigue en 2027, en la
pretemporada, porque el juego la toma de otro dato, no del año de inicio. Lo
comprobé en el código: al importar, el año de inicio solo cambia la temporada
si el archivo no trae una.

Qué cambia en el juego, según el código:

- **Los menús de temporadas** de todas las páginas van de 2027 a 1931 (hoy,
  2027 y 2026).
- **Los líderes:** "todas las temporadas", por año y progresivos arrancan en
  1931.
- **League Stats** muestra una fila por año desde 1931. Las estadísticas de
  equipo están vacías en todos los años, también en 2026, así que esas filas
  salen en cero.
- **El menú del draft** suma los 20 años anteriores al inicio, de 1911 a 1930,
  y salen vacíos. Lo agrega el juego solo; el archivo no tiene nada antes de
  1931.
- **La lista de ligas** muestra 97 temporadas.
- **Exhibition Game:** el menú de temporadas de esta liga también arranca en
  1931 (`exhibitionGame.ts`). No probé partidos con equipos viejos.
- **La negrita de la ficha de cada jugador.** En cada temporada, el juego marca
  en negrita al que más promedió cada estadística por partido, con un mínimo de
  58 de cada 82 partidos de su club. También marca el OVR más alto y el más
  viejo. Antes no lo hacía en las temporadas anteriores al inicio
  (`getSeasonLeaders.ts`: "Ignore any partial data from historical seasons
  before this league existed"). Ahora lo hace desde 1931:
  - **Rebotes, quites y tapones:** coincide con los títulos de líder, porque
    `lideres.ts` ya los armó con esa misma regla.
  - **Puntos y Bota de Oro:** en 25 de los 68 años con premio, la negrita es de
    otro.
    - En 2 de esos años, el ganador no llega al mínimo de partidos.
    - En 7, la diferencia es de 1 punto por partido o menos: 1931, 1951, 1956,
      1988, 1993, 1995 y 1998.
    - En 16 es mayor, hasta 19 puntos (Reinaldi 1978, contra Outes).
  - **Asistencias y Playmaker:** en 24 de los 68 años, la negrita es de otro.
    - En 3 de esos años, el ganador no llega al mínimo de partidos.
    - En 11, la diferencia es de media asistencia por partido o menos.
    - En 10 es mayor.
  - **El OVR más alto del año** no es del MVP en 32 de los 68 años. Es
    esperable: el MVP sale entre los mejores, no siempre el primero.
  - La razón: la negrita es el mejor promedio por partido, y los puntos del
    archivo son los goles más una base por puesto. Los premios, en cambio, van
    por el total de la temporada o por tu decisión. No lo toqué.
  - Lista año por año, con los promedios por partido (negrita, premio):

    Puntos por partido (negrita; Bota de Oro):

    - 1931: Alejandro Scopelli 45,4; Alberto Zozaya 45,4
    - 1933: Arturo Naón 49,4; Francisco Varallo 45,4
    - 1934: Bernabé Ferreyra 46,2; Evaristo Barrera 44,5
    - 1939: Isidro Lángara 53,5; Arsenio Erico 50,2
    - 1940: Ángel Ricardo Laferrara 47,8; Delfín Benítez Cáceres 46,0
    - 1942: Adolfo Pedernera 43,3; Rinaldo Martino 41,6
    - 1948: Ángel Labruna 38,0; Benjamín Santos sin el mínimo de partidos
    - 1949: Llamil Simes 42,0; Juan José Pizzuti 38,6
    - 1951: Gustavo Albella 35,3; Santiago Vernazza 34,6
    - 1956: Juan Alberto Castro 31,1; Ernesto Grillo 30,6
    - 1967: Juan Carlos Carone 36,5; Bernardo Acosta 32,4
    - 1972: Juan Felipe Barroso 38,8; Hugo Curioni 32,9
    - 1973: Mario Alberto Kempes 39,8; Juan Antonio Gómez Voglino 32,5
    - 1976: Luis Antonio Ludueña 32,1; Víctor Marchetti 30,7
    - 1977: Humberto Rafael Bravo 30,2; Roque Avallay 26,1
    - 1978: José Omar Reinaldi 51,7; Norberto Outes 32,5
    - 1981: Luis Amuchástegui 43,6; Diego Maradona 36,8
    - 1984: Enzo Francescoli 32,3; Pedro Pablo Pasculli 28,0
    - 1985: Pedro Pablo Pasculli 38,0; Jorge Alberto Comas 23,3
    - 1988: Oscar Dertycia 25,9; José Luis Rodríguez 24,9
    - 1993: Rubén Da Silva 24,7; Manteca Martínez 24,3
    - 1995: Enzo Francescoli 29,1; Turu Flores 28,7
    - 1996: Martín Palermo 26,9; Ariel López 24,7
    - 1997: Enzo Francescoli 28,3; José Luis Calderón sin el mínimo de partidos
    - 1998: Patricio Alejandro Camps 34,1; Roberto Carlos Sosa 33,7

    Asistencias por partido (negrita; Playmaker):

    - 1931: Oscar José Sciarra 8,6; Antonio Campilongo sin el mínimo de partidos
    - 1933: Ismael Morgada 7,1; Tomás Beristain 6,3
    - 1937: Adolfo Pedernera 9,5; Enrique García 9,4
    - 1943: Juan José Maril 7,2; Roberto Martino 7,1
    - 1948: Manuel Pelegrina 6,9; Norberto Méndez 6,7
    - 1954: José Borello 6,3; Eliseo Prado 6,1
    - 1962: Eduardo Pimentel do Barros 7,5; Delém 6,9
    - 1963: Jorge Hugo Fernández 8,9; Ermindo Onega 6,5
    - 1964: Osvaldo Mura 10,8; Luis Alberto Cubilla 10,0
    - 1966: Raúl Bernao 8,7; Jaime Martinoli 8,5
    - 1967: Miguel Reznik 6,8; Raúl Bernao 6,5
    - 1968: Luis Félix Leeb 6,8; José Luis Luna 6,1
    - 1972: Norberto Alonso 8,8; Omar Larrosa 8,4
    - 1974: Ricardo Bochini 8,0; Enzo Ferrero 7,0
    - 1976: Jorge Evaristo Augier 7,5; Miguel Oswaldo González 5,8
    - 1978: Hugo Alberto Olmos 8,0; Diego Maradona sin el mínimo de partidos
    - 1981: Emilio Commisso 9,0; Diego Maradona 8,7
    - 1982: Norberto Alonso 8,1; Luis Amuchástegui 7,5
    - 1986: Ricardo Bochini 8,2; Luis Amuchástegui 7,7
    - 1988: Ricardo Bochini 7,6; Sergio Almirón 7,5
    - 1992: Darío Andrés Siviski 6,7; Hugo Alberto Morales 5,8
    - 1993: Guillermo Pablo Guendulain 6,6; Gustavo Spallina 6,3
    - 1996: Claudio López 7,3; Eduardo Coudet sin el mínimo de partidos
    - 1998: Cristian Gastón Zermatten 7,0; Andrés Guglielminpietro 5,9

Lo que hay que tener en cuenta:

- **El Salón de la Fama del juego**, ya avisado el 28/12. Cuando un jugador se
  retira, el juego le sumaba los años entre su draft y el inicio de la liga,
  menos 5, contados como su mejor temporada (`madeHof.basketball.ts`).
  - Con 2026, eso eran 464 de los 870 activos, de 1 a 19 años (la mitad, 5 o
    más). Por ejemplo: Di María 15, Paredes 9 y Correa 8.
  - Con 1931 no se suma nada. Los veteranos de hoy van a entrar solo por lo
    que jueguen desde 2026, así que casi ninguno va a entrar solo.
  - Remedio: con God Mode, Edit player tiene "Hall of Fame: Yes".
  - Para los que debuten desde ahora no cambia nada.
- **Tu visualizador** (bbgm-league-explorer) reconoce cada liga por su año de
  inicio (`versions.js`: "startingSeason must agree"). La primera vez que
  abras este archivo lo va a tomar como otra liga. Lo que tenías guardado de
  la liga vieja (favoritos, colección, ajustes) queda en esa copia. Desde ahí,
  las versiones nuevas con 1931 se reconocen entre sí.

Herramientas:

- `estrellas.ts`, `premios-a-mano.ts` y `premios-web.ts` tomaban 2026 del año
  de inicio. Ahora lo tienen fijo, así no cambia nada.
- La auditoría espera 1931.
- `simulacion/sim-salon.mjs` cuenta solo los retirados desde 2027.

### Cómo lo comprobé

- Armé el borrador v.3.11.4.3 desde cero (1 minuto y 15 segundos).
  - Validación contra el esquema oficial: 0 errores.
  - Auditoría: 61 controles, 3 con las alertas de siempre. La de la temporada
    dice ahora "2027, pretemporada, inicio 1931".
- Lo comparé con el v.3.11.4.2: los mismos 16.276 jugadores con los mismos pid.
  - Cambian solo los rasgos de personalidad de 1.053 jugadores.
  - En la liga cambia solo el año de inicio.
- Las cuatro páginas, rehechas con el borrador, dan los mismos datos. Solo
  cambiaría la fecha y la versión, así que no las actualicé.
- La negrita la calculé sobre el borrador, con la regla del juego que usa
  `lideres.ts`: promedio por partido de la temporada regular, al menos 58 de
  cada 82 partidos del club y sin contar los ceros.
- Huella del borrador: `37cb3a82e53c65b48f07ae7dddb0f42b5ddd3de2239e9f8f4a9a3439b635e800`.
