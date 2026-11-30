# Revisión de libres: los 5 primeros de la planilla (30/11/2026)

Pedido del usuario: "ver cómo calculas a los cinco jugadores que dejé
preparados en la Revisión de libres 2026". **Solo para mirar: el archivo no
cambia** (v2.32.7). Planilla: https://claude.ai/artifact/FjBhUbTKH3inXnvN22VWCX
(revisión 91 al leerla).

## Lo que cargó el usuario

| Jugador | Situación | Club | Puesto | Nac. | Altura | Valor | PJ | Entró | Min | G | A | Sofascore |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mateo Retegui | Exterior: otra liga | Al-Qadsiah (Arabia Saudita) | Delantero centro | 29/03/1999 | 186 | 30 M€ | 15 | 2 | 1116 | 10 | 2 | 7,32 |
| Nicolás de la Cruz | Exterior: otra liga | Flamengo (Brasil) | Mediocentro | 01/06/1997 | 167 | 7 M€ | 26 | 20 | 681 | 1 | 1 | 6,69 |
| Alan Varela | Exterior: otra liga | Porto (Portugal) | Pivote | 04/07/2001 | 177 | 28 M€ | 13 | 7 | 596 | 0 | 0 | 6,60 |
| Augusto Batalla | Exterior: cinco grandes ligas | Rayo Vallecano (España) | Portero | 30/04/1996 | 186 | 6 M€ | 2 | 0 | 150 | 0 | 0 | 7,00 |
| Esequiel Barco | Exterior: otra liga | Spartak Moscú (Rusia) | Mediocentro ofensivo | 29/03/1999 | 166 | 16 M€ | 12 | 1 | 919 | 2 | 5 | 7,45 |

Notas del usuario:
- Retegui fue capocannoniere en la Serie A, y su pase al Al-Qadsiah fue el más
  caro de la historia del Atalanta. Italia ya no lo convoca.
- De la Cruz fue titular el año pasado en el Flamengo campeón de América. Este
  año fue suplente (Flamengo perdió la semifinal con EST). Es hermano de Carlos
  Sánchez; el lazo ya está en el archivo.
- Varela fue titular el año pasado (45 PJ, 3053') y estuvo en la Selección
  Argentina los últimos tres años, como suplente.
- Batalla fue titular el año pasado (49 PJ) y llegó a la final de la
  Conference League.
- Barco se perdió partidos solo por lesión.

## Cómo se calcula

1. **Situación.** Los de las cinco grandes ligas salen del archivo (regla del
   usuario): Batalla sale y no lleva OVR.
2. **Por partido en las ligas europeas y en la saudí.** Allá la temporada va
   de agosto a mayo, así que van por la mitad de la 2026/27 (dato del
   usuario): los minutos de Retegui, Varela y Barco cuentan doble, como los de
   los que llegaron en julio. Brasil juega el año calendario: los de De la
   Cruz van como están.
3. **El modelo general** (el de las revisiones, con valor de mercado, ajustado
   sobre los 870 de los planteles): da el OVR "esperado" por minutos,
   titularidades, goles y asistencias, Sofascore, valor y edad.
   - Para el equipo se usó un promedio de la liga, porque no sabe cuán fuerte
     es un club de afuera.
   - Los valores de Retegui y Varela (30 y 28 M€) están por encima del más
     alto de la liga (Almada, 20 M€): ahí el modelo estira.
4. **Más allá de los números.** El modelo no sabe:
   - el nivel de la liga donde juegan;
   - el rol del año pasado;
   - la Selección;
   - el talento probado.

   Eso se pesa a mano.
5. **Un par concreto en la escalera de hoy para cada uno.** Arriba de 72 cada
   valor tiene un solo jugador (Paredes 80, Di María 78, Montiel 76, Almada
   74, Correa 73, Arce 72); el 75, el 77 y el 79 están libres.

## Resultado

| Jugador | Hoy (2023) | Modelo | Propuesta | Por qué |
|---|---|---|---|---|
| Mateo Retegui | 67 | 75 | **75** | Goleador probado (capocannoniere en Italia) y el valor más alto (30 M€). Este año hizo 10 goles y 2 asistencias en 1116', con Sofascore 7,32, en una liga de menos nivel. Estaría arriba de Arce (INR, 72; 20 goles), el mejor delantero de la liga. El 75 está libre: queda entre Montiel (76) y Almada (74). |
| Esequiel Barco | 56 | 71 | **72** | Titular cuando estuvo sano (11 de 12), 2 goles y 5 asistencias en 919' y Sofascore 7,45, de los más altos (Paredes 7,74). 16 M€. Arriba de Campaz (ROS, 71; 7,29, 5,5 M€) y de Villa (BOC, 71). Mismo valor que Arce (72), en otro puesto. |
| Alan Varela | 59 | 59 | **69** | El modelo lo baja por los minutos: este semestre rota en el Porto (13 PJ, 6 de titular, Sofascore 6,60). Pero fue titular el año pasado (45 PJ), vale 28 M€ y está en la Selección, aunque como suplente. Como Florentín (INR, 69), debajo de Ibarra (ROS, 70), el mejor pivote después de Paredes. |
| Nicolás de la Cruz | 65 | 55 | **61** | Este año fue suplente en el Flamengo (26 PJ, 20 desde el banco, 681'), pero fue titular del campeón de América el año pasado y vale 7 M€. El modelo solo ve los minutos. Como J. Elías (EST, 61). Pasa de mediapunta a mediocentro. |
| Augusto Batalla | 56 | — | **sale** | Juega en LaLiga (una de las cinco grandes ligas). |

## Lo que cambia además del OVR (al aplicar)

- Puesto: De la Cruz (mediapunta → mediocentro) y Barco (extremo → mediapunta).
- Retegui: nació en 1999 (el archivo dice 2000).
- Alturas de la planilla: Retegui 186, De la Cruz 167, Varela 177, Barco 166.
  El archivo las tiene redondeadas de pulgadas (1 o 2 cm de diferencia).
  `libres.ts` va a tomar la de la planilla cuando se aplique.
