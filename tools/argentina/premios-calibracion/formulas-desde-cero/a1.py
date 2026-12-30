import os
import json, sys, numpy as np, collections
F = os.environ.get("CARPETA", ".").rstrip("/") + "/"
rows = json.load(open(F + "sim2068.json")) + json.load(open(F + "sim2040.json"))
POS = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
# regulares: 60 % o más de los minutos posibles de su club (32 partidos x 90)
reg = [r for r in rows if r["min"] >= 0.5 * 32 * 90 and r["ovr"] is not None]
print("filas", len(rows), "regulares", len(reg))
def per90(r, k): return r[k] / r["min"] * 90 if r["min"] else 0
K = ["pts", "ast", "tov", "stl", "blk", "drb", "orb", "pf", "ba", "fga"]
R = ["per", "obpm", "dbpm", "pm100", "onOff100", "drtg", "ortg", "usgp", "astp", "stlp", "blkp", "drbp"]
for pos in POS:
    g = [r for r in reg if r["pos"] == pos]
    if len(g) < 30: continue
    ovr = np.array([r["ovr"] for r in g], float)
    line = f"{pos:2} n={len(g):5} ovr {ovr.mean():5.1f} | "
    for k in K:
        v = np.array([per90(r, k) for r in g])
        line += f"{k} {v.mean():5.2f} ({np.corrcoef(v, ovr)[0,1]:+.2f}) "
    print(line)
    line = "          | "
    for k in R:
        v = np.array([r[k] for r in g], float)
        line += f"{k} {v.mean():6.1f} ({np.corrcoef(v, ovr)[0,1]:+.2f}) "
    print(line)
    v = np.array([r["ewa"] / r["min"] * 2880 for r in g]); w = np.array([r["vorp"] / r["min"] * 2880 for r in g]); pm = np.array([r["pm"] / r["min"] * 90 for r in g])
    print(f"          | ewa/2880 {v.mean():5.2f} ({np.corrcoef(v, ovr)[0,1]:+.2f}) vorp/2880 {w.mean():5.2f} ({np.corrcoef(w, ovr)[0,1]:+.2f}) pm/90 {pm.mean():5.2f} ({np.corrcoef(pm, ovr)[0,1]:+.2f}) winp ({np.corrcoef([r['winp'] for r in g], ovr)[0,1]:+.2f})")
