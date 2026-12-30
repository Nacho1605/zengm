# Control: la gala de la v3.11.7 sobre las ligas simuladas tiene que dar los
# ganadores que dio el juego.
import os
import json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gala import *
G = json.load(open(F + "gala-v3117.json"))
NOMBRE = {"BDO": "MVP", "Golden Boot": "GoldenBoot", "Playmaker Award": "PlaymakerAward", "Golden Glove": "GoldenGlove", "TOTS-D": "TOTSD", "TOTS-M": "TOTSM", "TOTS-A": "TOTSA", "All-Rookie": "AllRookie"}
for liga, hasta in (("sim2040.json", 2039), ("sim2068.json", 2067)):
    por = cargar(liga)
    iguales = total = 0
    malos = []
    for s in range(2027, hasta + 1):
        for a in G:
            if a.get("statRange") is not None or a.get("group"):
                continue
            k = NOMBRE.get(a["shortName"], a["shortName"])
            reales = {pid for pid, v in por[s].items() for p in v["premios"] if p[0] == k and p[1] == 1}
            if not reales:
                continue
            n = 5 if a.get("numTeams") else 1
            top = {pid for sc, pid in gala(a, por, s, n)}
            total += 1
            if top == reales:
                iguales += 1
            else:
                malos.append((s, k))
    print(liga, f"iguales {iguales} de {total}", malos[:12])
