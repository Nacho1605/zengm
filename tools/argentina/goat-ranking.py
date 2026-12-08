# Ranking del GOAT como lo calcula el juego (réplica de
# src/worker/util/goatFormula.ts, tipo "career"; comprobada el 08/12 contra el
# lector de fórmulas del juego: 33 jugadores, diferencia 0, y contra la captura
# del usuario con la fórmula de la v3.5.14: Labruna 167, Carrizo 143, Maradona
# 108,8).
#   python3 tools/argentina/goat-ranking.py ARCHIVO.json [FORMULA.txt] [N]
# Sin FORMULA.txt usa la del archivo (gameAttributes.goatFormula).
import json, re, sys, collections

DERIVED = ["per","ewa","astp","blkp","drbp","orbp","stlp","trbp","usgp","drtg","ortg","pm100","onOff100","dws","ows","obpm","dbpm","vorp"]
RAW = ["gp","gs","min","fg","fga","fgAtRim","fgaAtRim","fgLowPost","fgaLowPost","fgMidRange","fgaMidRange","tp","tpa","ft","fta","pm","orb","drb","ast","tov","stl","blk","ba","pf","pts","dd","td","qd","fxf"]
STATS = DERIVED + RAW
WBM = {"per","astp","blkp","drbp","orbp","stlp","trbp","usgp","drtg","ortg","obpm","dbpm","pm100","onOff100"}
SIMPLE = {"champ": "Won Championship", "allStar": "All-Star", "allStarMvp": "All-Star MVP"}

def objeto(p):
    rows = [r for r in p.get("stats", []) if r.get("gp", 0) != 0]
    if not rows:
        return None
    o = {}
    for s in STATS:
        o[s+"Peak"] = float("-inf"); o[s+"PeakPerGame"] = float("-inf"); o[s] = 0.0; o[s+"Playoffs"] = 0.0
        ms = 0.0; msp = 0.0
        for r in rows:
            v = r.get(s)
            if v is None:
                continue
            mn = r.get("min") or 0
            if r.get("playoffs"):
                if s in WBM:
                    o[s+"Playoffs"] += v*mn; msp += mn
                else:
                    o[s+"Playoffs"] += v
            else:
                if v > o[s+"Peak"]: o[s+"Peak"] = v
                pg = v / r["gp"] if r.get("gp") else 0
                if pg > o[s+"PeakPerGame"]: o[s+"PeakPerGame"] = pg
                if s in WBM:
                    o[s] += v*mn; ms += mn
                else:
                    o[s] += v
        if s in WBM:
            o[s] = o[s]/ms if ms else 0
            o[s+"Playoffs"] = o[s+"Playoffs"]/msp if msp else 0
    for s in STATS:
        o[s+"PerGame"] = o[s]/o["gp"] if o["gp"] > 0 else 0
        o[s+"PlayoffsPerGame"] = o[s+"Playoffs"]/o["gpPlayoffs"] if o["gpPlayoffs"] > 0 else 0
    o["numSeasons"] = len({r["season"] for r in p["stats"] if (r.get("min") or 0) > 0 or (r.get("gp") or 0) > 0})
    for k in SIMPLE: o[k] = 0
    aw = {}
    for a in p.get("awards", []):
        for k, t in SIMPLE.items():
            if a.get("type") == t: o[k] += 1
        if a.get("type") is None:
            sn = a.get("shortName")
            if a.get("numTeams") is None:
                if a.get("rank") == 1: aw[sn] = aw.get(sn, 0) + 1
            else:
                aw[sn] = aw.get(sn, 0) + 1
                k2 = f"{sn}{a.get('rank')}"; aw[k2] = aw.get(k2, 0) + 1
    o["awards"] = aw
    if o["gp"] < 30:
        for s in STATS: o[s] = 0; o[s+"PerGame"] = 0
    if o["gpPlayoffs"] < 15:
        for s in STATS: o[s+"Playoffs"] = 0; o[s+"PlayoffsPerGame"] = 0
    return o

class Aw(dict):
    def __getattr__(self, k): return self.get(k, 0)

def compilar(formula):
    f = formula.replace("^", "**")
    f = re.sub(r"\b(min|max|abs)\s*\(", r"_\1(", f)
    return compile(f, "<goat>", "eval")

def evaluar(code, o):
    ns = dict(o); ns["awards"] = Aw(o["awards"])
    try:
        v = eval(code, {"_max": max, "_min": min, "_abs": abs, "__builtins__": {}}, ns)
    except (OverflowError, ZeroDivisionError, ValueError, TypeError):
        return float("-inf")
    if isinstance(v, complex) or v != v: return float("-inf")
    return v

if __name__ == "__main__":
    archivo = sys.argv[1]
    d = json.load(open(archivo))
    ga = d["gameAttributes"]
    ga = ga if isinstance(ga, dict) else {x["key"]: x["value"] for x in ga}
    formula = open(sys.argv[2]).read().strip() if len(sys.argv) > 2 else ga["goatFormula"]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    c = compilar(formula)
    filas = []
    for p in d["players"]:
        o = objeto(p)
        if o is None:
            continue
        nombre = (p.get("firstName", "") + " " + p.get("lastName", "")).strip()
        filas.append((evaluar(c, o), nombre, p["ratings"][-1].get("pos"), p["born"]["year"]))
    filas.sort(key=lambda t: -t[0])
    for i, (v, nombre, pos, nac) in enumerate(filas[:n], 1):
        print(f"{i:3} {v:7.1f} {nombre} ({pos}, {nac})")
    for k in (10, 30, 100):
        print(f"top {k}:", dict(collections.Counter(pos for v, nombre, pos, nac in filas[:k])))
