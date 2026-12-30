# Calibra las fórmulas nuevas: peso del equipo (T) y ventaja por puesto (k) de
# cada premio que mezcla puestos, para que en las 54 temporadas simuladas los
# ganadores se repartan por puesto como los premios del usuario (1967-2026).
import os
import json, sys, numpy as np, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gala import cargar
from modelo import modelo, q, ORD
F = os.environ.get("CARPETA", ".").rstrip("/") + "/"
M = modelo(0.0)
METAS = json.load(open(F + "metas.json"))
BASE = 40.0
temporadas = []
for liga, h in (("sim2040.json", 2039), ("sim2068.json", 2067)):
    por = cargar(liga)
    for s in range(2027, h + 1):
        vs = list(por[s].values())
        d = dict(pos=np.array([ORD.index(v["pos"]) for v in vs]), Q=np.array([q(M[v["pos"]], v) for v in vs]),
                 minTot=np.array([v["minTot"] for v in vs]), gp=np.array([v["gp"] for v in vs]), winp=np.array([v["winp"] for v in vs]),
                 rookie=np.array([v["rookie"] for v in vs]), bench=np.array([v["bench"] for v in vs]), ovr=np.array([v["ovr"] for v in vs], float),
                 tid=np.array([v["tidUlt"] for v in vs]))
        # puesto del club por % de victorias
        cl = {}
        for t, w in zip(d["tid"], d["winp"]): cl[t] = w
        d["rkClub"] = np.array([1 + sum(1 for w2 in cl.values() if w2 > w + 1e-9) for w in d["winp"]])
        temporadas.append(d)
def puntajes(d, U, p, k, T, puestos, flags=(), gpmin=None):
    P = np.minimum(1, d["minTot"] / U) ** p
    if gpmin: P = P * np.minimum(1, d["gp"] / gpmin)
    kk = np.array([k.get(ORD[i], 0.0) for i in d["pos"]])
    sc = P * (d["Q"] - BASE + kk + T * (d["winp"] - 0.5))
    ok = np.isin(d["pos"], [ORD.index(x) for x in puestos])
    if "rookie" in flags: ok &= d["rookie"]
    if "bench" in flags: ok &= d["bench"]
    sc = np.where(ok, sc, -np.inf)
    return sc
def reparto(cfg, k, T, n):
    c = collections.Counter(); rk = []; club = []
    for d in temporadas:
        sc = puntajes(d, cfg["U"], cfg["p"], k, T, cfg["puestos"], cfg.get("flags", ()), cfg.get("gpmin"))
        idx = np.argsort(-sc)[:n]
        idx = [i for i in idx if np.isfinite(sc[i])]
        for i in idx: c[ORD[d["pos"][i]]] += 1
        if idx:
            i = idx[0]; club.append(d["rkClub"][i])
            # puesto por OVR del ganador entre los elegibles con la mitad de los minutos
            ok = np.isfinite(sc) & (d["minTot"] >= 0.5 * 32 * 90)
            rk.append(1 + int(np.sum(d["ovr"][ok] > d["ovr"][i])))
    return c, rk, club
def meta(nombre, puestos):
    m = METAS.get(nombre, {})
    v = {p: m.get(p, 0) + 0.5 for p in puestos}
    t = sum(v.values()); return {p: v[p] / t for p in puestos}
def error(c, objetivo, grupos):
    t = sum(c.values()) or 1
    return sum(abs(sum(c[p] for p in g) / t - sum(objetivo[p] for p in g)) for g in grupos)
def calibrar(cfg, T, nombre, n, grupos, pasos=(4, 2, 1, 0.5)):
    objetivo = meta(nombre, cfg["puestos"])
    k = {p: 0.0 for p in cfg["puestos"]}
    mejor = error(reparto(cfg, k, T, n)[0], objetivo, grupos)
    for paso in pasos:
        mejoro = True
        while mejoro:
            mejoro = False
            for g in grupos:
                for sgn in (1, -1):
                    k2 = dict(k)
                    for p in g: k2[p] += sgn * paso
                    e = error(reparto(cfg, k2, T, n)[0], objetivo, grupos)
                    if e < mejor - 1e-9:
                        mejor, k, mejoro = e, k2, True
    # el promedio de las ventajas en 0 (solo importan las diferencias)
    m = np.mean([k[p] for p in cfg["puestos"]])
    k = {p: round(v - m, 2) for p, v in k.items()}
    return k, mejor, objetivo
if __name__ == "__main__":
    CEN = [["C"], ["FC", "PF"], ["GF"], ["G"], ["SG"], ["PG"], ["SF"], ["F"]]
    MVP = dict(U=2010, p=1.5, puestos=ORD)
    for T in (0, 10, 20, 30, 40, 60):
        c, rk, club = reparto(MVP, {}, T, 1)
        print(f"T={T:3} sin ventajas | MVP: club 1.º {100*np.mean(np.array(club)==1):.0f}% top3 {100*np.mean(np.array(club)<=3):.0f}% | OVR 1.º {100*np.mean(np.array(rk)==1):.0f}% top3 {100*np.mean(np.array(rk)<=3):.0f}% top10 {100*np.mean(np.array(rk)<=10):.0f}% | " + " ".join(f"{p} {c[p]}" for p in ORD if c[p]))
