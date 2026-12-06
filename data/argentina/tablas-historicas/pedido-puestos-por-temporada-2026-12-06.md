# Pedido al proyecto "Anuarios": el puesto de cada jugador en cada temporada (1932-1989)

Redactado el 06/12/2026 para que el usuario lo mande a su proyecto. Él lo
ofreció al cargar los premios de 1955-1966: "a partir de 1960 hubo muchos
cambios en las formaciones en el fútbol argentino y los jugadores empezaron a
desempeñarse en varias posiciones... puedo pedirle al 'proyecto de Anuarios'
que me arme un archivo con las posiciones que jugó cada jugador en cada año,
para que también puedas cambiarlo en el archivo año por año". Ejemplos suyos:
Pedernera (de puntero izquierdo a "falso nueve" a principios de los 40) y Di
Stéfano (centrodelantero en River y Huracán; "todocampista" después, afuera).

Para qué sirve: hoy cada histórico tiene un solo puesto en toda su carrera (el
lugar que más ocupó en las formaciones: 1 arquero, 2 y 3 zagueros, 4 y 6
medios, 5 centrohalf, 7 y 11 punteros, 8 y 10 insiders, 9 centrodelantero).
El juego guarda un puesto por temporada (cada fila de ratings tiene el suyo):
con este archivo, cada temporada puede tener su puesto, la forma de los ratings
lo sigue y los premios de puesto (N10, WNG, STR, CB, FB, MID) se controlan con
el puesto de ese año. Lo que el usuario ya decidió en
`historicos/puestos.json` (Seoane, Sastre, Di Stéfano, Villa) se compara con
el archivo antes de cambiar nada.

Equivalencias con los puestos del archivo: Arquero C; Central derecho FC;
Central izquierdo PF; Lateral GF; Volante central G; Volante SG; Enganche PG;
Puntero SF; Centrodelantero F.

---

Necesito un archivo nuevo: **el puesto que jugó cada jugador en cada
temporada, de 1932 a 1989**. Hoy cada jugador tiene un solo puesto para toda
su carrera, sacado del orden de las formaciones (1 arquero, 2 y 3 zagueros, 4
y 6 medios, 5 centrohalf, 7 y 11 punteros, 8 y 10 insiders, 9
centrodelantero). Eso sirve hasta los años 50, pero desde 1960 cambian los
esquemas (4-2-4, 4-3-3) y el número ya no dice dónde jugaba cada uno. Y hay
casos de antes que tampoco lo dice, como Pedernera de "falso nueve".

## Una hoja: "Puestos"

Una fila por jugador, temporada y club (si jugó en dos clubes el mismo año,
dos filas):

| Columna | Qué va |
|---|---|
| Año, Torneo, Club, Jugador | Exactamente como en la hoja "Jugadores" de las planillas (`jugadores_1932_1966.xlsx` y la parte 2 de 1967-1989). Con eso se cruza cada fila. |
| Puesto | El que más jugó esa temporada, de la lista de abajo. |
| Otro puesto | Si alternó mucho (más o menos un cuarto de los partidos o más), el segundo. Si no, vacía. |
| Pie | "derecho", "izquierdo" o "ambidiestro", solo si se sabe (sirve para los centrales). |
| Seguridad | "anuario" (lo dice el anuario: crónica, formación con esquema), "conocido" (lo que se sabe del jugador en esa época) o "deducido" (por el orden de la formación o por los compañeros). |
| Fuente | Página del anuario o una nota corta. |
| Observaciones | Lo que el puesto no alcanza a decir: "falso nueve", "líbero", "todocampista", "volante por izquierda"… |

## Lista de puestos (escribirlos así)

1. **Arquero**.
2. **Central derecho**: el zaguero derecho de la 2-3-5 y la WM; desde los 60, el marcador central o primer central.
3. **Central izquierdo**: el zaguero izquierdo; desde los 60, el segundo central o líbero.
4. **Lateral**: los medios 4 y 6 de la 2-3-5 y la WM; desde los 60, los marcadores de punta.
5. **Volante central**: el centrohalf, el 5.
6. **Volante**: el de ida y vuelta que no es el 5 ni el enganche (volante por derecha o por izquierda, interior retrasado). Antes de los 60, casi nadie.
7. **Enganche**: el que armaba el juego detrás de los delanteros (los insiders 8 y 10 clásicos, el mediapunta, el "falso nueve").
8. **Puntero**: el wing, el 7 y el 11.
9. **Centrodelantero**: el 9.

## Reglas

1. Los mismos nombres que en las hojas "Jugadores", sin corregir nada (si un
   nombre tiene un error, va igual y se avisa en Observaciones).
2. Si no sabés el puesto, la fila va con "Puesto" vacío: para esos sigo con
   el orden de la formación, como hoy. Mejor vacío que adivinado.
3. Primero los que jugaron 10 partidos o más en la temporada, y primero de
   1955 a 1989 (donde más cambiaron las formaciones); después 1932-1954. Si
   es mucho, se puede mandar por partes (por década), siempre con este
   formato.
4. Una hoja "Controles" con una fila por año: cuántos jugadores de la hoja
   "Jugadores" jugaron 10 partidos o más, cuántos tienen puesto en "Puestos",
   y que no haya filas que no crucen con "Jugadores".
