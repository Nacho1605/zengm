# Tanda 3 de históricos (04/12/2026, v3.5.0)

Pedido del usuario (04/12): "Para mañana quiero que carguemos en la v3.5.0
los 9.000+ jugadores en el archivo con su respectivo OVR y que sean
guardados en la página de 'retirados e históricos'. Para los históricos NO
hay ni piso ni techo."

## Quiénes

Todos los jugadores de las planillas del usuario (1932-1966 y 1967-1989, solo
los campeonatos), menos:

- los 14 de la tanda 1 y las 10 leyendas de la tanda 2, que ya estaban;
- las 24 leyendas de la base que siguieron jugando después de 1990 (Bochini,
  Kempes, Maradona, Francescoli, Ruggeri, Redondo...): esperan, porque los
  anuarios llegan hasta 1989 y quedarían sin sus últimos años.

Son **9.666 jugadores** con 31.827 temporadas (OVR por temporada) y su
carrera en el juego. Lo arma `tools/argentina/historicos-tanda.py ... --tanda 3`
→ `historicos/tanda-3.json` → `historicos.ts`.

## Cómo se calculó

- **OVR:** el mismo método de las tandas 1 y 2 (aceptado el 04/12): cada
  temporada contra los de su línea ese año, a la escala de hoy; sin "montaña
  rusa"; con el peso de los partidos de la carrera. 1967-1989 con el puesto
  de la parte 3 y sin la edad.
- **Sin piso ni techo** (pedido del usuario): el único límite es el 0 del
  juego. Hasta la v3.4 el método tenía un piso de 25; ninguno de las tandas
  1 y 2 llegaba a tocarlo, así que salen iguales.
- **Jerarquía:** ninguno de estos 9.666 tiene (las de `jerarquia.json` son de
  las tandas 1 y 2 y de las leyendas que esperan). Se puede anotar en la
  página de retirados.
- **Nombres:** la planilla escribe "APELLIDO, Nombres", el apellido en
  mayúsculas y sin tildes. Cada palabra va con la forma más común en los
  nombres que ya hay (el archivo, los planteles, las leyendas, los goleadores
  y los nombres de pila de las mismas planillas): "González", "D'Agostino",
  "Montes de Oca". Las planillas ponen bien las tildes de los nombres de pila
  (José, Héctor, Félix), salvo la de la mayúscula inicial: "Angel" pasa a
  "Ángel" (394 jugadores). Los que la planilla da sin coma (62: apodos de
  brasileños, como "ADROALDO Giordano Martins", o solo un apellido): un solo
  nombre, como Rick ("Adroaldo").
- **Nombres repetidos:** si el mismo nombre de la planilla tiene un hueco de
  10 años o más entre temporadas, son dos jugadores distintos (84 nombres,
  169 jugadores; uno, en tres). Ejemplo: Bernabé Ferreyra (el de River de
  1932) y otro Bernabé Ferreyra de los años 70. En la página llevan el año de
  nacimiento al lado del nombre.
- **Puesto:** el más repetido de sus temporadas (1932-1966, el "Puesto" de
  la planilla; 1967-1989, el número de la formación). El que entraba de
  suplente toma el puesto del titular que salía en ese minuto. Arquero, si
  la mitad de sus partidos o más fue al arco. 11 sin ningún dato: SG
  (mediocentro), marcados "puestoEstimado".
- **Altura y nacimiento:** estimados como en la tanda 1 (debut a los 20; la
  altura de hoy de su puesto, −5 cm hasta 1966 y −3 después, ±3 cm por
  nombre).
- **Draft:** el club de su debut, el año anterior a su primera temporada.
  Los que llegaron del exterior, sin draft.
- **College:** el club de donde llegó a su primer club de Primera
  ("Procedencia" de la planilla): si está en el archivo, con su nombre
  oficial (6.970); si no, el texto de la planilla, como "Liga Rosarina"
  (2.696). Sin procedencia: el club del debut.
- **País:** Argentina, salvo que la procedencia sea un club del exterior
  (567) o la tabla de goleadores diga otro (4): 571 del exterior (Uruguay
  285, Paraguay 83, Brasil 65, Perú 26, España 23, Italia 19, Chile 17...).
- **Anillos:** los que jugaron el campeonato con el campeón.

## Resultado

Mejor OVR de cada uno:

| OVR | Jugadores |
|---|---|
| 70 a 79 | 196 |
| 60 a 69 | 1.364 |
| 50 a 59 | 1.291 |
| 40 a 49 | 1.348 |
| 30 a 39 | 1.747 |
| 20 a 29 | 1.893 |
| 10 a 19 | 1.250 |
| 1 a 9 | 445 |
| 0 | 132 |

Arriba: Bernabé Ferreyra y Llamil Simes 79; Artime y Oscar Más 77; Alfaro
Moreno, Biasutto, Pizzuti y Vernazza 75; Andrada, Delfín Benítez Cáceres,
Bertoni, Bianchi, Boggio, Boyé, Carone, De la Mata, Houseman, Magán, Méndez,
Obberti, los Onega, Peucelle, Potente y Prado 74.

**Abajo, la cola sin piso:** los de 0 a 9 son casi todos de uno o dos
partidos (de los 132 con 0, 95 jugaron uno solo). Con tan pocos minutos, su
temporada queda muy por debajo de los regulares de su línea, más abajo que el
17 de hoy. Es lo que pidió el usuario ("ni piso ni techo"); se le preguntó si
lo deja así. Respuesta: "arreglaremos el piso" (abajo, v3.5.1).

## v3.5.1: piso suave y POT

El usuario (04/12), con un gráfico de su analizador: "Ahora corregiremos POT
que da cero en todos los jugadores y arreglaremos el piso de los 587
jugadores entre 0 y 9" (en el archivo eran 577: 132 en 0 y 445 de 1 a 9).

**Piso suave** (`piso_suave` en `historicos-tanda.py`): de 20 para arriba
no cambia nada; abajo, cada punto vale cada vez menos y nadie baja de 10. Se
conserva el orden (el que estaba más abajo sigue más abajo) y no se forma un
montón en el piso:

| Antes | 0 | 3 | 5 | 9 | 10 | 12 | 15 | 17 | 19 | 20 o más |
|---|---|---|---|---|---|---|---|---|---|---|
| Ahora | 10-11 | 12 | 12 | 13 | 13-14 | 14-15 | 16 | 17-18 | 19-20 | igual |

(Los negativos, que antes quedaban en 0, van a 10 u 11.) Para no desordenar,
también suben un poco los que estaban entre 10 y 19. Cambian 1.664
temporadas de 1.426 jugadores; el valor de antes queda guardado en la tanda
("sinPiso"). Mejor OVR de cada uno, ahora:

| OVR | Jugadores |
|---|---|
| 70 a 79 | 196 |
| 60 a 69 | 1.364 |
| 50 a 59 | 1.291 |
| 40 a 49 | 1.348 |
| 30 a 39 | 1.747 |
| 20 a 29 | 1.893 |
| 10 a 19 | 1.827 (unos 200 por valor; 9 en 10) |

Las tandas 1 y 2 no cambian (su temporada más baja es 32).

**Confirmado por el usuario** (04/12, con la v3.5.1 en la mano): "Dejalo en
10". El piso suave queda así.

**POT:** el archivo no traía el POT de ningún jugador. El juego lo calcula al
importar, pero el analizador del usuario lee el archivo tal cual y veía 0.
Desde la v3.5.1, `historicos.ts` se lo escribe a cada temporada de todos los
retirados (los de las planillas, las leyendas y los de la planilla de
libres), con la misma estimación que usa el juego para las temporadas
pasadas, sin su ±2 al azar:

- desde los 29 años, el POT es el OVR;
- antes, 72,31 − 2,33 × edad + 0,83 × OVR, nunca menos que el OVR.

Con el POT escrito, el juego lo respeta (solo lo recalcula si falta o si es
menor que el OVR). El draft de los históricos (que tenía OVR y POT en 0)
lleva el OVR y el POT de su primera temporada. A los activos no se les
escribe: el juego les calcula el suyo al importar, con sus carreras
simuladas, como siempre (CLAUDE.md, juveniles).

## En la página de retirados e históricos

Los 9.755 retirados del archivo (9.690 de los anuarios, 64 leyendas de la base
y 12 de la planilla de libres; las leyendas con carrera cuentan en dos). Se
ven de a 200, con buscador (también por el nombre del anuario), club y época.
Los 89 de antes conservan su clave (lo que el usuario anotó sigue). La
escalera no cambia: RET sigue con los 89 de antes.

## Qué se verificó

- Las tandas 1 y 2 salen idénticas con el programa nuevo (archivo contra
  archivo).
- La v3.5.0, armada dos veces desde la v2.0: misma huella.
- Esquema oficial: 0 errores.
- Auditoría: 56 controles, igual a la v3.4 salvo el número de retirados
  (89 → 9.755).
- `control-carrera.ts` contra la v3.4: 9.702 retirados con carrera y 33.115
  temporadas; todas cuadran. Por encima del récord del motor de su puesto
  (temporadas de 10 partidos o más), como con los anteriores: puntos y tiros
  (los goles convertidos, a propósito), asistencias, triples y pérdidas de
  los goleadores; nuevo: 10 temporadas de centrales con tapas arriba del
  récord (1,3 a 1,9 por partido contra 1,0).
- Contra la v3.4: los 4.974 jugadores de antes, idénticos (mismo número de
  jugador y mismos datos); el resto del archivo, idéntico; 9.666 nuevos, todos
  retirados.
- Tamaño: 38,6 MB (la v3.4, 9,7 MB); comprimido, 6,3 MB. El armado tarda
  unos 7 minutos.
