# Salón de la Fama propio (desde la v3.5.17, 07/12/2026; reglas nuevas desde la v3.6.10, 11/12/2026)

El usuario, 07/12: "Borrar el Hall of Fame de todos los jugadores que lo
tienen en el archivo en este momento (armar una lista en el repositorio con
sus nombres para no olvidarlos). Acto seguido, armar tu propio Hall of Fame
con los jugadores que tenemos cargados en el archivo hasta el momento. Te doy
libertad creativa."

El usuario, 11/12 (v3.6.10): "descongeles el Salón de la Fama solo por este
mensaje. No hay reglas estrictas para el HOF – te doy total libertad
creativa." Después de la v3.6.10 vuelve a quedar en pausa (no correr
`salon-de-la-fama.py` sin pedido; el armado usa la lista guardada y no frena).

- **El de la base:** `salon-de-la-base-2023.md` (los 32 de la base, todos
  inducidos en 2023; con cuáles siguen). `SALON=base` arma con ese.
- **El de la v3.5.17 a la v3.6.9** (139 miembros, las cuatro puertas):
  `miembros-hasta-v3.6.9.json` y `miembros-hasta-v3.6.9.md`, copias exactas;
  sus reglas, abajo, en la historia.
- **El de hoy:** `miembros.json` (lo aplica `tools/argentina/salon-de-la-fama.ts`
  al final del armado) y el cuadro `miembros.md`. Los elige
  `tools/argentina/salon-de-la-fama.py ARCHIVO.json --escribir`; sin
  `--escribir`, compara con la lista guardada.

## Las reglas (desde la v3.6.10)

117 miembros entre los 9.921 retirados del archivo (1,2 %).

**Puntaje de carrera**, todo lo que el archivo sabe de cada uno:
- 3 por cada **Estrella** (All-Star: los 36 mejores de cada año, repartidos
  por línea desde la v3.6.10): mide cuántos años estuvo entre los mejores;
- los **premios**: BDO 10; DPOY 6; los de puesto (CB, FB, MID, WNG, N10, STR)
  y el Golden Glove 5; FMVP, Golden Boot y Playmaker 3; equipos ideales 2;
  ROY 1; MIP, SUB y All-Rookie 0,5;
- 1 por cada **título**;
- 4 por cada **lista mundial** (los 23 mejores del mundo de ese año, la lista
  que mandaste el 06/12) y 2 más por cada podio;
- **nivel**: 1,5 por cada punto por encima de 60 del promedio de sus 5
  mejores OVR.

**Lugares:** 115 (136 desde el 02/01/2027, con 1999 y 2000: la misma proporción, 70 temporadas; 140 miembros desde la v3.13.1, el usuario: "Con el Salón de la Fama actualizado de vuelta", con la lista de Glavisted: entran Alfredo Pérez, Dertycia y Marchetti y sale Biasutto; antes, el mismo día, 138; el usuario: "actualizá el Salón de la Fama", con las Estrellas que suman la Selección y los equipos ideales de 1978; entran Tarantini, Olguín, Palermo, Salas, Zozaya, Trotta, Coletta, Ibarra, Hernán Díaz, Lombardo y Guillermo Barros Schelotto; salen Griguol, Martino, Marchetti, Alfredo Pérez, Latorre, Rosl, Agonil, Wergifker y Malazzo. Antes, 133 desde el 26/12/2026, con 1998: la misma proporción, 68 temporadas; 136 miembros; el usuario: "descongela el Salón de la Fama. Harás el recálculo, ahora que actualizamos All-Leagues y All-Stars"; entran Alfredo Pérez, Alzamendi, Rosl, Latorre, Musimessi, Astrada, Fabbri, Larrosa, Marchetti y Comizzo; salen Daniel Onega, Prado, Evaristo Barrera, Frassoldatti, Simes, Amuchástegui, Conde y Almirón. Antes, 131 desde el 19/12/2026, con 1990-1997: la misma proporción por temporada, 67 en lugar de 59; 134 miembros con los de las listas mundiales; el usuario: "descongela el HOF y actualizalo").
1. **Por línea** (86): el 75 % de los lugares se reparte entre las 7 líneas
   según lo que jugó cada una en toda la historia (titularidades), así
   ninguna queda afuera: ARQ 8, CEN 16, LAT 16, MED 12, MED-OF 11, EXT 15,
   DEL 8.
2. **Generales** (29): el resto, a los mejores puntajes de cualquier línea
   (el último entra con 34,9). Acá se llenan sobre todo los delanteros, que
   juntan premios y listas.
3. **Lista mundial** (2): los que estuvieron en dos listas o en un podio y
   no entraron por los lugares: Antonio Angelillo y Claudio Borghi.

Ya no hay puerta de jerarquía (las jerarquías están en 0 desde el 11/12) ni
de leyendas de la base (las 30 sin anuario salieron del archivo el 11/12,
en `retirados/en-pausa.json`). Para los que siguieron después de 1989 no
hay premios ni Estrellas cargados de esos años: se los mide por lo que el
archivo tiene (sus temporadas hasta 1989 y, si las hay, las que agregó el
usuario).

**Inducción:** cinco años después del retiro, como en los salones de verdad
(Labruna, retirado en 1959, entra en 1964); a lo sumo 2025, la última
temporada jugada (o la del retiro, si se retiró en 2026).

**Cómo se ubica a cada uno:** por su pid (si el nombre o el nacimiento
coinciden: así no se pierde al que se le corrige uno de los dos) o, si no,
por nombre y año de nacimiento. Las listas mundiales salen de
`historicos/analisis-ovr.json` y se llevan a cada retirado por su nombre y
sus temporadas.

## Lo que queda (v3.6.10)

- **Por línea:** 21 centrales, 21 enganches, 20 delanteros, 16 laterales, 16
  volantes, 15 extremos y 8 arqueros.
- **Por década de inducción:** 13 en los 40, 25 en los 50, 22 en los 60, 18
  en los 70, 16 en los 80, 18 en los 90 y 5 en los 2000 (Maradona, Ruggeri,
  Francescoli, Burruchaga y Batista).
- **Los 10 de más puntaje:** Labruna 214,6, Carrizo 181,1, Moreno 173,5,
  Bochini 173,0, Sanfilippo 167,5, Maradona 165,9, Passarella 157,5, Erico
  155,4, Sastre 154,9 y Norberto Méndez 143,9.
- **Contra la v3.6.9** (139): salen 44. De ellos, 12 salieron del archivo
  (Riquelme, Juan Sebastián Verón, Tévez, Palermo, Salas, Abbondanzieri,
  Córdoba, Bermúdez, Samuel, Gabriel Milito, Maxi Rodríguez y Luis Miguel
  Rodríguez). Los otros 32 salen por las reglas nuevas:
  - 9 que entraban por la jerarquía: Da Guia, Della Torre, Peçanha,
    Meléndez, Madurga, Márcico, Palma, Rubén Paz y Redondo;
  - 7 que entraban como leyendas de la base: Yazalde, Alzamendi, Juan Simón,
    Héctor Enrique, Goycochea, Alberto Acosta y Chilavert;
  - 16 que entraban por la carrera: Cuello, Yustrich, Coletta, Sued,
    Santoro, Rosl, José Jorge González, Suñe, Villar, Pedro Alexis González,
    Santamaría, José Antonio Castro, Gottardi, Saporiti, Giusti y Alfaro
    Moreno.

  Entran 22: Varallo, Masantonio, Lángara, Sarlanga, Severino Varela,
  Maschio, Angelillo, Grillo, Borghi, Bertoni, Babington, Roque Alfaro,
  Tarabini, Vairo, Allegri, Navarro, Perucca, Baldonedo, Diego García,
  Malazzo, Arico Suárez y Ogando.

## Dudas (para el usuario)

- **Los que siguieron después de 1989** (Redondo, Chilavert, Juan Simón,
  Héctor Enrique, Goycochea, Alberto Acosta, Rubén Paz, Alfaro Moreno): el
  archivo todavía no tiene premios ni Estrellas de esos años. Cuando vuelvan
  los años de después de 1990, hay que mirarlos de nuevo.
- **Primeros afuera de cada línea:** Gualco (ARQ), Mouzo (CEN), Celestino
  Martínez (LAT), Corazzo (MED), Norberto Conde (MED-OF), Carone (EXT) y
  Evaristo Barrera (DEL). Los cinco primeros de cada línea, en `miembros.md`.

Para sumar o sacar a alguien: decímelo, o una entrada en `miembros.json` con
nombre, nacimiento, inducción y `"puerta": "usuario"`.

## Cómo se comprobó (v3.6.10)

- `salon-de-la-fama.py` sobre el archivo armado: la lista sale igual que la
  guardada (0 entrarían, 0 saldrían).
- El armado encontró a los 117 (ningún aviso) y la auditoría controla que
  cada uno sea retirado y tenga su premio de inducción (117 miembros).

## Historia: las reglas de la v3.5.17 a la v3.6.9

Lo que decía este archivo hasta la v3.6.9, tal cual:

### Las reglas (las cuatro puertas)

133 miembros entre los 9.767 retirados del archivo (1,4 %; desde la v3.5.18: 130 en la v3.5.17, ver abajo).

1. **Carrera: 100 lugares.** Puntaje = premios + títulos + nivel por
   titularidades, con los pesos de la fórmula del GOAT de la v3.5.14 (BDO 10,
   DPOY 8, premios de puesto 7 o 4, equipos ideales 3 o 2, finales 2, los
   chicos 1, All-Rookie 0,5; cada título 3). La diferencia con el GOAT: el
   nivel es el OVR de verdad (el promedio de sus 5 mejores temporadas), no el
   que se estima con estadísticas. Lo que pasa de 45 se eleva a 1,5 y se
   multiplica por las titularidades (hasta 700).
   **Los 100 lugares se reparten entre las 7 líneas según lo que jugó cada
   una en toda la historia** (las titularidades: lo parejo, la misma vara
   que pediste para el GOAT): ARQ 9, CEN 18, LAT 19, MED 14, MED-OF 13, EXT
   18, DEL 9. Sin eso, los centrales y los enganches se llevaban casi todo
   (en un ranking único, 26 centrales y 12 laterales entre los 100) y los
   arqueros y los extremos quedaban cortos.
2. **Jerarquía** (12): los que tienen jerarquía positiva en
   `historicos/jerarquia.json` (lo que los números no ven; los que pusiste
   "entre los que descollaban") y no entran por la carrera: Salomón, Di
   Stéfano, Walter Gómez, Sivori, Juan Ramón Verón, Marcico, Palma, Kempes,
   Ruggeri, Francescoli, Rubén Paz y Redondo.
3. **Leyendas de la base con 62 o más** (20): muchas brillaron después de
   1989, años que el archivo no tiene (ni carrera ni premios). Riquelme,
   Juan Sebastián Verón, Tévez, Palermo, Salas, Abbondanzieri, Córdoba,
   Bermúdez, Chilavert, Maxi Rodríguez, Samuel, Gabriel Milito, Pastoriza,
   Yazalde, Héctor Scotta, Alzamendi, Juan Simón, Héctor Enrique,
   Goycochea y Acosta.
4. **Después de 1989** (1): los que jugaron después de 1989 todavía no
   tienen premios cargados; entran si su nivel por titularidades está entre
   los 30 mejores de la historia. Luis Miguel Rodríguez (28.º).

Así estaban en la v3.5.17: jerarquía (8) Salomón, Di Stéfano, Juan Ramón
Verón, Kempes, Ruggeri, Francescoli, Burruchaga y Redondo; leyendas (21),
las de arriba y Rubén Paz; Luis Miguel Rodríguez 24.º (630 titularidades con
nivel 66,6).

**Inducción:** cinco años después del retiro, como en los salones de verdad
(Labruna, retirado en 1959, entra en 1964); a lo sumo 2025, la última
temporada jugada (o la del retiro, si se retiró en 2026).

Lo que queda (v3.5.18): 24 centrales, 21 volantes, 20 delanteros, 19
laterales, 19 extremos, 17 enganches y 13 arqueros; por década de
inducción, de 11 en los 40 a 23 en los 90 (en la v3.5.17: 24 centrales, 21
volantes, 19 laterales, 19 extremos, 18 delanteros, 16 enganches y 13
arqueros; 22 en los 90).

Los 10 de más puntaje (v3.5.18): Labruna 182,8, Carrizo 173,1, Passarella
131,3, Sanfilippo 127,3, Vaghi 124,4, Sastre 115,5, Rattín 115,3, Erico
114,3, Moreno 113,9 y Bochini 113,2 (en la v3.5.17: Labruna 182,8, Carrizo
170,1, Sanfilippo 127,3, Passarella 127,1, Vaghi 124,4, Rattín 115,3, Erico
114,3, Moreno 113,9, Bochini 113,7 y Oscar Más 110,2).

### Dudas (para el usuario)

- **Goycochea** entra por la puerta de las leyendas (63 en la base), pero en
  el archivo tiene 69 titularidades y nivel 47,6.
- **Islas** (61) e **Ibarra** (58), que estaban en el de la base, quedan
  afuera por la regla del 62.
- **Primeros afuera** de cada línea (v3.5.18): Musimessi (ARQ), Trossero
  (CEN), Celestino Martínez (LAT), Giusti (MED), Marchetti (MED-OF),
  Santamaría (EXT), Francisco Varallo (DEL). En la v3.5.17 decía Vasini
  (CEN; el control de esa versión daba Trossero), Marangoni (MED) y
  Tarabini (EXT).
- **Andújar** (nivel por titularidades 89.º) y Lautaro Acosta (153.º) no
  llegan por la cuarta puerta.

Para sumar o sacar a alguien: decímelo, o una entrada en `miembros.json` con
nombre, nacimiento, inducción y `"puerta": "usuario"`.

### Cambios de la v3.5.18 (lista de la página de retirados del 07/12)

Con la jerarquía, los nombres, los nacimientos y las temporadas nuevas que
pidió el usuario:
- **Entran** Sivori (+4), Walter Gómez (+3), Marcico (+1) y Palma (+1), por
  la jerarquía, y Carlos Alfaro Moreno por la carrera (12.º de los
  extremos, con sus temporadas de 1990 a 2000).
- **Salen** Ricardo Omar Giusti (MED) y Santiago Santamaría (EXT): quedan
  primeros afuera de su línea (Burruchaga, ahora por la carrera con sus
  temporadas de 1995 a 1998, y Alfaro Moreno ocupan esos lugares).
- **Cambian de puerta:** Burruchaga (de jerarquía a carrera) y Rubén Paz
  (de leyenda a jerarquía, +5).
- Con otro nombre o nacimiento (la misma persona): Norberto Méndez,
  Ermindo Onega, Rodolfo Fischer, Rodolfo Micheli, Pedernera (1918),
  Sastre (1911), Bernabé Ferreyra (1909), Bianchi, Passarella, Benítez
  Cáceres, Francescoli, Gatti, Héctor Scotta, Artime, Raimondo, Oscar Más y
  Bargas.
- Los homónimos (el Bernabé Ferreyra de 1958 y el Antonio Sastre de 1945)
  no toman la jerarquía ni los datos de los de 1909 y 1911: el script los
  separa por nombre y nacimiento.

### Cómo se comprobó (v3.5.17)

- `salon-de-la-fama.py` sobre el archivo armado: la lista sale igual que la
  guardada (0 entrarían, 0 saldrían).
- El armado frena si algún miembro no está entre los retirados o si hay dos
  con el mismo nombre y año.
- La auditoría cuenta los del Salón y controla que cada uno tenga su premio
  de inducción.
