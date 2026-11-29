# Revisión general de OVR (v2.30.2 → v2.30.3)

Pedido del usuario (29/11/2026): "la misma revisión que antes —pero en vez de
arquetipos y defectos, que ataques directamente el OVR de los jugadores. Revisa
los 28 equipos cargados hasta ahora". 28 planteles, 811 jugadores.

Aplicados: **8 cambios**. Aparte, sin aplicar: **3 propuestas** sobre valores
tuyos o tu criterio, y 3 dudas. En la misma versión van las dos listas de la
escalera del 29/11 (Hesar 53, Elías 61 y los 12 cambios de rasgos).

## Cómo se hizo

1. **Números del año completo** de cada jugador (las salidas sumadas):
   minutos, titularidades, goles y asistencias, Sofascore, valor, edad,
   capitán, y la tabla anual y las copas de su equipo.
2. **Tres modelos** (`revision-modelo.py`, `revision-defensores.py`,
   `revision-juveniles.py`): el OVR "esperado" de cada uno según cómo está
   valorado el resto. El general explica el 94% de las diferencias entre
   jugadores de campo (error típico 2,6 puntos) y el 94% entre arqueros (3,8).
   Marcan; no deciden.
3. **Pares concretos**: los 8 de su puesto con números más parecidos en toda
   la liga, tus listas de Sofascore por puesto, los de minutos parecidos
   (`pares-minutos.mjs`) y tu comentario de cada equipo (a quién nombra como
   sostén).
4. **Historial**: se respetan los valores tuyos (listas de la escalera,
   cambios en el juego, decisiones). Lo que se revisó el 25/11 con los mismos
   números no se vuelve a tocar salvo que haya algo nuevo.
5. **Dos correcciones en la herramienta** (no cambian el archivo):
   - Atlético Tucumán (semifinal de Copa Argentina, como Banfield) y Aldosivi
     (octavos) no tenían el peso de su copa.
   - La marca de "valor del usuario" no tenía a 25 jugadores: los 12 OVR que
     cambiaste en el juego (v2.27.7), los juveniles que sostuviste, las
     propuestas que denegaste, el top 5 y Pombo.

## Lo que encontré

- **El archivo está parejo.** Ningún equipo se aparta más de ±1,5 puntos de lo
  que esperan los modelos. La mayoría de los que más se apartan son valores
  tuyos (Flores, Farías, López Muñoz, Adrián Martínez, Miljevic, Cetré, el top
  5).
- **Riestra y Estudiantes de Río Cuarto quedaron bajos desde el cambio de
  escala (23/11).** Vos ya los fuiste subiendo: Sansotre, Bracamonte y Céliz
  (RIE), Alanís, Maffini y Hesar (ERC). Yo subí a Quintana, Gariglio y Stringa
  el 25/11.
  - Aun así, RIE seguía siendo el equipo más abajo del modelo (−1,4), con
    titulares de muchos minutos que no se habían tocado.
  - Riestra tuvo el peor ataque (16 goles), pero su defensa recibió 31: mucho
    menos que Aldosivi (45) o Sarmiento (44).
- **Jugadores con muchos minutos y Sofascore alto**, por debajo de sus pares:
  Amor (SLO) y Tripichio (SLO), Villalba (INR) y Barrionuevo (TIG, valor tuyo:
  va como propuesta).

## Cambios aplicados (8)

### Centrales

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| SLO | Emiliano Amor | 57 → 59 | Titular en los 28 partidos que jugó (2476', con DYJ), Sofascore 6,81. Como Vallejo (ATU, 59; 2049', 6,86) y C. Paz (RIE, 59; 3090'), arriba de G. Hernández (SLO, 58; 799'). Modelo 61. No es por la bandera de Siria, que no subiste. |
| INR | Iván Villalba | 61 → 62 | 2678', Sofascore 6,86, en el 4.º de la tabla. Entre Demartini (BAR, 61; 2676', 6,80) y Magallán (VEL, 63; 2697', 6,85). Modelo 64. |
| RIE | Juan Randazzo | 53 → 55 | "Pesó en ambas áreas" (tu comentario): 1925' y 4 goles. Como Bracamonte y Sansotre (RIE, 55, los subiste vos) y Suso (ATU, 55; 1508'). Modelo 56. |
| ERC | Juan Antonini | 48 → 50 | 1659', 18 de titular. Como Valenti (ERC, 50; 1732'). Modelo 52. |

### Laterales

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| RIE | Rodrigo Gallo | 43 → 46 | 759'. Era el más bajo de los laterales con 600 a 800 minutos en el año (los otros, de 44 a 51, sin contar los que llegaron a mitad de año). Queda entre R. Lozano (ERC, 44; 630') y L. Rodríguez (ALD, 47; 722'). Modelo 46. |

### Mediocampistas

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| SLO | Nicolás Tripichio | 64 → 65 | Capitán, jugó todo (3447', 40 de titular), y tu comentario lo pone como el sostén. Como Abregú (INS, 65; 2710', 6,86) y A. Sánchez (BEL, 65; 3120'). Modelo 68. El 25/11 ya había subido de 63 a 64. |
| RIE | Yonatan Goitía | 52 → 54 | El mismo año que Watson (RIE, 54): 2006' contra 2112', 36 y 35 partidos, 13 desde el banco cada uno. Modelo 56. |

### Delanteros

| Eq. | Jugador | OVR | Por qué |
|---|---|---|---|
| RIE | Nicolás Benegas | 47 → 49 | 2 goles en 1259'. Como Candia (BAR, 49; 1 gol en 1427') y Lencina (PLA, 50; 2 en 1320'). Modelo 51. |

Arqueros y ofensivos: sin cambios.

Después de los cambios:
- Riestra pasa de −1,4 a −1,1 contra el modelo (once 57,2 → 57,4).
- Río Cuarto queda en −0,8 (once 52,0 → 52,2, con Hesar).
- San Lorenzo, de +0,9 a +1,1. Sube porque Amor y Tripichio estaban debajo
  de lo esperado; lo de arriba son Farías, G. Hernández y Barrios, valores
  tuyos.

## Propuestas sobre valores tuyos o tu criterio (sin aplicar)

| Eq. | Jugador | Hoy | Propuesta | Por qué |
|---|---|---|---|---|
| TIG | Alan Barrionuevo | 64 | 66 | Lo bajaste vos en el juego (66 → 64, el 26/11). Jugó todo (3732', 43 partidos), con Sofascore 7,16 en la Liga y 7,00 en la Sudamericana (el mejor de Tigre). Tu comentario lo nombra: "la firmeza de Felipe Zenobio y Alan Barrionuevo". Los centrales con Sofascore de 7,12 a 7,21 están en 62 a 69; los que tienen 7 o más y jugaron 3000' o más, en 65 a 70. Como Rivero (RIV, 66; 2608', 7,15). Modelo 69. |
| TAL | Giovanni Baroni | 41 | 43 | El método de juveniles hoy da 44 a 45: el modelo se reajustó con tres equipos más (el 26/11 daba 41). 43 era tu valor del juego. Juega el Mundial Sub-17. |
| ATU | Ezequiel Ham | 52 | 53 (pregunta) | A Hesar y Elías les diste +1 por la Selección de Siria (Copa Asiática 2023). Ham también la jugó y tiene medio punto por eso. ¿Le damos el mismo +1? Abraham (BAN) y Amor (SLO), solo con la bandera, quedan sin ese plus. |

## Dudas (no toqué nada)

- **Montones.** Con 811 jugadores, 19 valores (del 43 al 66) pasan de 20
  jugadores; los que más tienen son el 55 y el 58, con 31 cada uno. La regla de
  "unos 20 por valor" es de cuando había menos equipos.
  - Opción 1: dejarla crecer con los equipos (con 30 serían unos 28 por valor).
  - Opción 2: abrir la escala, que mueve a todo el archivo.
- **Equipos arriba del modelo:** RAC (+1,5), HUR (+1,4) y EST (+1,4).
  - EST se explica por la final de la Libertadores.
  - En RAC pesan valores tuyos (Adrián Martínez, Miljevic, Carboni, Colombo).
  - HUR tuvo la 4.ª mejor defensa (29 goles en contra).
  - No propongo nada.
- **Arqueros.** Los que jugaron todo están abajo del modelo: Losada 68
  (3900'), Zenobio 65 (3780'), Bolcato 66 (3856'). Los de media temporada
  están arriba: Cozzani 63 (1980'), Marchiori 64 (1830'), Marchesín 60
  (1084'). Esos valores salen de tu lista y no los toqué. ¿Querés que los
  revise con la temporada?

## Mirados y sin cambios

- **Seoane (GIM, 60; modelo 56):** Gimnasia sumó bastante más con él (+0,32
  puntos por partido).
- **Porcel (ARG, 59; modelo 55):** tu comentario: "asumió protagonismo
  ofensivo" cuando bajaron Molina y López Muñoz.
- **G. Verón (ARG, 63; modelo 59):** 7 goles y asistencias en 1171' (15 de
  titular), casi el doble por minuto que Molina (63).
- **Candia (BAR, 49; modelo 55):** 1 gol en 1427'. El modelo lo sube solo
  por los minutos.
- **E. Martínez (GIM, 64; modelo 67):** Sofascore 7,03, pero tu comentario
  marca la fragilidad defensiva de Gimnasia.
- **Izquierdoz (LAN, 68), Marcich (LAN, 66) y Rak (BAR, 63):** ya ajustados
  el 25/11; quedan en línea con sus pares.
- **Juveniles:** el método de hoy da lo mismo que sus valores (±3), salvo los
  que fijaste vos (Flores, Barros Schelotto, Loza, Perrotta) y Baroni (va
  como propuesta). Juan Villalba (TIG, 50) y Demián Domínguez (DYJ, 47) quedan 2 a
  4 arriba, con menos de 900': la regla de mitad de camino los deja cerca.
- **Los de 0 minutos** (el piso de la escala, de 20 a 38): sin cambios.
