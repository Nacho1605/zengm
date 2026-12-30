# Modelo de las fórmulas nuevas: nivel estimado de cada puesto (Q, en la escala
# del OVR) con los números del motor, ajustado en las dos ligas simuladas del
# usuario y, con menos peso, en la historia del archivo.
import os
import json, sys, numpy as np
from scipy.optimize import lsq_linear
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gala import cargar
ORD = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
FEAT = ["pm100", "pts90", "ast90", "stl90", "blk90", "drb90", "orb90", "tov90", "dbpm", "obpm", "per", "drtg", "tsp"]
SIGNO = {"pm100": 1, "onOff100": 1, "usgp": 1, "pts90": 1, "ast90": 1, "stl90": 1, "blk90": 1, "drb90": 1, "orb90": 1, "tov90": -1, "dbpm": 1, "obpm": 1, "per": 1, "drtg": -1, "ortg": 1, "tsp": 1}
def x(v, k):
    if k.endswith("90"):
        return v[k[:-2]] / max(v["_min"], 1) * 90
    return v[k]
def filas(por, desde, hasta, pos, minimo=0.5):
    return [v for s in range(desde, hasta + 1) for v in por.get(s, {}).values() if v["pos"] == pos and v["minTot"] >= minimo * v["teamGp"] * 90 and v["ovr"] is not None]
def ajustar(grupos, feat=FEAT, lam=0.02):
    rows = [v for g, w in grupos for v in g]
    X = np.array([[x(v, k) for k in feat] for v in rows], float)
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Zs, ys = [], []
    for g, w in grupos:
        if not g or w == 0: continue
        Xg = (np.array([[x(v, k) for k in feat] for v in g], float) - mu) / sd
        yg = np.array([v["ovr"] for v in g], float)
        f = np.sqrt(w / len(g))
        Zs.append(np.hstack([Xg, np.ones((len(g), 1))]) * f); ys.append(yg * f)
    Z = np.vstack(Zs + [np.hstack([np.sqrt(lam) * np.eye(len(feat)), np.zeros((len(feat), 1))])]); y = np.concatenate(ys + [np.zeros(len(feat))])
    lo = [0 if SIGNO[k] > 0 else -np.inf for k in feat] + [-np.inf]; hi = [np.inf if SIGNO[k] > 0 else 0 for k in feat] + [np.inf]
    r = lsq_linear(Z, y, bounds=(lo, hi))
    b = r.x[:-1] / sd; c = r.x[-1] - (r.x[:-1] / sd) @ mu
    return {k: float(bk) for k, bk in zip(feat, b) if abs(bk * sd[feat.index(k)]) > 0.02}, float(c)
def modelo(peso_h=0.0, feat=FEAT):
    A = cargar("sim2040.json"); B = cargar("sim2068.json"); H = cargar("hist.json")
    M = {}
    for pos in ORD:
        a = filas(A, 2027, 2039, pos); b = filas(B, 2027, 2067, pos); h = filas(H, 1931, 1998, pos) + filas(H, 2026, 2026, pos)
        M[pos] = ajustar([(a + b, 1.0), (h, peso_h)], feat)
    return M
# Expresión de Q para las fórmulas del juego
VAR = {"pts90": "pts", "ast90": "ast", "stl90": "stl", "blk90": "blk", "drb90": "drb", "orb90": "orb", "tov90": "tov"}
def expr_q(m, dec=3):
    coefs, c = m
    partes = [f"{c:.2f}"]
    for k, b in coefs.items():
        t = f"{VAR[k]}*90/max(min, 1)" if k in VAR else k
        partes.append(f"{'+' if b >= 0 else '-'} {abs(b):.{dec}f}*{t}")
    return "(" + " ".join(partes) + ")"
def q(m, v):
    coefs, c = m
    return c + sum(b * x(v, k) for k, b in coefs.items())
if __name__ == "__main__":
    M = modelo(float(sys.argv[1]) if len(sys.argv) > 1 else 0.0)
    json.dump(M, open(F + "modelo.json", "w"), indent=1)
    for pos in ORD:
        print(pos, expr_q(M[pos]))
