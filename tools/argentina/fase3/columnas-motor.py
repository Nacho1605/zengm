# Columnas de la carrera de un jugador en las ligas simuladas por el usuario
# (fase 3, 02/12/2026). Solo lee las ligas. Uso:
#
#   python3 -I tools/argentina/fase3/columnas-motor.py SALIDA.json LIGA1.json [LIGA2.json ...]
#
# Guarda, por jugador y temporada regular (desde 2026, un solo club en la
# temporada, 10 partidos o más): puesto, edad, OVR y ratings, y todas las
# columnas que guarda el juego en la fila de estadísticas (las de Per Game,
# Shot Locations and Feats, Advanced y Game Highs). Lo lee
# columnas-analisis.py.
import json
import sys
from collections import defaultdict

RAT = ["hgt", "stre", "spd", "jmp", "endu", "ins", "dnk", "ft", "fg", "tp", "oiq", "diq", "drb", "pss", "reb"]
RAW = ["gp", "gs", "min", "fg", "fga", "fgAtRim", "fgaAtRim", "fgLowPost", "fgaLowPost", "fgMidRange", "fgaMidRange",
       "tp", "tpa", "ft", "fta", "pm", "orb", "drb", "ast", "tov", "stl", "blk", "ba", "pf", "pts", "dd", "td", "qd", "fxf"]
ADV = ["per", "ewa", "astp", "blkp", "drbp", "orbp", "stlp", "trbp", "usgp", "drtg", "ortg", "pm100", "onOff100",
       "dws", "ows", "obpm", "dbpm", "vorp"]
MAX = ["minMax", "fgMax", "fgaMax", "tpMax", "tpaMax", "ftMax", "ftaMax", "pmMax", "orbMax", "drbMax", "astMax",
       "tovMax", "stlMax", "blkMax", "baMax", "pfMax", "ptsMax", "2pMax", "2paMax", "trbMax", "gmscMax"]

salida, ligas = sys.argv[1], sys.argv[2:]
filas = []
for f in ligas:
    L = json.load(open(f))
    for p in L["players"]:
        rat = {r["season"]: r for r in p.get("ratings", [])}
        por = defaultdict(list)
        for s in p.get("stats", []):
            if s.get("playoffs") or s["season"] < 2026 or s.get("tid", -1) < 0:
                continue
            por[s["season"]].append(s)
        for season, ss in por.items():
            if len(ss) != 1 or season not in rat:
                continue
            s = ss[0]
            if s.get("gp", 0) < 10:
                continue
            r = rat[season]
            fila = {"liga": f.split("/")[-1], "season": season, "pos": r["pos"], "edad": season - p["born"]["year"], "ovr": r["ovr"]}
            # Los ratings con prefijo "r_": fg, tp, ft y drb se llaman igual
            # que estadísticas (en la primera extracción del 02/12 se pisaban)
            fila.update({"r_" + k: r[k] for k in RAT})
            fila.update({k: s.get(k) for k in RAW + ADV})
            fila.update({k: (s[k][0] if isinstance(s.get(k), list) else None) for k in MAX})
            filas.append(fila)
    del L
cols = list(filas[0])
json.dump({"columnas": cols, "filas": [[x[c] for c in cols] for x in filas]}, open(salida, "w"))
print(f"{len(filas)} temporadas de jugador de {len(ligas)} ligas")
