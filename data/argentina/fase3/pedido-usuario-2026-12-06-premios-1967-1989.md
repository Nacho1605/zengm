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
