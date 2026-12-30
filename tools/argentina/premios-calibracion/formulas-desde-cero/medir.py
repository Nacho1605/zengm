# Mide una gala: en las ligas simuladas, el OVR de los ganadores (puesto entre
# los de su premio) y el reparto por puesto; en 2026 y en 1931-1998, dónde
# deja la fórmula a los ganadores del usuario.
import os
import json, sys, collections, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gala import *
G32 = json.load(open(F + sys.argv[1]))
G43 = json.load(open(F + sys.argv[2])) if len(sys.argv) > 2 else None
NOMBRE = {"BDO": "MVP", "Golden Boot": "GoldenBoot", "Playmaker Award": "PlaymakerAward", "Golden Glove": "GoldenGlove", "TOTS-D": "TOTSD", "TOTS-M": "TOTSM", "TOTS-A": "TOTSA", "All-Rookie": "AllRookie"}
ORD = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
sims = [cargar("sim2040.json"), cargar("sim2068.json")]
hasta = [2039, 2067]
def elegibles(a, S, season):
    out = []
    for pid, v in S.items():
        if a.get("rookie") and not v["rookie"]: continue
        if a.get("bench") and not v["bench"]: continue
        if evaluar(a, v) <= -500: continue
        out.append(v)
    return out
print("=== Ligas simuladas (2040: 2027-2039; 2068: 2027-2067)")
for a in G32:
    if a.get("statRange") is not None or a.get("group") or a.get("mip"): continue
    n = 5 if a.get("numTeams") else 1
    rangos, ovrs, pos = [], [], collections.Counter()
    for por, h in zip(sims, hasta):
        for s in range(2027, h + 1):
            S = por[s]
            top = gala(a, por, s, max(n, 3))
            # puesto por OVR entre los elegibles con la mitad de los minutos
            el = [v for v in elegibles(a, S, s) if v["minTot"] >= 0.5 * v["teamGp"] * 90]
            el.sort(key=lambda v: -v["ovr"])
            rk = {v["pid"]: i + 1 for i, v in enumerate(el)}
            for sc, pid in top[:n]:
                rangos.append(rk.get(pid, len(el) + 1)); ovrs.append(S[pid]["ovr"])
            for sc, pid in top[:max(n, 3)]:
                pos[S[pid]["pos"]] += 1
    tot = sum(pos.values())
    print(f"{a['shortName']:15} OVR ganadores {statistics.mean(ovrs):5.1f} | puesto por OVR: 1.º {100*sum(r==1 for r in rangos)/len(rangos):3.0f}% top3 {100*sum(r<=3 for r in rangos)/len(rangos):3.0f}% top10 {100*sum(r<=10 for r in rangos)/len(rangos):3.0f}% mediana {statistics.median(rangos):4.0f} | " + " ".join(f"{p} {100*pos[p]/tot:.0f}" for p in ORD if pos[p]))
if G43:
    print("=== Historia 1931-1998 y 2026: lugar de los ganadores del usuario en la fórmula")
    H = cargar("hist.json")
    for a32, a43 in zip(G32, G43):
        if a32.get("statRange") is not None or a32.get("group") or a32.get("mip") or a32.get("numTeams"): continue
        k = NOMBRE.get(a32["shortName"], a32["shortName"])
        lug = []
        l26 = None
        for s in sorted(H):
            if s > 1998 and s != 2026: continue
            a = a32 if s == 2026 else a43
            w = [pid for pid, v in H[s].items() for p in v["premios"] if p[0] == k and p[1] == 1]
            if not w: continue
            r = [pid for sc, pid in gala(a, H, s, 0)]
            x = r.index(w[0]) + 1 if w[0] in r else 999
            if s == 2026: l26 = (H[s][w[0]]["n"], x)
            else: lug.append(x)
        if lug:
            print(f"{a32['shortName']:15} {len(lug)} años: 1.º {100*sum(x==1 for x in lug)/len(lug):3.0f}% top3 {100*sum(x<=3 for x in lug)/len(lug):3.0f}% top10 {100*sum(x<=10 for x in lug)/len(lug):3.0f}% mediana {statistics.median(lug):4.0f} | 2026: {l26}")
