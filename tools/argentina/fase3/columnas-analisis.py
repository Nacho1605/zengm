# Qué columnas de la carrera se pueden deducir de los datos que vamos a
# tener (fase 3, 02/12/2026). Uso:
#
#   python3 -I tools/argentina/fase3/columnas-analisis.py COLUMNAS.json
#
# COLUMNAS.json sale de columnas-motor.py (ligas simuladas por el usuario).
# Para cada columna, cuánto de su variación (R², de 0 a 1) explica, dentro de
# cada puesto, una regresión lineal con cada juego de datos:
#   A  minutos, goles (puntos) y asistencias por partido, y titularidades
#   B  como A, sin asistencias (los antiguos)
#   C  solo partidos y minutos (defensores y arqueros)
#   A+R, B+R, C+R  lo mismo más el OVR y los 15 ratings (puesto, arquetipos)
# También: la mediana del récord de un partido sobre el promedio (Game Highs).
import json
import sys

import numpy as np

D = json.load(open(sys.argv[1]))
C = D["columnas"]
X = {c: np.array([f[i] if f[i] is not None else np.nan for f in D["filas"]], dtype=float) for i, c in enumerate(C) if c not in ("liga", "pos")}
pos = np.array([f[C.index("pos")] for f in D["filas"]])
gp = X["gp"]
pg = lambda k: X[k] / gp
seguro = lambda a, b: np.where(b > 0, a / np.where(b > 0, b, 1), np.nan)

RAT = ["ovr", "hgt", "stre", "spd", "jmp", "endu", "ins", "dnk", "ft", "fg", "tp", "oiq", "diq", "drb", "pss", "reb"]
base = {
    "A": [pg("min"), pg("pts"), pg("ast"), seguro(X["gs"], gp)],
    "B": [pg("min"), pg("pts"), seguro(X["gs"], gp)],
    "C": [gp, pg("min"), seguro(X["gs"], gp)],
}
rat = [X[k] for k in ["ovr"]] + [X["r_" + k] for k in RAT[1:]]
juegos = {**base, **{k + "+R": v + rat for k, v in base.items()}}

objetivos = {
    "FGA por partido": pg("fga"), "FG%": seguro(X["fg"], X["fga"]),
    "3PA por partido": pg("tpa"), "3P%": seguro(X["tp"], X["tpa"]),
    "FTA por partido": pg("fta"), "FT%": seguro(X["ft"], X["fta"]),
    "ORB por partido": pg("orb"), "DRB por partido": pg("drb"),
    "TOV por partido": pg("tov"), "STL por partido": pg("stl"), "BLK por partido": pg("blk"),
    "BA por partido": pg("ba"), "PF por partido": pg("pf"), "+/- por partido": pg("pm"),
    "Tiros At Rim (parte de FGA)": seguro(X["fgaAtRim"], X["fga"]), "Low Post (parte)": seguro(X["fgaLowPost"], X["fga"]),
    "Mid-Range (parte)": seguro(X["fgaMidRange"], X["fga"]), "At Rim %": seguro(X["fgAtRim"], X["fgaAtRim"]),
    "DD por partido": pg("dd"), "TD por partido": pg("td"),
    "PER": X["per"], "EWA por partido": pg("ewa"), "AST%": X["astp"], "BLK%": X["blkp"], "DRB%": X["drbp"],
    "ORB%": X["orbp"], "STL%": X["stlp"], "TRB%": X["trbp"], "USG%": X["usgp"], "ORtg": X["ortg"], "DRtg": X["drtg"],
    "+/- cada 100": X["pm100"], "On-Off": X["onOff100"], "OWS por partido": pg("ows"), "DWS por partido": pg("dws"),
    "OBPM": X["obpm"], "DBPM": X["dbpm"], "VORP por partido": pg("vorp"),
    "Asistencias por partido": pg("ast"),
}


def r2(y, feats, m):
    Z = np.column_stack([f[m] for f in feats] + [np.ones(m.sum())])
    ok = np.isfinite(Z).all(1) & np.isfinite(y[m])
    Z, yy = Z[ok], y[m][ok]
    if len(yy) < 50 or yy.std() == 0:
        return np.nan, 0
    b, *_ = np.linalg.lstsq(Z, yy, rcond=None)
    return 1 - ((yy - Z @ b) ** 2).sum() / ((yy - yy.mean()) ** 2).sum(), len(yy)


print(f"{len(gp)} temporadas de jugador (10 partidos o más, un club)\n")
print("| Columna | " + " | ".join(juegos) + " |")
print("|---|" + "---|" * len(juegos))
for nombre, y in objetivos.items():
    vals = []
    for k, feats in juegos.items():
        s = n = 0
        for g in sorted(set(pos)):
            v, k_ = r2(y, feats, pos == g)
            if k_ and np.isfinite(v):
                s += v * k_
                n += k_
        vals.append(s / n if n else np.nan)
    print(f"| {nombre} | " + " | ".join(f"{v:.2f}" if np.isfinite(v) else "—" for v in vals) + " |")

print("\nRécord de un partido sobre el promedio de la temporada (mediana; 10% y 90%):")
for k in ["pts", "ast", "orb", "drb", "stl", "blk", "tov", "pf", "min", "fg", "fga", "ft", "fta", "tp", "tpa"]:
    mx = X[k + "Max"]
    r = seguro(mx, pg(k))
    r = r[np.isfinite(r)]
    print(f"  {k}: {np.median(r):.2f} ({np.quantile(r, .1):.2f}-{np.quantile(r, .9):.2f})")
