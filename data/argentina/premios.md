# Premios de la liga (gala; pesos por puesto del 29/12/2026)

Generado desde `tools/argentina/premios.ts` (con 32 partidos por temporada, desde la v3.7.4). Las estadísticas son del motor (básquet por dentro) y por partido; "gp" = partidos, "min" = minutos por partido, "winp" = % de victorias del equipo, "seasonFraction" = parte de la temporada que jugó. Ninguna fórmula usa las WS (ver `analisis-premios.md`).

Peso de ataque y defensa por puesto: F 0.85/0.15, SF 0.75/0.25, PG 0.7/0.3, SG 0.5/0.5, G 0.35/0.65, GF 0.35/0.65, FC 0.2/0.8, PF 0.2/0.8, C 0.1/0.9. Peso del puesto en el Ballon d'Or (desde el 29/12/2026, calibrado con las dos ligas simuladas del usuario para que cada premio se reparta por puesto como los suyos de 1967-2026: `premios-calibracion/sim-calibrar-puestos.ts`): C 0.92, FC 1.05, PF 1.05, GF 0.78, G 0.92, SG 0.99, PG 0.71, SF 0.77, F 0.95.

## Ballon d'Or (BDO)

El mejor jugador de la temporada (cuenta como MVP para el juego). Rendimiento según el puesto, cuánto jugó y cuánto ganó su equipo. Desde el 29/12/2026, el peso de cada puesto hace que se reparta como los Balones de Oro del usuario de 1967-2026 (centrales 1,05, mediocentros 0,99, nueves 0,95, arqueros y pivotes 0,92, laterales 0,78, extremos 0,77, enganches 0,71): en el motor, los enganches, los extremos y los nueves sacan mucho más que el resto (en las ligas simuladas ganaban todos los años).

Condiciones: cuenta como MVP para el juego.

- F: `0.95 * min(1, gp*min/2010)^1.5 * (0.85*(per/15 + (obpm + 3)/3) + 0.15*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SF: `0.77 * min(1, gp*min/2010)^1.5 * (0.75*(per/15 + (obpm + 3)/3) + 0.25*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- PG: `0.71 * min(1, gp*min/2010)^1.5 * (0.7*(per/15 + (obpm + 3)/3) + 0.3*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SG: `0.99 * min(1, gp*min/2010)^1.5 * (0.5*(per/15 + (obpm + 3)/3) + 0.5*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- G: `0.92 * min(1, gp*min/2010)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- GF: `0.78 * min(1, gp*min/2010)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- FC, PF: `1.05 * min(1, gp*min/2010)^1.5 * (0.2*(per/15 + (obpm + 3)/3) + 0.8*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- C: `0.92 * min(1, gp*min/2010)^1.5 * (0.1*(per/15 + (obpm + 3)/3) + 0.9*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## Player of the Year (ZPOY)

El mejor de cada zona, con la fórmula del Ballon d'Or: dos ganadores. El juego le antepone la zona: "Metropolitano Player of the Year" y "Federal Player of the Year".

- F: `0.95 * min(1, gp*min/2010)^1.5 * (0.85*(per/15 + (obpm + 3)/3) + 0.15*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SF: `0.77 * min(1, gp*min/2010)^1.5 * (0.75*(per/15 + (obpm + 3)/3) + 0.25*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- PG: `0.71 * min(1, gp*min/2010)^1.5 * (0.7*(per/15 + (obpm + 3)/3) + 0.3*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SG: `0.99 * min(1, gp*min/2010)^1.5 * (0.5*(per/15 + (obpm + 3)/3) + 0.5*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- G: `0.92 * min(1, gp*min/2010)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- GF: `0.78 * min(1, gp*min/2010)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- FC, PF: `1.05 * min(1, gp*min/2010)^1.5 * (0.2*(per/15 + (obpm + 3)/3) + 0.8*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- C: `0.92 * min(1, gp*min/2010)^1.5 * (0.1*(per/15 + (obpm + 3)/3) + 0.9*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## Golden Boot (Golden Boot)

El goleador: los puntos del motor en toda la temporada, con un plus por la eficacia.

`pts*gp*(0.85 + 0.3*tsp/100)`

## Playmaker of the Year (Playmaker Award)

undefined

`ast*gp*(1 + astp/100) - 0.25*tov*gp`

## Golden Glove (Golden Glove)

El mejor arquero (solo arqueros): defensa, atajadas (tapones), rebotes y robos, minutos y victorias.

- F, SF, PG, SG, G, GF, FC, PF: `-1000 + 0*gp` (no participan)
- C: `min(1, gp*min/2010)^1.2 * ((dbpm + 3) + 0.3*blk + 0.08*drb + 0.1*stl) * (0.7 + 0.6*winp)`

## Defender of the Year (DPOY)

El mejor defensor, sin arqueros (tienen el Guante): centrales, laterales (−5%) y pivotes (−11%), por defensa, titularidad y victorias. Desde el 29/12/2026, como los DPOY del usuario de 1967-2026 sin los arqueros (en las ligas simuladas, los laterales ganaban uno de cada tres).

- F, SF, PG, SG, C: `-1000 + 0*gp` (no participan)
- G: `0.9 * min(1, gp*min/2010)^1.5 * (2*(dbpm + 3)/3 + 0.15*gs/max(gp, 1)) * (0.75 + 0.5*winp) + 0.25*seasonFraction*winp`
- GF: `0.96 * min(1, gp*min/2010)^1.5 * (2*(dbpm + 3)/3 + 0.15*gs/max(gp, 1)) * (0.75 + 0.5*winp) + 0.25*seasonFraction*winp`
- FC, PF: `1.01 * min(1, gp*min/2010)^1.5 * (2*(dbpm + 3)/3 + 0.15*gs/max(gp, 1)) * (0.75 + 0.5*winp) + 0.25*seasonFraction*winp`

## Breakthrough of the Year (ROY)

La revelación (solo novatos; cuenta como ROY): como el Ballon d'Or, con menos minutos exigidos y, desde el 29/12/2026, los pesos de los ROY del usuario de 1967-2026 (extremos 1,36, mediocentros 1,10, laterales 1,09, nueves 1,03, pivotes 0,91, enganches 0,75, centrales 0,65, arqueros 0,45).

Condiciones: solo novatos; cuenta como ROY para el juego.

- F: `1.03 * min(1, gp*min/1340)^1.5 * (0.85*(per/15 + (obpm + 3)/3) + 0.15*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SF: `1.36 * min(1, gp*min/1340)^1.5 * (0.75*(per/15 + (obpm + 3)/3) + 0.25*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- PG: `0.75 * min(1, gp*min/1340)^1.5 * (0.7*(per/15 + (obpm + 3)/3) + 0.3*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SG: `1.1 * min(1, gp*min/1340)^1.5 * (0.5*(per/15 + (obpm + 3)/3) + 0.5*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- G: `0.91 * min(1, gp*min/1340)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- GF: `1.09 * min(1, gp*min/1340)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- FC, PF: `0.65 * min(1, gp*min/1340)^1.5 * (0.2*(per/15 + (obpm + 3)/3) + 0.8*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- C: `0.45 * min(1, gp*min/1340)^1.5 * (0.1*(per/15 + (obpm + 3)/3) + 0.9*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## Super Sub of the Year (SUB)

El mejor suplente (titular en menos de la mitad de sus partidos): rendimiento, con 15 partidos y 670 minutos para sumar completo (los 20 y 900 de 43 partidos, llevados a 32). Sin arqueros. Desde el 29/12/2026, los enganches con 0,59 (en las ligas simuladas ganaban 8 de cada 10) y los volantes y laterales con más peso, como los SUB del usuario de 1967-2026.

Condiciones: solo suplentes.

- F: `0.98 * min(1, gp/15) * min(1, gp*min/670)^1.2 * (per/15 + (obpm + dbpm + 3)/3) * (0.85 + 0.3*winp)`
- SF: `0.87 * min(1, gp/15) * min(1, gp*min/670)^1.2 * (per/15 + (obpm + dbpm + 3)/3) * (0.85 + 0.3*winp)`
- PG: `0.59 * min(1, gp/15) * min(1, gp*min/670)^1.2 * (per/15 + (obpm + dbpm + 3)/3) * (0.85 + 0.3*winp)`
- SG: `1.1 * min(1, gp/15) * min(1, gp*min/670)^1.2 * (per/15 + (obpm + dbpm + 3)/3) * (0.85 + 0.3*winp)`
- G: `1.14 * min(1, gp/15) * min(1, gp*min/670)^1.2 * (per/15 + (obpm + dbpm + 3)/3) * (0.85 + 0.3*winp)`
- GF: `1.2 * min(1, gp/15) * min(1, gp*min/670)^1.2 * (per/15 + (obpm + dbpm + 3)/3) * (0.85 + 0.3*winp)`
- FC, PF: `0.81 * min(1, gp/15) * min(1, gp*min/670)^1.2 * (per/15 + (obpm + dbpm + 3)/3) * (0.85 + 0.3*winp)`
- C: `-1000 + 0*gp` (no participan)

## Most Improved Player (MIP)

El que más mejoró su nivel contra la temporada anterior (PER y BPM); los minutos solo cuentan hasta 600', así pasar de suplente a titular no es "progreso".

Condiciones: mejora contra el año anterior.

`min(1, gp*min/445)^0.5 * (per/15 + (obpm + dbpm + 3)/3)`

## Striker of the Year (STR)

El mejor delantero centro.

- F: `1 * min(1, gp*min/2010)^1.5 * (0.85*(per/15 + (obpm + 3)/3) + 0.15*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SF, PG, SG, G, GF, FC, PF, C: `-1000 + 0*gp` (no participan)

## Winger of the Year (WNG)

El mejor extremo.

- F, PG, SG, G, GF, FC, PF, C: `-1000 + 0*gp` (no participan)
- SF: `1 * min(1, gp*min/2010)^1.5 * (0.75*(per/15 + (obpm + 3)/3) + 0.25*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## Number 10 of the Year (N10)

El mejor mediapunta (el diez).

- F, SF, SG, G, GF, FC, PF, C: `-1000 + 0*gp` (no participan)
- PG: `1 * min(1, gp*min/2010)^1.5 * (0.7*(per/15 + (obpm + 3)/3) + 0.3*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## Midfielder of the Year (MID)

El mejor del medio: pivotes (−10%) y volantes. Desde el 29/12/2026, mitad y mitad, como los del usuario (en las ligas simuladas, los pivotes ganaban 8 de cada 10).

- F, SF, PG, GF, FC, PF, C: `-1000 + 0*gp` (no participan)
- SG: `1.08 * min(1, gp*min/2010)^1.5 * (0.5*(per/15 + (obpm + 3)/3) + 0.5*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- G: `0.97 * min(1, gp*min/2010)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## Full-Back of the Year (FB)

El mejor lateral.

- F, SF, PG, SG, G, FC, PF, C: `-1000 + 0*gp` (no participan)
- GF: `1 * min(1, gp*min/2010)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## Center-Back of the Year (CB)

El mejor central (#2 y #6).

- F, SF, PG, SG, G, GF, C: `-1000 + 0*gp` (no participan)
- FC, PF: `1 * min(1, gp*min/2010)^1.5 * (0.2*(per/15 + (obpm + 3)/3) + 0.8*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## Liguilla MVP (LMVP)

El mejor de la liguilla: rendimiento, cuántos partidos jugó (llegar lejos suma) y minutos por partido. Arquero y centrales, con menos peso.

Condiciones: solo playoffs.

- F: `1.2 * (min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)`
- SF: `1 * (min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)`
- PG, GF: `0.88 * (min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)`
- SG: `0.96 * (min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)`
- G: `0.92 * (min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)`
- FC, PF: `0.8 * (min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)`
- C: `0.4 * (min(gp, 4)/4)^0.7 * min(1, min/60) * (per/15 + (obpm + dbpm + 3)/3)`

## Finals MVP (FMVP)

La figura de la final: puntaje del partido, robos, tapones y asistencias; vale casi el doble si ganó; 45 minutos para sumar completo. Arquero (−60%) y centrales (−20%), con menos peso: sus rebotes inflan el puntaje.

Condiciones: la final.

- F: `1.2 * (gmsc + 0.4*(stl + blk) + 0.3*ast) * (1 + 0.75*won) * min(1, min/45)`
- SF: `1 * (gmsc + 0.4*(stl + blk) + 0.3*ast) * (1 + 0.75*won) * min(1, min/45)`
- PG, GF: `0.88 * (gmsc + 0.4*(stl + blk) + 0.3*ast) * (1 + 0.75*won) * min(1, min/45)`
- SG: `0.96 * (gmsc + 0.4*(stl + blk) + 0.3*ast) * (1 + 0.75*won) * min(1, min/45)`
- G: `0.92 * (gmsc + 0.4*(stl + blk) + 0.3*ast) * (1 + 0.75*won) * min(1, min/45)`
- FC, PF: `0.8 * (gmsc + 0.4*(stl + blk) + 0.3*ast) * (1 + 0.75*won) * min(1, min/45)`
- C: `0.4 * (gmsc + 0.4*(stl + blk) + 0.3*ast) * (1 + 0.75*won) * min(1, min/45)`

## All-Defense (TOTS-D)

Los 5 mejores de la defensa: centrales y laterales (+13%). Desde el 29/12/2026, en promedio 3 centrales y 2 laterales (la regla del usuario desde 1962; en un equipo de 5 no se pueden fijar puestos): con +50% salían 3,7 laterales por equipo en las ligas simuladas.

Condiciones: equipo de 5.

- F, SF, PG, SG, G, C: `-1000 + 0*gp` (no participan)
- GF: `1.27 * min(1, gp*min/2010)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- FC, PF: `1.12 * min(1, gp*min/2010)^1.5 * (0.2*(per/15 + (obpm + 3)/3) + 0.8*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## All-Midfield (TOTS-M)

Los 5 mejores del medio: pivotes (−7%), volantes y mediapuntas (−33%: en el motor sacan mucho más que un pivote). Desde el 29/12/2026, como los del usuario de 1967-2026: casi dos enganches y medio por equipo (antes, uno).

Condiciones: equipo de 5.

- F, SF, GF, FC, PF, C: `-1000 + 0*gp` (no participan)
- PG: `0.67 * min(1, gp*min/2010)^1.5 * (0.7*(per/15 + (obpm + 3)/3) + 0.3*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SG: `1 * min(1, gp*min/2010)^1.5 * (0.5*(per/15 + (obpm + 3)/3) + 0.5*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- G: `0.93 * min(1, gp*min/2010)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

## All-Attack (TOTS-A)

Los 5 mejores del ataque: extremos y delanteros (+12%): mitad y mitad, como los del usuario.

Condiciones: equipo de 5.

- F: `1.16 * min(1, gp*min/2010)^1.5 * (0.85*(per/15 + (obpm + 3)/3) + 0.15*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SF: `1.04 * min(1, gp*min/2010)^1.5 * (0.75*(per/15 + (obpm + 3)/3) + 0.25*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- PG, SG, G, GF, FC, PF, C: `-1000 + 0*gp` (no participan)

## All-Rookie (All-Rookie)

Los 5 mejores novatos, con la fórmula de la revelación y, desde el 29/12/2026, los pesos de los All-Rookie del usuario de 1967-2026 (con arquero 0,58).

Condiciones: equipo de 5; solo novatos.

- F: `1.01 * min(1, gp*min/1340)^1.5 * (0.85*(per/15 + (obpm + 3)/3) + 0.15*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SF: `1.22 * min(1, gp*min/1340)^1.5 * (0.75*(per/15 + (obpm + 3)/3) + 0.25*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- PG: `0.72 * min(1, gp*min/1340)^1.5 * (0.7*(per/15 + (obpm + 3)/3) + 0.3*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- SG: `1.11 * min(1, gp*min/1340)^1.5 * (0.5*(per/15 + (obpm + 3)/3) + 0.5*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- G: `0.86 * min(1, gp*min/1340)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- GF: `1.1 * min(1, gp*min/1340)^1.5 * (0.35*(per/15 + (obpm + 3)/3) + 0.65*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- FC, PF: `0.7 * min(1, gp*min/1340)^1.5 * (0.2*(per/15 + (obpm + 3)/3) + 0.8*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`
- C: `0.58 * min(1, gp*min/1340)^1.5 * (0.1*(per/15 + (obpm + 3)/3) + 0.9*2*(dbpm + 3)/3) * (0.8 + 0.4*winp) + 0.3*seasonFraction*winp`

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
