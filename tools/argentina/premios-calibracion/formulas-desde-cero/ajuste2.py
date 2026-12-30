# Ajuste con signos fijos (lo bueno suma, las pérdidas y los goles recibidos restan)
import os
import json, sys, numpy as np
from scipy.optimize import lsq_linear
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gala import cargar
ORD = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
A = cargar("sim2040.json"); B = cargar("sim2068.json"); H = cargar("hist.json")
SIGNO = {"pm100": 1, "onOff100": 1, "usgp": 1, "pts90": 1, "ast90": 1, "stl90": 1, "blk90": 1, "drb90": 1, "orb90": 1, "tov90": -1, "dbpm": 1, "obpm": 1, "per": 1, "drtg": -1, "ortg": 1, "tsp": 1, "ba90": -1}
FEAT = sys.argv[1].split(",")
PESO_H = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
def x(v, k):
    if k.endswith("90"):
        return v[k[:-2]] / max(v["_min"], 1) * 90
    return v[k]
def filas(por, desde, hasta, pos, minimo=0.5):
    return [v for s in range(desde, hasta + 1) for v in por.get(s, {}).values() if v["pos"] == pos and v["minTot"] >= minimo * v["teamGp"] * 90 and v["ovr"] is not None]
def ajustar(grupos, lam=0.02):
    # grupos: [(filas, peso)]; normaliza con todas
    rows = [v for g, w in grupos for v in g]
    X = np.array([[x(v, k) for k in FEAT] for v in rows], float)
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Zs, ys = [], []
    for g, w in grupos:
        if not g or w == 0: continue
        Xg = (np.array([[x(v, k) for k in FEAT] for v in g], float) - mu) / sd
        yg = np.array([v["ovr"] for v in g], float)
        f = np.sqrt(w / len(g))
        Zs.append(np.hstack([Xg, np.ones((len(g), 1))]) * f); ys.append(yg * f)
    Z = np.vstack(Zs + [np.hstack([np.sqrt(lam) * np.eye(len(FEAT)), np.zeros((len(FEAT), 1))])]); y = np.concatenate(ys + [np.zeros(len(FEAT))])
    lo = [0 if SIGNO[k] > 0 else -np.inf for k in FEAT] + [-np.inf]; hi = [np.inf if SIGNO[k] > 0 else 0 for k in FEAT] + [np.inf]
    r = lsq_linear(Z, y, bounds=(lo, hi))
    b = r.x[:-1]; c = r.x[-1]
    return dict(mu=mu, sd=sd, b=b, c=c)
def pred(m, rows):
    X = np.array([[x(v, k) for k in FEAT] for v in rows], float)
    return m["c"] + ((X - m["mu"]) / m["sd"]) @ m["b"]
corr = lambda a, b: np.corrcoef(a, b)[0, 1]
tot = []
for pos in ORD:
    a = filas(A, 2027, 2039, pos); b = filas(B, 2027, 2067, pos); h = filas(H, 1931, 1998, pos)
    m = ajustar([(a + b, 1.0), (h, PESO_H)])
    ma = ajustar([(a, 1.0), (h, PESO_H)]); mb = ajustar([(b, 1.0), (h, PESO_H)])
    r1 = corr(pred(ma, b), [v["ovr"] for v in b]); r2 = corr(pred(mb, a), [v["ovr"] for v in a]); rh = corr(pred(m, h), [v["ovr"] for v in h])
    tot.append((r1, r2, rh))
    print(f"{pos:2} R otra liga {r1:.2f}/{r2:.2f} historia {rh:.2f} | " + " ".join(f"{k} {c:+.2f}" for k, c in zip(FEAT, m["b"]) if abs(c) > 0.005))
print("promedio", np.round(np.mean(tot, 0), 3))
