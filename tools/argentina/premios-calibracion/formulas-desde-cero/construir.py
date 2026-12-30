# Arma la gala nueva (fórmulas del juego) con el modelo y las ventajas calibradas.
import os
import json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from modelo import modelo, expr_q, ajustar, filas, ORD
from gala import cargar
F = os.environ.get("CARPETA", ".").rstrip("/") + "/"
CAL = json.load(open(F + sys.argv[1]))
T, K = CAL["T"], CAL["k"]
TJ = CAL.get("TJ", T)
U1 = round(CAL.get("U1", 2010) * 43 / 32 / 5) * 5  # umbral del MVP con 43 partidos
M = modelo(0.0)
# Para la final (estadísticas de la serie: sin PER, BPM ni +/- cada 100 posesiones):
# el mismo ajuste con el +/- por partido cada 90'
A = cargar("sim2040.json"); B = cargar("sim2068.json")
for por in (A, B):
    for S in por.values():
        for v in S.values():
            v["pm90"] = v["pm"]  # pm ya es por partido
MS = {}
SER = ["pm90", "pts90", "ast90", "stl90", "blk90", "drb90", "orb90", "tov90"]
import modelo as mm
mm.SIGNO["pm90"] = 1
for pos in ORD:
    MS[pos] = ajustar([(filas(A, 2027, 2039, pos) + filas(B, 2027, 2067, pos), 1.0)], SER)
mm.VAR["pm90"] = "pm"
BASE = 40
FUERA = "-1000 + 0*gp"
def armar(partidos):
    e = lambda m: round(m * partidos / 43 / 5) * 5  # umbrales calibrados con 43 partidos
    P = lambda U, p: f"min(1, gp*min/{e(U)})^{p}"
    def temp(pos, k, U=None, p=1.5, equipo=True, t_=None):
        U = U or U1
        tt = T if t_ is None else t_
        t = f" + {tt:g}*(winp - 0.5)" if equipo and tt else ""
        kk = f" {'+' if k >= 0 else '-'} {abs(k):g}" if k else ""
        return f"{P(U, p)} * ({expr_q(M[pos])} - {BASE}{kk}{t})"
    def por(puestos, f):
        return {p: (f(p) if p in puestos else FUERA) for p in ORD}
    def principal(p, fb):
        return dict(formula=fb[p], formulaByPos=fb)
    G = []
    pr = lambda sn, n, ss, **r: G.append(dict(shortName=sn, name=n, showStats=ss, **r))
    mvp = por(ORD, lambda p: temp(p, K["MVP"][p]))
    pr("BDO", "Ballon d'Or", "offense", actAs="mvp", **principal("SG", mvp))
    pr("ZPOY", "Player of the Year", "offense", group="conf", **principal("SG", mvp))
    pr("Golden Boot", "Golden Boot", "offense", formula="pts*gp")
    pr("Playmaker Award", "Playmaker of the Year", "offense", formula="ast*gp")
    pr("Golden Glove", "Golden Glove", "defense", **principal("C", por(["C"], lambda p: temp(p, 0, p=1.2))))
    pr("DPOY", "Defender of the Year", "defense", **principal("FC", por(list(K["DPOY"]), lambda p: temp(p, K["DPOY"][p]))))
    pr("ROY", "Breakthrough of the Year", "offense", actAs="roy", rookie=True, **principal("SG", por(ORD, lambda p: temp(p, K["ROY"][p], 1345, t_=TJ))))
    gpmin = round(20 * partidos / 43)
    pr("SUB", "Super Sub of the Year", "offense", bench=True, **principal("F", por(list(K["SUB"]), lambda p: f"min(1, gp/{gpmin}) * " + temp(p, K["SUB"][p], 900, 1.2, t_=TJ))))
    pr("MIP", "Most Improved Player", "offense", mip=True, **principal("SG", por(ORD, lambda p: temp(p, 0, 600, 0.5, equipo=False))))
    for sn, n, ss, p in (("STR", "Striker of the Year", "offense", "F"), ("WNG", "Winger of the Year", "offense", "SF"), ("N10", "Number 10 of the Year", "offense", "PG")):
        pr(sn, n, ss, **principal(p, por([p], lambda q: temp(q, 0))))
    pr("MID", "Midfielder of the Year", "offense", **principal("SG", por(["G", "SG"], lambda p: temp(p, K["MID"][p]))))
    pr("FB", "Full-Back of the Year", "defense", **principal("GF", por(["GF"], lambda p: temp(p, 0))))
    pr("CB", "Center-Back of the Year", "defense", **principal("FC", por(["FC", "PF"], lambda p: temp(p, 0))))
    serie = por(ORD, lambda p: f"min(1, min/45) * ({expr_q(MS[p])} - {BASE}) * (0.5 + won)")
    pr("FMVP", "Finals MVP", "offense", statRange=-1, **principal("SG", serie))
    pr("TOTS-D", "All-Defense", "defense", numTeams=1, **principal("FC", por(["FC", "PF", "GF"], lambda p: temp(p, K["TOTS-D"][p]))))
    pr("TOTS-M", "All-Midfield", "offense", numTeams=1, **principal("G", por(["G", "SG", "PG"], lambda p: temp(p, K["TOTS-M"][p]))))
    pr("TOTS-A", "All-Attack", "offense", numTeams=1, **principal("SF", por(["SF", "F"], lambda p: temp(p, K["TOTS-A"][p]))))
    pr("All-Rookie", "All-Rookie", "offense", numTeams=1, rookie=True, **principal("SG", por(ORD, lambda p: temp(p, K["All-Rookie"][p], 1345, t_=TJ))))
    return G
json.dump(armar(32), open(F + "gala-nueva.json", "w"), ensure_ascii=False, indent=1)
json.dump(armar(43), open(F + "gala-nueva-43.json", "w"), ensure_ascii=False, indent=1)
json.dump({"T": T, "K": K, "BASE": BASE, "Q": M, "Qserie": MS}, open(F + "gala-nueva-param.json", "w"), indent=1)
print(json.load(open(F + "gala-nueva.json"))[0]["formulaByPos"]["F"])
