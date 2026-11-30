# Revisión de libres: los 11 de la planilla, con el nivel de cada liga (30/11/2026)

Pedido del usuario: "Evalúa a los 11 jugadores cargados [...] que tengas en
cuenta el nivel de la liga en la que juegan en comparación con la liga
argentina para darles más o menos OVR." También decidió que, por ahora, solo
los retirados llevan carrera (pregunta 5 de `fase3-historia-2026-11-30.md`).

**Solo propuesta: el archivo no cambia** (sigue la v2.32.8). Datos de la
planilla (revisión 191), copiados tal cual en `libres-planilla-2026-11-30.json`.

## En pocas palabras

| Jugador | Liga | Hoy | Propuesta |
|---|---|---|---|
| Rodrigo Garro | Brasil | 53 | **73** |
| Mateo Retegui | Arabia Saudita | 67 | **73** (en la prueba, 75) |
| Esequiel Barco | Rusia | 56 | **72** (igual que en la prueba) |
| Alan Varela | Portugal | 59 | **70** (en la prueba, 69) |
| Pablo Vegetti | Paraguay | 53 | **64** |
| Miguel Borja | México | 53 | **63** |
| Nicolás de la Cruz | Brasil | 65 | **62** (en la prueba, 61) |
| Juan Ignacio Nardoni | Brasil | 53 | **59** |
| Augusto Batalla | España | 56 | **sale** (cinco grandes ligas) |
| Mariano Andujar | — | 53 | **retirado** (retiro 2023) |
| Rafael Pérez | — | 53 | **retirado** (retiro 2025) |

## El nivel de cada liga

Esta es mi lectura, comparada con la Liga Profesional; la podés corregir.

| Liga | Comparada con la argentina | Ajuste |
|---|---|---|
| Portugal | Más fuerte; además, el Porto es de los grandes de Europa | +2 |
| Brasil | Más fuerte y más pareja; los clubes tienen más plata | +2 |
| Rusia | Algo más fuerte, aunque está aislada de las copas europeas | +1 |
| México | Parecida | 0 |
| Arabia Saudita | Algo más débil: tiene figuras, pero los planteles son desparejos | −1 |
| Paraguay | Más débil | −3 |

**Cómo se usa:**
- **A qué se aplica:** a lo que dicen los números de este año: minutos,
  titularidades, goles, asistencias y Sofascore. Un 7 de Sofascore cuesta más
  en Brasil que en Paraguay, y 15 goles también.
- **Lo que se pesa aparte, como antes:**
  - el valor de mercado, que también depende de la liga: en Portugal y en
    Arabia se paga más por el mismo jugador;
  - el año pasado;
  - la Selección;
  - el talento probado.
- **El club también cuenta, pero poco:** el modelo mueve 1 o 2 puntos entre
  un equipo que pelea el descenso y uno que pelea arriba. Gremio, que pelea
  el descenso, le resta un punto y medio a Nardoni; el Flamengo semifinalista
  de la Libertadores le suma unos 3 a De la Cruz.

Cada propuesta sale de dos cálculos del modelo general (el de las revisiones,
ajustado sobre los 870 de los planteles):
- **"Números"**: lo que valdría con esos números en la liga argentina, sin el
  valor de mercado.
- **"Con valor"**: el mismo cálculo, sumando el valor de mercado.

A los dos les sumo el ajuste de la liga. Después, el análisis y un par
concreto en la escalera.

## Mediocampistas

| Jugador | Puesto | Números + liga | Con valor + liga | OVR | Por qué |
|---|---|---|---|---|---|
| Alan Varela | G (pivote) | 53 + 2 = 55 | 59 + 2 = 61 | **70** | Este semestre rota en el Porto: 13 PJ, 6 de titular, 596', Sofascore 6,60. Pero ser rotación en el Porto vale más que serlo acá (+2 de la liga y unos +2 del club). Fue titular el año pasado (45 PJ, 3053'), vale 28 M€ y estuvo en la Selección los últimos tres años, como suplente. La liga lo sube de 69 a 70: queda como Ibarra (ROS, 70), el mejor pivote después de Paredes, no arriba, porque hoy no es titular. |
| Nicolás de la Cruz | SG (mediocentro) | 51 + 2 + 3 (Flamengo) = 56 | 55 + 2 + 3 = 60 | **62** | Suplente en el Flamengo: 26 PJ, 20 desde el banco, 681'. Fue titular del campeón de América el año pasado y vale 7 M€. Ser suplente en el mejor equipo de Brasil pesa más que serlo acá: sube de 61 a 62. Como Lodico (RAC, 62; titular, 7,10). No llega a Zabala (SAR, 63), que juega todo. Pasa de mediapunta a mediocentro (Transfermarkt). |
| Juan Ignacio Nardoni | G (pivote) | 55 + 2 − 1,5 (Gremio) = 56 | 58 + 2 − 1,5 = 59 | **59** | Titular cuando estuvo sano (28 PJ, 21 de titular, 1560'; se perdió partidos por dos lesiones en el muslo y la rodilla), en un Gremio que pelea el descenso. Sofascore bajo (6,58). 7 M€, y River y Racing lo quieren para 2027: por eso no lo bajo más. Como Peña Biafore (LAN, 59; 2083', 6,91) y Sforza (TAL, 59; 1454', 7,02). |

## Ofensivos

| Jugador | Puesto | Números + liga | Con valor + liga | OVR | Por qué |
|---|---|---|---|---|---|
| Rodrigo Garro | PG (mediapunta) | 72 + 2 = 74 | 73,5 + 2 = 75,5 | **73** | Temporada completa en el Corinthians: 54 PJ, 41 de titular, 3738', 3 goles y 13 asistencias. Sofascore 7,11, y cuatro años seguidos arriba de 7 (7,04, 7,45, 7,42 y 7,24). 12 M€. Produce como Villa (BOC, 71; 5+17, 7,18) en una liga más fuerte, así que queda arriba de Villa y de Barco. Como Correa (RIV, 73). Pasa de pivote a mediapunta (Transfermarkt). |
| Esequiel Barco | PG (mediapunta) | 68 + 1 = 69 | 71 + 1 = 72 | **72** | Titular cuando estuvo sano (11 de 12; se perdió partidos por lesión): 2 goles y 5 asistencias en 919', medio año. Sofascore 7,45: en los planteles, solo Paredes tiene más (7,74). Y lo hizo en una liga algo más fuerte. 16 M€. La liga confirma el 72 de la prueba: arriba de Campaz (ROS, 71; 7,29) y como Arce (INR, 72), en otro puesto. Pasa de extremo a mediapunta. |

## Delanteros

| Jugador | Puesto | Números + liga | Con valor + liga | OVR | Por qué |
|---|---|---|---|---|---|
| Mateo Retegui | F | 71 − 1 = 70 | 75 − 1 = 74 | **73** | 10 goles y 2 asistencias en 1116' (15 PJ, medio año), Sofascore 7,32, el valor más alto (30 M€). Pero los hizo en una liga algo más débil: es el ritmo de Arce (INR, 72; 20 goles en el año), no más. Lo que lo pone arriba de Arce es el talento probado: fue capocannoniere en Italia. Baja de 75 a 73, como Correa (RIV, 73). |
| Pablo Vegetti | F | 68 − 3 = 65 | 67 − 3 = 64 | **64** | Titular todo el año en el Cerro Porteño: 51 PJ, 47 de titular, 4017', 15 goles y 3 asistencias (mejor en el Clausura: 8 en 20). Sofascore 6,55. Produce por minuto como Russo (TIG, 65; 11+4 en 3442', 6,74), pero en una liga más débil: queda un escalón abajo. Como Passerini (BEL, 64) y Agustín Auzmendi (GIM, 64). La edad (38) no se castiga. |
| Miguel Borja | F | 64 + 0 = 64 | 65 + 0 = 65 | **63** | En el América desde el 20/08: 12 PJ (5 de titular), 584', 7 goles, Sofascore 6,94. El ritmo es altísimo, pero en pocos minutos y como revulsivo, y del semestre en Emiratos no hay datos. Por eso queda un punto abajo del modelo. Fue el mejor jugador de América en 2016. Entre Vombergar (ALD, 62; 7 goles en 953') y Valencia (BOC, 64; 6+2 en 623'). Como Molina y Verón (ARG, 63). |

### Una duda para vos: el 73

Garro y Retegui quedarían en 73 con Correa. Hasta ahora, en la punta no se
repetía ningún valor: Paredes 80, Di María 78, Montiel 76, Almada 74, Correa
73 y Arce 72.

Si querés mantenerlo así, la alternativa que sale de los números es:

- **Garro 75:** el 75 está libre, y es el que mejor da en los dos cálculos.
- **Retegui 72:** con Arce y Barco.

## Arqueros y centrales: los que salen y los retirados

| Jugador | Qué pasa | Por qué |
|---|---|---|
| Augusto Batalla | **Sale del archivo** | Juega en LaLiga, una de las cinco grandes ligas (tu regla, como Lomónaco). |
| Mariano Andujar | **Retirado, retiro 2023** | Lo decidiste el 30/11. Además: nacimiento 1983, 196 cm, sin la fila vacía de 2026 con Estudiantes, y una nota con sus totales. Draft de Huracán en 2001, como está. |
| Rafael Pérez | **Retirado, retiro 2025** | Se retiró el 01/01/2026, así que su última temporada fue la 2025. Lleva una nota con sus totales: 477 PJ, 12 goles, 1 asistencia, 40.864', valor máximo 3,2 M€ (19/10/2021). |

### La carrera de los dos retirados

Con tus decisiones del 30/11:
- **Van:** solo los años en clubes del archivo; los demás quedan como hiato.
- **Tal cual:** partidos y titularidades.
- **Con la escala de la fase 3:** puntos y minutos.

| Jugador | Años que se cargarían | Hiato |
|---|---|---|
| Andujar | Huracán (9 PJ) y Estudiantes (458 PJ: 2006–2009, 2012 y 2015–2023) | Catania, Napoli y Palermo |
| Rafael Pérez | Talleres (112 PJ, 9512', 2020–2023) y San Lorenzo (52 PJ, 4603', 2023–2024) | Todo lo de afuera (313 PJ) |

Lo que miré en el código del juego: una fila puede tener solo partidos y
titularidades. Las columnas que falten (minutos, puntos) se ven vacías, como
pasa en las ligas históricas del juego con estadísticas que antes no se
anotaban. Así que se pueden cargar ya, con partidos y titularidades, y sumar
puntos y minutos cuando esté la escala.

**Para eso necesito, de cada uno, el Rendimiento por temporada** (la captura de
Transfermarkt de toda la carrera), al menos de los años en clubes del archivo:
- por temporada y club: partidos, titular o entró, minutos y goles;
- Andujar, como arquero: goles recibidos y vallas invictas;
- el número de camiseta de cada año, si lo tenés.

## Dudas para vos

1. **El nivel de las ligas** (el cuadro de arriba): ¿estás de acuerdo con los
   ajustes?
2. **El 73:** ¿Garro y Retegui en 73 con Correa, o Garro 75 y Retegui 72?
3. **Rafael Pérez, nacimiento:** la planilla dice 09/01/1980 y el archivo,
   1990. Su draft en el archivo es de 2008 (Real Cartagena), que cuadra con
   1990. Con 1980 se habría retirado a los 46. ¿Cuál es?
4. **Rafael Pérez, "dos goles en ambos":** ¿dos en cada club (cuatro en total)
   o dos entre los dos?

## Lo que cambia además del OVR (al aplicar)

- **Puestos:**
  - Garro: pivote → mediapunta.
  - Barco: extremo → mediapunta.
  - De la Cruz: mediapunta → mediocentro.
- **Nacimientos:** Retegui 1999 (el archivo dice 2000) y Vegetti 1988 (1989).
  Andujar 1983 (1984).
- **Draft de Vegetti:** Villa San Carlos 2012 (VSC está en el archivo, como
  club inactivo). El archivo hoy dice 2013, sin club.
- **Alturas** de la planilla:
  - Retegui 186, De la Cruz 167, Varela 177, Barco 166, Nardoni 180;
  - Borja 184, Vegetti 187, Garro 174 (el archivo le tenía 152), Andujar 196
    y Pérez 186.
- **Para más adelante:** De la Cruz anota que su hermano, Carlos Sánchez (41,
  Rentistas, Uruguay), está en el archivo como libre; el lazo ya existe.
  Cuando lo cargues en la planilla, se valora como los demás.

## Cómo se verificó

- **La planilla** leída con el conector (revisión 191). Las 11 filas
  completas están guardadas tal cual; las otras 408 siguen vacías.
- **El modelo general** ajustado sobre los 870 de los planteles de la v2.32.8:
  - con valor de mercado: error medio 2,3 puntos;
  - sin valor de mercado: error medio 2,7 puntos.

  Los del exterior van con un equipo promedio de la liga argentina; Gremio y
  Flamengo se probaron aparte.
- **Los que juegan en ligas de temporada partida** (Arabia, Portugal, Rusia y
  México, donde Borja llegó en agosto) van por partido: sus minutos cuentan
  doble, como los de los que llegaron a mitad de año. Brasil y Paraguay
  juegan el año calendario: van como están.
- **Los pares**, buscados en la escalera de la v2.32.8 por puesto, minutos y
  producción.
- **Los retirados:** en el código del juego, cómo muestra una fila con
  columnas que faltan (`processPlayerStats.basketball.ts`).
