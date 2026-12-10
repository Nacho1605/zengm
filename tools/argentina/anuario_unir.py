# Jugadores que la planilla de los anuarios escribe de dos formas y que el
# usuario junta en uno (desde el 10/12/2026: los 11 brasileños): cada celda
# igual a una forma de data/argentina/historicos/unir.json se lee como la
# otra. Lo usan las herramientas que leen las planillas (envolver cada
# iter_rows con filas()).
import json
from pathlib import Path

UNIR = json.load(open(Path(__file__).resolve().parents[2] / "data/argentina/historicos/unir.json"))["unir"]


def fila(r):
    if not r:
        return r
    return tuple(UNIR.get(c, c) if isinstance(c, str) else c for c in r)


def filas(it):
    return (fila(r) for r in it)
