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

130 miembros entre los 9.767 retirados del archivo (1,3 %).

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
2. **Jerarquía** (8): los que tienen jerarquía positiva en
   `historicos/jerarquia.json` (lo que los números no ven; los que pusiste
   "entre los que descollaban"): Salomón, Di Stéfano, Juan Ramón Verón,
   Kempes, Ruggeri, Francescoli, Burruchaga y Redondo.
3. **Leyendas de la base con 62 o más** (21): muchas brillaron después de
   1989, años que el archivo no tiene (ni carrera ni premios). Riquelme,
   Juan Sebastián Verón, Tévez, Palermo, Salas, Abbondanzieri, Córdoba,
   Bermúdez, Chilavert, Maxi Rodríguez, Samuel, Gabriel Milito, Pastoriza,
   Yazalde, Héctor Scotta, Alzamendi, Juan Simón, Héctor Enrique,
   Goycochea, Rubén Paz y Acosta.
4. **Después de 1989** (1): los que jugaron después de 1989 todavía no
   tienen premios cargados; entran si su nivel por titularidades está entre
   los 30 mejores de la historia. Luis Miguel Rodríguez (24.º: 630
   titularidades con nivel 66,6).

**Inducción:** cinco años después del retiro, como en los salones de verdad
(Labruna, retirado en 1959, entra en 1964); a lo sumo 2025, la última
temporada jugada (o la del retiro, si se retiró en 2026).

Lo que queda: 24 centrales, 21 volantes, 19 laterales, 19 extremos, 18
delanteros, 16 enganches y 13 arqueros; por década de inducción, de 11 en
los 40 a 22 en los 90.

Los 10 de más puntaje: Labruna 182,8, Carrizo 170,1, Sanfilippo 127,3,
Passarella 127,1, Vaghi 124,4, Rattín 115,3, Erico 114,3, Moreno 113,9,
Bochini 113,7 y Oscar Más 110,2.

## Dudas (para el usuario)

- **Goycochea** entra por la puerta de las leyendas (63 en la base), pero en
  el archivo tiene 69 titularidades y nivel 47,6.
- **Islas** (61) e **Ibarra** (58), que estaban en el de la base, quedan
  afuera por la regla del 62.
- **Primeros afuera** de cada línea: Musimessi (ARQ), Vasini (CEN),
  Celestino Martínez (LAT), Marangoni (MED), Marchetti (MED-OF), Tarabini
  (EXT), Varallo (DEL).
- **Andújar** (nivel por titularidades 89.º) y Lautaro Acosta (153.º) no
  llegan por la cuarta puerta.

Para sumar o sacar a alguien: decímelo, o una entrada en `miembros.json` con
nombre, nacimiento, inducción y `"puerta": "usuario"`.

## Cómo se comprobó (v3.5.17)

- `salon-de-la-fama.py` sobre el archivo armado: la lista sale igual que la
  guardada (0 entrarían, 0 saldrían).
- El armado frena si algún miembro no está entre los retirados o si hay dos
  con el mismo nombre y año.
- La auditoría cuenta los del Salón y controla que cada uno tenga su premio
  de inducción.
