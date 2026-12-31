# Segunda revisión de los premios de 1931-1989 (13/12/2026). El usuario:
# "hacemos una segunda revisión extensiva de los premiados no guiándose
# únicamente por el OVR" y "Yo me refería a los premiados de 1931-1989, no
# solo de 1985". Sus notas sobre las menciones del 12/12: usar la lista
# mundial, usar mis listas anteriores (no solo el OVR) y no poner
# mediocampistas ofensivos en el DPOY (José María Minella).
#
# No toca el archivo ni premios/a-mano.json: escribe un MD con cada premio
# (el ganador con sus números, si queda o hay duda, y las menciones 2 a 5 que
# propongo) y un JSON con la propuesta, para aplicarla solo si el usuario la
# acepta.
#
# Uso:
#   python3 -I tools/argentina/premios-revision2.py ARCHIVO.json DATOS.json SALIDA.md PROPUESTA.json [LECTURAS.json]
# DATOS.json: el de premios-revision2-datos.py.
#
# La lectura de cada premio está explicada en el MD (sección "Cómo leí cada
# premio"), en el mismo orden que el código.
import json
import os
import re
import statistics
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "data/argentina"
ARCHIVO, DATOS, SALIDA, PROPUESTA = sys.argv[1:5]
# (17/12) Con un quinto argumento, también el orden de la lectura de cada premio
# y año (para la revisión combinada con las fórmulas, premios-combinada.py)
LECTURAS = sys.argv[5] if len(sys.argv) > 5 else None
L = json.load(open(ARCHIVO))
X = json.load(open(DATOS))
norm = lambda s: " ".join(unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower().replace("'", " ").replace("-", " ").split())
f1 = lambda x: f"{x:.1f}".replace(".", ",")
f2 = lambda x: f"{x:.2f}".replace(".", ",")
# (25/12/2026: hasta 1998, con 1990-1998 de premios-revision2-datos.py; el
# usuario: "amplialo hasta 1998 con la lectura de El Gráfico")
HASTA = json.load(open(Path(__file__).resolve().parents[2] / "data/argentina/historicos/ultima-temporada.json"))["ultima"]

# ---------------------------------------------------------------------------
# 1. El archivo: jugadores, OVR y puesto de cada temporada, premios
ab = {t["tid"]: t["abbrev"] for t in L["teams"]}
P = {p["pid"]: p for p in L["players"]}
nombre = lambda p: " ".join(x for x in (p["firstName"], p["lastName"]) if x)
RAT = {}  # (pid, s) -> (ovr, pos)
for p in L["players"]:
    for r in p.get("ratings", []):
        if r["season"] <= HASTA:
            RAT[(p["pid"], r["season"])] = (r["ovr"], r["pos"])
AST = Counter()  # (pid, s) -> asistencias del archivo, temporada regular
for p in L["players"]:
    for r in p.get("stats", []):
        if not r.get("playoffs") and r["season"] >= 1990:
            AST[(p["pid"], r["season"])] += r.get("ast", 0)
CORTO = {"BDO": "MVP", "Ballon d'Or": "MVP", "GoldenBoot": "Golden Boot", "PlaymakerAward": "Playmaker", "PMK": "Playmaker", "GoldenGlove": "Golden Glove",
         "TOTSD": "TOTS-D", "TOTSM": "TOTS-M", "TOTSA": "TOTS-A", "AllRookie": "All-Rookie", "TOTSR": "All-Rookie"}
GANA = defaultdict(lambda: defaultdict(list))  # s -> premio -> [(rank, pid)]
for p in L["players"]:
    for a in p.get("awards", []):
        if a["season"] <= HASTA and a.get("shortName"):
            q = CORTO.get(a["shortName"], a["shortName"])
            GANA[a["season"]][q].append((a.get("rank", 1), p["pid"]))
for s in GANA:
    for q in GANA[s]:
        GANA[s][q].sort()

# ---------------------------------------------------------------------------
# 2. De la planilla al archivo: cada nombre de las planillas, por temporada y
# club, a su jugador (las tandas guardan el nombre de la planilla y su carrera)
idx = {}
por_nombre = defaultdict(list)
for p in L["players"]:
    por_nombre[norm(nombre(p))].append(p)
for f in sorted((D / "historicos").glob("tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        pid = e.get("pid")
        if pid is None:
            temps = {c["temporada"] for c in e["carrera"]}
            c = [p for p in por_nombre.get(norm(f"{e['nombre']} {e['apellido']}"), []) if any((p["pid"], t) in RAT for t in temps)]
            if c:
                pid = min(c, key=lambda p: abs(p["born"]["year"] - e["nacimiento"]))["pid"]
        if pid is None:
            continue
        for c in e["carrera"]:
            idx[(e["anuario"], c["temporada"], c["clubAnuario"])] = pid
CLUB_TXT = {c["ab"]: c["club"] for c in X["clubes"]}
CL = {(c["s"], c["club"]): c for c in X["clubes"]}
J = []  # una fila por jugador y temporada, con su pid
sin_pid = Counter()
for x in X["jugadores"]:
    pid = next((idx[(x["n"], x["s"], cl)] for cl in sorted(x["clubes"], key=lambda c: -x["clubes"][c]) if (x["n"], x["s"], cl) in idx), None)
    if pid is None:
        sin_pid[x["s"]] += 1
        continue
    if (pid, x["s"]) not in RAT:
        sin_pid[x["s"]] += 1
        continue
    x["pid"] = pid
    x["ovr"], x["pos"] = RAT[(pid, x["s"])]
    c = CL[(x["s"], x["club"])]
    # con dos clubes el mismo año, los partidos del que más jugó (sumados, el
    # que pasó de un club a otro quedaba con media temporada)
    x["club_pj"] = max(max(CL[(x["s"], k)]["pj"] for k in x["clubes"]), 1)
    x["cuota"] = x["min"] / (x["club_pj"] * 90)
    x["c"] = c
    J.append(x)
POR_S = defaultdict(list)
for x in J:
    POR_S[x["s"]].append(x)
# Un jugador con dos filas el mismo año (dos nombres en la planilla): la de más minutos
for s, xs in POR_S.items():
    m = {}
    for x in xs:
        if x["pid"] not in m or x["min"] > m[x["pid"]]["min"]:
            m[x["pid"]] = x
    POR_S[s] = list(m.values())
FILA = {(x["pid"], x["s"]): x for xs in POR_S.values() for x in xs}


def titular_que_falto(pid, s):
    a, b = FILA.get((pid, s - 1)), FILA.get((pid, s + 1))
    return a is not None and a["pj"] / a["club_pj"] >= 0.6 and (b is None or b["pj"] / b["club_pj"] >= 0.6)
# Candidatos del ROY, el SUB y el MIP (26/12/2026): los de
# premios/elegibles-1931-1998.json (premios-elegibles.py, las reglas del
# usuario; ELEGIBLES=ARCHIVO en el entorno para otro)
_EL = Path(os.environ.get("ELEGIBLES", D / "premios/elegibles-1931-1998.json"))
ELEG = {int(t): {k: set(v) for k, v in x.items()} for t, x in json.load(open(_EL))["temporadas"].items()} if _EL.exists() else {}
DEBUT = {}
for x in J:
    DEBUT[x["pid"]] = min(DEBUT.get(x["pid"], 9999), x["s"])

# ---------------------------------------------------------------------------
# 3. La lista mundial (los 23 mejores del mundo de cada año): la lista N es de
# temporada europea. Hasta 1984 cubre media temporada N-1 y media N; la de 1985,
# media 1984 y la 1985 entera (el Nacional); desde 1986, la N entera.
MUNDIAL = json.load(open(D / "premios/fuente/lista-mundial-1920-1994.json"))["anios"]
CL_MUNDIAL = {"Estudiantes de La Plata": "Estudiantes (LP)", "Racing Club": "Racing Club"}
OTRO_NOMBRE = {("DOMINGOS da Guia", ""): ("DA GUIA", "Domingos"), ("ARICO SUÁREZ", "Pedro"): ("SUAREZ", "Pedro"),
               ("CORBATTA", "Omar"): ("CORBATTA", "Oreste")}


def cobertura(N):
    if N <= 1984:
        return [(N - 1, 0.5), (N, 0.5)]
    if N == 1985:
        return [(1984, 0.5), (1985, 1.0)]
    return [(N, 1.0)]


LISTA = defaultdict(list)  # (s, pid) -> [(N, lugar en el podio o None, peso)]
LISTA_SIN = []
for k, v in MUNDIAL.items():
    N = int(k)
    for y in v["jugadores"]:
        if y["liga"] != "ARG":
            continue
        cob = [(s, w) for s, w in cobertura(N) if 1931 <= s <= HASTA]
        if not cob:
            continue
        club = CL_MUNDIAL.get(y["club"], y["club"])
        ap, no = OTRO_NOMBRE.get((y["apellido"], y["nombre"]), (y["apellido"], y["nombre"]))
        ap, pn = norm(ap).split(), norm(no).split()
        halló = False
        for s, w in cob:
            for x in POR_S.get(s, []):
                a_ap, _, a_no = x["n"].partition(",")
                if club not in x["clubes"] or ap[0] not in norm(a_ap).split() or (pn and pn[0] not in norm(a_no).split()):
                    continue
                lugar = next((i + 1 for i, pp in enumerate(v["podio"]) if ap[0] in norm(pp).split() and (not pn or pn[0] in norm(pp).split())), None)
                LISTA[(s, x["pid"])].append((N, lugar, w))
                halló = True
        if not halló:
            LISTA_SIN.append(f"lista {N}: {y['nombre']} {y['apellido']} ({y['club']})")
for x in J:
    ls = LISTA.get((x["s"], x["pid"]), [])
    x["lista"] = ls
    x["lista_w"] = sum(w for _, _, w in ls)
    x["podio"] = sum(w for _, pp, w in ls if pp)

# ---------------------------------------------------------------------------
# 4. Mis listas anteriores: la propuesta de 1967-1989 (07/12), con los cinco
# candidatos de cada premio y las menciones, en orden
PROP = defaultdict(dict)  # s -> premio -> [nombre normalizado (club)]
QP = {"BDO": "MVP", "Golden Glove": "Golden Glove", "DPOY": "DPOY", "CB": "CB", "FB": "FB", "MID": "MID", "N10": "N10", "WNG": "WNG",
      "STR": "STR", "ROY": "ROY", "MIP": "MIP", "Playmaker": "Playmaker", "SUB": "SUB", "Golden Boot": "Golden Boot", "FMVP": "FMVP"}
s_act = q_act = None
for lin in (D / "premios/propuesta-1967-1989-2026-12-07.md").read_text().splitlines():
    m = re.match(r"^## (\d{4})$", lin)
    if m:
        s_act, q_act = int(m.group(1)), None
        continue
    m = re.match(r"^\*\*(BDO|Golden Glove|DPOY|CB|FB|MID|N10|WNG|STR|ROY|MIP|Playmaker|SUB|Golden Boot|FMVP)\b", lin)
    if m and s_act:
        q_act = QP[m.group(1)]
        PROP[s_act][q_act] = []
        continue
    if lin.startswith("### ") or lin.startswith("**TOTS") or lin.startswith("**All"):
        q_act = None
    if q_act and s_act:
        m = re.match(r"^\d+\. \*\*(.+?) \(([A-Z]{3})\)", lin)
        if m:
            PROP[s_act][q_act].append((norm(m.group(1)), m.group(2)))
        elif lin.startswith("- Menciones:"):
            for nm, cl in re.findall(r"([^;:]+?) \(([A-Z]{3})\)", lin[len("- Menciones:"):]):
                PROP[s_act][q_act].append((norm(nm), cl))


def lugar_prop(x, q):
    """Lugar en mi propuesta del 07/12 (1967-1989): 1 a 5, menciones 6; None si no estaba."""
    lst = PROP.get(x["s"], {}).get(q)
    if not lst:
        return None
    a_ap, _, a_no = x["n"].partition(",")
    nn = norm(f"{a_no} {a_ap}")
    for i, (nm, cl) in enumerate(lst):
        if nm == nn and cl == x["ab"]:
            return min(i + 1, 6)
    return None


# Playmaker 1967-1989: los candidatos y menciones del 09/12, en orden (pases
# estimados: "no los uses como regla de oro", el usuario)
PM67 = {int(k): [(e["anuario"], e["club"]) for e in v] for k, v in
        json.load(open(D / "premios/playmaker-candidatos-1967-1989.json"))["temporadas"].items()}
# BDO 1967-1989 que vienen del Olimpia de Plata (el usuario, PD4 de su lista
# del 07/12: "la mayoría de los BDO –salvo el de 1987...– vienen del premio
# Olimpia de Plata"): los de esa lista que siguen igual
OLIMPIA = {}
s_act = None
for lin in (D / "premios/listas/2026-12-07-15-1967-1989.txt").read_text().splitlines():
    m = re.match(r"^PREMIOS (\d{4})", lin)
    if m:
        s_act = int(m.group(1))
    m = re.match(r"^BDO: (.+) \(([A-Z]{3})\)", lin)
    if m and s_act and s_act != 1987:
        OLIMPIA[s_act] = (norm(m.group(1)), m.group(2))


def es_olimpia(s, pid):
    if s not in OLIMPIA or pid is None:
        return False
    nm, cl = OLIMPIA[s]
    x = FILA.get((pid, s))
    ap = norm(P[pid]["lastName"]).split()
    return bool(x) and x["ab"] == cl and ap and ap[-1] in nm.split()


# ---------------------------------------------------------------------------
# 5. Las medidas de cada temporada. Todas salen de los partidos:
# - ataque: goles cada 90' (los de penal, la mitad) y, hasta 1966, pases de gol
#   cada 90' (los del texto de cada gol: se identificó un poco más de la mitad);
# - valla: goles que recibió su club con él en cancha, cada 90';
# - puntos con él: puntos por partido de su club en los partidos que jugó
#   (3 por victoria, para comparar épocas);
# - minutos: la parte de los minutos de su club que jugó;
# - club: el lugar del club en la tabla del año (campeón y subcampeón aparte);
# - OVR del año (el del archivo): uno más, no el único.
ATAQUE = {"F", "SF", "PG"}
DEFENSA = {"C", "FC", "PF", "GF"}


def ataque90(x):
    g = x["goles"] - 0.5 * x["pen"] + (x["pases"] or 0)
    return g / max(x["min"], 270) * 90


def valla90(x):
    return x["gcc"] / max(x["min"], 270) * 90


def puntos_con(x):
    return (3 * x["W"] + x["E"]) / max(x["pj"], 1)


def club_val(x):
    c = x["c"]
    return 1.0 if c["campeon"] else 0.6 if c["sub"] else max(0.0, 0.5 - (c["lugar"] - 1) / max(c["de"] - 1, 1))


def zs(xs, f):
    v = [f(x) for x in xs]
    if len(v) < 2:
        return {id(x): 0.0 for x in xs}
    mu, sd = statistics.mean(v), statistics.pstdev(v) or 1.0
    return {id(x): (f(x) - mu) / sd for x in xs}


def lectura(xs, prod, q=None, pesos=None, zovr=None):
    """La lectura de un grupo: OVR, producción de su puesto, puntos con él,
    minutos, club, lista mundial y mi propuesta anterior (1967-1989)."""
    w = dict(ovr=1.0, prod=1.0, pts=0.5, min=0.5, club=0.75, lista=1.0, prop=0.5, eg=1.0, rk=0.4)
    w.update(pesos or {})
    zo, zp, zt, zm = zs(xs, lambda x: x["ovr"]), zs(xs, prod), zs(xs, puntos_con), zs(xs, lambda x: min(x["cuota"], 1.0))
    if zovr:
        zo = {id(x): zovr(x) for x in xs}
    # (25/12/2026) 1990-1998: el promedio de puntajes de El Gráfico contra los
    # del grupo (con 5 partidos calificados o más; con pocos, se acerca a la
    # media: calificados / (calificados + 5)) y sus rankings (top ten, equipo
    # ideal, mejores por puesto, mejor de su club: hasta 2,5)
    cal = [x["prom"] for x in xs if x.get("calif", 0) >= 5]
    mu_eg, sd_eg = (statistics.mean(cal), statistics.pstdev(cal) or 1.0) if len(cal) >= 3 else (None, None)
    for x in xs:
        lp = lugar_prop(x, q) if q else None
        zeg = (x["prom"] - mu_eg) / sd_eg * x["calif"] / (x["calif"] + 5) if mu_eg is not None and x.get("calif") else 0.0
        parte = dict(ovr=w["ovr"] * zo[id(x)], prod=w["prod"] * zp[id(x)], pts=w["pts"] * zt[id(x)], min=w["min"] * zm[id(x)],
                     club=w["club"] * club_val(x), lista=w["lista"] * (x["lista_w"] + x["podio"]),
                     prop=w["prop"] * ((6 - lp) / 5 if lp else 0.0), eg=w["eg"] * zeg, rk=w["rk"] * x.get("egRank", 0.0))
        x["_l"] = sum(parte.values())
        x["_parte"] = parte
    return sorted(xs, key=lambda x: -x["_l"])


def prod_linea(x):
    if x["pos"] == "C":
        return -valla90(x)
    if x["pos"] in ("FC", "PF", "GF"):
        return -valla90(x) + 0.3 * ataque90(x)
    if x["pos"] == "G":
        return -0.6 * valla90(x) + 0.6 * ataque90(x)
    if x["pos"] == "SG":
        return -0.4 * valla90(x) + 0.8 * ataque90(x)
    return ataque90(x)


def por_puesto(s, f):
    """f de cada uno contra todos los titulares de su puesto esa temporada."""
    out = {}
    tit = [x for x in POR_S[s] if x["cuota"] >= 0.4]
    for pos in {x["pos"] for x in POR_S[s]}:
        g = [x for x in tit if x["pos"] == pos]
        out.update(zs(g, f))
        for x in POR_S[s]:
            if x["pos"] == pos and id(x) not in out:  # el que no es titular, contra ellos
                v = [f(y) for y in g]
                mu, sd = (statistics.mean(v), statistics.pstdev(v) or 1.0) if len(v) > 1 else (f(x), 1.0)
                out[id(x)] = (f(x) - mu) / sd
    return lambda x: out[id(x)]


def prod_mixta(xs):
    """Producción de cada uno contra los de su mismo puesto (para comparar líneas)."""
    out = {}
    for pos in {x["pos"] for x in xs}:
        g = [x for x in xs if x["pos"] == pos]
        out.update(zs(g, prod_linea))
    return lambda x: out[id(x)]


# ---------------------------------------------------------------------------
# 6. Los premios
POS_PREMIO = lambda q, s: {
    "Golden Glove": {"C"}, "CB": {"FC", "PF"}, "FB": {"GF"}, "MID": {"G", "SG", "GF"} if s < 1962 else {"G", "SG"},
    "N10": {"PG"}, "WNG": {"SF"}, "STR": {"F"},
    # DPOY: arqueros, centrales, laterales y los volantes centrales que
    # defendían (ver defensivo())
    "DPOY": {"C", "FC", "PF", "GF", "G"},
}.get(q)
# Las líneas de los equipos ideales, como los armó el usuario: hasta 1961
# (2-3-5) los medios eran los laterales y el centrohalf, y los insiders (PG)
# iban arriba; desde 1962 los laterales van atrás y el enganche al medio
LINEA_EQ = lambda q, s: ({"TOTS-D": {"FC", "PF"}, "TOTS-M": {"GF", "G", "SG"}, "TOTS-A": {"F", "PG", "SF"}} if s < 1962 else
                         {"TOTS-D": {"FC", "PF", "GF"}, "TOTS-M": {"PG", "SG", "G"}, "TOTS-A": {"SF", "F"}})[q]
TOPE_CLUB = {"FMVP": 3, "Golden Boot": 99, "Playmaker": 99}


def titulares(s, cuota=0.4):
    return [x for x in POR_S[s] if x["cuota"] >= cuota]


CUARTIL_G = {}


def defensivo(x):
    """El volante central (G) entra al DPOY salvo que haya sido de los que más
    atacaron: el cuarto de arriba de los G titulares de su año y 0,15 goles (y
    pases de gol, hasta 1966) cada 90' o más, con 15 partidos completos o más
    (con menos, unos pocos goles no dicen nada: 1985) (tu nota sobre Minella:
    "a pesar de que la posición es correcta"). El arquero, solo el del Golden
    Glove (tu regla: el DPOY arquero es el Guante)."""
    if x["pos"] == "C":
        return x["pid"] in [pid for rk, pid in GANA[x["s"]].get("Golden Glove", []) if rk == 1]
    if x["pos"] != "G":
        return x["pos"] in ("FC", "PF", "GF")
    if x["min"] < 15 * 90:
        return True
    s = x["s"]
    if s not in CUARTIL_G:
        v = sorted(ataque90(y) for y in titulares(s) if y["pos"] == "G") or [0]
        CUARTIL_G[s] = max(v[int(len(v) * 0.75)] if len(v) > 1 else v[0], 0.15)
    return ataque90(x) < CUARTIL_G[s]


def con_ganador(g, s, ganador, ok=None):
    """El ganador siempre entra en su grupo (marcado), para ver dónde queda."""
    if ganador is None or any(x["pid"] == ganador for x in g):
        return g
    x = FILA.get((ganador, s))
    if x is None or (ok and not ok(x)):
        return g
    x["_fuera_grupo"] = True
    return g + [x]


def ranking(s, q, ganador=None):
    """Los candidatos de un premio en orden, con el dato que se muestra."""
    xs = POR_S[s]
    for x in xs:
        x.pop("_fuera_grupo", None)
    if q == "Golden Boot":
        return sorted([x for x in xs if x["goles"] > 0], key=lambda x: (-x["goles"], x["pj"]))
    if q == "Playmaker":
        if s <= 1966:
            return sorted([x for x in xs if (x["pases"] or 0) > 0], key=lambda x: (-x["pases"], x["pj"]))
        # (25/12/2026) 1990-1998: las asistencias del archivo (estimadas)
        if s >= 1990:
            return sorted([x for x in xs if AST.get((x["pid"], s), 0) > 0], key=lambda x: (-AST[(x["pid"], s)], x["pj"]))
        # 1967-1989: los candidatos y menciones del 09/12 (pases estimados)
        orden = []
        for an, cl in PM67.get(s, []):
            orden += [x for x in xs if x["ab"] == cl and x["n"] == an and x not in orden]
        return orden
    if q == "Golden Glove":
        g = con_ganador([x for x in xs if x["arq"] and x["arq_min"] >= x["club_pj"] * 90 / 3], s, ganador, lambda x: x["arq"])
        for x in g:
            x["_inv"] = x["invictas"] / max(x["arq"], 1)
            x["_gc"] = x["arq_gc"] / max(x["arq_min"], 1) * 90
        zv, zi = zs(g, lambda x: -x["_gc"]), zs(g, lambda x: x["_inv"])
        for x in g:
            x["_extra"] = zv[id(x)] + 0.5 * zi[id(x)]
        return lectura(g, lambda x: x["_extra"], q, dict(prod=1.5, club=0.5))
    if q == "MVP":
        g = con_ganador(titulares(s), s, ganador)
        # el arquero, con freno: compite por su valla, no por su OVR (en la
        # escala de hoy el arquero titular tiene más OVR que el atacante)
        r = lectura(g, prod_mixta(g), q)
        for x in r:
            if x["pos"] == "C":
                x["_l"] -= 1.0
        return sorted(r, key=lambda x: -x["_l"])
    if q in ("DPOY", "CB", "FB", "MID", "N10", "WNG", "STR"):
        if q == "FB" and s < 1962:
            return []
        g = [x for x in titulares(s) if x["pos"] in POS_PREMIO(q, s) and (q != "DPOY" or defensivo(x))]
        g = con_ganador(g, s, ganador)
        if q == "DPOY":
            # cada uno contra los de su puesto (OVR y producción): el arquero
            # del Guante, contra los arqueros
            return lectura(g, por_puesto(s, prod_linea), q, zovr=por_puesto(s, lambda x: x["ovr"]))
        prod = prod_mixta(g) if q == "MID" else prod_linea
        return lectura(g, prod, q)
    if q == "ROY":
        g = [x for x in POR_S[s] if DEBUT[x["pid"]] == s and x["cuota"] >= 0.25 and (s not in ELEG or x["pid"] in ELEG[s]["ROY"])]
        g = con_ganador(g, s, ganador)
        # el club pesa poco: el debutante no elige dónde juega
        return lectura(g, prod_mixta(g), q, dict(club=0.25, lista=0.5))
    if q == "SUB":
        # (titularidades reales: 1970-1989 (formaciones de los anuarios; en 1967-1969 casi no registran entradas desde el banco: 0, 1 y 0 suplentes por la regla del juego), 1992 (las fichas de El Gráfico de cada fecha) y 1998 (las hojas "Sem."); en 1990-1991 y 1993-1997 son estimadas por los partidos del año (anuario_eg.py) y no distinguen al suplente: ahí, como antes de 1967, por partidos)
        if s in ELEG:
            # (26/12/2026, la regla del usuario: titular en menos de 2/5 de los
            # partidos de su club durante su estadía, o la mitad o más desde el
            # banco; premios-elegibles.py)
            g = con_ganador([x for x in POR_S[s] if x["pid"] in ELEG[s]["SUB"]], s, ganador)
            r = lectura(g, prod_mixta(g), q, dict(min=0.25, club=0.5))
            if any(x["entro"] for x in g):
                ze = zs(g, lambda x: x["entro"])
                for x in r:  # el que más veces entró desde el banco
                    x["_l"] += 0.5 * ze[id(x)]
            return sorted(r, key=lambda x: -x["_l"])
        elif s in set(range(1970, 1990)) | {1992, *range(1998, HASTA + 1)}:
            # (desde el 25/12/2026 (2), la regla del juego: titular en menos de
            # la mitad de sus partidos; antes, entrar desde el banco la mitad de
            # las veces que fue titular, y entraban Batista 1990 o Francescoli 1996)
            g = [x for x in POR_S[s] if x["entro"] >= 3 and 2 * x["tit"] < x["pj"] and x["pj"] >= x["club_pj"] / 6]
            pesos = dict(min=0.25, club=0.5)
            g = con_ganador(g, s, ganador)
            ze = zs(g, lambda x: x["entro"])
            r = lectura(g, prod_mixta(g), q, pesos)
            for x in r:  # el que más veces entró desde el banco
                x["_l"] += 0.5 * ze[id(x)]
            return sorted(r, key=lambda x: -x["_l"])
        else:
            # casi no había cambios: los de rotación (entre un sexto y el 60 %
            # de los partidos de su club; el 60 % justo entra desde el 17/12:
            # Menotti 1964, 18 de 30, SUB del usuario), sin los arqueros suplentes que no
            # entraron desde el banco. Pesa lo que hizo en sus partidos, no el
            # nombre: la estrella que se perdió partidos no es un suplente
            # (desde el 25/12/2026 (2), sin el titular que se perdió partidos: el
            # 60 % o más el año anterior y el siguiente, o sin año siguiente)
            g = [x for x in POR_S[s] if 1 / 6 <= x["pj"] / x["club_pj"] <= 0.6 and (x["pos"] != "C" or x["entro"] > 0) and not titular_que_falto(x["pid"], s)]
            pesos = dict(ovr=0.5, prod=1.5, min=0.25, club=0.5, lista=0.0)
        g = con_ganador(g, s, ganador)
        return lectura(g, prod_mixta(g), q, pesos)
    if q == "MIP":
        g = []
        base = titulares(s)
        if ganador is not None and (ganador, s) in FILA and FILA[(ganador, s)] not in base:
            FILA[(ganador, s)]["_fuera_grupo"] = True
            base = base + [FILA[(ganador, s)]]
        for x in base:
            # (26/12/2026: un jugador en ascenso, no un regreso; premios-elegibles.py)
            if s in ELEG and x["pid"] not in ELEG[s]["MIP"] and x["pid"] != ganador:
                continue
            antes = [FILA[(x["pid"], t)] for t in range(s - 1, 1930, -1) if (x["pid"], t) in FILA and FILA[(x["pid"], t)]["pj"] >= 5]
            if not antes and x["pid"] == ganador:
                antes = [FILA[(x["pid"], t)] for t in range(s - 1, 1930, -1) if (x["pid"], t) in FILA]
            if not antes:
                continue
            x["_antes"] = antes[0]
            x["_antes3"] = antes[:3]
            g.append(x)
        # lo que mejoró: su producción (contra los de su puesto de cada año),
        # el OVR (5 puntos = 1) y, menos, los minutos; más su nivel de ese año
        # (el MIP es el que pegó el salto, no el suplente que pasó a jugar)
        zn = zs(g, lambda y: y["ovr"])
        for x in g:
            # (desde el 26/12/2026, contra el promedio de sus últimas temporadas,
            # hasta 3; el usuario: "el Most Improved evalúa 'las últimas
            # temporadas' y no solo 'la última'")
            gb = [y for y in POR_S[x["s"]] if y["pos"] == x["pos"] and y["pj"] >= 5 and y is not x] + [x]
            zb = zs(gb, prod_linea)
            zmb = zs(gb, lambda y: min(y["cuota"], 1))
            sumas = []
            for a in x["_antes3"]:
                ga = [y for y in POR_S[a["s"]] if y["pos"] == a["pos"] and y["pj"] >= 5 and y is not a] + [a]
                za = zs(ga, prod_linea)
                zma = zs(ga, lambda y: min(y["cuota"], 1))
                sumas.append((zb[id(x)] - za[id(a)]) + 0.25 * (zmb[id(x)] - zma[id(a)]) + (x["ovr"] - a["ovr"]) / 5)
            x["_mip"] = sum(sumas) / len(sumas) + 0.5 * zn[id(x)]
            lp = lugar_prop(x, q)  # mi propuesta del 07/12 (1967-1989)
            x["_mip"] += 0.5 * ((6 - lp) / 5 if lp else 0.0)
        return sorted(g, key=lambda x: -x["_mip"])
    if q == "FMVP":
        camp = [x for x in POR_S[s] if x["c"]["campeon"]]
        if not camp:
            return []
        # la temporada del campeón y lo que hizo en los partidos de eliminación,
        # finales y desempates (las finales reales de 1932, 1936 y 1951, las
        # llaves de 1967-1989; la planilla no dice de qué torneo ganó el
        # campeón, así que los suma todos: un gol ahí vale tres cuartos de
        # desvío)
        g = con_ganador([x for x in camp if x["cuota"] >= 0.4], s, ganador)
        r = lectura(g, prod_mixta(g), q)
        for x in r:
            if x["elim"]:
                x["_l"] += 0.75 * x["elim_goles"] + 0.25 * x["elim_tit"] / x["elim"]
        return sorted(r, key=lambda x: -x["_l"])
    return []


def n_(n, uno, varios):
    return f"{n} {uno if n == 1 else varios}"


def dato(x, q):
    """El dato con que se ve a cada uno."""
    t = f"{x['pj']} PJ"
    if x["entro"] and q in ("SUB", "ROY", "MVP"):
        t += f" ({x['entro']} desde el banco)"
    if q == "Golden Glove" or (q in ("DPOY", "MVP", "ROY", "FMVP", "SUB") and x["pos"] == "C"):
        if x["arq"]:
            return t + f", {f2(x['arq_gc'] / max(x['arq_min'], 1) * 90)} goles en contra cada 90', {x['invictas']} invictas"
    if q == "Playmaker":
        if x["pases"] is not None:
            return t + f", {n_(x['pases'], 'pase de gol', 'pases de gol')}, {n_(x['goles'], 'gol', 'goles')}"
        return t + f", {n_(x['goles'], 'gol', 'goles')} (pases estimados, candidatos del 09/12)"
    if q == "MIP" and "_antes" in x:
        a = x["_antes"]
        return f"{a['s']}: {a['pj']} PJ, {n_(a['goles'], 'gol', 'goles')}, OVR {a['ovr']} → {x['pj']} PJ, {n_(x['goles'], 'gol', 'goles')}, OVR {x['ovr']}"
    if q == "FMVP" and x.get("elim"):
        return f"{n_(x['elim'], 'partido', 'partidos')} de eliminación y finales ({n_(x['final'], 'final', 'finales')}), {n_(x['elim_goles'], 'gol', 'goles')}"
    if x["pos"] in DEFENSA and q not in ("Golden Boot",):
        t += f", su club recibió {f2(valla90(x))} cada 90' con él"
        if x["goles"]:
            t += f", {n_(x['goles'], 'gol', 'goles')}"
        return t
    t += f", {n_(x['goles'], 'gol', 'goles')}"
    if x["pen"]:
        t += f" ({x['pen']} de penal)"
    if x["pases"]:
        t += f", {n_(x['pases'], 'pase de gol', 'pases de gol')}"
    return t


def quien(x, q=None, ovr=True):
    t = f"{nombre(P[x['pid']])} ({x['ab']}"
    if ovr:
        t += f", {x['ovr']}"
    t += ")"
    return t


def marcas(x):
    m = []
    if x["lista"]:
        m.append(", ".join(f"lista {N}" + (f" {pp}.º del podio" if pp else "") for N, pp, _ in x["lista"]))
    if x["c"]["campeon"]:
        m.append("campeón")
    elif x["c"]["sub"]:
        m.append("subcampeón")
    return f" [{'; '.join(m)}]" if m else ""


# ---------------------------------------------------------------------------
# 7. Revisar: el ganador contra la lectura, y las menciones con el tope por
# club (2; FMVP 3; Golden Boot y Playmaker sin tope)
PREMIOS = ["MVP", "Golden Boot", "Playmaker", "Golden Glove", "DPOY", "ROY", "SUB", "MIP", "FMVP", "STR", "WNG", "N10", "MID", "FB", "CB"]
VERDICT = Counter()
RES = {}
DUDAS = []
PROP_OUT = defaultdict(dict)
for s in range(1931, HASTA + 1):
    RES[s] = {}
    for q in PREMIOS:
        g = GANA[s].get(q, [])
        ganador = next((pid for rk, pid in g if rk == 1), None)
        r = ranking(s, q, ganador)
        if ganador is None and not r:
            continue
        gx = FILA.get((ganador, s)) if ganador is not None else None
        en = [x for x in r if x["pid"] == ganador]
        lug = r.index(en[0]) + 1 if en else None
        # Veredicto
        if ganador is None:
            v = "sin ganador"
        elif q in ("Golden Boot",):
            v = "✔" if gx and r and gx["goles"] >= r[0]["goles"] else "⚠"
        elif q == "Playmaker" and s <= 1966:
            v = "✔" if lug and lug <= 3 else "·" if lug and lug <= 6 else "⚠"
        elif q == "Playmaker":
            # 1967-1989: sin pases reales; la lista del 09/12 ya pone primero a tu
            # ganador, así que no hay con qué dudar
            v = "✔" if lug == 1 else "·"
        elif q == "ROY" and s == 1931:
            # la primera temporada: todos debutan en la liga, no hay con qué medir
            v = "✔" if lug and lug <= 3 else "·"
        elif q == "FMVP" and ganador in [pid for rk, pid in GANA[s].get("MVP", []) if rk == 1] and gx and gx["c"]["campeon"]:
            # la regla: si el MVP es del campeón, el FMVP es el MVP
            v = "✔" if lug and lug <= 3 else "·"
        elif q == "DPOY" and es_olimpia(s, ganador):
            # el DPOY que sigue a tu MVP del Olimpia (el mejor de su puesto)
            v = "✔" if lug and lug <= 3 else "·"
        elif q == "MVP" and es_olimpia(s, ganador):
            # tu fuente (el Olimpia de Plata): no lo marco como duda
            v = "✔" if lug and lug <= 3 else "·"
        elif lug is None:
            v = "⚠" if r else "·"
        elif q in ("MIP", "SUB"):
            # sin una medida clara (cientos de candidatos): banda más ancha
            v = "✔" if lug <= 5 else "·" if lug <= max(15, 0.08 * len(r)) else "⚠"
        elif lug <= 3:
            v = "✔"
        elif lug <= max(6, 0.08 * len(r)):
            # entre los primeros (con cien candidatos o más, el 8 %)
            v = "·"
        else:
            v = "⚠"
        VERDICT[v] += 1
        # Menciones: los que siguen en la lectura, sin el ganador, con el tope por club
        tope = TOPE_CLUB.get(q, 2)
        cuenta = Counter([gx["ab"]] if gx else [])
        menc, afuera = [], []
        for x in r:
            if x["pid"] == ganador:
                continue
            if cuenta[x["ab"]] >= tope:
                afuera.append(x)
                continue
            menc.append(x)
            cuenta[x["ab"]] += 1
            if len(menc) == 4:
                break
        actuales = [pid for rk, pid in g if rk > 1]
        RES[s][q] = dict(ganador=ganador, gx=gx, lugar=lug, v=v, r=r, menc=menc, actuales=actuales,
                         fuera_grupo=bool(gx and gx.get("_fuera_grupo")), olimpia=q in ("MVP", "DPOY") and es_olimpia(s, ganador))
        PROP_OUT[s][q] = [x["pid"] for x in menc]
        if v == "⚠":
            DUDAS.append((s, q))

# ---------------------------------------------------------------------------
# 8. Reglas: el DPOY sin volantes ofensivos, los equipos ideales
REGLAS = defaultdict(list)
for s in range(1931, HASTA + 1):
    # el DPOY: sin volantes ofensivos (solo el ganador: las menciones de hoy se
    # reemplazan con la propuesta)
    for rk, pid in GANA[s].get("DPOY", []):
        x = FILA.get((pid, s))
        if rk == 1 and x and x["pos"] != "C" and not defensivo(x):
            if x["pos"] == "G":
                t = f"ganador: {quien(x)} es volante central, pero de los que más atacaban entre los de su puesto ese año ({f2(ataque90(x))} goles y pases de gol cada 90'; el cuarto que más atacó, {f2(CUARTIL_G[s])} o más)"
            else:
                t = f"ganador: {quien(x)} es mediocampista ofensivo o delantero ({x['pos']})"
            alt = [y for y in RES[s]["DPOY"]["r"] if y["pid"] != pid][:2]
            t += "; primeros de la lectura: " + "; ".join(f"{quien(y)}: {dato(y, 'DPOY')}{marcas(y)}" for y in alt)
            REGLAS[s].append(("DPOY", rk, pid, t))
    for q in ("TOTS-D", "TOTS-M", "TOTS-A"):
        lin = LINEA_EQ(q, s)
        miembros = [pid for rk, pid in GANA[s].get(q, [])]
        if not miembros:
            continue
        g = [x for x in titulares(s) if x["pos"] in lin]
        for pid in miembros:
            if (pid, s) in FILA and FILA[(pid, s)] not in g:
                g.append(FILA[(pid, s)])
        r = lectura(g, prod_mixta(g), None)
        lugares_ = {x["pid"]: i + 1 for i, x in enumerate(r)}
        dentro = {pid for q2 in ("TOTS-D", "TOTS-M", "TOTS-A") for _, pid in GANA[s].get(q2, [])}
        clubes = Counter(FILA[(pid, s)]["ab"] for pid in miembros if (pid, s) in FILA)
        camp = next((c["ab"] for c in X["clubes"] if c["s"] == s and c["campeon"]), None)
        for pid in miembros:
            x = FILA.get((pid, s))
            if not x:
                continue
            lg = lugares_.get(pid)
            fuera_linea = x["pos"] not in lin
            if lg > 10:
                # el mejor que quedó afuera, sin pasar el tope por club
                mejor = next((y for y in r if y["pid"] not in dentro and (clubes[y["ab"]] < (3 if y["ab"] == camp else 2) or y["ab"] == x["ab"])), None)
                if mejor and lugares_[mejor["pid"]] + 5 < lg:
                    REGLAS[s].append((q, 1, pid, f"{quien(x)} ({x['pos']}{', otra línea' if fuera_linea else ''}): {lg}.º de {len(r)} en la lectura de su línea ({dato(x, q)}); afuera quedó {quien(mejor)} ({mejor['pos']}), {lugares_[mejor['pid']]}.º ({dato(mejor, q)}){marcas(mejor)}"))

# ---------------------------------------------------------------------------
# 9. El MD
# Lo más fuerte, con mi opinión (escrito a mano después de mirar cada caso con
# sus números; si cambian los datos, revisarlo)
CASOS = [
    ("1985: MVP, FMVP y el 10 (el caso más fuerte)",
     "Bochini jugó 9 partidos, hizo 1 gol e Independiente no llegó a la final: "
     "en la lectura del MVP sale 74.º y entre los enganches, 7.º. Borghi (FMVP) "
     "fue titular solo en las 4 finales (8 partidos, 4 desde el banco, 1 gol); "
     "está en el podio de la lista mundial 1985, pero en las finales pesó más "
     "Sergio Batista: 2 goles en las finales (el del título incluido), en la "
     "lista 1985, y ya es tu DPOY, tu MID y está en el TOTS-M. **Mi propuesta: "
     "MVP y FMVP Batista** (si el MVP es del campeón, el FMVP es el MVP) y **el "
     "10 a Mario Videla** (Argentinos, 13 partidos, 4 goles). Si preferís un "
     "goleador como MVP: Jorge Comas (Vélez, 15 partidos, 12 goles, 9 en la "
     "ronda de ganadores, finalista; ya tiene el Golden Boot y el WNG)."),
    ("1977: Golden Boot",
     "Roque Avallay hizo 34 goles (11 de penal, entre Chacarita y Racing) y "
     "Norberto Outes 33, 2 de ellos en la llave del Nacional. Contando solo la "
     "liga: Avallay 34, Outes 31. Por los números, el Botín es de Avallay. Si tu "
     "fuente es otra (la tabla de goleadores de un torneo), queda Outes."),
    ("1947 y 1970: DPOY volantes que atacaban (tu nota sobre Minella)",
     "Néstor Rossi 1947 (3 goles y 3 pases de gol en 29 partidos) y Norberto "
     "Madurga 1970 (11 goles en 31) son volantes centrales del cuarto que más "
     "atacó de su año. Por los números, el DPOY de 1947 sería un defensor de "
     "River (Ricardo Vaghi) y el de 1970, Rubén Suñe (Boca: recibió 0,91 por "
     "partido con él). Rattín (1964 y 1965) y Raimondo (1974) no entran en esta "
     "regla: atacaban poco."),
    ("1982, 1972 y 1974: DPOY que siguen a tu MVP del Olimpia",
     "Gatti 1982 queda 10.º: Estudiantes, el campeón, recibió 0,62 goles por "
     "partido con José Luis Brown, que además hizo 10. Bargas 1972 queda 13.º "
     "(San Lorenzo, campeón: Ricardo Rezza, 0,80). Raimondo 1974 queda 8.º (la "
     "defensa de Rosario Central: Solari y Killer). Como vienen del Olimpia, no "
     "los marco como duda; te los dejo para que decidas."),
    ("1969: MID",
     "Juan Carlos Rulli (Racing) queda 9.º; arriba, Orlando Medina (Boca, campeón, "
     "33 partidos) y Carlos Rodríguez (River). Duda chica."),
    ("SUB antes de 1967",
     "Harry Hayes 1939 (14 goles en 12 partidos), Federico Geronis 1945 (10 en "
     "14) y Airton 1961 (8 en 11) salen abajo en la lectura porque pesan el club "
     "y el OVR, pero son de los que más goles hicieron por partido entre los de "
     "rotación: tus elecciones se sostienen."),
    ("MIP",
     "Es el premio sin una medida clara: 12 de tus MIP no salen arriba (casi "
     "siempre porque otro dio un salto más grande desde menos). No propongo "
     "cambios; la lista está abajo por si querés mirarla."),
]
W = []
w = W.append
w("# Segunda revisión de los premios 1931-1989 (13/12/2026)")
w("")
w("Pedido del usuario: \"hacemos una segunda revisión extensiva de los premiados no")
w("guiándose únicamente por el OVR\" (de 1931 a 1989). Esta revisión **no cambia")
w("nada**: tu lista manda. Te muestro, premio por premio, cómo queda cada ganador")
w("con los números de los partidos, y propongo las menciones (lugares 2 a 5) con")
w("la misma lectura, en lugar de las que puse el 12/12 solo por OVR (con tus notas:")
w("la lista mundial, mis listas anteriores y sin volantes ofensivos en el DPOY).")
w("")
w(f"Archivo revisado: `{Path(ARCHIVO).name}`. Datos: `premios-revision2-datos.py` (cada partido de")
w("las planillas: formaciones, goles con su minuto y, hasta 1966, pases de gol).")
w("")
w("## Lo más fuerte, con mi opinión")
w("")
for t, txt in CASOS:
    w(f"- **{t}.** {txt}")
w("")
w("## Cómo leí cada premio")
w("")
w("De cada jugador y temporada miro, además del OVR del año:")
w("")
w("- **ataque**: goles cada 90' (los de penal valen la mitad) y, hasta 1966, los")
w("  pases de gol reales cada 90';")
w("- **valla**: goles que recibió su club con él en cancha, cada 90' (con el")
w("  minuto de cada gol, los cambios y las expulsiones);")
w("- **puntos con él**: puntos por partido de su club en los partidos que jugó;")
w("- **minutos**: qué parte de los minutos de su club jugó;")
w("- **club**: campeón, subcampeón o su lugar en la tabla;")
w("- **lista mundial**: estar en la lista del año (y en el podio) suma;")
w("- **mis listas anteriores**: la propuesta del 07/12 (1967-1989) y los candidatos")
w("  al Playmaker del 09/12; estar entre los cinco suma un poco.")
w("")
w("Cada cosa se compara contra los de su temporada (y, la producción, contra los de")
w("su mismo puesto). Ningún dato decide solo. El ganador siempre entra en la")
w("lectura de su premio, aunque no cumpla el corte, para ver dónde queda.")
w("")
w("- **MVP**: los titulares (40 % de los minutos de su club o más), todos los")
w("  puestos; el arquero compite por su valla, con un freno (en la escala de hoy")
w("  el arquero titular tiene más OVR que el atacante). Los de 1967-1989 que")
w("  vienen del Olimpia de Plata (tu PD4) no se marcan como duda.")
w("- **Golden Boot**: los goles reales. **Playmaker**: hasta 1966, los pases de gol")
w("  reales; 1967-1989, los candidatos del 09/12 (pases estimados: no se marcan).")
w("- **Golden Glove**: arqueros con un tercio de los minutos: goles en contra cada")
w("  90' con él al arco, vallas invictas, minutos, club y OVR.")
w("- **DPOY**: centrales, laterales, el arquero del Guante (tu regla) y los")
w("  volantes centrales, salvo los que más atacaban: el cuarto de arriba de su")
w("  año y 0,15 goles (y pases de gol) cada 90' o más, con 15 partidos completos")
w("  (tu nota sobre Minella). Cada uno, OVR y producción, contra los de su puesto.")
w("- **CB, FB, MID, N10, WNG, STR**: los titulares de ese puesto en la temporada")
w("  (el del archivo), con la producción de su puesto: valla para los defensores,")
w("  ataque para los de arriba, las dos para los volantes.")
w("- **ROY**: debutantes en la liga con un cuarto de los minutos; el club pesa")
w("  poco. En 1931 todos debutan: no se marca.")
w("- **SUB**: desde 1967, los que entraron desde el banco 3 veces o más (y no")
w("  fueron titulares fijos), y suma cuántas veces entró; hasta 1966 (casi no había")
w("  cambios), los de rotación: entre un sexto y el 60 % de los partidos de su")
w("  club, sin arqueros suplentes; pesa lo que hizo en sus partidos, no el nombre.")
w("- **MIP**: lo que mejoró contra su temporada anterior (5 partidos o más), en")
w("  producción (contra los de su puesto de cada año), OVR (5 puntos = 1) y,")
w("  menos, minutos; más su nivel de ese año.")
w("- **FMVP**: del campeón: su temporada y lo que hizo en los partidos de")
w("  eliminación, finales y desempates (las finales reales de 1932, 1936 y 1951;")
w("  las llaves de 1967-1989). Si el MVP es del campeón, el FMVP es el MVP (tu")
w("  regla): no se marca.")
w("")
w("Marcas: ✔ el ganador está entre los 3 primeros de la lectura; · entre los")
w("primeros (hasta el 6.º, o el 8 % de los candidatos si son más de cien); ⚠ más")
w("abajo (duda para que mires). SUB y MIP, sin una medida clara: ✔ hasta el 5.º,")
w("· hasta el 15.º (o el 8 %). Las menciones van con el tope por club (2; FMVP 3;")
w("Golden Boot y Playmaker sin tope).")
w("")
w("## Resumen")
w("")
tot = sum(VERDICT.values())
w(f"- Premios revisados: {tot}. ✔ {VERDICT['✔']}, · {VERDICT['·']}, ⚠ {VERDICT['⚠']}" + (f", sin ganador {VERDICT['sin ganador']}" if VERDICT["sin ganador"] else "") + ".")
porq = Counter(q for _, q in DUDAS)
w("- Dudas (⚠) por premio: " + ", ".join(f"{q} {n}" for q, n in porq.most_common()) + ".")
nreg = sum(len(v) for v in REGLAS.values())
w(f"- Reglas y equipos ideales para mirar: {nreg}.")
w(f"- Jugadores-temporada con datos: {len(FILA):,}".replace(",", ".") + f"; filas de las planillas sin su jugador en el archivo: {sum(sin_pid.values())} (casi todos de muy pocos partidos).")
if LISTA_SIN:
    w(f"- Nombres de la lista mundial que no encontré en las planillas: {len(LISTA_SIN)}: " + "; ".join(LISTA_SIN) + ".")
w("")
w("## Las dudas (⚠), en una lista")
w("")
for s, q in DUDAS:
    d = RES[s][q]
    gx = d["gx"]
    top = d["r"][0] if d["r"] else None
    gt = f"{quien(gx)}: {dato(gx, q)}{marcas(gx)}" if gx else f"{nombre(P[d['ganador']])} (sin partidos en las planillas ese año)"
    lg = f"{d['lugar']}.º de {len(d['r'])}" if d["lugar"] else "fuera de la lectura"
    w(f"- **{s} {q}**: {gt} — {lg}. Primero: {quien(top)}: {dato(top, q)}{marcas(top)}" if top else f"- **{s} {q}**: {gt}")
w("")
w("## Reglas y equipos ideales")
w("")
for s in sorted(REGLAS):
    for q, rk, pid, t in REGLAS[s]:
        w(f"- {s} {q}: {t}")
w("")
w("## Temporada por temporada")
w("")
for s in range(1931, HASTA + 1):
    if not RES[s]:
        continue
    camp = next((c for c in X["clubes"] if c["s"] == s and c["campeon"]), None)
    w(f"### {s}" + (f" · campeón {camp['ab']}" if camp else ""))
    w("")
    for q in PREMIOS:
        d = RES[s].get(q)
        if not d:
            continue
        gx = d["gx"]
        if d["ganador"] is None:
            g = "sin ganador"
        elif gx is None:
            g = f"{nombre(P[d['ganador']])} (sin partidos en las planillas ese año)"
        else:
            g = f"**{quien(gx)}**: {dato(gx, q)}{marcas(gx)}"
        lg = f" ({d['lugar']}.º de {len(d['r'])})" if d["lugar"] and d["v"] != "✔" else ""
        if d["fuera_grupo"]:
            lg += " (no llega al corte de su premio)"
        if d["olimpia"]:
            lg += " (Olimpia de Plata)"
        w(f"- {d['v']} **{q}**: {g}{lg}")
        if d["menc"]:
            nuevo = [x["pid"] for x in d["menc"]] != d["actuales"]
            w("  - Menciones" + (" (cambian)" if nuevo else " (como están)") + ": " + "; ".join(f"{i + 2}. {quien(x)}: {dato(x, q)}{marcas(x)}" for i, x in enumerate(d["menc"])))
    w("")
open(SALIDA, "w").write("\n".join(W) + "\n")
PROP_JSON = {"_nota": "Segunda revisión de los premios 1931-1989 (13/12/2026): lugares 2 a 5 que propongo para cada premio individual "
                     "(en orden), con la lectura de premios-revision2.py. Sin aplicar: el archivo sigue con los de premios-lugares.ts "
                     "hasta que el usuario los acepte.",
             "temporadas": {str(s): {q: [{"pid": pid, "nombre": nombre(P[pid]), "club": FILA[(pid, s)]["ab"]} for pid in v]
                                     for q, v in d.items() if v} for s, d in PROP_OUT.items()}}
json.dump(PROP_JSON, open(PROPUESTA, "w"), ensure_ascii=False, indent=1)
print(f"premios {tot}: {dict(VERDICT)}; dudas {len(DUDAS)}: {dict(porq)}; reglas {nreg}; sin pid {sum(sin_pid.values())}; lista sin encontrar {len(LISTA_SIN)}")

# ---------------------------------------------------------------------------
# 10. (17/12) El orden de la lectura de cada premio y año, para la revisión
# combinada con las fórmulas del juego (premios-combinada.py). "DPOY*": el
# DPOY con todos los arqueros titulares (el del Guante puede cambiar); los
# equipos ideales, por las líneas de LINEA_EQ con sus miembros de hoy; el
# All-Rookie, los debutantes del ROY con sus miembros de hoy.
if LECTURAS:
    def fila_out(x, q, score):
        return dict(pid=x["pid"], ab=x["ab"], pos=x["pos"], ovr=x["ovr"], l=round(score, 4), pj=x["pj"], club_pj=x["club_pj"],
                    cuota=round(x["cuota"], 3), goles=x["goles"], pases=x["pases"], dato=dato(x, q), marcas=marcas(x),
                    campeon=bool(x["c"]["campeon"]), fuera=bool(x.get("_fuera_grupo")), defensivo=bool(x["pos"] != "C" and defensivo(x)) if q.startswith("DPOY") else None)

    def score_de(x, q, i):
        if q == "Golden Boot":
            return x["goles"]
        if q == "Playmaker":
            return (x["pases"] or 0) if x["s"] <= 1966 else AST.get((x["pid"], x["s"]), 0) if x["s"] >= 1990 else -i
        if q == "MIP":
            return x["_mip"]
        return x["_l"]

    _defensivo = defensivo
    OUT = {}
    for s in range(1931, HASTA + 1):
        OUT[s] = {"campeon": next((c["ab"] for c in X["clubes"] if c["s"] == s and c["campeon"]), None),
                  "olimpia": [pid for rk, pid in GANA[s].get("MVP", []) if rk == 1 and es_olimpia(s, pid)], "premios": {}}
        for q in PREMIOS + ["DPOY*"]:
            q0 = q.rstrip("*")
            ganador = next((pid for rk, pid in GANA[s].get(q0, []) if rk == 1), None)
            if q == "DPOY*":
                defensivo = lambda x: True if x["pos"] == "C" else _defensivo(x)
            r = ranking(s, q0, ganador)
            OUT[s]["premios"][q] = [fila_out(x, q, score_de(x, q0, i)) for i, x in enumerate(r)]
            defensivo = _defensivo
        for q in ("TOTS-D", "TOTS-M", "TOTS-A", "All-Rookie"):
            miembros = [pid for rk, pid in GANA[s].get(q, [])]
            if q == "All-Rookie":
                g = [x for x in POR_S[s] if DEBUT[x["pid"]] == s and x["cuota"] >= 0.25]
            else:
                g = [x for x in titulares(s) if x["pos"] in LINEA_EQ(q, s)]
            for x in g:
                x.pop("_fuera_grupo", None)
            for pid in miembros:
                if (pid, s) in FILA and FILA[(pid, s)] not in g:
                    FILA[(pid, s)]["_fuera_grupo"] = True
                    g.append(FILA[(pid, s)])
            if q == "All-Rookie":
                r = lectura(g, prod_mixta(g), "ROY", dict(club=0.25, lista=0.5))
            else:
                r = lectura(g, prod_mixta(g), None)
            OUT[s]["premios"][q] = [fila_out(x, q, x["_l"]) for x in r]
            for x in g:
                x.pop("_fuera_grupo", None)
        # (26/12/2026) el promedio de El Gráfico de cada uno en la temporada
        # (1990-1998; en 1996-97 las fichas no lo traen: el de "Mejores por
        # puesto (temporada)", los 5 mejores de cada puesto), para los equipos
        # ideales de premios-coherencia.py
        if s >= 1990:
            eg = {}
            for x in POR_S[s]:
                pr, ca, fu = x.get("prom"), x.get("calif"), "puntajes"
                if not ca:
                    tl = [y for y in x.get("egListas", []) if y["lista"].startswith("Mejores por puesto") and y.get("prom") is not None and y.get("calif")]
                    if tl:
                        pr, ca, fu = tl[0]["prom"], tl[0]["calif"], "lista"
                if ca:
                    eg[x["pid"]] = dict(prom=pr, calif=ca, pj=x["pj"], club_pj=x["club_pj"], ab=x["ab"], fuente=fu,
                                        listas=[f"{y['torneo']}: {y['lista']}" + (f", {y['puesto']}" if y.get("puesto") else "") + f" ({y['orden']}.º)" for y in x.get("egListas", [])])
            OUT[s]["eg"] = eg
    json.dump(OUT, open(LECTURAS, "w"), ensure_ascii=False)
    print(f"lecturas: {sum(len(v['premios']) for v in OUT.values())} premios-año en {LECTURAS}")
