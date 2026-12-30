import os
import json, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calib import *
T = float(sys.argv[1]) if len(sys.argv) > 1 else 30
TJ = float(sys.argv[2]) if len(sys.argv) > 2 else T / 2  # premios de juveniles y suplentes
U1 = float(sys.argv[3]) if len(sys.argv) > 3 else 1450
CEN = [["C"], ["FC", "PF"], ["GF"], ["G"], ["SG"], ["PG"], ["SF"], ["F"]]
CFG = {
    "MVP": (dict(U=U1, p=1.5, puestos=ORD), "MVP", 3, CEN),
    "ROY": (dict(U=1000, T=TJ, p=1.5, puestos=ORD, flags=("rookie",)), "ROY", 3, CEN),
    "All-Rookie": (dict(U=1000, T=TJ, p=1.5, puestos=ORD, flags=("rookie",)), "AllRookie", 5, CEN),
    "DPOY": (dict(U=U1, p=1.5, puestos=["FC", "PF", "GF", "G"]), "DPOY", 3, [["FC", "PF"], ["GF"], ["G"]]),
    "SUB": (dict(U=670, T=TJ, p=1.2, puestos=ORD[1:], flags=("bench",), gpmin=15), "SUB", 3, CEN[1:]),
    "MID": (dict(U=U1, p=1.5, puestos=["G", "SG"]), "MID", 3, [["G"], ["SG"]]),
    "TOTS-D": (dict(U=U1, p=1.5, puestos=["FC", "PF", "GF"]), "TOTSD", 5, [["FC", "PF"], ["GF"]]),
    "TOTS-M": (dict(U=U1, p=1.5, puestos=["G", "SG", "PG"]), "TOTSM", 5, [["G"], ["SG"], ["PG"]]),
    "TOTS-A": (dict(U=U1, p=1.5, puestos=["SF", "F"]), "TOTSA", 5, [["SF"], ["F"]]),
}
out = {}
for nombre, (cfg, mn, n, grupos) in CFG.items():
    t_ = cfg.get("T", T)
    k, e, obj = calibrar(cfg, t_, mn, n, grupos)
    c, rk, club = reparto(cfg, k, t_, n)
    c1, rk1, club1 = reparto(cfg, k, t_, 1)
    t = sum(c.values())
    out[nombre] = k
    print(f"{nombre:10} error {e:.2f} | k " + " ".join(f"{p} {k[p]:+.1f}" for p in cfg["puestos"]) )
    print(f"           sale  " + " ".join(f"{p} {100*c[p]/t:.0f}" for p in cfg["puestos"]) + " | meta " + " ".join(f"{p} {100*obj[p]:.0f}" for p in cfg["puestos"]))
    rk1 = np.array(rk1); club1 = np.array(club1)
    print(f"           ganador: OVR 1.º {100*np.mean(rk1==1):.0f}% top3 {100*np.mean(rk1<=3):.0f}% top10 {100*np.mean(rk1<=10):.0f}% | club 1.º {100*np.mean(club1==1):.0f}% top3 {100*np.mean(club1<=3):.0f}%")
json.dump({"T": T, "TJ": TJ, "U1": U1, "k": out}, open(F + f"k-T{int(T)}-U{int(U1)}.json", "w"), indent=1)
