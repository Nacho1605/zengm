# Pedido del usuario: premios 1967-1989 (06/12/2026, después de la v3.5.15)

Tal cual:

> No podría ser yo quien eligiese al Playmaker del año; no tengo esa capacidad.
>
> Y a eso le agrego: estaba intentando trabajar con Gemini Neon los awards de
> 1967-1989 pero los anuarios son extremadamente largos en comparación con los
> del período 1932-1966 por lo que Gemini no consigue leerlos enteros y
> devolverme premios.
>
> ¿Crees que podríamos trabajarlos nosotros mismos a través de un algoritmo, o
> algo por el estilo?

Respuesta de Claude (propuesta, esperando el sí del usuario): elegirlos con
`premios-objetivos.py` pasado de "revisar" a "elegir" para 1967-1989, con el
puntaje de cada temporada que ya está en el archivo (las planillas parte 2 y
parte 3 ya están cargadas: no hace falta leer los anuarios), las reglas de
coherencia de 1932-1966 y la lista mundial de BigSoccer (llega a 1994).
Playmaker: el mejor creador (enganches y punteros de la formación, por su
puntaje y los goles de su club), avisando que es una estimación; o vacío.

## Respuesta del usuario (07/12/2026)

Tal cual:

> Me parece una buena metodología.
>
> Tengo las siguientes peticiones:
>
> 1. Dejar bien en claro cuál es el algoritmo usado para elegir cada premio
> 2. Devolver el resultado en un MD para poder debatir
> 3. En el caso de Golden Glove, BDO, DPOY, ROY, MIP, Playmaker Award y premios por puesto, dar cinco nombres posibles y una cantidad indeterminada de menciones honoríficas (dependiendo de qué tan ajustada es esa camada). Para el FMVP dar solo tres nombres.
> 4. Para los equipos ideales (por puesto) y All-Rookie dar dos quintetos ideales, el titular y el suplente. También utilizaremos menciones honoríficas.
> 5. Hacer la comparación con estadísticas duras (anuarios) y la lista mundial de BigSoccer (1966-1994).
>
> Buena suerte.

## La lista del usuario (07/12/2026)

Después de la propuesta, el usuario mandó su lista completa de 1967 a 1989
(armada sobre la propuesta). Copiada tal cual, con su comentario, en
`premios/listas/2026-12-07-15-1967-1989.txt`. El comentario, tal cual:

> ¿Opiniones?
>
> PD1: hay jugadores que no están cargados en el archivo (cárgalos).
> PD2: Pedro Alexi González es en realidad Pedro Alexis –con "s"–; está mal escrito.
> PD3: hacé una revisión, por las dudas.
> PD4: la mayoría de los BDO –salvo el de 1987 porque no le encontré sentido (Néstor Fabbri)– vienen del premio Olimpia de Plata al Mejor Futbolista del año en Argentina. Puede haber errores metodológicos como los que hubo con la lista de Tom Stevens.

Qué se hizo (v3.5.16): las leyendas de la base que siguieron después de 1990,
cargadas con su carrera de los anuarios (tanda 4); Pedro Alexis con "s" (el
azar de antes, por la semilla); los lugares que había dejado vacíos para
ellas, como estaban en la propuesta (`premios/listas/2026-12-07-16-huecos-leyendas.txt`);
y la revisión en `premios/revision-lista-1967-1989-2026-12-07.md`.
