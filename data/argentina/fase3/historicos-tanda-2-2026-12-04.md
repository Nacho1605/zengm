# Tanda 2 de históricos (04/12/2026, v3.4)

Pedido del usuario (04/12): "Sí, carga solo a los que se retiraron hasta
1990." Son las leyendas de la base que dejaron de jugar hasta 1990 y que
están en los anuarios. Fillol (retiro 1990) ya estaba en la tanda 1.

Quedan para más adelante las que siguieron jugando después de 1990
(Bochini, retiro 1991; Maradona, Kempes, Francescoli, Ruggeri, Redondo y
las demás): los anuarios llegan hasta 1989 y quedarían sin sus últimos
años.

## Cómo se calculó

Con el mismo método de la tanda 1 (aceptado el 04/12, "Acepto todo"):

- cada temporada contra los de su línea ese año, a la escala de hoy, más
  su jerarquía (`historicos/jerarquia.json`);
- 1967-1989 con el puesto de la parte 3 y sin la edad;
- sin "montaña rusa" y con el peso de los partidos de la carrera
  (`historicos-suavizado-carrera-2026-12-04.md`).

Lo arma `tools/argentina/historicos-tanda.py ... --tanda 2` →
`historicos/tanda-2.json` → `historicos.ts`.

Como leyendas de la base, conservan su nombre, nacimiento, altura, foto,
premios, Salón de la Fama, draft y College. Lo nuevo: un OVR por temporada,
la carrera de los anuarios (en la escala del motor) y los anillos.

Dos detalles:

- **Puesto:** el de la base (el del archivo del usuario). Las planillas daban
  otro en cuatro casos, guardado en la tanda como "posAnuarios":
  - Pastoriza, lateral (era uno de los "halves" de 1932-1966);
  - Perfumo, central #6;
  - Brindisi, volante;
  - Héctor Scotta, extremo.
- **Retiro de Gatti:** 1988 en la base, pero jugó un partido en 1988/89, y
  las temporadas partidas van con el año en que terminan. Pasa a 1989.

## Resultado

| Jugador | Puesto | OVR de la base | Jer. | Mejor año | PJ (anuarios) | Anillos |
|---|---|---|---|---|---|---|
| Daniel Alberto Passarella | PF | 74 | +8 | **78** (1979, 1980) | 290 | 1975, 1979, 1980 |
| Roberto Perfumo | FC | 69 | +6 | **76** (1975) | 316 | 1966, 1975 |
| Norberto Alonso | PG | 71 | +3 | **75** (1979) | 447 | 1975, 1979, 1980, 1986 |
| Hugo Orlando Gatti | C | 66 | 0 | **74** (1974) | 729 | 1976, 1981 |
| Héctor Yazalde | F | 62 | 0 | **73** (1970) | 233 | — |
| Miguel Ángel Brindisi | G | 68 | +3 | **73** (1981) | 417 | 1973, 1981 |
| Héctor Scotta | F | 62 | 0 | **73** (1974) | 260 | 1972 |
| Juan Ramón Verón | SF | 67 | +3 | **69** (1975) | 292 | 1967 |
| Néstor Scotta | F | 57 | 0 | **67** (1974) | 272 | — |
| José Pastoriza | G | 63 | 0 | **65** (1971) | 236 | 1971 |

En el juego, el OVR de la última temporada queda también en el año del
retiro (Pastoriza 1976, Verón 1981...). Los años afuera no están en los
anuarios: quedan sin fila, como un hueco.

Por temporada:

- José Pastoriza: 1964 60, 1965 60, 1966 60, 1967 61, 1968 61, 1969 64, 1970 64, 1971 65, 1972 59
- Roberto Perfumo: 1964 65, 1965 71, 1966 75, 1967 73, 1968 73, 1969 73, 1970 71, 1975 76, 1976 73, 1977 66, 1978 59
- Juan Ramón Verón: 1962 56, 1965 58, 1966 61, 1967 67, 1968 67, 1969 67, 1970 67, 1971 63, 1972 62, 1975 69, 1980 63, 1981 57
- Héctor Yazalde: 1967 63, 1968 68, 1969 72, 1970 73, 1977 62, 1978 64, 1979 63, 1980 61, 1981 58, 1982 56
- Miguel Ángel Brindisi: 1968 62, 1969 66, 1970 65, 1971 67, 1972 70, 1973 70, 1974 69, 1975 70, 1976 68, 1979 65, 1980 69, 1981 73, 1982 70, 1983 62
- Néstor Scotta: 1969 62, 1970 58, 1972 57, 1973 64, 1974 67, 1975 63, 1976 56, 1981 53, 1983 63
- Norberto Alonso: 1971 64, 1972 71, 1973 70, 1974 71, 1975 74, 1976 70, 1977 70, 1978 74, 1979 75, 1980 74, 1981 71, 1982 71, 1983 72, 1984 70, 1985 66, 1986 63, 1987 59
- Hugo Orlando Gatti: 1962 58, 1963 62, 1964 61, 1965 59, 1966 61, 1967 65, 1968 66, 1969 67, 1970 68, 1971 70, 1972 70, 1973 72, 1974 74, 1975 73, 1976 72, 1977 68, 1978 67, 1979 68, 1980 70, 1981 70, 1982 72, 1983 71, 1984 68, 1985 68, 1986 70, 1987 73, 1988 69, 1989 67
- Héctor Scotta: 1970 61, 1971 67, 1972 67, 1973 69, 1974 73, 1975 72, 1976 64, 1980 58, 1981 58, 1982 55
- Daniel Alberto Passarella: 1974 68, 1975 72, 1976 77, 1977 77, 1978 76, 1979 78, 1980 78, 1981 77, 1989 70

Contra la propuesta del 04/12 (sin suavizar y sin la carrera), los picos
bajan algo. Alonso pierde más: 79 en 1975 → 74, porque sus temporadas de
al lado son flojas (1976 y 1977, 14 partidos cada una). Lo mismo que se
aceptó para la tanda 1.

## Una corrección en la conversión a puntos (todas las carreras)

En los años de dos campeonatos (1967-1985: Metropolitano y Nacional) hay
jugadores con más de 34 partidos. En el juego los partidos se multiplican
×43/34 con tope de 43 por temporada, pero los goles no tenían tope. El
promedio por partido quedaba inflado: Héctor Scotta 1975 (60 goles en 57
partidos) daba 77,6 puntos por partido, más que Erico 1938 (62,9), que tiene
más goles por partido.

Desde la v3.4 (`conversion/escala.ts`), cuando los partidos llegan al tope,
los goles bajan en la misma proporción: el promedio por partido es el real.
Las asistencias ya se calculaban así. Scotta 1975 queda en 46,3 por partido
y Erico 1938 sigue en 62,9.

También cambian algunas temporadas, ya cargadas, de más de 34 partidos con
goles:

- 7 retirados de la planilla de libres (sus temporadas con todas las
  copas): Rafael Pérez, Lautaro Acosta, el Pulga Rodríguez, Lema, Bianchi,
  Boselli y Bou. Ejemplo: Boselli 2010, de 34,9 a 28,3 por partido.
- Sanfilippo 1966 (Banfield, 36 partidos): de 883 a 840 puntos.

Partidos, titularidades y OVR, sin cambios.

## Qué se verificó

- La tanda 1 sale idéntica con el script nuevo (archivo contra archivo).
- La v3.4, armada dos veces desde la v2.0: misma huella.
- Esquema oficial: 0 errores.
- Auditoría: 56 controles, las mismas 5 alertas de siempre (igual a la
  v3.3.5, línea por línea).
- `control-carrera.ts` contra la v3.3.5: todas las temporadas cuadran.
- Contra la v3.3.5 cambian solo:
  - las 10 leyendas: ratings, carrera, anillos (solo se agregan; ningún
    premio sale) y el retiro de Gatti;
  - los puntos de esas 8 carreras.
  
  Nada más del archivo.
