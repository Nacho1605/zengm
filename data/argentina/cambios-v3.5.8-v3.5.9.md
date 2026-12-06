# Cambios de la v3.5.8 y la v3.5.9 (06/12/2026)

## v3.5.8: el puesto de cada temporada

- Con tu archivo de puestos, cada histórico tiene el puesto de **cada
  temporada**, según su lugar en las formaciones (2-3-5 hasta 1961, 4-2-4 en
  1962-1966, 4-3-3 después). Antes tenía uno solo para toda la carrera.
- El puesto de la carrera es el que más jugó. Las leyendas de la base
  conservan el suyo.
- Lo que decidiste vos manda: Seoane PG, Sastre SG y Villa G; Pedernera de 9
  con el enganche como segundo puesto (1942-1946 y 1948); Di Stéfano de 9 en
  River y Huracán.
- Un premio de puesto (N10, WNG, STR, CB, FB, MID) manda sobre el puesto de
  ese año.
- 8 premios corregidos: Reynoso 1959, el reparto por club de los equipos
  ideales y 3 All-Rookie que ya habían jugado.

## v3.5.9

- **Banderas:** los países van en inglés, como los pide el juego (Brazil,
  Peru, Spain, Italy, Mexico, France). Eran 149 jugadores.
- **Miguel Ángel Rodríguez:** ahora son cuatro: RIV-BOC-FCO-PLA
  (1957-1966), INS (1979-1986), AJA (1975) y GEM-INR-CAE (1981-1982). Uno de
  Racing de Córdoba en 1978 quedó con el de Instituto (los dos de Córdoba,
  años seguidos). El de Ferro 1938-1943 ya estaba aparte. A ningún otro
  jugador le cambió el número interno (pid), así que tus anotaciones en las
  páginas siguen en su lugar.
- **Premios 1932-1966, revisión objetiva:** cambian 122 de 1.048.
  - Cada premiado se midió con los números de esa temporada: partidos,
    goles, puntos de su club y si salió campeón. Son los mismos números del
    OVR, sin la edad, que es estimada.
  - Si el elegido estaba 4 puntos o más atrás del mejor, el premio pasó al
    mejor.
  - Arqueros: la valla menos vencida.
  - Defensores: además, que su club haya recibido menos goles.
  - Detalle de cada cambio: `premios/revision-objetiva-2026-12-06.md`.

## Cómo se comprobó (v3.5.9)

- Armada dos veces desde la v2.0: mismo archivo (huella `3c594f02…`).
- Validación del juego: 0 errores.
- Auditoría: igual a la v3.5.8, salvo los 3 Rodríguez nuevos.
- Carreras: 0 temporadas que no cuadran.
- Los 180 premios de puesto, cada uno en su puesto.
