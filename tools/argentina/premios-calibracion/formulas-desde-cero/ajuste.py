# Qué números del motor distinguen a los buenos de cada puesto (OVR), en las dos
# ligas simuladas; se prueba con la otra liga y con la historia del archivo.
import os
import json, sys, numpy as np, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gala import cargar
ORD = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
A = cargar("sim2040.json"); B = cargar("sim2068.json"); H = cargar("hist.json")
FEAT = sys.argv[1].split(",") if len(sys.argv) > 1 else ["per", "obpm", "dbpm", "pm100", "onOff100", "drtg", "ortg", "usgp", "stl90", "blk90", "drb90", "orb90", "ast90", "pts90", "tov90", "ba90", "tsp"]
def x(v, k):
    if k.endswith("90"):
        b = k[:-2]
        return v[b] / max(v["_min"], 1) * 90
    return v[k]
def filas(por, desde, hasta, pos, minimo=0.5):
    out = []
    for s in range(desde, hasta + 1):
        for v in por.get(s, {}).values():
            if v["pos"] == pos and v["minTot"] >= minimo * v["teamGp"] * 90 and v["ovr"] is not None:
                out.append(v)
    return out
def ajustar(rows, lam=1.0):
    X = np.array([[x(v, k) for k in FEAT] for v in rows], float); y = np.array([v["ovr"] for v in rows], float)
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = (X - mu) / sd
    b = np.linalg.solve(Z.T @ Z + lam * len(rows) * 0.01 * np.eye(len(FEAT)), Z.T @ (y - y.mean()))
    return dict(mu=mu, sd=sd, b=b, y0=y.mean())
def pred(m, rows):
    X = np.array([[x(v, k) for k in FEAT] for v in rows], float)
    return m["y0"] + ((X - m["mu"]) / m["sd"]) @ m["b"]
for pos in ORD:
    a = filas(A, 2027, 2039, pos); b = filas(B, 2027, 2067, pos); h = [v for s in range(1931, 1999) for v in filas(H, s, s, pos)]
    mab = ajustar(a + b)
    ma, mb = ajustar(a), ajustar(b)
    r_ab = np.corrcoef(pred(ma, b), [v["ovr"] for v in b])[0, 1]
    r_ba = np.corrcoef(pred(mb, a), [v["ovr"] for v in a])[0, 1]
    r_h = np.corrcoef(pred(mab, h), [v["ovr"] for v in h])[0, 1] if len(h) > 20 else float("nan")
    print(f"{pos:2} n={len(a)+len(b):5} hist={len(h):5} | R otra liga {r_ab:.2f}/{r_ba:.2f} historia {r_h:.2f} | " + " ".join(f"{k} {c:+.2f}" for k, c in sorted(zip(FEAT, mab["b"]), key=lambda t: -abs(t[1]))[:9]))
