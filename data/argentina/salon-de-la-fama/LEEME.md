# Salón de la Fama propio (desde la v3.5.17, 07/12/2026)

El usuario, 07/12: "Borrar el Hall of Fame de todos los jugadores que lo
tienen en el archivo en este momento (armar una lista en el repositorio con
sus nombres para no olvidarlos). Acto seguido, armar tu propio Hall of Fame
con los jugadores que tenemos cargados en el archivo hasta el momento. Te doy
libertad creativa."

- **El de antes:** `salon-de-la-base-2023.md` (los 32 de la base, todos
  inducidos en 2023; con cuáles siguen). `SALON=base` arma con ese.
- **El nuevo:** `miembros.json` (lo aplica `tools/argentina/salon-de-la-fama.ts`
  al final del armado) y el cuadro `miembros.md`. Los elige
  `tools/argentina/salon-de-la-fama.py ARCHIVO.json --escribir`; sin
  `--escribir`, compara con la lista guardada (control de cada versión).

## Las reglas (las cuatro puertas)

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

## Dudas (para el usuario)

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

## Cambios de la v3.5.18 (lista de la página de retirados del 07/12)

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

## Cómo se comprobó (v3.5.17)

- `salon-de-la-fama.py` sobre el archivo armado: la lista sale igual que la
  guardada (0 entrarían, 0 saldrían).
- El armado frena si algún miembro no está entre los retirados o si hay dos
  con el mismo nombre y año.
- La auditoría cuenta los del Salón y controla que cada uno tenga su premio
  de inducción.
