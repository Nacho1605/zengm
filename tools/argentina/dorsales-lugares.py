# Dorsal de cada lugar de las formaciones de los anuarios (21/12/2026; el
# usuario: "Quisiera usar el lado para las numeraciones de los jugadores" y
# "los números deben calcularse desde cero"). De las mismas planillas que
# puestos-temporada.py (puestos_1932_1989.xlsx y la hoja "Puestos" del anuario
# de 1931), cuántas veces fue titular cada jugador con cada número, por
# temporada y club. El anuario escribe cada línea de derecha a izquierda
# (comprobado con Muñoz y Loustau, Corbatta y Oscar Más, Marzolini, Perfumo y
# Passarella...).
#
# Uso:
#   python3 -I tools/argentina/dorsales-lugares.py PUESTOS_1932_1989.xlsx ANUARIO_1931.xlsx data/argentina/historicos/lugares-por-temporada.json
#
# Numeración (la del usuario, 21/12/2026):
#   1 arquero; 2 defensor derecho; 3 zaguero izquierdo (1931-1961) / lateral
#   izquierdo (1962-1997); 4 medio derecho (1931-1961) / lateral derecho
#   (1962-1997); 5 medio defensivo (1931-1961 y 1967-1997) / mediocampista
#   derecho (1962-1966); 6 medio izquierdo (1931-1961) / defensor izquierdo
#   (1962-1997); 7 extremo derecho; 8 inside derecho (1931-1961) /
#   mediocampista izquierdo (1962-1966) / centrocampista (1967-1997); 9
#   delantero centro; 10 inside izquierdo (1931-1961) / segundo delantero
#   (1962-1966) / enganche (1967-1989); 11 extremo izquierdo.
# Por esquema del anuario (cada línea, de derecha a izquierda):
#   2-3-5 (1931-1961): 2 3 / 4 5 6 / 7 8 9 10 11
#   4-2-4 (1962-1966): 4 2 6 3 / 5 8 / 7 9 10 11 (desde el 21/12/2026 (2), el
#     5 y el 8 dados vuelta; el usuario: "para prevenir el caso Rattín")
#   4-3-3 (1967-1984): 4 2 6 3 / 8 5 10 / 7 9 11
#   sin líneas (1985/86-1989): 4 2 6 3 8 5 10 7 9 11 (el orden de la 4-3-3)
#   4-3-1-2 (1982-1984, 1.018 partidos; elección de Claude): 4 2 6 3 / 8 5 11 / 10 / 7 9
#   4-4-2 (166 partidos; elección de Claude): 4 2 6 3 / 8 5 10 11 / 7 9
#   los esquemas raros (2-8, 5-5, 2-3-1-4...; unos 300 partidos) no cuentan.
# Quién lleva cada número (un solo jugador por número en cada club y
# temporada), los suplentes (12 a 16) y las temporadas sin formación los decide
# historicos.ts (dorsales-historicos.ts), con la titularidad y el puesto.
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anuario_unir import filas as unir_filas  # noqa: E402 (los 11 brasileños, 10/12/2026)

*planillas, salida = sys.argv[1:]

DEF4 = {1: 4, 2: 2, 3: 6, 4: 3}
NUMERO = {
    "2-3-5": {1: {1: 2, 2: 3}, 2: {1: 4, 2: 5, 3: 6}, 3: {1: 7, 2: 8, 3: 9, 4: 10, 5: 11}},
    "4-2-4": {1: DEF4, 2: {1: 5, 2: 8}, 3: {1: 7, 2: 9, 3: 10, 4: 11}},
    "4-3-3": {1: DEF4, 2: {1: 8, 2: 5, 3: 10}, 3: {1: 7, 2: 9, 3: 11}},
    "4-3-1-2": {1: DEF4, 2: {1: 8, 2: 5, 3: 11}, 3: {1: 10}, 4: {1: 7, 2: 9}},
    "4-4-2": {1: DEF4, 2: {1: 8, 2: 5, 3: 10, 4: 11}, 3: {1: 7, 2: 9}},
}
SIN_LINEAS = {2: 4, 3: 2, 4: 6, 5: 3, 6: 8, 7: 5, 8: 10, 9: 7, 10: 9, 11: 11}
RE_LUGAR = re.compile(
    r"(\d+) como (?:(arquero)|(\d+) de (\d+) en la línea (\d+) \(([\d-]+)\)|(\d+)º de la formación sin líneas)"
)


def temporada(anio, torneo):
    """Como en la tanda y en puestos-temporada.py: las temporadas partidas, al
    año en que terminan, salvo el Nacional (1985/86: el Nacional 1985 se jugó
    en 1985)."""
    s = str(anio)
    if "/" not in s:
        return int(s)
    return int(s[:4]) + (0 if "Nacional" in torneo else 1)


lugares = defaultdict(Counter)
sin_numero = Counter()
partidos = 0
for xlsx in planillas:
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    for r in list(unir_filas(wb["Puestos"].iter_rows(values_only=True)))[1:]:
        if r[0] is None:
            continue
        clave = f"{r[3]}|{temporada(r[0], r[1])}|{r[2]}"
        for m in RE_LUGAR.finditer(r[9] or ""):
            n = int(m.group(1))
            if m.group(2):
                num = 1
            elif m.group(7):
                num = SIN_LINEAS.get(int(m.group(7)))
            else:
                k, linea, esquema = int(m.group(3)), int(m.group(5)), m.group(6)
                num = NUMERO.get(esquema, {}).get(linea, {}).get(k)
                if num is None:
                    sin_numero[esquema] += n
            if num is not None:
                lugares[clave][num] += n
                partidos += n

Path(salida).write_text(
    json.dumps(
        {
            "_nota": "Veces que cada jugador fue titular con cada número, por temporada y club ('anuario|temporada|club', como las tandas), del lugar en las formaciones de los anuarios 1931-1989 (cada línea, de derecha a izquierda). La escribe tools/argentina/dorsales-lugares.py y la lee historicos.ts (dorsales-historicos.ts). Numeración del usuario del 21/12/2026.",
            "lugares": {k: {str(n): c for n, c in sorted(v.items())} for k, v in sorted(lugares.items())},
        },
        ensure_ascii=False,
        indent=0,
    )
    + "\n",
    encoding="utf8",
)
print(f"Filas con lugar: {len(lugares)}; partidos de titular con número: {partidos}")
print(f"Sin número (esquemas raros): {sum(sin_numero.values())} partidos: {dict(sin_numero.most_common())}")
