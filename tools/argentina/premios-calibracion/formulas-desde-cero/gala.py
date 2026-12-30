# Recalcula la gala (fórmulas del juego) sobre filas jugador-temporada.
import os
import json, math, re, collections
F = os.environ.get("CARPETA", ".").rstrip("/") + "/"
QLF = math.sqrt(90 / 48)

def cargar(nombre, desde=None, hasta=None):
    rows = json.load(open(F + nombre))
    por = collections.defaultdict(dict)
    for r in rows:
        gp = r["gp"]
        v = dict(r)
        for k in ("pts", "ast", "tov", "stl", "blk", "drb", "orb", "fg", "fga", "ft", "fta", "tp", "tpa", "pf", "pm", "ba"):
            v[k] = r[k] / gp
        v["_min"] = r["min"] / gp
        v.pop("min")
        v["minTot"] = r["min"]
        v["trb"] = v["drb"] + v["orb"]
        tsa = r["fga"] + 0.44 * r["fta"]
        v["tsp"] = 100 * r["pts"] / (2 * tsa) if tsa > 0 else 0
        v["bpm"] = r["obpm"] + r["dbpm"]
        v["seasonFraction"] = 1
        v.setdefault("winp", 0.5)
        v.setdefault("teamGp", 32)
        v["rookie"] = r["primera"] >= r["season"]
        v["bench"] = r["gs"] == 0 or r["gp"] / r["gs"] > 2
        por[r["season"]][r["pid"]] = v
    return por

_cache = {}
def compilar(f):
    if f not in _cache:
        e = re.sub(r"\bmin\b(?!\s*\()", "_min", f.replace("^", "**"))
        _cache[f] = compile(e, f, "eval")
    return _cache[f]

def evaluar(award, v):
    f = (award.get("formulaByPos") or {}).get(v["pos"], award["formula"])
    try:
        return eval(compilar(f), {"min": min, "max": max, "abs": abs, "sqrt": math.sqrt, "log": math.log, "exp": math.exp}, v)
    except ZeroDivisionError:
        return float("nan")

def gala(award, por, season, n=5):
    """Los n primeros del premio en la temporada (sin playoffs ni zonas)."""
    S = por[season]
    cands = []
    for pid, v in S.items():
        if award.get("rookie") and not v["rookie"]:
            continue
        if award.get("bench") and not v["bench"]:
            continue
        if award.get("mip"):
            prev = por.get(season - 1, {}).get(pid)
            if not prev or (v.get("ronda") == 1 and v.get("draft") is not None and v["draft"] + 2 >= season):
                continue
            if v["minTot"] < 20 * v["teamGp"] * QLF or prev["minTot"] < 0.5 * 20 * 32 * QLF:
                continue
            olds = []
            for s2 in range(season - 1, season - 30, -1):
                p2 = por.get(s2, {}).get(pid)
                if p2 and p2["minTot"] >= 0.5 * 20 * 32 * QLF:
                    olds.append(evaluar(award, p2))
            if not olds:
                continue
            sc = 2 * evaluar(award, v) - olds[0] - max(olds)
        else:
            sc = evaluar(award, v)
        if sc is None or sc != sc or sc <= -500:
            continue
        cands.append((sc, pid))
    cands.sort(reverse=True)
    return cands[:n] if n else cands
