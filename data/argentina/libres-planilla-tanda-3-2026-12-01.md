# Revisión de libres: tercera tanda y Sofascore corregidos (01/12/2026)

Lo que mandó el usuario (planilla, revisión 366):
- **Sofascore corregidos** de las filas 2 a 20: antes había anotado el
  promedio de los últimos cinco partidos y no el de la temporada.
- **Dos jugadores nuevos:** Santiago Hezze y Sergio Barreto (filas 21 y 22).
  Bruno Valdez (fila 23) tiene solo la situación: queda para la próxima.
- **"Recordá si la liga es anual o bianual"** al leer los números.
- **"Agregales el College":** a los libres del último archivo les faltaba.
- **Pregunta:** qué tiene que ir sí o sí en las notas.

**Aplicada en la v2.33.0:** el usuario aceptó a Hezze y Barreto en 64; sin
cambios por los Sofascore corregidos; College de 47 libres por su club de draft.
Faltan 8 Colleges (los que no tienen draft).
Datos en `libres-planilla-2026-12-01.json`.

## Los Sofascore corregidos no mueven a nadie

El modelo general, con el Sofascore nuevo, cambia como mucho un punto:

| Jugador | Sofascore | Cambio en el modelo | OVR hoy |
|---|---|---|---|
| Nicolás de la Cruz | 6,69 → 6,92 | +1,2 | 66 (el que pusiste en el juego: el nuevo Sofascore lo respalda) |
| Ramón Sosa | 6,68 → 6,80 | +0,6 | 68 |
| Miguel Borja | 6,94 → 7,04 | +0,5 | 67 |
| Pablo Vegetti | 6,55 → 6,63 | +0,4 | 60 |
| Rodrigo Garro | 7,11 → 7,04 | −0,4 | 70 |
| Esequiel Barco | 7,45 → 7,50 | +0,3 | 68 |
| Retegui, R. Martínez, Cauteruccio | apenas abajo | −0,3 | 75, 66, 61 |
| Varela, Nardoni, Villagra, Alemán, De la Vega | casi igual | 0 a +0,1 | sin cambios |

Propuesta: **ningún cambio**.

## Anual o bianual: cómo se leyó cada liga

| Liga | Temporada | Cómo se leen sus números |
|---|---|---|
| Argentina, Brasil, Paraguay, Uruguay, Bolivia, MLS | Anual (el año calendario) | Como están |
| Europa (Portugal, Grecia, Rusia), Arabia, México | Bianual: la 2026/27 va por la mitad | Por partido: sus minutos cuentan doble, como los de los que llegaron en julio |

México juega el Apertura y el Clausura dentro de una misma temporada (de
julio a mayo). Lo de Barreto es solo el Apertura 2026, y Borja llegó al
América en agosto. Lo revisé con los 19 de las dos tandas anteriores: todos
se leyeron bien.

## Los dos nuevos

| Jugador | Club → como qué club de acá | Hoy | OVR | Por qué |
|---|---|---|---|---|
| Santiago Hezze | Olympiakos (Grecia) → como Boca (provisorio) | 52 | **64** | Medio año: 15 PJ (10 de titular), 943', Sofascore 7,04. El modelo da 63 a 65. La temporada pasada jugó 39 partidos (2716'), vale 14 M€ y River lo quiere. Como Fausto Vera (RIV, 64) y Waller (HUR, 64). Pasa de mediocentro a pivote. **Lesionado:** "Lesión de ligamentos", 3 partidos (vuelve el 21/12). |
| Sergio Barreto | Pachuca (México) → como Lanús (provisorio) | 52 | **64** | Titular en todo el Apertura: 17 PJ, 1530', 1 asistencia, Sofascore 6,78. 3 M€. El modelo da 65 a 66. Pero su Sofascore está abajo del de sus pares (los centrales de 63 a 66 andan en 7,06 a 7,09), así que queda un poco abajo del modelo. Como Damián Fernández (DYJ, 64). Central de pie derecho: pasa a central #2 (FC). |

Además: nacimientos Hezze 2001 (el archivo dice 2002) y Barreto 1999 (2000);
alturas 178 y 186.

## College

**53 libres de la planilla y de los 44 no tienen College.**

- **45 tienen club de draft.** La regla del archivo dice: si no sabemos dónde
  hizo inferiores, va el club del draft, con el nombre oficial. Ejemplos:
  - Retegui → Club Atlético Boca Juniors;
  - Garro → Instituto Atlético Central Córdoba;
  - Andujar → Club Atlético Huracán;
  - Romero → Racing Club.

  Si en alguno sabés que las inferiores fueron en otro club, decímelo. Lo
  mismo va para Hezze (Huracán) y Barreto (Independiente).
- **8 no tienen ni College ni draft.** Debutaron afuera o no hay dato.
  Necesito el club de inferiores de cada uno:
  - Armando Méndez, Jherson Mosquera, Gabriel Ávalos, Franco Frías, Fabricio
    Oviedo y Braian Romero, de los 44;
  - Brahian Alemán y Martín Cauteruccio, de la planilla.
- **Los otros 8 ya lo tienen:** Cavani, Paulo Díaz, De la Cruz, Borja,
  Vegetti, Rafael Pérez, Lema y Ramón Sosa.

## Qué tiene que ir sí o sí en las notas

Para valorar, lo que más me hace falta es lo que no está en los números:

1. **Inferiores y debut:** el club donde se formó (College) y el club y el año
   en que lo subieron a Primera (draft). Si debutó afuera, el club.
2. **Su rol este año:** titular, rotación o suplente. Si jugó poco, por qué
   (lesión, llegó a mitad de año, no lo tenían en cuenta).
3. **Cómo le va a su club:** dónde terminó o qué pelea (arriba, mitad, el
   descenso, una copa). Con eso lo ubico entre los clubes de acá.
4. **Lesión actual**, si tiene: qué es y cuándo vuelve.
5. **Si cambió de club en el año:** desde cuándo y, si se puede, sus números
   en el club anterior.
6. **Si su temporada va por la mitad** (Europa, Arabia, México): los números
   de la temporada pasada (PJ, minutos, goles, asistencias y Sofascore).

Lo demás suma, pero es opcional: Selección, títulos, quién lo quiere,
parientes en la liga.

## Cómo se verificó

- **La planilla**, leída con el conector (revisión 366).
- **El modelo general**, ajustado sobre los 870 de los planteles, con el
  Sofascore viejo y el nuevo de cada uno.
- **Los pares** de Hezze y Barreto, buscados en la escalera.
- **El College y el draft** de todos los libres de la lista, leídos de la
  v2.32.11.
