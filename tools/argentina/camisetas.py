# Pesos de los números de camiseta por puesto (desde la v3.5.17), para el
# ajuste "Jersey Numbers" del juego (gameAttributes.jerseyNumbers; el usuario,
# 07/12/2026: "El juego se actualizó y tenemos un nuevo feature muy útil para
# nuestra liga"). Escribe data/argentina/camisetas.json; cargar-plantel.ts lo
# pasa al archivo.
#
#   python3 tools/argentina/camisetas.py ARCHIVO.json
#
# Cómo elige el juego (worker de play.basketball-gm.com, 06/12/2026): el
# jugador que ya tiene número lo conserva si está libre en su club; si no, sale
# un número al azar de la lista de su puesto ("positions", o "default" si su
# puesto no está), con probabilidad según el peso, entre los que no usa nadie
# del plantel ni están retirados. Los que no están en la lista (o con peso 0)
# no salen nunca: así quedan prohibidos el 0 y el 00.
#
# Las pautas del usuario:
#   arqueros #1; laterales #3 y #4; centrales #2 y #6; pivotes #5;
#   mediocentros #8; mediocentros ofensivos #10; extremos #7 y #11;
#   delanteros centro #9; prohibidos el #0 y el #00; "se intentará limitar los
#   números mayores a cincuenta"; "la lógica de la numeración del fútbol
#   argentino tradicional".
# Puestos del archivo: C arquero, FC central #2, PF central #6, GF lateral,
# G pivote, SG mediocentro, PG mediapunta, SF extremo, F delantero.
#
# La cuenta, para cada puesto:
# - el número de prioridad: si está libre, sale 2 de cada 3 veces (con dos,
#   mitad cada uno; en los centrales, el #2 para el FC y el #6 para el PF, el
#   otro con la mitad);
# - el resto, de 1 a 50, como los usan hoy los 870 jugadores reales de los 30
#   planteles en ese puesto (Transfermarkt), más una base pareja de todos los
#   puestos para que ningún número del 13 al 50 quede en cero;
# - los números clásicos de otro puesto (del 2 al 11), poco (un cuarto); el
#   #1, solo arqueros (los demás, casi nunca); el #12, sobre todo arqueros
#   (el suplente tradicional);
# - del 51 al 99, casi nunca (0,05 cada uno, como los raros del juego).
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ARCHIVO = sys.argv[1]
SALIDA = Path(__file__).resolve().parents[2] / "data/argentina/camisetas.json"

PRIORIDAD = {
    "C": {"1": 1},
    "FC": {"2": 1, "6": 0.5},
    "PF": {"6": 1, "2": 0.5},
    "GF": {"3": 1, "4": 1},
    "G": {"5": 1},
    "SG": {"8": 1},
    "PG": {"10": 1},
    "SF": {"7": 1, "11": 1},
    "F": {"9": 1},
}
CLASICOS = {str(n) for n in range(1, 12)}
PARTE_PRIORIDAD = 2 / 3
RARO = 0.05

d = json.load(open(ARCHIVO))
emp = defaultdict(Counter)
todos = Counter()
for p in d["players"]:
    n = p.get("jerseyNumber")
    if p["tid"] < 0 or n is None:
        continue
    pos = p["ratings"][-1].get("pos")
    emp[pos][n] += 1
    todos[n] += 1
reales = sum(todos.values())


def pesos(pos):
    w = {}
    base = todos if pos is None else emp[pos]
    tot = sum(base.values())
    for n in range(1, 100):
        k = str(n)
        if n > 50:
            w[k] = RARO
            continue
        # lo de su puesto (por cada 100 jugadores) y una base pareja de todos
        x = 100 * base[k] / tot + 0.5 * max(100 * todos[k] / reales, 0.3)
        if pos is not None and k in CLASICOS and k not in PRIORIDAD[pos]:
            x *= 0.25
        if k == "1" and pos != "C":
            x = RARO
        if k == "12" and pos not in ("C", None):
            x *= 0.3
        if pos == "C" and k in CLASICOS and k != "1":
            x = RARO
        w[k] = x
    if pos is not None:
        resto = sum(v for k, v in w.items() if k not in PRIORIDAD[pos])
        partes = PRIORIDAD[pos]
        total = PARTE_PRIORIDAD / (1 - PARTE_PRIORIDAD) * resto
        principal = max(partes.values())
        n_principal = sum(1 for v in partes.values() if v == principal)
        for k, v in partes.items():
            if v == principal:
                w[k] = total / n_principal
            else:
                w[k] = total / n_principal * v
    return {k: round(v, 2) for k, v in w.items() if round(v, 2) > 0}


salida = {
    "_nota": (
        "Pesos de los números de camiseta (ajuste Jersey Numbers del juego, gameAttributes.jerseyNumbers; "
        "desde la v3.5.17, pautas del usuario del 07/12/2026). Los arma tools/argentina/camisetas.py "
        "(ahí está la cuenta) y los pasa al archivo cargar-plantel.ts. Sin el 0 ni el 00 (prohibidos: no "
        "están en ninguna lista); del 51 al 99, casi nunca."
    ),
    "default": pesos(None),
    "positions": {pos: pesos(pos) for pos in PRIORIDAD},
}
json.dump(salida, open(SALIDA, "w"), ensure_ascii=False, indent="\t")
SALIDA.open("a").write("\n")
print(f"{reales} jugadores reales con número")
for pos, w in salida["positions"].items():
    tot = sum(w.values())
    top = sorted(w.items(), key=lambda kv: -kv[1])[:8]
    mas50 = sum(v for k, v in w.items() if int(k) > 50) / tot
    print(pos, sum(emp[pos].values()), " ".join(f"#{k} {100 * v / tot:.0f}%" for k, v in top), f"| >50: {100 * mas50:.1f}%")
