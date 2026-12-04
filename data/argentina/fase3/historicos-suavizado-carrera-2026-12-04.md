# Históricos: sin "montaña rusa" y con el peso de la carrera (propuesta del 04/12/2026)

Respuesta del usuario del 04/12 a los límites de cargar todos los planteles
de 1932-1989 (`TRASPASO.md`, bitácora del 04/12), guardada tal cual en lo
que importa:

1. "Los partidos totales de la carrera también deberían influir de cierta
   manera en el OVR del jugador, hasta cierto punto. Si un jugador puede
   mantenerse por años en la liga, debe ser, simplemente por lógica, mejor
   que aquel que solo se mantiene 10 partidos. Las excepciones son casi
   nulas."
2. "Draft y College podemos mantener como hicimos con los otros retirados ya
   cargados: basados 100% en los anuarios y corregidos a mano desde el
   'retirados o históricos', si así lo requiriese."
3. "Deberíamos agregar un apartado al 'retirados o históricos' que permita
   agregar jerarquía a los jugadores."
4. (El tamaño del archivo) "No hay problema alguno."
5. (Los que siguieron después de 1989) "Eventualmente lo solucionaremos."

PD: "noté, en el caso de Zárate, por nombrar a alguien, que hay saltos muy
abstractos a ambos lados de un pico. No tengo ningún problema en que haya
picos o que un jugador fluctúe hacia arriba o hacia abajo el OVR a lo largo
de su carrera. Hay jugadores (ej., Acosta/Bochini) que incluso pueden tener
dos peaks a lo largo de su carrera. Lo que no es natural es pasar de 60 OVR
a 79 y luego a 56 en tan solo dos temporadas. No me molesta la fluctuación
de OVR, pero evitemos el efecto rollercoaster."

## Lo que se hizo (sin cargar en el archivo)

En `tools/argentina/historicos-tanda.py` (`--metodo-02-12` arma como antes):

- **Sin montaña rusa.** La serie de cada jugador se ajusta pesando cada
  temporada por sus partidos (al cuadrado, sobre 30): las de pocos partidos
  siguen a sus vecinas y las completas casi no se mueven. Se castiga poco el
  salto y más el zigzag (subir y bajar seguido); ningún salto pasa de 8
  puntos por año (más si hubo años sin jugar en Primera). Los años buenos de
  a varios quedan: Bochini conserva sus dos picos (1974 y 1986-1989).
  - Por qué así: entre dos temporadas completas seguidas (25 partidos o más
    cada una), el valor por los números cambia 3 puntos en la mitad de los
    casos y más de 8 solo en uno de cada diez. Los saltos grandes vienen
    casi siempre de una temporada con menos partidos (lesión, suplencia,
    pase), que dice poco del nivel.
  - En los 9.137 jugadores de 1932-1989, las subidas y bajadas seguidas de
    más de 6 puntos pasan de 4.528 a 10.
- **La carrera pesa.** 1,5 puntos por cada vez que se duplican los partidos
  de la carrera sobre 150, de −4 a +2 ("hasta cierto punto"): 30 partidos,
  −3,5; 75, −1,5; 150, 0; 300, +1,5; 400 o más, +2. Sin descuento si la
  carrera toca un borde de las planillas (jugó en 1932 o en 1989).
  - Por los números ya se veía: el nivel medio de las temporadas completas
    va de 47 (carreras de 10 a 30 partidos) a 62 (más de 400).
- **1967-1989** con el puesto de la parte 3 (como los cuadros del 04/12).

Draft y College, sin cambios (como los 14 de la tanda 1: el club del debut
en las planillas y el año de antes).

## Los 14 de la tanda 1, antes y ahora

| Jugador | PJ de la carrera | Por la carrera | Mejor año antes | Mejor año ahora |
|---|---|---|---|---|
| Arsenio Erico | 334 | +1.7 | 85 (1937) | 85 (1938) |
| José Manuel Moreno | 360 | +1.9 | 84 (1937) | 84 (1937) |
| Ángel Labruna | 515 | +2.0 | 84 (1944) | 85 (1944) |
| Adolfo Pedernera | 335 | +1.7 | 81 (1942) | 79 (1942) |
| René Pontoni | 212 | +0.7 | 76 (1946) | 73 (1946) |
| Rinaldo Martino | 239 | +1.0 | 81 (1942) | 77 (1942) |
| Alfredo Di Stéfano | 91 | -1.1 | 81 (1947) | 73 (1947) |
| José Sanfilippo | 328 | +1.7 | 85 (1959) | 84 (1959) |
| Roberto Zárate | 273 | +1.3 | 79 (1957) | 71 (1957) |
| José Salomón | 311 | +1.6 | 76 (1940) | 76 (1940) |
| Carlos Sosa | 312 | +1.6 | 74 (1943) | 74 (1943) |
| Natalio Pescia | 346 | +1.8 | 73 (1944) | 73 (1946) |
| Amadeo Carrizo | 520 | +2.0 | 81 (1960) | 80 (1961) |
| Ubaldo Fillol | 529 | +2.0 | 81 (1979) | 81 (1980) |

Series completas:

- **Arsenio Erico**
  - antes: 1934 59 · 1935 73 · 1936 70 · 1937 85 · 1938 83 · 1939 84 · 1940 76 · 1941 76 · 1942 64 · 1943 72 · 1944 67 · 1945 76 · 1946 59 · 1947 47
  - ahora: 1934 63 · 1935 70 · 1936 76 · 1937 83 · 1938 85 · 1939 84 · 1940 80 · 1941 77 · 1942 75 · 1943 74 · 1944 73 · 1945 72 · 1946 64 · 1947 56
- **José Manuel Moreno**
  - antes: 1935 60 · 1936 80 · 1937 84 · 1938 80 · 1939 75 · 1940 75 · 1941 81 · 1942 80 · 1943 72 · 1944 67 · 1946 65 · 1947 79 · 1948 71 · 1950 64 · 1953 51
  - ahora: 1935 71 · 1936 79 · 1937 84 · 1938 82 · 1939 80 · 1940 79 · 1941 81 · 1942 80 · 1943 77 · 1944 74 · 1946 75 · 1947 77 · 1948 74 · 1950 66 · 1953 55
- **Ángel Labruna**
  - antes: 1939 58 · 1940 67 · 1941 75 · 1942 80 · 1943 82 · 1944 84 · 1945 83 · 1946 76 · 1947 74 · 1948 76 · 1949 80 · 1950 80 · 1951 76 · 1952 73 · 1953 82 · 1954 71 · 1955 78 · 1956 73 · 1957 83 · 1958 66 · 1959 49
  - ahora: 1939 62 · 1940 70 · 1941 77 · 1942 81 · 1943 84 · 1944 85 · 1945 83 · 1946 80 · 1947 78 · 1948 79 · 1949 81 · 1950 81 · 1951 79 · 1952 79 · 1953 80 · 1954 78 · 1955 79 · 1956 79 · 1957 78 · 1958 70 · 1959 62
- **Adolfo Pedernera**
  - antes: 1935 62 · 1936 66 · 1937 75 · 1938 72 · 1939 65 · 1940 68 · 1941 70 · 1942 81 · 1943 78 · 1944 72 · 1945 75 · 1946 69 · 1947 58 · 1948 54 · 1954 47
  - ahora: 1935 67 · 1936 70 · 1937 74 · 1938 73 · 1939 71 · 1940 71 · 1941 74 · 1942 79 · 1943 79 · 1944 76 · 1945 75 · 1946 69 · 1947 62 · 1948 56 · 1954 47
- **René Pontoni**
  - antes: 1941 67 · 1942 73 · 1943 61 · 1944 61 · 1945 67 · 1946 76 · 1947 72 · 1948 57 · 1954 53
  - ahora: 1941 69 · 1942 69 · 1943 65 · 1944 64 · 1945 69 · 1946 73 · 1947 71 · 1948 65 · 1954 58
- **Rinaldo Martino**
  - antes: 1941 68 · 1942 81 · 1943 73 · 1944 75 · 1945 74 · 1946 78 · 1947 73 · 1948 70 · 1951 52
  - ahora: 1941 72 · 1942 77 · 1943 77 · 1944 76 · 1945 76 · 1946 77 · 1947 74 · 1948 69 · 1951 57
- **Alfredo Di Stéfano**
  - antes: 1945 57 · 1946 60 · 1947 81 · 1948 69 · 1949 57
  - ahora: 1945 60 · 1946 65 · 1947 73 · 1948 69 · 1949 63
- **José Sanfilippo**
  - antes: 1953 62 · 1954 50 · 1955 67 · 1956 59 · 1957 76 · 1958 79 · 1959 85 · 1960 80 · 1961 79 · 1962 72 · 1963 64 · 1966 70 · 1967 47 · 1972 56
  - ahora: 1953 54 · 1954 59 · 1955 65 · 1956 68 · 1957 75 · 1958 81 · 1959 84 · 1960 83 · 1961 79 · 1962 74 · 1963 70 · 1966 68 · 1967 60 · 1972 59
- **Roberto Zárate**
  - antes: 1951 42 · 1953 54 · 1954 48 · 1955 53 · 1956 60 · 1957 79 · 1958 56 · 1959 50 · 1960 65 · 1963 60 · 1964 60 · 1965 64 · 1966 56 · 1967 42
  - ahora: 1951 32 · 1953 41 · 1954 49 · 1955 57 · 1956 65 · 1957 71 · 1958 65 · 1959 62 · 1960 64 · 1963 62 · 1964 63 · 1965 62 · 1966 57 · 1967 49
- **José Salomón**
  - antes: 1934 57 · 1935 55 · 1936 61 · 1937 68 · 1938 68 · 1939 73 · 1940 76 · 1941 74 · 1942 72 · 1943 73 · 1944 73 · 1945 70
  - ahora: 1934 56 · 1935 59 · 1936 63 · 1937 68 · 1938 71 · 1939 74 · 1940 76 · 1941 76 · 1942 74 · 1943 74 · 1944 74 · 1945 72
- **Carlos Sosa**
  - antes: 1939 49 · 1940 59 · 1941 62 · 1942 67 · 1943 74 · 1944 74 · 1945 65 · 1946 74 · 1947 66 · 1948 68 · 1949 53 · 1950 73 · 1951 61
  - ahora: 1939 53 · 1940 59 · 1941 65 · 1942 70 · 1943 74 · 1944 74 · 1945 73 · 1946 73 · 1947 70 · 1948 68 · 1949 67 · 1950 70 · 1951 66
- **Natalio Pescia**
  - antes: 1942 59 · 1943 61 · 1944 73 · 1945 68 · 1946 72 · 1947 70 · 1948 68 · 1949 57 · 1950 69 · 1951 69 · 1952 68 · 1953 64 · 1954 72 · 1955 61 · 1956 66
  - ahora: 1942 64 · 1943 68 · 1944 72 · 1945 72 · 1946 73 · 1947 71 · 1948 69 · 1949 66 · 1950 69 · 1951 70 · 1952 70 · 1953 69 · 1954 70 · 1955 68 · 1956 67
- **Amadeo Carrizo**
  - antes: 1945 55 · 1946 55 · 1948 57 · 1949 75 · 1950 72 · 1951 75 · 1952 68 · 1953 77 · 1954 75 · 1955 76 · 1956 77 · 1957 76 · 1958 68 · 1959 61 · 1960 81 · 1961 77 · 1962 73 · 1963 79 · 1964 74 · 1965 66 · 1966 74 · 1967 66 · 1968 65
  - ahora: 1945 59 · 1946 62 · 1948 66 · 1949 73 · 1950 75 · 1951 75 · 1952 75 · 1953 77 · 1954 78 · 1955 79 · 1956 78 · 1957 77 · 1958 74 · 1959 75 · 1960 79 · 1961 80 · 1962 79 · 1963 78 · 1964 76 · 1965 74 · 1966 73 · 1967 71 · 1968 68
- **Ubaldo Fillol**
  - antes: 1969 65 · 1970 66 · 1972 74 · 1973 65 · 1974 70 · 1975 78 · 1976 78 · 1977 76 · 1978 66 · 1979 81 · 1980 79 · 1981 78 · 1982 70 · 1983 76 · 1987 67 · 1988 81 · 1989 71
  - ahora: 1969 68 · 1970 70 · 1972 73 · 1973 72 · 1974 74 · 1975 78 · 1976 79 · 1977 78 · 1978 77 · 1979 80 · 1980 81 · 1981 79 · 1982 76 · 1983 77 · 1987 77 · 1988 79 · 1989 76

Los que más bajan en su mejor año son los que tenían el pico solo, rodeado
de años mucho más bajos: Di Stéfano (81 → 73) y Zárate (79 → 71). La
jerarquía de cada uno se puede corregir desde la página de retirados e
históricos (apartado nuevo del 04/12).

## Qué se verificó

- `historicos-tanda.py --metodo-02-12` da los mismos OVR que la tanda 1 del
  repositorio, temporada por temporada (comparado archivo contra archivo:
  solo cambia el año de draft, que desde el 04/12 es el de antes del debut,
  como lo corrigió el usuario en el juego).
- La comparación de arriba es esa tanda 1 contra la del método nuevo, con
  los mismos datos.

## Página de retirados e históricos

Desde el 04/12, la ficha tiene "Jerarquía" (de −15 a +15), con la que hay
hoy (aceptada o propuesta) y el porqué; las barras de OVR por temporada
muestran el efecto al cambiarla. En la lista sale así:
`RET Roberto Zárate (1932): jerarquía −4 → 0`. En la tabla, al lado del
nombre, "jer +6" (con "?" si es una propuesta sin respuesta).
