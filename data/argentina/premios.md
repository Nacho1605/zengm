# Premios de la liga (gala desde cero, 30/12/2026 (4))

Generado desde `tools/argentina/premios.ts` (con 32 partidos por temporada, desde la v3.7.4). La gala de antes (pesos de ataque y defensa y factores por puesto del 29/12/2026): `PREMIOS_FORMULAS=v3.11.9` arma con ella. Las estadísticas son del motor (básquet por dentro) y por partido; "gp" = partidos, "min" = minutos por partido, "winp" = % de victorias del equipo, "pm100" = la diferencia de gol con él en cancha cada 100 posesiones. Ninguna fórmula usa las WS (ver `analisis-premios.md`).

## Cómo se calculan

Todos los premios salen de una sola medida: **el nivel de la temporada de cada jugador, en la escala del OVR**, con los números que en el motor distinguen a los buenos de cada puesto. Los pesos se aprendieron de las 54 temporadas de las dos ligas simuladas del usuario (2027-2039 y 2027-2067), solo con su signo lógico (lo bueno suma, las pérdidas restan), con `tools/argentina/premios-calibracion/formulas-desde-cero/`. Los números que terminan en 90 son cada 90 minutos (en la fórmula, `X*90/max(min, 1)`):

- arqueros (C): 32,76 + 0,082 × pm100 + 0,189 × pts90 + 2,603 × ast90 + 8,313 × stl90 + 0,091 × drb90 + 0,902 × orb90 − 1,773 × tov90 + 1,972 × dbpm
- centrales #2 (FC): 29,64 + 0,111 × pm100 + 1,528 × pts90 + 1,527 × ast90 + 7,005 × stl90 + 0,74 × blk90 + 0,319 × drb90 + 1,139 × orb90 − 0,092 × tov90
- centrales #6 (PF): 29,91 + 0,128 × pm100 + 1,446 × pts90 + 1,49 × ast90 + 6,802 × stl90 + 1,245 × blk90 + 0,42 × drb90 + 0,921 × orb90 − 1,067 × tov90
- laterales (GF): 33,12 + 0,117 × pm100 + 1,29 × pts90 + 0,776 × ast90 + 3,346 × stl90 + 2,466 × blk90 + 1,47 × drb90 + 2,022 × orb90 − 1,682 × tov90
- pivotes (G): 33,54 + 0,137 × pm100 + 1,189 × pts90 + 0,606 × ast90 + 5,583 × stl90 + 1,093 × blk90 + 1,683 × drb90 + 1,148 × orb90 − 2,275 × tov90
- mediocentros (SG): 33,78 + 0,107 × pm100 + 0,907 × pts90 + 0,764 × ast90 + 5,325 × stl90 + 2,683 × blk90 + 1,434 × drb90 + 1,835 × orb90 − 2,318 × tov90
- enganches (PG): 33,86 + 0,139 × pm100 + 0,791 × pts90 + 0,233 × ast90 + 6,002 × stl90 + 2,141 × blk90 + 3,851 × drb90 + 1,506 × orb90 − 3,239 × tov90 + 0,312 × obpm
- extremos (SF): 28,77 + 0,131 × pm100 + 0,87 × pts90 + 0,597 × ast90 + 5,006 × stl90 + 3,469 × blk90 + 3,146 × drb90 + 2,278 × orb90 − 2,257 × tov90 + 0,057 × tsp
- delanteros (F): 28,84 + 0,126 × pm100 + 0,871 × pts90 + 1,982 × ast90 + 4,718 × stl90 + 1,782 × blk90 + 1,55 × drb90 + 2,555 × orb90 − 1,56 × tov90

El premio = participación × (nivel − 40 + ventaja del puesto + equipo):

- participación: los minutos de la temporada sobre un umbral, con tope 1, elevados a 1,5 (1450' con 32 partidos; en el motor los mejores juegan unos 60' por partido); los novatos, 1000'; el suplente, 670' y 15 partidos, elevados a 1,2;
- 40: el nivel de un suplente de la liga (así el que jugó pocos minutos no gana por números de pocos minutos);
- ventaja del puesto (puntos de OVR): la que hace que cada premio se reparta por puesto como los premios del usuario de 1967-2026;
- equipo: 20 × (% de victorias − 0,5): el club que ganó el 75 % de los puntos le suma 5; los premios de novatos y el del suplente, 10; el MIP, nada.

## Ballon d'Or (BDO)

El mejor jugador de la temporada (cuenta como MVP para el juego): el nivel de la temporada de su puesto, por la parte de la temporada que jugó y con el equipo. La ventaja de cada puesto hace que se reparta como los MVP del usuario de 1967-2026: arqueros +6,11, delanteros +6,11, mediocentros +2,11, extremos +1,11, enganches +0,61, centrales #2 -1,39, centrales #6 -1,39, pivotes -2,39, laterales -10,89.

Condiciones: cuenta como MVP para el juego.

- C: `min(1, gp*min/1450)^1.5 * ((32.76 + 0.082*pm100 + 0.189*pts*90/max(min, 1) + 2.603*ast*90/max(min, 1) + 8.313*stl*90/max(min, 1) + 0.091*drb*90/max(min, 1) + 0.902*orb*90/max(min, 1) - 1.773*tov*90/max(min, 1) + 1.972*dbpm) - 40 + 6.11 + 20*(winp - 0.5))`
- FC: `min(1, gp*min/1450)^1.5 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40 - 1.39 + 20*(winp - 0.5))`
- PF: `min(1, gp*min/1450)^1.5 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40 - 1.39 + 20*(winp - 0.5))`
- GF: `min(1, gp*min/1450)^1.5 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40 - 10.89 + 20*(winp - 0.5))`
- G: `min(1, gp*min/1450)^1.5 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40 - 2.39 + 20*(winp - 0.5))`
- SG: `min(1, gp*min/1450)^1.5 * ((33.78 + 0.107*pm100 + 0.907*pts*90/max(min, 1) + 0.764*ast*90/max(min, 1) + 5.325*stl*90/max(min, 1) + 2.683*blk*90/max(min, 1) + 1.434*drb*90/max(min, 1) + 1.835*orb*90/max(min, 1) - 2.318*tov*90/max(min, 1)) - 40 + 2.11 + 20*(winp - 0.5))`
- PG: `min(1, gp*min/1450)^1.5 * ((33.86 + 0.139*pm100 + 0.791*pts*90/max(min, 1) + 0.233*ast*90/max(min, 1) + 6.002*stl*90/max(min, 1) + 2.141*blk*90/max(min, 1) + 3.851*drb*90/max(min, 1) + 1.506*orb*90/max(min, 1) - 3.239*tov*90/max(min, 1) + 0.312*obpm) - 40 + 0.61 + 20*(winp - 0.5))`
- SF: `min(1, gp*min/1450)^1.5 * ((28.77 + 0.131*pm100 + 0.870*pts*90/max(min, 1) + 0.597*ast*90/max(min, 1) + 5.006*stl*90/max(min, 1) + 3.469*blk*90/max(min, 1) + 3.146*drb*90/max(min, 1) + 2.278*orb*90/max(min, 1) - 2.257*tov*90/max(min, 1) + 0.057*tsp) - 40 + 1.11 + 20*(winp - 0.5))`
- F: `min(1, gp*min/1450)^1.5 * ((28.84 + 0.126*pm100 + 0.871*pts*90/max(min, 1) + 1.982*ast*90/max(min, 1) + 4.718*stl*90/max(min, 1) + 1.782*blk*90/max(min, 1) + 1.550*drb*90/max(min, 1) + 2.555*orb*90/max(min, 1) - 1.560*tov*90/max(min, 1)) - 40 + 6.11 + 20*(winp - 0.5))`

## Player of the Year (ZPOY)

El mejor de cada zona, con la fórmula del MVP: dos ganadores. El juego le antepone la zona: "Metropolitano Player of the Year" y "Federal Player of the Year". Desde el 30/12/2026 también en la historia (1967-1998 y 2026, los años con las dos zonas y jugadores cargados).

- C: `min(1, gp*min/1450)^1.5 * ((32.76 + 0.082*pm100 + 0.189*pts*90/max(min, 1) + 2.603*ast*90/max(min, 1) + 8.313*stl*90/max(min, 1) + 0.091*drb*90/max(min, 1) + 0.902*orb*90/max(min, 1) - 1.773*tov*90/max(min, 1) + 1.972*dbpm) - 40 + 6.11 + 20*(winp - 0.5))`
- FC: `min(1, gp*min/1450)^1.5 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40 - 1.39 + 20*(winp - 0.5))`
- PF: `min(1, gp*min/1450)^1.5 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40 - 1.39 + 20*(winp - 0.5))`
- GF: `min(1, gp*min/1450)^1.5 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40 - 10.89 + 20*(winp - 0.5))`
- G: `min(1, gp*min/1450)^1.5 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40 - 2.39 + 20*(winp - 0.5))`
- SG: `min(1, gp*min/1450)^1.5 * ((33.78 + 0.107*pm100 + 0.907*pts*90/max(min, 1) + 0.764*ast*90/max(min, 1) + 5.325*stl*90/max(min, 1) + 2.683*blk*90/max(min, 1) + 1.434*drb*90/max(min, 1) + 1.835*orb*90/max(min, 1) - 2.318*tov*90/max(min, 1)) - 40 + 2.11 + 20*(winp - 0.5))`
- PG: `min(1, gp*min/1450)^1.5 * ((33.86 + 0.139*pm100 + 0.791*pts*90/max(min, 1) + 0.233*ast*90/max(min, 1) + 6.002*stl*90/max(min, 1) + 2.141*blk*90/max(min, 1) + 3.851*drb*90/max(min, 1) + 1.506*orb*90/max(min, 1) - 3.239*tov*90/max(min, 1) + 0.312*obpm) - 40 + 0.61 + 20*(winp - 0.5))`
- SF: `min(1, gp*min/1450)^1.5 * ((28.77 + 0.131*pm100 + 0.870*pts*90/max(min, 1) + 0.597*ast*90/max(min, 1) + 5.006*stl*90/max(min, 1) + 3.469*blk*90/max(min, 1) + 3.146*drb*90/max(min, 1) + 2.278*orb*90/max(min, 1) - 2.257*tov*90/max(min, 1) + 0.057*tsp) - 40 + 1.11 + 20*(winp - 0.5))`
- F: `min(1, gp*min/1450)^1.5 * ((28.84 + 0.126*pm100 + 0.871*pts*90/max(min, 1) + 1.982*ast*90/max(min, 1) + 4.718*stl*90/max(min, 1) + 1.782*blk*90/max(min, 1) + 1.550*drb*90/max(min, 1) + 2.555*orb*90/max(min, 1) - 1.560*tov*90/max(min, 1)) - 40 + 6.11 + 20*(winp - 0.5))`

## Golden Boot (Golden Boot)

El goleador: los puntos del motor de toda la temporada (en fútbol, los goles). Sin el plus por la eficacia de antes: con él, en la historia, el Botín no era siempre del que más goles hizo.

`pts*gp`

## Playmaker of the Year (Playmaker Award)

El asistidor: las asistencias de toda la temporada. Sin el plus ni el descuento de antes (con ellos, en la historia, 8 de los 68 Playmaker no eran del que más pases dio).

`ast*gp`

## Golden Glove (Golden Glove)

El mejor arquero (solo arqueros): el nivel de arquero (quites, pases, rebotes, pérdidas, la diferencia de gol con él en cancha y su parte de la defensa, dbpm), por la parte de la temporada que jugó (elevada a 1,2) y con el equipo.

- C: `min(1, gp*min/1450)^1.2 * ((32.76 + 0.082*pm100 + 0.189*pts*90/max(min, 1) + 2.603*ast*90/max(min, 1) + 8.313*stl*90/max(min, 1) + 0.091*drb*90/max(min, 1) + 0.902*orb*90/max(min, 1) - 1.773*tov*90/max(min, 1) + 1.972*dbpm) - 40 + 20*(winp - 0.5))`
- FC, PF, GF, G, SG, PG, SF, F: `-1000 + 0*gp` (no participan)

## Defender of the Year (DPOY)

El mejor defensor, sin arqueros (tienen el Guante): el nivel de su puesto, con la ventaja que hace que se reparta como los DPOY del usuario de 1967-2026 sin los arqueros: centrales #2 +3, centrales #6 +3, laterales -1, pivotes -5.

- C, SG, PG, SF, F: `-1000 + 0*gp` (no participan)
- FC: `min(1, gp*min/1450)^1.5 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40 + 3 + 20*(winp - 0.5))`
- PF: `min(1, gp*min/1450)^1.5 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40 + 3 + 20*(winp - 0.5))`
- GF: `min(1, gp*min/1450)^1.5 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40 - 1 + 20*(winp - 0.5))`
- G: `min(1, gp*min/1450)^1.5 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40 - 5 + 20*(winp - 0.5))`

## Breakthrough of the Year (ROY)

La revelación (solo novatos; cuenta como ROY): el nivel de su puesto, con 1000' para sumar completo y el equipo a la mitad (el novato no elige dónde juega); ventaja como los ROY del usuario: extremos +4,67, delanteros +4,67, enganches +2,67, laterales +0,67, mediocentros +0,67, pivotes -0,33, centrales #2 -1,83, centrales #6 -1,83, arqueros -9,33.

Condiciones: solo novatos; cuenta como ROY para el juego.

- C: `min(1, gp*min/1000)^1.5 * ((32.76 + 0.082*pm100 + 0.189*pts*90/max(min, 1) + 2.603*ast*90/max(min, 1) + 8.313*stl*90/max(min, 1) + 0.091*drb*90/max(min, 1) + 0.902*orb*90/max(min, 1) - 1.773*tov*90/max(min, 1) + 1.972*dbpm) - 40 - 9.33 + 10*(winp - 0.5))`
- FC: `min(1, gp*min/1000)^1.5 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40 - 1.83 + 10*(winp - 0.5))`
- PF: `min(1, gp*min/1000)^1.5 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40 - 1.83 + 10*(winp - 0.5))`
- GF: `min(1, gp*min/1000)^1.5 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40 + 0.67 + 10*(winp - 0.5))`
- G: `min(1, gp*min/1000)^1.5 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40 - 0.33 + 10*(winp - 0.5))`
- SG: `min(1, gp*min/1000)^1.5 * ((33.78 + 0.107*pm100 + 0.907*pts*90/max(min, 1) + 0.764*ast*90/max(min, 1) + 5.325*stl*90/max(min, 1) + 2.683*blk*90/max(min, 1) + 1.434*drb*90/max(min, 1) + 1.835*orb*90/max(min, 1) - 2.318*tov*90/max(min, 1)) - 40 + 0.67 + 10*(winp - 0.5))`
- PG: `min(1, gp*min/1000)^1.5 * ((33.86 + 0.139*pm100 + 0.791*pts*90/max(min, 1) + 0.233*ast*90/max(min, 1) + 6.002*stl*90/max(min, 1) + 2.141*blk*90/max(min, 1) + 3.851*drb*90/max(min, 1) + 1.506*orb*90/max(min, 1) - 3.239*tov*90/max(min, 1) + 0.312*obpm) - 40 + 2.67 + 10*(winp - 0.5))`
- SF: `min(1, gp*min/1000)^1.5 * ((28.77 + 0.131*pm100 + 0.870*pts*90/max(min, 1) + 0.597*ast*90/max(min, 1) + 5.006*stl*90/max(min, 1) + 3.469*blk*90/max(min, 1) + 3.146*drb*90/max(min, 1) + 2.278*orb*90/max(min, 1) - 2.257*tov*90/max(min, 1) + 0.057*tsp) - 40 + 4.67 + 10*(winp - 0.5))`
- F: `min(1, gp*min/1000)^1.5 * ((28.84 + 0.126*pm100 + 0.871*pts*90/max(min, 1) + 1.982*ast*90/max(min, 1) + 4.718*stl*90/max(min, 1) + 1.782*blk*90/max(min, 1) + 1.550*drb*90/max(min, 1) + 2.555*orb*90/max(min, 1) - 1.560*tov*90/max(min, 1)) - 40 + 4.67 + 10*(winp - 0.5))`

## Super Sub of the Year (SUB)

El mejor suplente (titular en menos de la mitad de sus partidos): el nivel de su puesto, con 15 partidos y 670' para sumar completo (los 20 y 900' de 43 partidos, llevados a 32) y el equipo a la mitad. Sin arqueros. Ventaja como los SUB del usuario: mediocentros +2,31, delanteros +2,31, extremos +0,81, enganches +0,31, laterales -0,69, pivotes -0,69, centrales #2 -2,19, centrales #6 -2,19.

Condiciones: solo suplentes.

- C: `-1000 + 0*gp` (no participan)
- FC: `min(1, gp/15) * min(1, gp*min/670)^1.2 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40 - 2.19 + 10*(winp - 0.5))`
- PF: `min(1, gp/15) * min(1, gp*min/670)^1.2 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40 - 2.19 + 10*(winp - 0.5))`
- GF: `min(1, gp/15) * min(1, gp*min/670)^1.2 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40 - 0.69 + 10*(winp - 0.5))`
- G: `min(1, gp/15) * min(1, gp*min/670)^1.2 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40 - 0.69 + 10*(winp - 0.5))`
- SG: `min(1, gp/15) * min(1, gp*min/670)^1.2 * ((33.78 + 0.107*pm100 + 0.907*pts*90/max(min, 1) + 0.764*ast*90/max(min, 1) + 5.325*stl*90/max(min, 1) + 2.683*blk*90/max(min, 1) + 1.434*drb*90/max(min, 1) + 1.835*orb*90/max(min, 1) - 2.318*tov*90/max(min, 1)) - 40 + 2.31 + 10*(winp - 0.5))`
- PG: `min(1, gp/15) * min(1, gp*min/670)^1.2 * ((33.86 + 0.139*pm100 + 0.791*pts*90/max(min, 1) + 0.233*ast*90/max(min, 1) + 6.002*stl*90/max(min, 1) + 2.141*blk*90/max(min, 1) + 3.851*drb*90/max(min, 1) + 1.506*orb*90/max(min, 1) - 3.239*tov*90/max(min, 1) + 0.312*obpm) - 40 + 0.31 + 10*(winp - 0.5))`
- SF: `min(1, gp/15) * min(1, gp*min/670)^1.2 * ((28.77 + 0.131*pm100 + 0.870*pts*90/max(min, 1) + 0.597*ast*90/max(min, 1) + 5.006*stl*90/max(min, 1) + 3.469*blk*90/max(min, 1) + 3.146*drb*90/max(min, 1) + 2.278*orb*90/max(min, 1) - 2.257*tov*90/max(min, 1) + 0.057*tsp) - 40 + 0.81 + 10*(winp - 0.5))`
- F: `min(1, gp/15) * min(1, gp*min/670)^1.2 * ((28.84 + 0.126*pm100 + 0.871*pts*90/max(min, 1) + 1.982*ast*90/max(min, 1) + 4.718*stl*90/max(min, 1) + 1.782*blk*90/max(min, 1) + 1.550*drb*90/max(min, 1) + 2.555*orb*90/max(min, 1) - 1.560*tov*90/max(min, 1)) - 40 + 2.31 + 10*(winp - 0.5))`

## Most Improved Player (MIP)

El que más mejoró: la cuenta del juego (2 × el nivel de hoy − el del año anterior − el de su mejor año), con el nivel de su puesto y sin el equipo; los minutos solo cuentan hasta 600' (raíz cuadrada), así pasar de suplente a titular no es "progreso".

Condiciones: mejora contra el año anterior.

- C: `min(1, gp*min/445)^0.5 * ((32.76 + 0.082*pm100 + 0.189*pts*90/max(min, 1) + 2.603*ast*90/max(min, 1) + 8.313*stl*90/max(min, 1) + 0.091*drb*90/max(min, 1) + 0.902*orb*90/max(min, 1) - 1.773*tov*90/max(min, 1) + 1.972*dbpm) - 40)`
- FC: `min(1, gp*min/445)^0.5 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40)`
- PF: `min(1, gp*min/445)^0.5 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40)`
- GF: `min(1, gp*min/445)^0.5 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40)`
- G: `min(1, gp*min/445)^0.5 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40)`
- SG: `min(1, gp*min/445)^0.5 * ((33.78 + 0.107*pm100 + 0.907*pts*90/max(min, 1) + 0.764*ast*90/max(min, 1) + 5.325*stl*90/max(min, 1) + 2.683*blk*90/max(min, 1) + 1.434*drb*90/max(min, 1) + 1.835*orb*90/max(min, 1) - 2.318*tov*90/max(min, 1)) - 40)`
- PG: `min(1, gp*min/445)^0.5 * ((33.86 + 0.139*pm100 + 0.791*pts*90/max(min, 1) + 0.233*ast*90/max(min, 1) + 6.002*stl*90/max(min, 1) + 2.141*blk*90/max(min, 1) + 3.851*drb*90/max(min, 1) + 1.506*orb*90/max(min, 1) - 3.239*tov*90/max(min, 1) + 0.312*obpm) - 40)`
- SF: `min(1, gp*min/445)^0.5 * ((28.77 + 0.131*pm100 + 0.870*pts*90/max(min, 1) + 0.597*ast*90/max(min, 1) + 5.006*stl*90/max(min, 1) + 3.469*blk*90/max(min, 1) + 3.146*drb*90/max(min, 1) + 2.278*orb*90/max(min, 1) - 2.257*tov*90/max(min, 1) + 0.057*tsp) - 40)`
- F: `min(1, gp*min/445)^0.5 * ((28.84 + 0.126*pm100 + 0.871*pts*90/max(min, 1) + 1.982*ast*90/max(min, 1) + 4.718*stl*90/max(min, 1) + 1.782*blk*90/max(min, 1) + 1.550*drb*90/max(min, 1) + 2.555*orb*90/max(min, 1) - 1.560*tov*90/max(min, 1)) - 40)`

## Striker of the Year (STR)

El mejor delantero centro: el nivel de nueve, por la parte de la temporada que jugó y con el equipo.

- C, FC, PF, GF, G, SG, PG, SF: `-1000 + 0*gp` (no participan)
- F: `min(1, gp*min/1450)^1.5 * ((28.84 + 0.126*pm100 + 0.871*pts*90/max(min, 1) + 1.982*ast*90/max(min, 1) + 4.718*stl*90/max(min, 1) + 1.782*blk*90/max(min, 1) + 1.550*drb*90/max(min, 1) + 2.555*orb*90/max(min, 1) - 1.560*tov*90/max(min, 1)) - 40 + 20*(winp - 0.5))`

## Winger of the Year (WNG)

El mejor extremo: el nivel de extremo, por la parte de la temporada que jugó y con el equipo.

- C, FC, PF, GF, G, SG, PG, F: `-1000 + 0*gp` (no participan)
- SF: `min(1, gp*min/1450)^1.5 * ((28.77 + 0.131*pm100 + 0.870*pts*90/max(min, 1) + 0.597*ast*90/max(min, 1) + 5.006*stl*90/max(min, 1) + 3.469*blk*90/max(min, 1) + 3.146*drb*90/max(min, 1) + 2.278*orb*90/max(min, 1) - 2.257*tov*90/max(min, 1) + 0.057*tsp) - 40 + 20*(winp - 0.5))`

## Number 10 of the Year (N10)

El mejor mediapunta (el diez): el nivel de enganche, por la parte de la temporada que jugó y con el equipo.

- C, FC, PF, GF, G, SG, SF, F: `-1000 + 0*gp` (no participan)
- PG: `min(1, gp*min/1450)^1.5 * ((33.86 + 0.139*pm100 + 0.791*pts*90/max(min, 1) + 0.233*ast*90/max(min, 1) + 6.002*stl*90/max(min, 1) + 2.141*blk*90/max(min, 1) + 3.851*drb*90/max(min, 1) + 1.506*orb*90/max(min, 1) - 3.239*tov*90/max(min, 1) + 0.312*obpm) - 40 + 20*(winp - 0.5))`

## Midfielder of the Year (MID)

El mejor del medio: pivotes y mediocentros, mitad y mitad como los del usuario (mediocentros +2,5, pivotes -2,5).

- C, FC, PF, GF, PG, SF, F: `-1000 + 0*gp` (no participan)
- G: `min(1, gp*min/1450)^1.5 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40 - 2.5 + 20*(winp - 0.5))`
- SG: `min(1, gp*min/1450)^1.5 * ((33.78 + 0.107*pm100 + 0.907*pts*90/max(min, 1) + 0.764*ast*90/max(min, 1) + 5.325*stl*90/max(min, 1) + 2.683*blk*90/max(min, 1) + 1.434*drb*90/max(min, 1) + 1.835*orb*90/max(min, 1) - 2.318*tov*90/max(min, 1)) - 40 + 2.5 + 20*(winp - 0.5))`

## Full-Back of the Year (FB)

El mejor lateral: el nivel de lateral, por la parte de la temporada que jugó y con el equipo.

- C, FC, PF, G, SG, PG, SF, F: `-1000 + 0*gp` (no participan)
- GF: `min(1, gp*min/1450)^1.5 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40 + 20*(winp - 0.5))`

## Center-Back of the Year (CB)

El mejor central (#2 y #6), sin ventaja entre ellos.

- C, GF, G, SG, PG, SF, F: `-1000 + 0*gp` (no participan)
- FC: `min(1, gp*min/1450)^1.5 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40 + 20*(winp - 0.5))`
- PF: `min(1, gp*min/1450)^1.5 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40 + 20*(winp - 0.5))`

## Finals MVP (FMVP)

La figura de la final: el nivel de su puesto con los números de la serie (la diferencia de gol por partido en lugar de cada 100 posesiones), 45' por partido para sumar completo; × 1,5 el que ganó y × 0,5 el que perdió.

Condiciones: la final.

- C: `min(1, min/45) * ((32.69 + 0.224*pm*90/max(min, 1) + 0.071*pts*90/max(min, 1) + 3.330*ast*90/max(min, 1) + 9.911*stl*90/max(min, 1) + 1.018*blk*90/max(min, 1) + 0.143*drb*90/max(min, 1) + 0.475*orb*90/max(min, 1) - 2.087*tov*90/max(min, 1)) - 40) * (0.5 + won)`
- FC: `min(1, min/45) * ((29.39 + 0.223*pm*90/max(min, 1) + 1.608*pts*90/max(min, 1) + 1.491*ast*90/max(min, 1) + 6.956*stl*90/max(min, 1) + 0.732*blk*90/max(min, 1) + 0.329*drb*90/max(min, 1) + 1.109*orb*90/max(min, 1) - 0.187*tov*90/max(min, 1)) - 40) * (0.5 + won)`
- PF: `min(1, min/45) * ((29.54 + 0.257*pm*90/max(min, 1) + 1.542*pts*90/max(min, 1) + 1.474*ast*90/max(min, 1) + 6.756*stl*90/max(min, 1) + 1.233*blk*90/max(min, 1) + 0.431*drb*90/max(min, 1) + 0.880*orb*90/max(min, 1) - 1.169*tov*90/max(min, 1)) - 40) * (0.5 + won)`
- GF: `min(1, min/45) * ((32.73 + 0.234*pm*90/max(min, 1) + 1.313*pts*90/max(min, 1) + 0.745*ast*90/max(min, 1) + 3.497*stl*90/max(min, 1) + 2.439*blk*90/max(min, 1) + 1.545*drb*90/max(min, 1) + 1.893*orb*90/max(min, 1) - 1.707*tov*90/max(min, 1)) - 40) * (0.5 + won)`
- G: `min(1, min/45) * ((32.91 + 0.276*pm*90/max(min, 1) + 1.209*pts*90/max(min, 1) + 0.584*ast*90/max(min, 1) + 5.935*stl*90/max(min, 1) + 1.109*blk*90/max(min, 1) + 1.750*drb*90/max(min, 1) + 1.024*orb*90/max(min, 1) - 2.268*tov*90/max(min, 1)) - 40) * (0.5 + won)`
- SG: `min(1, min/45) * ((33.48 + 0.216*pm*90/max(min, 1) + 0.930*pts*90/max(min, 1) + 0.758*ast*90/max(min, 1) + 5.480*stl*90/max(min, 1) + 2.684*blk*90/max(min, 1) + 1.449*drb*90/max(min, 1) + 1.788*orb*90/max(min, 1) - 2.357*tov*90/max(min, 1)) - 40) * (0.5 + won)`
- PG: `min(1, min/45) * ((30.96 + 0.277*pm*90/max(min, 1) + 1.039*pts*90/max(min, 1) + 0.383*ast*90/max(min, 1) + 5.634*stl*90/max(min, 1) + 2.476*blk*90/max(min, 1) + 3.810*drb*90/max(min, 1) + 1.603*orb*90/max(min, 1) - 3.592*tov*90/max(min, 1)) - 40) * (0.5 + won)`
- SF: `min(1, min/45) * ((31.15 + 0.272*pm*90/max(min, 1) + 0.971*pts*90/max(min, 1) + 0.543*ast*90/max(min, 1) + 4.703*stl*90/max(min, 1) + 3.537*blk*90/max(min, 1) + 3.124*drb*90/max(min, 1) + 2.204*orb*90/max(min, 1) - 2.448*tov*90/max(min, 1)) - 40) * (0.5 + won)`
- F: `min(1, min/45) * ((27.56 + 0.247*pm*90/max(min, 1) + 1.032*pts*90/max(min, 1) + 1.919*ast*90/max(min, 1) + 4.436*stl*90/max(min, 1) + 1.964*blk*90/max(min, 1) + 1.406*drb*90/max(min, 1) + 2.558*orb*90/max(min, 1) - 1.993*tov*90/max(min, 1)) - 40) * (0.5 + won)`

## All-Defense (TOTS-D)

Los 5 mejores de la defensa: el nivel de su puesto, con la ventaja que da en promedio 3 centrales y 2 laterales, como la regla del usuario desde 1962 (en un equipo de 5 no se pueden fijar puestos): laterales +0,67, centrales #2 -0,33, centrales #6 -0,33.

Condiciones: equipo de 5.

- C, G, SG, PG, SF, F: `-1000 + 0*gp` (no participan)
- FC: `min(1, gp*min/1450)^1.5 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40 - 0.33 + 20*(winp - 0.5))`
- PF: `min(1, gp*min/1450)^1.5 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40 - 0.33 + 20*(winp - 0.5))`
- GF: `min(1, gp*min/1450)^1.5 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40 + 0.67 + 20*(winp - 0.5))`

## All-Midfield (TOTS-M)

Los 5 mejores del medio: pivotes, mediocentros y enganches, como los del usuario de 1967-2026: mediocentros +1,17, enganches +1,17, pivotes -2,33.

Condiciones: equipo de 5.

- C, FC, PF, GF, SF, F: `-1000 + 0*gp` (no participan)
- G: `min(1, gp*min/1450)^1.5 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40 - 2.33 + 20*(winp - 0.5))`
- SG: `min(1, gp*min/1450)^1.5 * ((33.78 + 0.107*pm100 + 0.907*pts*90/max(min, 1) + 0.764*ast*90/max(min, 1) + 5.325*stl*90/max(min, 1) + 2.683*blk*90/max(min, 1) + 1.434*drb*90/max(min, 1) + 1.835*orb*90/max(min, 1) - 2.318*tov*90/max(min, 1)) - 40 + 1.17 + 20*(winp - 0.5))`
- PG: `min(1, gp*min/1450)^1.5 * ((33.86 + 0.139*pm100 + 0.791*pts*90/max(min, 1) + 0.233*ast*90/max(min, 1) + 6.002*stl*90/max(min, 1) + 2.141*blk*90/max(min, 1) + 3.851*drb*90/max(min, 1) + 1.506*orb*90/max(min, 1) - 3.239*tov*90/max(min, 1) + 0.312*obpm) - 40 + 1.17 + 20*(winp - 0.5))`

## All-Attack (TOTS-A)

Los 5 mejores del ataque: extremos y delanteros, mitad y mitad como los del usuario: delanteros +0,5, extremos -0,5.

Condiciones: equipo de 5.

- C, FC, PF, GF, G, SG, PG: `-1000 + 0*gp` (no participan)
- SF: `min(1, gp*min/1450)^1.5 * ((28.77 + 0.131*pm100 + 0.870*pts*90/max(min, 1) + 0.597*ast*90/max(min, 1) + 5.006*stl*90/max(min, 1) + 3.469*blk*90/max(min, 1) + 3.146*drb*90/max(min, 1) + 2.278*orb*90/max(min, 1) - 2.257*tov*90/max(min, 1) + 0.057*tsp) - 40 - 0.5 + 20*(winp - 0.5))`
- F: `min(1, gp*min/1450)^1.5 * ((28.84 + 0.126*pm100 + 0.871*pts*90/max(min, 1) + 1.982*ast*90/max(min, 1) + 4.718*stl*90/max(min, 1) + 1.782*blk*90/max(min, 1) + 1.550*drb*90/max(min, 1) + 2.555*orb*90/max(min, 1) - 1.560*tov*90/max(min, 1)) - 40 + 0.5 + 20*(winp - 0.5))`

## All-Rookie (All-Rookie)

Los 5 mejores novatos, con la fórmula de la revelación y la ventaja de los All-Rookie del usuario: delanteros +2,44, extremos +1,44, arqueros +0,94, mediocentros +0,94, laterales +0,44, enganches +0,44, centrales #2 -1,56, centrales #6 -1,56, pivotes -3,56.

Condiciones: equipo de 5; solo novatos.

- C: `min(1, gp*min/1000)^1.5 * ((32.76 + 0.082*pm100 + 0.189*pts*90/max(min, 1) + 2.603*ast*90/max(min, 1) + 8.313*stl*90/max(min, 1) + 0.091*drb*90/max(min, 1) + 0.902*orb*90/max(min, 1) - 1.773*tov*90/max(min, 1) + 1.972*dbpm) - 40 + 0.94 + 10*(winp - 0.5))`
- FC: `min(1, gp*min/1000)^1.5 * ((29.64 + 0.111*pm100 + 1.528*pts*90/max(min, 1) + 1.527*ast*90/max(min, 1) + 7.005*stl*90/max(min, 1) + 0.740*blk*90/max(min, 1) + 0.319*drb*90/max(min, 1) + 1.139*orb*90/max(min, 1) - 0.092*tov*90/max(min, 1)) - 40 - 1.56 + 10*(winp - 0.5))`
- PF: `min(1, gp*min/1000)^1.5 * ((29.91 + 0.128*pm100 + 1.446*pts*90/max(min, 1) + 1.490*ast*90/max(min, 1) + 6.802*stl*90/max(min, 1) + 1.245*blk*90/max(min, 1) + 0.420*drb*90/max(min, 1) + 0.921*orb*90/max(min, 1) - 1.067*tov*90/max(min, 1)) - 40 - 1.56 + 10*(winp - 0.5))`
- GF: `min(1, gp*min/1000)^1.5 * ((33.12 + 0.117*pm100 + 1.290*pts*90/max(min, 1) + 0.776*ast*90/max(min, 1) + 3.346*stl*90/max(min, 1) + 2.466*blk*90/max(min, 1) + 1.470*drb*90/max(min, 1) + 2.022*orb*90/max(min, 1) - 1.682*tov*90/max(min, 1)) - 40 + 0.44 + 10*(winp - 0.5))`
- G: `min(1, gp*min/1000)^1.5 * ((33.54 + 0.137*pm100 + 1.189*pts*90/max(min, 1) + 0.606*ast*90/max(min, 1) + 5.583*stl*90/max(min, 1) + 1.093*blk*90/max(min, 1) + 1.683*drb*90/max(min, 1) + 1.148*orb*90/max(min, 1) - 2.275*tov*90/max(min, 1)) - 40 - 3.56 + 10*(winp - 0.5))`
- SG: `min(1, gp*min/1000)^1.5 * ((33.78 + 0.107*pm100 + 0.907*pts*90/max(min, 1) + 0.764*ast*90/max(min, 1) + 5.325*stl*90/max(min, 1) + 2.683*blk*90/max(min, 1) + 1.434*drb*90/max(min, 1) + 1.835*orb*90/max(min, 1) - 2.318*tov*90/max(min, 1)) - 40 + 0.94 + 10*(winp - 0.5))`
- PG: `min(1, gp*min/1000)^1.5 * ((33.86 + 0.139*pm100 + 0.791*pts*90/max(min, 1) + 0.233*ast*90/max(min, 1) + 6.002*stl*90/max(min, 1) + 2.141*blk*90/max(min, 1) + 3.851*drb*90/max(min, 1) + 1.506*orb*90/max(min, 1) - 3.239*tov*90/max(min, 1) + 0.312*obpm) - 40 + 0.44 + 10*(winp - 0.5))`
- SF: `min(1, gp*min/1000)^1.5 * ((28.77 + 0.131*pm100 + 0.870*pts*90/max(min, 1) + 0.597*ast*90/max(min, 1) + 5.006*stl*90/max(min, 1) + 3.469*blk*90/max(min, 1) + 3.146*drb*90/max(min, 1) + 2.278*orb*90/max(min, 1) - 2.257*tov*90/max(min, 1) + 0.057*tsp) - 40 + 1.44 + 10*(winp - 0.5))`
- F: `min(1, gp*min/1000)^1.5 * ((28.84 + 0.126*pm100 + 0.871*pts*90/max(min, 1) + 1.982*ast*90/max(min, 1) + 4.718*stl*90/max(min, 1) + 1.782*blk*90/max(min, 1) + 1.550*drb*90/max(min, 1) + 2.555*orb*90/max(min, 1) - 1.560*tov*90/max(min, 1)) - 40 + 2.44 + 10*(winp - 0.5))`

## Comprobación de la gala nueva (30/12/2026 (4))

Con la cuenta del juego (la de `premios-calibracion/formulas-desde-cero/gala.py`, que con la gala de antes da los mismos ganadores que dio el juego en los 968 premios-año de las dos ligas simuladas del usuario):

| En las ligas simuladas: el ganador es el de más OVR de los que jugaron la mitad / está entre los 3 / entre los 10 | Gala de antes | Gala nueva |
|---|---|---|
| MVP | 37 % / 56 % / 81 % | 61 % / 74 % / 85 % |
| DPOY | 35 / 52 / 76 | 46 / 72 / 96 |
| CB | 28 / 63 / 83 | 41 / 80 / 93 |
| N10 | 52 / 74 / 98 | 63 / 85 / 98 |
| WNG | 43 / 72 / 96 | 50 / 81 / 98 |
| STR | 41 / 80 / 96 | 44 / 80 / 96 |
| FB | 63 / 74 / 96 | 57 / 80 / 96 |
| MID | 50 / 67 / 91 | 41 / 76 / 96 |
| Guante | 31 / 56 / 93 | 26 / 56 / 81 |
| ROY | 30 / 65 / 93 | 31 / 48 / 80 |

El MVP de un club de los tres primeros: 38 % antes, 61 % ahora (en la historia del usuario, el 82 %).

| En la historia del usuario (1931-1998): premios-año en que la fórmula da el mismo ganador que el usuario (`premios-formula.ts`) | Gala de antes | Gala nueva |
|---|---|---|
| MVP | 21 de 68 | 26 |
| DPOY | 4 | 11 |
| Guante | 14 | 34 |
| Botín de Oro | 52 | 56 |
| Playmaker | 60 | 68 |
| ROY | 33 | 36 |
| SUB | 31 | 30 |
| MIP | 19 | 18 |
| STR | 37 | 43 |
| WNG | 31 | 39 |
| N10 | 43 | 48 |
| MID | 15 | 26 |
| FB | 7 de 37 | 8 |
| CB | 10 | 18 |
| Todos los individuales | 377 de 920 | 461 |
| Equipos ideales (lugares) | 562 de 1360 | 635 |

Detalle, dudas y lo que queda abierto: `data/argentina/premios/formulas-desde-cero-2026-12-30.md`.

## Comprobación con la liga del usuario (2026 y 2027 simuladas en la v2.24.5)

Las cuentas de `tools/argentina/premios-calibracion/` dan los mismos 5 primeros que el juego en cada premio. Con las fórmulas de la v2.24.6/v2.24.7, esos dos años habrían dado (sin los de playoffs, que dependen de cada serie):

| Premio | 2026 | 2027 |
|---|---|---|
| Ballon d'Or | SF Ángel Di María (ROS) | PG Thiago Almada (RIV) |
| Player of the Year | Metro: G Leandro Paredes (BOC); Fed: SF Ángel Di María (ROS) | Metro: PG Thiago Almada (RIV); Fed: F Nicolás Fernández (BEL) |
| Golden Boot | F Cristian Tarragona (UNI) | F Mateo Retegui (TIG) |
| Playmaker of the Year | PG Nacho Fernández (GIM) | PG Nacho Fernández (GIM) |
| Golden Glove | C Santiago Beltrán (RIV) | C Santiago Beltrán (RIV) |
| Defender of the Year | FC Sheyko Studer (INR) | PF Tomás Palacios (EST) |
| Breakthrough of the Year | PG Tomás Porra (BAR) | FC Mateo Martínez (CCO) |
| Super Sub of the Year | PG Óscar Romero (HUR) | PG Baltasar Rodríguez (EST) |
| Most Improved Player | — (primera temporada) | F Nicolás Fernández (BEL) |
| Striker of the Year | F Álex Arce (INR) | F Nicolás Fernández (BEL) |
| Winger of the Year | SF Ángel Di María (ROS) | SF Jáminton Campaz (ROS) |
| Number 10 of the Year | PG Thiago Almada (RIV) | PG Thiago Almada (RIV) |
| Midfielder of the Year | G Leandro Paredes (BOC) | G Nicolás Barros Schelotto (GIM) |
| Full-Back of the Year | GF Alexis Steimbach (GIM) | GF Marcos Acuña (RIV) |
| Center-Back of the Year | FC Sheyko Studer (INR) | PF Tomás Palacios (EST) |
| Team of the Season: Defense | GF Alexis Steimbach (GIM), FC Sheyko Studer (INR), PF Tomás Palacios (EST), GF Gonzalo Montiel (RIV), GF Elías Gómez (VEL) | PF Tomás Palacios (EST), FC Sheyko Studer (INR), GF Marcos Acuña (RIV), FC Germán Conti (GIM), GF Emanuel Coronel (ROS) |
| Team of the Season: Midfield | G Leandro Paredes (BOC), PG Thiago Almada (RIV), SG Lucas Robertone (VEL), SG José Florentín (INR), G Franco Ibarra (ROS) | G Nicolás Barros Schelotto (GIM), G Leandro Paredes (BOC), PG Thiago Almada (RIV), G Franco Ibarra (ROS), PG Alex Luna (INS) |
| Team of the Season: Attack | SF Ángel Di María (ROS), F Álex Arce (INR), SF Tiago Palacios (EST), SF Santiago Montiel (IND), F Jordy Caicedo (HUR) | F Nicolás Fernández (BEL), SF Jáminton Campaz (ROS), F Mateo Retegui (TIG), SF Ángel Di María (ROS), SF Tiago Palacios (EST) |
| Rookie Team of the Season | PG Tomás Porra (BAR), FC Mateo Mendía (PLA), PG Tomás Aranda (BOC), FC Thiago Silvero (VEL), PG Facundo Gulli (SLO) | FC Mateo Martínez (CCO), C Ayrton Martínez (SAR), PG Lautaro Ortiz (DYJ), F Alan Alcaraz (ALD), PF Santino Gianini (RIE) |
