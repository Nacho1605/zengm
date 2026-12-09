# Fichas de los ganadores del Playmaker Award (1931-1989)

Revisión del 09/12/2026, pedida por el usuario con su lista de los Playmakers
("revisar que todos los jugadores estén correctamente cargados (edité todos
salvo los que me mencionaste al principio) y que no haya errores ni omisiones
graves"). Lista: `retirados/listas-tal-cual/2026-12-09.txt` (tal cual) y
`retirados/listas/2026-12-09.txt` (la que se aplicó: sin la foto de Juan Carlos
Muñoz, un link "blob:" que solo abre en el navegador del usuario). Sobre el
borrador `v.3.6.3.1` (la v3.6.3 con esta lista).

## 1. Lo anotado, contra el archivo

`retirados-lista-control.py`: 300 cambios mirados, todos en el archivo
(`retirados/aplicado-2026-12-09.md`). La única marca:

- **Roberto Martino, 150 cm**: la ficha muestra 150 cm (59 pulgadas), pero el
  rating de altura del juego no baja de 0 (con 150 cm le tocaría −14). No hay
  nada que corregir: es el piso del juego.

Las jerarquías movieron el OVR de cada uno exactamente lo anotado (tanda 3,
contra la anterior: solo cambiaron los 27 de la lista con nombre o jerarquía
nuevos; nadie más).

## 2. Omisiones

Los ganadores son 45: los 7 que ya estaban completos (Pedernera, Pontoni,
Méndez, Sanfilippo, Onega, Maradona y Bochini) y los 38 de la lista. No falta
ninguno.

## 3. Errores encontrados

- **Delém, partido en dos jugadores** (la nota del usuario: "solo se cuentan dos
  temporadas"). En la planilla 1932-1966 figura "DELEM, Vladem Lázaro Ruiz
  Quevedo" (con coma) en 1962 y 1963, y "DELEM Vladem Lázaro Ruiz Quevedo" (sin
  coma) en 1961 y 1964-1967: `historicos-tanda.py` los tomó como dos jugadores.
  Juntos: River 1961-1967, 98 partidos y 36 goles (el usuario: 1961-1968, 108 y
  35; 1968 no está en los anuarios). Con lo de la lista quedó cargado el de 1962-1963
  ("Delém", 47 partidos); el otro ("Delem", 51 partidos) sigue aparte. Por
  esto también su draft quedó River 1952: el de 1962-1963 no trae la
  procedencia (Vasco da Gama), así que no se lo toma como del exterior.
- **El mismo error de la coma en otros 10 jugadores** (todos brasileños con
  apodo; temporadas que se continúan en el mismo club): Alfeu, Ayres Moraes,
  Belisario de Oliveira, Claudio, Conceição (Deraldo), Diogo, Machado
  (Rudymar), Orlando Peçanha (105 partidos con Boca; el otro, 1 partido en
  1965), Paulinho y Zezinho.
- **Asistencias de los Playmakers de 1967-1989.** En esos años los anuarios no
  traen pases de gol: se estiman por puesto y goles, con azar. 15 de los 23
  Playmakers no son los que más asistencias dan en su año (solo Bochini,
  Maradona y Bernao 1967 lo son). Los peores: Pedro Alexis González 1969 con 0
  (40 partidos; 557.º del año), Miguel Oswaldo González 1976 con 58 (186.º),
  Chazarreta 1971 con 93 (82.º), Bernao 1970 con 89 (74.º), Ferrero 1973 con
  124 (55.º). Ya estaba así en la v3.6.3 (el armado lo avisa).

Los tres, pendientes de lo que decida el usuario (no se construye nada sin
preguntar).

## 4. Ficha completa (los 45)

- Personalidad: la tienen los 45; 36 al azar (no la anotó el usuario).
- Foto vacía (4): Miguel Ángel Lauri, Juan Carlos Muñoz (el link de la lista
  era "blob:"), Héctor Osvaldo Facundo y Martín Canseco.
- Dorsal vacío (2): Manuel Pelegrina y Ramón Boveda.
- Muerte vacía (12; si viven, está bien): Juan Portaluppi, Pedro Alexis
  González, Enrique Chazarreta, Omar Larrosa, Enzo Ferrero, Ramón Boveda,
  Miguel Oswaldo González, Ricardo Bochini, Luis Amuchástegui, José Antonio
  Castro, Eduardo Hernández y Sergio Almirón.
- Sin club de draft (1): Luis Alberto Cubilla (del exterior; año 1958).
- Altura y peso estimados (ninguno de los dos anotado; 22): Morgada,
  Bugueyro, Tosoni, Juan Silvano Ferreyra, Belén, Pesarini, Pierino González,
  Murúa, Osvaldo Héctor Cruz, Eliseo Prado, Portaluppi, Federico, Facundo,
  Canseco, Martinoli, Bernao, Pedro Alexis González, Larrosa, Boveda, Miguel
  Oswaldo González, José Antonio Castro y Eduardo Hernández.
- Nacimiento estimado (debut a los 20; 8): Martino, Muñoz, Pierino González,
  Osvaldo Héctor Cruz, Bernao, Pedro Alexis González, Larrosa y José Antonio
  Castro.
- Sin rasgos (18): Campilongo, Morgada, Bugueyro, Tosoni, Juan Silvano
  Ferreyra, Belén, Pesarini, Murúa, Osvaldo Héctor Cruz, Eliseo Prado,
  Portaluppi, Federico, Canseco, Martinoli, Ferrero, Boveda, Miguel Oswaldo
  González y Eduardo Hernández.
