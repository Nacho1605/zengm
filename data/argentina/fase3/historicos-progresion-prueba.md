# ¿Se puede calcular el OVR de los históricos con progresión? (02/12/2026)

Pregunta del usuario: "¿Se puede calcular el OVR de los jugadores con
progresión como hicimos con los retirados hasta el momento?"

**Respuesta: sí, con el mismo método, adaptado a lo que traen los anuarios.**
Prueba con 8 jugadores, hecha con `tools/argentina/historicos-progresion.py`
(solo lee; no cambia el archivo).

## Cómo

Es el modelo de los retirados (`progresion-retirados.py`), ajustado sobre los
870 jugadores de 2026 con tus OVR, pero solo con lo que traen los anuarios.

**Lo que usa:**
- **Minutos y titularidades:** antes de los cambios, casi todos los partidos
  eran completos.
- **Goles por 90 minutos, en la escala de 2026:** cada temporada se compara
  con los goles por partido de su época. En 1937 se hacían 4,2 por partido y
  en 2026, 2,2, así que los 47 goles de Erico ese año valen como 24 de hoy.
- **La fuerza del club:** sus puntos por partido en las tablas de esa
  temporada, con 3 por victoria, y si salió campeón.
- **La edad:** la del archivo si es leyenda; si no, se supone que debutó a los
  20.
- **El puesto:** el que figura en la lista (de las formaciones).

**Lo que no usa** (no está en los anuarios): asistencias, Sofascore, valor de
mercado y capitanía.

**Cómo acierta con los de 2026:** explica el 92 % de sus OVR, con un error
típico de 3,1 puntos en los jugadores de campo y 4,8 en los arqueros.

## Resultado de la prueba

| Jugador | Puesto | Mejor año del modelo | En el archivo hoy |
|---|---|---|---|
| Arsenio Erico | Centrodelantero | 76 (1937 y 1939) | no está |
| José Manuel Moreno | Insider | 75 (1937) | no está |
| Diego Maradona | Insider | 74 (1981) | 86 (escala de 2023) |
| Ángel Labruna | Insider | 73 (1945) | no está |
| Ricardo Bochini | Insider | 69 (1977, 1987, 1989) | 73 (escala de 2023) |
| Néstor Rossi | Centrojás | 67 (1947) | no está |
| Ubaldo Fillol | Arquero | 67 (1988) | 69 (escala de 2023) |
| Amadeo Carrizo | Arquero | 63 (varios años) | no está |

**Lectura:**
- **La forma de la carrera sale bien:** la subida de la juventud, los años
  buenos y la caída del final. Sirve como base.
- **Los más grandes quedan apretados.** El modelo los lee como a un jugador de
  2026 con esos números: Maradona da 74, cuando hoy el mejor es Paredes con
  81. Lo que hace grande a un jugador más allá de sus números no está en los
  anuarios.
- **Los arqueros salen planos:** solo se sabe cuánto jugaron y cómo le fue al
  club. Carrizo da 63.
- **Por eso, como con los retirados, conviene fijar el mejor año de los
  grandes** ("ovrFijado", con los años de al lado ajustados). El modelo
  completa el resto de la carrera y a los demás de la lista.

## Lo que falta para hacerlo con todos

- **Puesto de los que jugaron solo en 1967-1989** (284 de la lista): hace
  falta la parte 3, con las formaciones.
- **Fechas de nacimiento:** los anuarios no las traen. Se suponen con el
  debut a los 20, salvo que las des vos.
- **Escala:** decidir si los más grandes pueden pasar el 81 ("casos
  excepcionales"). Las 64 leyendas del archivo tienen hoy el OVR de tu liga de
  2023, que no pasó por la escala abierta.

## Detalle de la prueba

```
Modelo para los históricos (sin asistencias ni Sofascore), sobre los 870 de 2026: R² campo 0.92 (error típico 3.1), arqueros 0.92 (4.8); goles por partido 2026 2.18

ERICO, Arsenio Pastor (centrodelantero; nacido en 1914, supuesto)
   1934 Independiente      21 PJ 12 goles (en escala 2026:  7.2)  club 1.97 pts/p  →  58.1
   1935 Independiente      18 PJ 22 goles (en escala 2026: 13.2)  club 2.32 pts/p  →  66.4
   1936 Independiente      26 PJ 21 goles (en escala 2026: 11.9)  club 1.82 pts/p  →  65.4
   1937 Independiente      34 PJ 47 goles (en escala 2026: 24.4)  club 2.26 pts/p  →  76.2
   1938 Independiente      30 PJ 43 goles (en escala 2026: 19.1)  club 2.44 pts/p campeón  →  74.3
   1939 Independiente      33 PJ 40 goles (en escala 2026: 21.3)  club 2.44 pts/p campeón  →  76.4
   1940 Independiente      30 PJ 29 goles (en escala 2026: 14.9)  club 1.97 pts/p  →  70.3
   1941 Independiente      27 PJ 26 goles (en escala 2026: 14.1)  club 1.63 pts/p  →  67.3
   1942 Independiente       3 PJ  0 goles (en escala 2026:  0.0)  club 1.27 pts/p  →  38.7
   1943 Independiente      29 PJ 16 goles (en escala 2026:  9.3)  club 1.40 pts/p  →  64.7
   1944 Independiente      26 PJ 12 goles (en escala 2026:  6.8)  club 1.47 pts/p  →  62.6
   1945 Independiente      30 PJ 20 goles (en escala 2026: 11.0)  club 1.93 pts/p  →  69.0
   1946 Independiente      20 PJ  4 goles (en escala 2026:  2.3)  club 1.57 pts/p  →  57.5
   1947 Huracán             7 PJ  0 goles (en escala 2026:  0.0)  club 1.13 pts/p  →  43.0
   pico 76 (1937, 1939)

MORENO, José Manuel (insider; nacido en 1915, supuesto)
   1935 River Plate        20 PJ  6 goles (en escala 2026:  3.6)  club 1.85 pts/p  →  56.6
   1936 River Plate        33 PJ 23 goles (en escala 2026: 13.0)  club 2.09 pts/p campeón  →  71.5
   1937 River Plate        32 PJ 31 goles (en escala 2026: 16.1)  club 2.50 pts/p campeón  →  75.2
   1938 River Plate        31 PJ 24 goles (en escala 2026: 10.7)  club 2.31 pts/p  →  71.8
   1939 River Plate        24 PJ 21 goles (en escala 2026: 11.2)  club 2.15 pts/p  →  68.8
   1940 River Plate        33 PJ 16 goles (en escala 2026:  8.2)  club 1.74 pts/p  →  69.0
   1941 River Plate        29 PJ 14 goles (en escala 2026:  7.6)  club 2.10 pts/p campeón  →  69.4
   1942 River Plate        28 PJ 10 goles (en escala 2026:  5.8)  club 2.20 pts/p campeón  →  68.9
   1943 River Plate        22 PJ  6 goles (en escala 2026:  3.5)  club 2.10 pts/p  →  64.2
   1944 River Plate         6 PJ  4 goles (en escala 2026:  2.3)  club 2.03 pts/p  →  53.9
   1946 River Plate        13 PJ  8 goles (en escala 2026:  4.5)  club 1.93 pts/p  →  59.6
   1947 River Plate        28 PJ 10 goles (en escala 2026:  5.8)  club 2.33 pts/p campeón  →  69.9
   1948 River Plate        23 PJ  6 goles (en escala 2026:  3.5)  club 1.63 pts/p  →  62.2
   1950 Boca Juniors       23 PJ  7 goles (en escala 2026:  4.3)  club 1.59 pts/p  →  62.1
   1953 Ferro Carril Oeste 15 PJ  1 goles (en escala 2026:  0.7)  club 1.13 pts/p  →  51.4
   pico 75 (1937)

LABRUNA, Angel Amadeo (insider; nacido en 1919, supuesto)
   1939 River Plate        11 PJ  7 goles (en escala 2026:  3.7)  club 2.15 pts/p  →  53.7
   1940 River Plate        26 PJ 14 goles (en escala 2026:  7.2)  club 1.74 pts/p  →  64.0
   1941 River Plate        28 PJ 11 goles (en escala 2026:  6.0)  club 2.10 pts/p campeón  →  66.9
   1942 River Plate        28 PJ 15 goles (en escala 2026:  8.8)  club 2.20 pts/p campeón  →  69.1
   1943 River Plate        23 PJ 23 goles (en escala 2026: 13.4)  club 2.10 pts/p  →  69.5
   1944 River Plate        30 PJ 25 goles (en escala 2026: 14.2)  club 2.03 pts/p  →  72.0
   1945 River Plate        29 PJ 25 goles (en escala 2026: 13.8)  club 2.20 pts/p campeón  →  72.7
   1946 River Plate        27 PJ 15 goles (en escala 2026:  8.5)  club 1.93 pts/p  →  68.1
   1947 River Plate        18 PJ 16 goles (en escala 2026:  9.3)  club 2.33 pts/p campeón  →  67.6
   1948 River Plate        22 PJ 16 goles (en escala 2026:  9.4)  club 1.63 pts/p  →  65.2
   1949 River Plate        32 PJ 18 goles (en escala 2026: 11.2)  club 1.79 pts/p  →  70.9
   1950 River Plate        33 PJ 21 goles (en escala 2026: 12.9)  club 1.56 pts/p  →  70.7
   1951 River Plate        29 PJ 12 goles (en escala 2026:  7.7)  club 1.84 pts/p  →  68.4
   1952 River Plate        22 PJ 11 goles (en escala 2026:  6.8)  club 1.90 pts/p campeón  →  65.1
   1953 River Plate        28 PJ 16 goles (en escala 2026: 11.4)  club 2.03 pts/p campeón  →  70.7
   1954 River Plate        22 PJ  8 goles (en escala 2026:  5.4)  club 1.80 pts/p  →  63.4
   1955 River Plate        25 PJ 10 goles (en escala 2026:  7.2)  club 2.10 pts/p campeón  →  67.3
   1956 River Plate        22 PJ  9 goles (en escala 2026:  6.2)  club 2.00 pts/p campeón  →  64.6
   1957 River Plate        29 PJ 13 goles (en escala 2026:  9.3)  club 2.17 pts/p campeón  →  69.9
   1958 River Plate        19 PJ  9 goles (en escala 2026:  5.4)  club 1.70 pts/p  →  60.2
   1959 River Plate        12 PJ  0 goles (en escala 2026:  0.0)  club 1.53 pts/p  →  49.9
   pico 73 (1945)

MARADONA, Diego Armando (insider; nacido en 1960; en el archivo: OVR 86)
   1976 Argentinos Juniors 11 PJ  2 goles (en escala 2026:  1.6)  club 1.04 pts/p  →  39.8
   1977 Argentinos Juniors 49 PJ 19 goles (en escala 2026: 10.4)  club 1.29 pts/p  →  61.5
   1978 Argentinos Juniors 35 PJ 25 goles (en escala 2026: 19.8)  club 1.41 pts/p  →  66.4
   1979 Argentinos Juniors 26 PJ 26 goles (en escala 2026: 20.3)  club 1.66 pts/p  →  66.6
   1980 Argentinos Juniors 45 PJ 43 goles (en escala 2026: 27.0)  club 1.68 pts/p  →  71.9
   1981 Boca Juniors       40 PJ 28 goles (en escala 2026: 20.2)  club 2.02 pts/p campeón  →  74.3
   pico 74 (1981)

BOCHINI, Ricardo Enrique (insider; nacido en 1954; en el archivo: OVR 73)
   1972 Independiente      10 PJ  1 goles (en escala 2026:  0.7)  club 1.36 pts/p  →  40.0
   1973 Independiente      21 PJ  4 goles (en escala 2026:  2.9)  club 1.60 pts/p  →  53.9
   1974 Independiente      36 PJ 15 goles (en escala 2026: 10.1)  club 1.65 pts/p  →  65.1
   1975 Independiente      35 PJ 10 goles (en escala 2026:  6.7)  club 1.30 pts/p  →  64.9
   1976 Independiente      19 PJ  1 goles (en escala 2026:  0.8)  club 1.53 pts/p  →  55.8
   1977 Independiente      57 PJ  8 goles (en escala 2026:  3.8)  club 1.98 pts/p campeón  →  68.5
   1978 Independiente      39 PJ 11 goles (en escala 2026:  7.8)  club 1.63 pts/p campeón  →  68.4
   1979 Independiente      28 PJ  5 goles (en escala 2026:  3.9)  club 1.78 pts/p  →  65.1
   1980 Independiente      35 PJ  1 goles (en escala 2026:  0.8)  club 1.46 pts/p  →  65.2
   1981 Independiente      48 PJ  5 goles (en escala 2026:  3.0)  club 1.69 pts/p  →  67.6
   1982 Independiente      26 PJ  3 goles (en escala 2026:  2.4)  club 1.98 pts/p  →  63.8
   1983 Independiente      54 PJ  4 goles (en escala 2026:  2.1)  club 1.81 pts/p campeón  →  68.3
   1984 Independiente      31 PJ  5 goles (en escala 2026:  4.4)  club 1.29 pts/p  →  64.8
   1986 Independiente      42 PJ 10 goles (en escala 2026:  7.7)  club 1.42 pts/p  →  68.2
   1987 Independiente      38 PJ  8 goles (en escala 2026:  6.4)  club 1.68 pts/p  →  69.2
   1988 Independiente      32 PJ  3 goles (en escala 2026:  2.9)  club 1.29 pts/p  →  64.4
   1989 Independiente      33 PJ  2 goles (en escala 2026:  1.9)  club 2.03 pts/p campeón  →  68.6
   pico 69 (1977, 1987, 1989)

ROSSI, Néstor Raúl (centrojás; nacido en 1925, supuesto)
   1945 River Plate         9 PJ  0 goles (en escala 2026:  0.0)  club 2.20 pts/p campeón  →  48.2
   1946 River Plate        25 PJ  2 goles (en escala 2026:  1.1)  club 1.93 pts/p  →  61.4
   1947 River Plate        29 PJ  3 goles (en escala 2026:  1.7)  club 2.33 pts/p campeón  →  66.5
   1948 River Plate        18 PJ  0 goles (en escala 2026:  0.0)  club 1.63 pts/p  →  56.0
   1949 River Plate        11 PJ  1 goles (en escala 2026:  0.6)  club 1.79 pts/p  →  52.1
   1955 River Plate        20 PJ  0 goles (en escala 2026:  0.0)  club 2.10 pts/p campeón  →  61.5
   1956 River Plate        22 PJ  1 goles (en escala 2026:  0.7)  club 2.00 pts/p campeón  →  62.3
   1957 River Plate        19 PJ  0 goles (en escala 2026:  0.0)  club 2.17 pts/p campeón  →  61.2
   1958 River Plate         1 PJ  0 goles (en escala 2026:  0.0)  club 1.70 pts/p  →  39.7
   1959 Huracán            18 PJ  0 goles (en escala 2026:  0.0)  club 1.30 pts/p  →  55.3
   1960 Huracán            22 PJ  1 goles (en escala 2026:  0.6)  club 1.27 pts/p  →  57.7
   1961 Huracán            14 PJ  0 goles (en escala 2026:  0.0)  club 1.07 pts/p  →  50.7
   pico 67 (1947)

FILLOL, Ubaldo Matildo (arquero; nacido en 1951; en el archivo: OVR 69)
   1969 Quilmes             1 PJ  0 goles (en escala 2026:  0.0)  club 1.49 pts/p  →  26.9
   1970 Quilmes            20 PJ  0 goles (en escala 2026:  0.0)  club 1.15 pts/p  →  47.1
   1972 Racing Club        40 PJ  0 goles (en escala 2026:  0.0)  club 1.62 pts/p  →  60.9
   1973 Racing Club        21 PJ  0 goles (en escala 2026:  0.0)  club 1.19 pts/p  →  48.9
   1974 River Plate        22 PJ  0 goles (en escala 2026:  0.0)  club 1.53 pts/p  →  51.9
   1975 River Plate        58 PJ  0 goles (en escala 2026:  0.0)  club 2.16 pts/p campeón  →  63.6
   1976 River Plate        39 PJ  0 goles (en escala 2026:  0.0)  club 1.82 pts/p  →  63.3
   1977 River Plate        56 PJ  0 goles (en escala 2026:  0.0)  club 1.90 pts/p  →  63.9
   1978 River Plate        19 PJ  0 goles (en escala 2026:  0.0)  club 1.74 pts/p  →  51.6
   1979 River Plate        37 PJ  0 goles (en escala 2026:  0.0)  club 1.81 pts/p campeón  →  64.3
   1980 River Plate        47 PJ  0 goles (en escala 2026:  0.0)  club 1.92 pts/p campeón  →  64.9
   1981 River Plate        43 PJ  0 goles (en escala 2026:  0.0)  club 1.65 pts/p  →  64.7
   1982 River Plate        23 PJ  0 goles (en escala 2026:  0.0)  club 1.23 pts/p  →  55.0
   1983 Argentinos Juniors 31 PJ  0 goles (en escala 2026:  0.0)  club 1.46 pts/p  →  62.5
   1987 Racing Club        13 PJ  0 goles (en escala 2026:  0.0)  club 1.58 pts/p  →  48.4
   1988 Racing Club        35 PJ  0 goles (en escala 2026:  0.0)  club 1.66 pts/p  →  66.6
   1989 Racing Club        24 PJ  0 goles (en escala 2026:  0.0)  club 1.45 pts/p  →  58.1
   pico 67 (1988)

CARRIZO, Amadeo Raúl (arquero; nacido en 1925, supuesto)
   1945 River Plate         2 PJ  0 goles (en escala 2026:  0.0)  club 2.20 pts/p campeón  →  31.4
   1946 River Plate         1 PJ  0 goles (en escala 2026:  0.0)  club 1.93 pts/p  →  29.8
   1948 River Plate        17 PJ  0 goles (en escala 2026:  0.0)  club 1.63 pts/p  →  47.7
   1949 River Plate        34 PJ  0 goles (en escala 2026:  0.0)  club 1.79 pts/p  →  62.8
   1950 River Plate        33 PJ  0 goles (en escala 2026:  0.0)  club 1.56 pts/p  →  61.9
   1951 River Plate        30 PJ  0 goles (en escala 2026:  0.0)  club 1.84 pts/p  →  60.7
   1952 River Plate        22 PJ  0 goles (en escala 2026:  0.0)  club 1.90 pts/p campeón  →  54.3
   1953 River Plate        29 PJ  0 goles (en escala 2026:  0.0)  club 2.03 pts/p campeón  →  60.9
   1954 River Plate        29 PJ  0 goles (en escala 2026:  0.0)  club 1.80 pts/p  →  60.9
   1955 River Plate        30 PJ  0 goles (en escala 2026:  0.0)  club 2.10 pts/p campeón  →  62.6
   1956 River Plate        29 PJ  0 goles (en escala 2026:  0.0)  club 2.00 pts/p campeón  →  61.8
   1957 River Plate        30 PJ  0 goles (en escala 2026:  0.0)  club 2.17 pts/p campeón  →  63.4
   1958 River Plate        20 PJ  0 goles (en escala 2026:  0.0)  club 1.70 pts/p  →  54.3
   1959 River Plate        15 PJ  0 goles (en escala 2026:  0.0)  club 1.53 pts/p  →  49.7
   1960 River Plate        30 PJ  0 goles (en escala 2026:  0.0)  club 1.83 pts/p  →  63.4
   1961 River Plate        28 PJ  0 goles (en escala 2026:  0.0)  club 1.77 pts/p  →  61.9
   1962 River Plate        20 PJ  0 goles (en escala 2026:  0.0)  club 2.11 pts/p  →  56.2
   1963 River Plate        25 PJ  0 goles (en escala 2026:  0.0)  club 1.85 pts/p  →  60.0
   1964 River Plate        26 PJ  0 goles (en escala 2026:  0.0)  club 1.67 pts/p  →  60.5
   1965 River Plate        19 PJ  0 goles (en escala 2026:  0.0)  club 2.09 pts/p  →  55.8
   1966 River Plate        28 PJ  0 goles (en escala 2026:  0.0)  club 2.05 pts/p  →  63.4
   1967 River Plate        10 PJ  0 goles (en escala 2026:  0.0)  club 1.62 pts/p  →  46.4
   1968 River Plate        13 PJ  0 goles (en escala 2026:  0.0)  club 2.00 pts/p  →  49.7
   pico 63 (1949, 1955, 1957, 1960, 1966)
```
