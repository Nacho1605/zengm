# Quiénes pueden ganar el ROY (y el All-Rookie), el SUB y el MIP en cada
# temporada de 1931-1998 (26/12/2026), con las reglas del usuario; las leen
# premios-formula.ts, premios-revision2.py, premios-coherencia.py y
# premios-lugares.ts (este último en el armado, del archivo de la vuelta
# anterior: los pid de los históricos no cambian si no cambian las tandas).
#
# - Debutantes (ROY y All-Rookie): primera temporada en la liga. En 1931, la
#   primera de la liga, los de 21 años o menos, salvo lo que dice el usuario
#   (premios/fuente/debutantes-1931.json: Pacheco debutó en 1931, Varallo en
#   1928 y Guaita en 1929, en la Primera amateur) y los que debutaron en
#   Primera antes de 1931 según su draft ("draftAnioAntes" antes de 1930 con
#   un club del archivo en historicos/desde-juego.json: el draft es el año
#   anterior al debut). El que debutó en la Primera amateur no es debutante
#   en ningún año.
# - SUB (el usuario, 26/12/2026): "será necesario tener, como titular, menos
#   de 2/5 de los partidos totales del equipo para catalogar como SUB, o una
#   cantidad sin límite de partidos siempre y cuando el 50% de los mismos haya
#   entrado desde el banco"; el que llegó o se fue a mitad de año, con los
#   partidos de su club durante su estadía (premios/estadia-1931-1998.json,
#   de premios-estadia.py). Con un sexto de los partidos del año como mínimo,
#   como antes. En 1990-1991 y 1993-1997 las titularidades son estimadas por
#   los partidos del año (anuario_eg.py). Además, como antes, no es suplente
#   el titular habitual que se perdió partidos (el 60 % o más de los partidos
#   de su club el año anterior y el siguiente, o sin año siguiente en la liga:
#   lesión, Selección o se fue al exterior a mitad de año, como Moreno 1944,
#   Di Stéfano 1949 o Passarella 1978) ni el que llegó a mitad de año de afuera
#   de la liga (sin año anterior, 23 años o más y titular habitual el año
#   siguiente): en los años de un solo torneo no hay planilla por torneo para
#   ver la estadía.
# - MIP (el usuario, 26/12/2026: "destinado a un jugador en ascenso que
#   hubiera experimentado una mejora notable —y no a alguien que hubiera
#   protagonizado un regreso—... el Most Improved evalúa 'las últimas
#   temporadas' y no solo 'la última'"): el OVR del año, el más alto de su
#   carrera hasta ahí (no vuelve a un nivel que ya tuvo) y al menos MEJORA_MIN
#   por encima del promedio de sus últimas temporadas (hasta 3, con 5 partidos
#   o más); con un tercio de los partidos del año. El que ya jugaba en
#   Primera antes de 1931 (no es debutante en 1931) necesita tres temporadas
#   en la liga antes: sus años de antes no están (Seoane 1932).
#
# Uso: python3 -I tools/argentina/premios-elegibles.py ARCHIVO.json [SALIDA.json]
# (por defecto data/argentina/premios/elegibles-1931-1998.json)
import json
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "data/argentina"
ARCHIVO = sys.argv[1]
SALIDA = Path(sys.argv[2]) if len(sys.argv) > 2 else D / "premios/elegibles-1931-1998.json"
DESDE, HASTA = 1931, json.load(open(D / "historicos/ultima-temporada.json"))["ultima"]
MEJORA_MIN = 2
norm = lambda s: " ".join(unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower().split())

L = json.load(open(ARCHIVO))
ABR = {t["tid"]: t["abbrev"] for t in L["teams"]}
nombre = lambda p: " ".join(x for x in (p["firstName"], p["lastName"]) if x)
GCLUB = defaultdict(dict)
for t in L["teams"]:
    for ts in t.get("seasons", []):
        g = (ts.get("won") or 0) + (ts.get("lost") or 0) + (ts.get("tied") or 0) + (ts.get("otl") or 0)
        if g:
            GCLUB[ts["season"]][t["tid"]] = g
EST = json.load(open(D / "premios/estadia-1931-1998.json"))["temporadas"]
DEB = json.load(open(D / "premios/fuente/debutantes-1931.json"))
DJ = json.load(open(D / "historicos/desde-juego.json"))["jugadores"]
amateur = {norm(k.split(" (")[0]) for k, v in DJ.items() if isinstance(v, dict) and v.get("draftAnioAntes", 9999) < 1930 and v.get("draftClub")}
amateur |= {norm(x["nombre"]) for x in DEB["noDebutantes"]}
si_1931 = {norm(x["nombre"]) for x in DEB["debutantes"]}

T = defaultdict(dict)  # s -> pid -> {gp, gs, tids}
OVR = {}
primera = {}
P = {}
for p in L["players"]:
    rat = {r["season"]: r["ovr"] for r in p.get("ratings", [])}
    for r in p.get("stats", []):
        if r["playoffs"] or not r.get("gp"):
            continue
        primera[p["pid"]] = min(primera.get(p["pid"], 9999), r["season"])
        s = r["season"]
        if s < DESDE or s > HASTA or s not in rat:
            continue
        P[p["pid"]] = p
        x = T[s].setdefault(p["pid"], {"gp": 0, "gs": 0, "tids": defaultdict(lambda: [0, 0])})
        x["gp"] += r["gp"]
        x["gs"] += r.get("gs") or 0
        x["tids"][r["tid"]][0] += r["gp"]
        x["tids"][r["tid"]][1] += r.get("gs") or 0
        OVR[(p["pid"], s)] = rat[s]


def debutante(pid, s):
    if primera[pid] != s:
        return False
    n = norm(nombre(P[pid]))
    if n in amateur and primera[pid] <= 1935:
        return False
    if s > 1931 or n in si_1931:
        return True
    return s - P[pid]["born"]["year"] <= 21


usadas = set()


def estadia(pid, s, tid):
    e = EST.get(str(s), {}).get(ABR[tid], {}).get(norm(nombre(P[pid])))
    if e and not e.get("ambiguo"):
        usadas.add((s, ABR[tid], norm(nombre(P[pid]))))
        return e["estadia"]
    return GCLUB[s].get(tid)


def cuota(q, t):
    x = T.get(t, {}).get(q)
    if not x:
        return None
    tid = max(x["tids"], key=lambda k: x["tids"][k][0])
    return x["gp"] / max(GCLUB[t].get(tid, x["gp"]), 1)


def falto(q, s):
    a, b = cuota(q, s - 1), cuota(q, s + 1)
    if a is not None and a >= 0.6 and (b is None or b >= 0.6):
        return True
    return a is None and s - P[q]["born"]["year"] >= 23 and b is not None and b >= 0.6


salida = {}
for s in range(DESDE, HASTA + 1):
    d = T.get(s)
    if not d:
        continue
    G = max(GCLUB[s].values())
    deb = sorted(q for q in d if debutante(q, s))
    sub = []
    for q, x in d.items():
        est = sum(estadia(q, s, tid) or gp for tid, (gp, gs) in x["tids"].items())
        if x["gp"] >= G / 6 and (x["gs"] < 0.4 * est or x["gp"] - x["gs"] >= 0.5 * x["gp"]) and not falto(q, s):
            sub.append(q)
    mip = []
    for q, x in d.items():
        if x["gp"] < G / 3:
            continue
        prev = sorted(t for t in range(DESDE, s) if q in T.get(t, {}))
        if not prev:
            continue
        if primera[q] == 1931 and not debutante(q, 1931) and len(prev) < 3:
            continue
        o = OVR[(q, s)]
        if o <= max(OVR[(q, t)] for t in prev):
            continue
        rec = [t for t in prev if T[t][q]["gp"] >= 5][-3:] or prev[-3:]
        if o - sum(OVR[(q, t)] for t in rec) / len(rec) >= MEJORA_MIN:
            mip.append(q)
    salida[str(s)] = {"ROY": deb, "SUB": sorted(sub), "MIP": sorted(mip)}

# Tus decisiones (premios/decisiones-usuario.json, 26/12/2026 (2)): en 1931 los
# candidatos del ROY son los cinco del All-Rookie de la v3.11.0 ("En 1931 es
# imposible establecer con claridad la cuestión de los rookies"), y el ROY, el
# SUB o el MIP que fijaste es candidato (Gorosito, SUB 1986)
DECISIONES = json.load(open(D / "premios/decisiones-usuario.json"))["temporadas"]
TID = {v: k for k, v in ABR.items()}


def resolver(s, nom, cl):
    c = [q for q in T.get(s, {}) if norm(nombre(P[q])) == norm(nom) and TID.get(cl) in T[s][q]["tids"]]
    if len(c) != 1:
        raise SystemExit(f"{s}: no encuentro a {nom} ({cl}) de decisiones-usuario.json")
    return c[0]


for st, v in DECISIONES.items():
    if st not in salida:
        continue
    s = int(st)
    # (solo en 1931: el All-Rookie fijo de otro año, como el de 1992 del 30/12/2026,
    # no cambia los candidatos del ROY)
    if v.get("All-Rookie") and s == 1931:
        salida[st]["ROY"] = sorted({resolver(s, n, c) for n, c in v["All-Rookie"]})
    for k in ("ROY", "SUB", "MIP"):
        if k in v and not isinstance(v[k][0], list):
            q = resolver(s, *v[k])
            if q not in salida[st][k]:
                salida[st][k] = sorted(salida[st][k] + [q])

sin_usar = sum(len(v) for s, cs in EST.items() for ab, v in cs.items()) - len(usadas)
json.dump({"_nota": "Quiénes pueden ganar el ROY (y el All-Rookie), el SUB y el MIP en cada temporada (pid del archivo): reglas en el encabezado de "
           "tools/argentina/premios-elegibles.py (26/12/2026). La leen premios-formula.ts, premios-revision2.py, premios-coherencia.py y premios-lugares.ts.",
           "archivo": Path(ARCHIVO).name, "temporadas": salida}, open(SALIDA, "w"), ensure_ascii=False)
n = {k: sum(len(v[k]) for v in salida.values()) for k in ("ROY", "SUB", "MIP")}
print(f"{len(salida)} temporadas; candidatos ROY {n['ROY']}, SUB {n['SUB']}, MIP {n['MIP']}; estadías parciales sin su jugador en el archivo: {sin_usar}")
