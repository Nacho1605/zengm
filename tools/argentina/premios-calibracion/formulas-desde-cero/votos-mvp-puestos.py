# Ventaja de cada puesto en la votación del MVP (lugares 2 a 5), para que se
# reparta por puesto como los MVP del usuario de 1931-1998 (suavizados).
import os
import json, sys, collections, itertools
L = json.load(open(sys.argv[1])); O = json.load(open(sys.argv[2]))
ORD = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
GRUPO = {"C": "C", "FC": "CEN", "PF": "CEN", "GF": "GF", "G": "G", "SG": "SG", "PG": "PG", "SF": "SF", "F": "F"}
G = ["C", "CEN", "GF", "G", "SG", "PG", "SF", "F"]
clubgp = {}
for t in L["teams"]:
    for r in t.get("seasons", []):
        clubgp[(t["tid"], r["season"])] = r.get("gp", 0)
anios = {}
ganadores = collections.Counter()
for p in L["players"]:
    st = collections.defaultdict(list)
    for r in p.get("stats", []):
        if not r.get("playoffs") and r.get("gp", 0) > 0:
            st[r["season"]].append(r)
    aw = collections.defaultdict(set)
    for a in p.get("awards", []):
        if a.get("rank", 1) == 1 and not a.get("type"):
            aw[a["season"]].add(a.get("shortName") or a["name"])
    for s, rs in st.items():
        if str(s) not in O or s > 1998:
            continue
        rt = [x for x in p["ratings"] if x["season"] == s]
        pos = rt[-1]["pos"] if rt else p.get("pos")
        gp = sum(r["gp"] for r in rs)
        tid = max(rs, key=lambda r: r["gp"])["tid"]
        mitad = gp >= clubgp.get((tid, s), gp) / 2
        enEq = bool(aw[s] & {"TOTSD", "TOTSM", "TOTSA", "TOTS-D", "TOTS-M", "TOTS-A"})
        es = "MVP" in aw[s]
        if es:
            ganadores[GRUPO[pos]] += 1
        if enEq or (pos == "C" and mitad) or es:
            anios.setdefault(s, []).append((p["pid"], GRUPO[pos], O[str(s)][str(p["pid"])][1], es, tid))
n = sum(ganadores.values())
meta = {g: (ganadores[g] + 1.5) / (n + 1.5 * len(G)) for g in G}
print("MVP del usuario 1931-1998:", dict(ganadores), "→ meta", {g: round(100 * v) for g, v in meta.items()})
def reparto(k):
    c = collections.Counter()
    for s, xs in anios.items():
        w = [x for x in xs if x[3]]
        clubes = collections.Counter(x[4] for x in w)
        resto = sorted((x for x in xs if not x[3]), key=lambda x: -(x[2] + k[x[1]]))
        tomados = 0
        for x in resto:
            if tomados == 4: break
            if clubes[x[4]] >= 2: continue
            clubes[x[4]] += 1
            c[x[1]] += 1
            tomados += 1
    tot = sum(c.values())
    return {g: c[g] / tot for g in G}
def error(k):
    r = reparto(k)
    return sum((r[g] - meta[g]) ** 2 for g in G)
k = {g: 0.0 for g in G}
print("sin ventaja:", {g: round(100 * v) for g, v in reparto(k).items()})
paso = 0.5
for vuelta in range(60):
    mejor = error(k)
    cambio = False
    for g in G:
        for d in (paso, -paso):
            k2 = dict(k); k2[g] += d
            m = sum(k2.values()) / len(G)
            k2 = {x: v - m for x, v in k2.items()}
            e = error(k2)
            if e < mejor - 1e-9:
                k, mejor, cambio = k2, e, True
    if not cambio:
        paso /= 2
        if paso < 0.02: break
print("ventaja:", {g: round(v, 2) for g, v in k.items()})
print("con ventaja:", {g: round(100 * v) for g, v in reparto(k).items()})
json.dump({g: round(v, 2) for g, v in k.items()}, open(sys.argv[3], "w"))
