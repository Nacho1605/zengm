# Segunda revisión de los premios de 1931-1989, combinada (17/12/2026). El
# usuario: "Yo haría una segunda revisión de premios, no solo con las fórmulas
# oficiales, sino combinándolas. Antes de 1967, el SUB lo debe ganar un
# jugador que no sea titular habitual, no necesariamente un suplente de
# 'entrar y salir'. ... yo lo ordenaría por premio más que por año".
#
# Junta dos miradas de cada premio y año, sobre los mismos candidatos:
# - la fórmula del juego, con los partidos del año (premios-formula.ts, su
#   SALIDA.json: el puntaje de cada candidato);
# - la lectura de los partidos (premios-revision2.py con su quinto argumento:
#   goles, pases de gol, valla, puntos con él, minutos, club, OVR del año, la
#   lista mundial y mis listas anteriores).
# Cada una se mide en desvíos dentro de los candidatos (z) y se suman.
#
# Cuándo cambia un ganador: cuando otro le gana en las DOS miradas y la suma
# lo deja al menos UMBRAL adelante. Si las miradas no coinciden (una prefiere
# al tuyo), queda el tuyo; si la diferencia es grande, va como duda.
# Lo que no se toca:
# - Golden Boot: el que hizo más goles de verdad (la fórmula mira puntos del
#   motor, que no son goles);
# - MVP de 1967-1989 que vienen del Olimpia de Plata (premio real), con el
#   premio de su puesto;
# - FMVP: sin fórmula en el juego (lo da con los partidos de la final); solo
#   cambia por la regla del MVP del campeón (1936, Bernabé Ferreyra, aparte).
# Reglas (como en las listas del usuario):
# - SUB antes de 1967: el que no fue titular habitual (entre un sexto y el
#   60 % de los partidos de su club ese año, sin arqueros; como en las listas
#   del usuario: Yudica 1960, 57 %, y Menotti 1964, 60 %);
# - DPOY: el mejor de los que ganaron el premio de su puesto (Guante, CB, FB,
#   MID; sin volantes que atacaban);
# - el DPOY entra a su equipo ideal (el mediocampista, al TOTS-M) y, si
#   cambian, el MVP y los premios de puesto (sin arqueros); sin arqueros en los equipos;
#   un jugador en un solo equipo por año; como mucho 2 del mismo club (3 el
#   campeón) entre los que entran;
# - el ROY, en el All-Rookie.
#
# No toca el archivo ni premios/a-mano.json: escribe el informe (por premio y,
# dentro, por año), un JSON con la propuesta y la lista en el formato de
# premios-lista.ts (solo si el usuario la acepta).
#
# Uso:
#   python3 -I tools/argentina/premios-combinada.py ARCHIVO.json FORMULA.json LECTURAS.json INFORME.md PROPUESTA.json LISTA.txt [DECISION.json]
import json
import statistics
import sys
from collections import Counter, defaultdict

ARCHIVO, FORMULA, LECTURAS, INFORME, PROPUESTA, LISTA = sys.argv[1:7]
# (17/12) Con un séptimo argumento, la decisión del usuario sobre la propuesta
# (premios/revision-combinada-decision-FECHA.json): INFORME, PROPUESTA y LISTA
# pasan a ser lo que se aplica (sus cambios, las reglas que arrastran y los
# equipos ideales con el tope de 2 del mismo club por selección).
DEC = json.load(open(sys.argv[7])) if len(sys.argv) > 7 else None
L = json.load(open(ARCHIVO))
F = json.load(open(FORMULA))
LEC = {int(s): v for s, v in json.load(open(LECTURAS)).items()}
UMBRAL = 1.0  # suma de los dos z
ANIOS = range(1931, 1990)
CAMBIOS_DESDE = 1967
DOS_PREMIOS_REALES = {}

ab = {t["tid"]: t["abbrev"] for t in L["teams"]}
P = {p["pid"]: p for p in L["players"]}
nombre = lambda pid: " ".join(x for x in (P[pid]["firstName"], P[pid]["lastName"]) if x)
cuenta_nombre = Counter(nombre(pid) for pid in P)
CORTO = {"BDO": "MVP", "Ballon d'Or": "MVP", "GoldenBoot": "Golden Boot", "PlaymakerAward": "Playmaker", "PMK": "Playmaker", "Playmaker Award": "Playmaker",
         "GoldenGlove": "Golden Glove", "TOTSD": "TOTS-D", "TOTSM": "TOTS-M", "TOTSA": "TOTS-A", "AllRookie": "All-Rookie", "TOTSR": "All-Rookie"}
GANA = defaultdict(lambda: defaultdict(list))  # s -> premio -> [pid] (los de rank 1)
for p in L["players"]:
    for a in p.get("awards", []):
        if a["season"] <= 1989 and a.get("shortName") and a.get("rank", 1) == 1:
            GANA[a["season"]][CORTO.get(a["shortName"], a["shortName"])].append(p["pid"])

FS = {}  # (s, premio) -> {pid: puntaje}
FL = {}  # (s, premio) -> {pid: lugar}
for r in F["resultados"]:
    q = CORTO.get(r["premio"], r["premio"])
    FS[(r["anio"], q)] = {pid: sc for pid, sc in r["puntos"]}
    FL[(r["anio"], q)] = {pid: i + 1 for i, (pid, _) in enumerate(r["puntos"])}
CUOTA = {int(s): {int(k): v for k, v in d.items()} for s, d in F["cuotas"].items()}
PJ_ANIO = {int(s): v for s, v in F["partidosDelAnio"].items()}


def club_de(s, pid):
    for q, rows in LEC[s]["premios"].items():
        for x in rows:
            if x["pid"] == pid:
                return x["ab"]
    return "?"


def quien(s, pid, club=True):
    n = nombre(pid)
    if cuenta_nombre[n] > 1:
        n += f" ({P[pid]['born']['year']})"
    return f"{n} ({club_de(s, pid)})" if club else n


def zs(vals):
    v = [x for x in vals if x is not None]
    if len(v) < 2:
        return [0.0 if x is not None else None for x in vals]
    mu, sd = statistics.mean(v), statistics.pstdev(v) or 1.0
    return [(x - mu) / sd if x is not None else None for x in vals]


def medir(s, q, rows, fq=None, por_puesto=False):
    """Cada candidato con su z de la lectura, su z de la fórmula y la suma.
    El que la fórmula no cuenta (no entra en su filtro) queda medio desvío
    abajo del último. Con por_puesto (DPOY), la fórmula de cada uno contra los
    de su puesto, como la lectura: la del juego deja a los arqueros siempre
    abajo de los defensores."""
    fs = FS.get((s, fq or q), {})
    zl = zs([x["l"] for x in rows])
    if por_puesto:
        zf = [None] * len(rows)
        for pos in {x["pos"] for x in rows}:
            idx = [i for i, x in enumerate(rows) if x["pos"] == pos]
            for i, z in zip(idx, zs([fs.get(rows[i]["pid"]) for i in idx])):
                zf[i] = z
    else:
        zf = zs([fs.get(x["pid"]) for x in rows])
    fin = [z for z in zf if z is not None]
    piso = (min(fin) - 0.5) if fin else 0.0
    out = {}
    for i, x in enumerate(rows):
        f = zf[i] if zf[i] is not None else piso
        out[x["pid"]] = dict(x=x, zl=zl[i], zf=f, c=zl[i] + f, ll=i + 1, fl=FL.get((s, fq or q), {}).get(x["pid"]))
    if por_puesto:
        # el lugar de la fórmula, entre los de su puesto
        for pos in {x["pos"] for x in rows}:
            g = sorted((d for d in out.values() if d["x"]["pos"] == pos and fs.get(d["x"]["pid"]) is not None), key=lambda d: -fs[d["x"]["pid"]])
            for i, d in enumerate(g):
                d["fl_txt"] = f"fórmula {i + 1}.º de los {POS_TXT.get(pos, pos)}"
    return out


POS_TXT = {"C": "arqueros", "FC": "centrales", "PF": "centrales", "GF": "laterales", "G": "volantes centrales", "SG": "mediocentros",
           "PG": "mediapuntas", "SF": "extremos", "F": "delanteros"}


def lugar_txt(m, pid):
    d = m.get(pid)
    if not d:
        return "fórmula —, partidos —"
    return f"{d.get('fl_txt') or 'fórmula ' + (str(d['fl']) + '.º' if d['fl'] else '—')}, partidos {d['ll']}.º"


# OVR de cada temporada (para el MIP: el nuevo tiene que haber subido)
OVR = {(p["pid"], r["season"]): r["ovr"] for p in L["players"] for r in p.get("ratings", []) if r["season"] <= 1989}


def subio(pid, s):
    antes = next((t for t in range(s - 1, 1930, -1) if (pid, t) in OVR), None)
    return antes is not None and (pid, s) in OVR and OVR[(pid, s)] > OVR[(pid, antes)]


def decidir(m, actual):
    """(nuevo, duda): nuevo = el que le gana al tuyo en las dos miradas, con la
    mayor suma, si la suma lo deja UMBRAL adelante; duda = el de mayor suma
    cuando no hay cambio y está UMBRAL adelante del tuyo."""
    if not m:
        return None, None
    if actual not in m:
        mejor = max(m.values(), key=lambda d: d["c"])
        return mejor["x"]["pid"], None
    a = m[actual]
    retadores = [d for d in m.values() if d["zl"] > a["zl"] and d["zf"] > a["zf"]]
    if retadores:
        b = max(retadores, key=lambda d: d["c"])
        if b["c"] - a["c"] >= UMBRAL:
            return b["x"]["pid"], None
    top = max(m.values(), key=lambda d: d["c"])
    if top["x"]["pid"] != actual and top["c"] - a["c"] >= UMBRAL:
        return None, top["x"]["pid"]
    return None, None


# ---------------------------------------------------------------------------
# Premios individuales
PUESTO = ["Golden Glove", "CB", "FB", "MID", "N10", "WNG", "STR"]
OTROS = ["MVP", "Golden Boot", "Playmaker", "ROY", "SUB", "MIP"]
FINAL = {}  # (s, q) -> pid
PROP = {}  # (s, q) -> (tipo, pid): lo que propone la revisión (cambio, regla, duda, real)
NOTAS = defaultdict(list)  # q -> [(s, tipo, texto)]   tipo: cambio, regla, duda
MED = {}


def una_linea_cambio(s, q, actual, nuevo, m, motivo=None):
    t = f"**{s}**: {quien(s, actual) if actual else 'nadie'} → **{quien(s, nuevo)}**"
    if motivo:
        t += f" ({motivo})"
    if m:
        t += f". Tuyo: {lugar_txt(m, actual)}; nuevo: {lugar_txt(m, nuevo)}"
        d = m.get(nuevo)
        if d:
            t += f". {nombre(nuevo)}: {d['x']['dato']}{d['x']['marcas']}"
    return t


def una_linea_duda(s, q, actual, otro, m):
    a, o = m[actual], m[otro]
    if o["zf"] > a["zf"]:
        pref, resto = "la fórmula prefiere", "los partidos, al tuyo"
    else:
        pref, resto = "los partidos prefieren", "la fórmula, al tuyo"
    return (f"**{s}**: queda {quien(s, actual)} ({lugar_txt(m, actual)}); {pref} a {quien(s, otro)} "
            f"({lugar_txt(m, otro)}: {o['x']['dato']}{o['x']['marcas']}); {resto}")


def sub_pool(s, rows):
    if s >= CAMBIOS_DESDE:
        return rows
    c = CUOTA.get(s, {})
    out = []
    for x in rows:
        q = c.get(x["pid"])
        if q is None or not (1 / 6 <= q <= 0.6) or x["pos"] == "C":
            continue
        out.append(x)
    return out


SUB_FUERA = []
for s in ANIOS:
    pr = LEC[s]["premios"]
    for q in PUESTO + OTROS:
        actual = (GANA[s].get(q) or [None])[0]
        rows = pr.get(q, [])
        if q == "SUB":
            antes = len(rows)
            rows = sub_pool(s, rows)
            if actual is not None and actual not in {x["pid"] for x in rows} and s < CAMBIOS_DESDE:
                SUB_FUERA.append((s, actual))
        if actual is None and not rows:
            continue
        m = medir(s, q, rows)
        MED[(s, q)] = m
        if q == "ROY" and s == 1931:
            # la primera temporada: todos debutan; queda tu ROY (y tu All-Rookie)
            FINAL[(s, q)] = actual
            continue
        if q == "Golden Boot":
            # el que más goles hizo (empate: queda el tuyo)
            top = max(rows, key=lambda x: x["l"]) if rows else None
            ga = next((x["l"] for x in rows if x["pid"] == actual), None)
            if top and actual is not None and ga is not None and top["l"] > ga:
                FINAL[(s, q)] = top["pid"]
                NOTAS[q].append((s, "cambio", una_linea_cambio(s, q, actual, top["pid"], m, f"{top['l']} goles contra {ga}")))
            else:
                FINAL[(s, q)] = actual
            continue
        if q in PUESTO and actual in LEC[s]["olimpia"]:
            # el MVP del Olimpia de Plata (premio real) conserva el premio de su puesto
            FINAL[(s, q)] = actual
            nuevo, duda = decidir(m, actual)
            if nuevo or duda:
                PROP[(s, q)] = ("real", nuevo or duda)
                NOTAS[q].append((s, "real", f"**{s}**: queda {quien(s, actual)}, Olimpia de Plata ({lugar_txt(m, actual)}); "
                                 f"las dos miradas darían a {quien(s, nuevo or duda)} ({lugar_txt(m, nuevo or duda)})"))
            continue
        if q == "MVP" and actual in LEC[s]["olimpia"]:
            FINAL[(s, q)] = actual
            nuevo, duda = decidir(m, actual)
            if nuevo or duda:
                PROP[(s, q)] = ("real", nuevo or duda)
                NOTAS[q].append((s, "real", f"**{s}**: queda {quien(s, actual)}, Olimpia de Plata ({lugar_txt(m, actual)}); "
                                 f"las dos miradas darían a {quien(s, nuevo or duda)} ({lugar_txt(m, nuevo or duda)})"))
            continue
        if q == "MIP":
            # el que pegó el salto: solo candidatos que subieron de OVR (el tuyo queda medido igual)
            m = {pid: d for pid, d in m.items() if pid == actual or subio(pid, s)}
        nuevo, duda = decidir(m, actual)
        if nuevo and nuevo != actual:
            FINAL[(s, q)] = nuevo
            PROP[(s, q)] = ("cambio", nuevo)
            motivo = "el tuyo no entra en la regla" if actual is not None and actual not in m else None
            NOTAS[q].append((s, "cambio", una_linea_cambio(s, q, actual, nuevo, m, motivo)))
        else:
            FINAL[(s, q)] = actual
            if duda:
                PROP[(s, q)] = ("duda", duda)
                NOTAS[q].append((s, "duda", una_linea_duda(s, q, actual, duda, m)))

    # DPOY: el mejor de los ganadores del premio de su puesto (con la lectura
    # que deja entrar a todos los arqueros titulares)
    q = "DPOY"
    actual = (GANA[s].get(q) or [None])[0]
    rows = pr.get("DPOY*", [])
    m = medir(s, q, rows, por_puesto=True)
    MED[(s, q)] = m
    ganadores_puesto = {FINAL.get((s, k)) for k in ("Golden Glove", "CB", "FB", "MID")} - {None}
    # los nuevos, sin volantes que atacaban; el tuyo, aunque atacara (lo elegiste vos)
    cand = {pid: d for pid, d in m.items() if pid in ganadores_puesto and (d["x"]["pos"] == "C" or d["x"]["defensivo"] or pid == actual)}
    actuales_puesto = {(GANA[s].get(k) or [None])[0] for k in ("Golden Glove", "CB", "FB", "MID")}
    if actual in cand:
        nuevo, duda = decidir(cand, actual)
        if nuevo and nuevo != actual:
            FINAL[(s, q)] = nuevo
            PROP[(s, q)] = ("cambio", nuevo)
            NOTAS[q].append((s, "cambio", una_linea_cambio(s, q, actual, nuevo, m)))
        else:
            FINAL[(s, q)] = actual
            if duda:
                PROP[(s, q)] = ("duda", duda)
                NOTAS[q].append((s, "duda", una_linea_duda(s, q, actual, duda, m)))
    elif actual not in actuales_puesto:
        # ya hoy no es el ganador de un premio de puesto: queda (tu excepción)
        FINAL[(s, q)] = actual
        PROP[(s, q)] = ("aparte", actual)
        NOTAS[q].append((s, "aparte", f"**{s}**: queda {quien(s, actual)}: hoy no gana el premio de su puesto (tu excepción)"))
    elif cand:
        nuevo = max(cand.values(), key=lambda d: d["c"])["x"]["pid"]
        FINAL[(s, q)] = nuevo
        PROP[(s, q)] = ("regla", nuevo)
        perdio = next((f"{k} → {quien(s, FINAL[(s, k)], club=False)}" for k in ("Golden Glove", "CB", "FB", "MID") if (GANA[s].get(k) or [None])[0] == actual), "su premio de puesto")
        NOTAS[q].append((s, "regla", una_linea_cambio(s, q, actual, nuevo, m, f"regla: el tuyo pierde el {perdio}; el DPOY sale de los ganadores de los premios de puesto")))
    else:
        FINAL[(s, q)] = actual

    # FMVP: el MVP del campeón (1936 aparte)
    q = "FMVP"
    actual = (GANA[s].get(q) or [None])[0]
    FINAL[(s, q)] = actual
    mvp = FINAL.get((s, "MVP"))
    camp = {x["pid"] for x in pr.get("FMVP", []) if x["campeon"]}
    if s != 1936 and mvp is not None and mvp != (GANA[s].get("MVP") or [None])[0] and mvp in camp and mvp != actual:
        FINAL[(s, q)] = mvp
        PROP[(s, q)] = ("regla", mvp)
        NOTAS[q].append((s, "regla", f"**{s}**: {quien(s, actual)} → **{quien(s, mvp)}** (regla: el MVP nuevo es del campeón)"))

# ---------------------------------------------------------------------------
# (17/12) La decisión del usuario: sus cambios, lo que no nombró (queda), su
# nota a mano y las reglas que arrastran (DPOY y FMVP)
ORDEN_IND = ["MVP", "DPOY", "Golden Glove", "Golden Boot", "Playmaker", "FMVP", "ROY", "SUB", "MIP", "STR", "WNG", "N10", "MID", "FB", "CB"]
APLICADO = defaultdict(list)  # q -> [(s, tipo, texto)]
PROBLEMAS = []
NO_NOMBRADOS = []
if DEC:
    PROPUESTO = dict(FINAL)
    FINAL = {}
    for q in ORDEN_IND:
        d = DEC.get(q, {})
        listas = {k: set(d.get(k, [])) for k in ("mantiene", "mantiene_dudas", "cambia", "cambia_dudas")}
        # cada año nombrado tiene que estar en ese grupo de la revisión
        for k, anios in listas.items():
            esperado = ("cambio", "regla") if k in ("mantiene", "cambia") else ("duda", "real", "aparte")
            for s in sorted(anios):
                tipo = PROP.get((s, q), (None, None))[0]
                if tipo not in esperado:
                    PROBLEMAS.append(f"{q} {s}: está en '{k}', pero en la revisión es {tipo or 'sin cambio ni duda'}")
        for s in ANIOS:
            actual = (GANA[s].get(q) or [None])[0]
            FINAL[(s, q)] = actual
            if (s, q) not in PROP or d.get("todos") == "mantiene":
                continue
            tipo, cand = PROP[(s, q)]
            if (tipo in ("cambio", "regla") and s in listas["cambia"]) or (tipo in ("duda", "real") and s in listas["cambia_dudas"]):
                FINAL[(s, q)] = cand
                APLICADO[q].append((s, "tuyo", f"**{s}**: {quien(s, actual) if actual else 'nadie'} → **{quien(s, cand)}**"))
            elif tipo != "aparte" and not any(s in v for v in listas.values()) and not any(e["premio"] == q and e["anio"] == s for e in DEC.get("a_mano", [])):
                NO_NOMBRADOS.append((q, s, tipo, actual, cand))
    for e in DEC.get("a_mano", []):
        s, q = e["anio"], e["premio"]
        pid = next((x["pid"] for rows in LEC[s]["premios"].values() for x in rows if nombre(x["pid"]) == e["nombre"]), None)
        if pid is None:
            PROBLEMAS.append(f"{q} {s}: {e['nombre']} no está entre los jugadores de ese año")
            continue
        actual = (GANA[s].get(q) or [None])[0]
        FINAL[(s, q)] = pid
        APLICADO[q] = [x for x in APLICADO[q] if x[0] != s]
        APLICADO[q].append((s, "tuyo", f"**{s}**: {quien(s, actual)} → **{quien(s, pid)}** (tu nota)"))
    # DPOY: si el tuyo pierde el premio de su puesto, el DPOY pasa al nuevo
    # ganador de ese premio (tu regla: el DPOY es el mejor de su puesto)
    PUESTO_DPOY = ("Golden Glove", "CB", "FB", "MID")
    for s in ANIOS:
        dp = FINAL.get((s, "DPOY"))
        dp0 = (GANA[s].get("DPOY") or [None])[0]
        if dp is None:
            continue
        tenia = [k for k in PUESTO_DPOY if (GANA[s].get(k) or [None])[0] == dp]
        tiene = [k for k in PUESTO_DPOY if FINAL.get((s, k)) == dp]
        if dp == dp0 and tenia and not tiene:
            k = tenia[0]
            nuevo = FINAL[(s, k)]
            FINAL[(s, "DPOY")] = nuevo
            APLICADO["DPOY"].append((s, "regla", f"**{s}**: {quien(s, dp)} → **{quien(s, nuevo)}** (regla: el tuyo pierde el {k}, que pasa a {nombre(nuevo)}; el DPOY es el mejor de su puesto)"))
        elif dp != dp0 and not tiene:
            PROBLEMAS.append(f"DPOY {s}: {nombre(dp)} no gana el premio de su puesto")
    # FMVP: si el MVP nuevo es del campeón, el FMVP es el MVP (1936 aparte)
    for s in ANIOS:
        mvp, mvp0 = FINAL.get((s, "MVP")), (GANA[s].get("MVP") or [None])[0]
        camp = {x["pid"] for x in LEC[s]["premios"].get("FMVP", []) if x["campeon"]}
        f0 = FINAL.get((s, "FMVP"))
        if s != 1936 and mvp is not None and mvp != mvp0 and mvp in camp and f0 != mvp and s not in DEC.get("FMVP", {}).get("mantiene", []):
            FINAL[(s, "FMVP")] = mvp
            APLICADO["FMVP"].append((s, "regla", f"**{s}**: {quien(s, f0)} → **{quien(s, mvp)}** (regla: el MVP nuevo es del campeón)"))
    for q in APLICADO:
        APLICADO[q].sort(key=lambda x: x[0])

# ---------------------------------------------------------------------------
# Equipos ideales
LINEA = lambda pos, s: ("TOTS-D" if pos in ("FC", "PF") else "TOTS-M" if pos in ("GF", "G", "SG") else "TOTS-A") if s < 1962 else \
    ("TOTS-D" if pos in ("FC", "PF", "GF") else "TOTS-M" if pos in ("PG", "SG", "G") else "TOTS-A")
EQUIPOS = ["TOTS-D", "TOTS-M", "TOTS-A", "All-Rookie"]
FIN_EQ = {}
CAMBIOS_EQ = defaultdict(list)  # q -> [(s, texto, tipo)]
for s in ANIOS:
    pr = LEC[s]["premios"]
    camp = LEC[s]["campeon"]
    usados = set()
    PREMIADOS = {FINAL.get((s, k)) for k in ("MVP", "DPOY", "CB", "FB", "MID", "N10", "WNG", "STR")} - {None}
    # los obligados: el DPOY y, si cambian, el MVP y los premios de puesto (sin
    # arqueros); los tuyos que hoy no están en un equipo quedan como están
    oblig = {}
    for k in ("MVP", "DPOY", "CB", "FB", "MID", "N10", "WNG", "STR"):
        pid = FINAL.get((s, k))
        if pid is None or (k != "DPOY" and pid == (GANA[s].get(k) or [None])[0]):
            continue
        pos = next((x["pos"] for rows in pr.values() for x in rows if x["pid"] == pid), None)
        if pos in (None, "C") or pid in oblig:
            continue
        donde = next((e for e in ("TOTS-D", "TOTS-M", "TOTS-A") if pid in GANA[s].get(e, [])), None)
        if k == "DPOY" and pos in ("G", "SG") or (k == "DPOY" and pos == "GF" and s < 1962):
            donde = "TOTS-M"
        oblig[pid] = (donde or LINEA(pos, s), k)
    for q in EQUIPOS:
        rows = pr.get(q, [])
        # la fórmula de cada uno contra los de su puesto (las líneas de antes de
        # 1962 mezclan puestos que la fórmula del juego pesa distinto)
        m = medir(s, q, rows, por_puesto=True)
        MED[(s, q)] = m
        if s == 1931 and q == "All-Rookie":
            FIN_EQ[(s, q)] = list(GANA[s].get(q, []))
            continue
        # tope por club: con la decisión del 17/12, 2 en cada selección (el
        # usuario: "máximo dos jugadores de cada equipo por selección"), también
        # para los que ya estaban; antes, 3 el campeón entre los que entran
        if DEC:
            tope = lambda cl: DEC.get("equipos", {}).get("tope_por_club", 2)
        else:
            tope = lambda cl: (3 if cl == camp else 2) if q != "All-Rookie" else 99
        club_eq = lambda pid: m[pid]["x"]["ab"] if pid in m else club_de(s, pid)
        actuales = [pid for pid in GANA[s].get(q, [])]
        # los miembros de hoy y los obligados de los equipos que vienen después
        # quedan reservados para esos equipos (un jugador, un solo equipo)
        siguen = [e for e in ("TOTS-D", "TOTS-M", "TOTS-A") if q != "All-Rookie" and ("TOTS-D", "TOTS-M", "TOTS-A").index(e) > ("TOTS-D", "TOTS-M", "TOTS-A").index(q)]
        reservados = {pid for e in siguen for pid in GANA[s].get(e, [])} | {pid for pid, (e, k) in oblig.items() if e in siguen}
        usados_q = (usados | reservados) if q != "All-Rookie" else set()
        miembros = [pid for pid in actuales if pid not in usados_q and (q == "All-Rookie" or m.get(pid, {}).get("x", {}).get("pos") != "C")]
        # los que ganaron un premio individual ese año no salen de su equipo
        fijos = {pid for pid in miembros if q != "All-Rookie" and pid in PREMIADOS}
        if q == "All-Rookie":
            ob = [(FINAL.get((s, "ROY")), "ROY")] if FINAL.get((s, "ROY")) is not None else []
        else:
            ob = [(pid, k) for pid, (e, k) in oblig.items() if e == q]
        for pid, k in ob:
            fijos.add(pid)
            if pid not in miembros:
                sale = min((x for x in miembros if x not in fijos), key=lambda x: m[x]["c"] if x in m else -99, default=None)
                if sale is not None and len(miembros) >= 5:
                    miembros.remove(sale)
                    CAMBIOS_EQ[q].append((s, f"**{s}**: entra **{quien(s, pid)}** por {quien(s, sale)} (regla: {'el ' + k if k != 'ROY' else 'el ROY'} va a su equipo)", "regla"))
                else:
                    CAMBIOS_EQ[q].append((s, f"**{s}**: entra **{quien(s, pid)}** (regla: {'el ' + k if k != 'ROY' else 'el ROY'} va a su equipo)", "regla"))
                miembros.append(pid)
        if DEC:
            # el tope por club: sale el de menos peso (DPOY, MVP y premiados
            # al final) y entra el mejor de afuera que no pase el tope
            dpoy_s, mvp_s = FINAL.get((s, "DPOY")), FINAL.get((s, "MVP"))
            peso = lambda pid: (3 if pid == dpoy_s else 2 if pid == mvp_s else 1 if pid in PREMIADOS else 0, m[pid]["c"] if pid in m else -99)
            while True:
                cl_n = Counter(club_eq(pid) for pid in miembros)
                sobra = [cl for cl, n in cl_n.items() if n > tope(cl)]
                if not sobra:
                    break
                sale = min((pid for pid in miembros if club_eq(pid) == sobra[0]), key=peso)
                miembros.remove(sale)
                fijos.discard(sale)
                cl_n = Counter(club_eq(pid) for pid in miembros)
                afuera = sorted((d for pid, d in m.items() if pid not in miembros and pid not in usados_q and (q == "All-Rookie" or d["x"]["pos"] != "C")
                                 and cl_n[d["x"]["ab"]] < tope(d["x"]["ab"])), key=lambda d: -d["c"])
                if afuera:
                    b = afuera[0]
                    miembros.append(b["x"]["pid"])
                    CAMBIOS_EQ[q].append((s, f"**{s}**: entra **{quien(s, b['x']['pid'])}** por {quien(s, sale)} (tope de 2 por club: había {cl_n[sobra[0]] + 1} de {sobra[0]}). "
                                             f"Entra: {lugar_txt(m, b['x']['pid'])}; {nombre(b['x']['pid'])}: {b['x']['dato']}{b['x']['marcas']}", "tope"))
                else:
                    CAMBIOS_EQ[q].append((s, f"**{s}**: sale {quien(s, sale)} (tope de 2 por club) y no hay con quién completar", "tope"))
        # si quedó incompleto, el mejor de afuera que no pase el tope
        while len(miembros) < 5:
            cl_n = Counter(club_eq(pid) for pid in miembros)
            afuera = sorted((d for pid, d in m.items() if pid not in miembros and pid not in usados_q and (q == "All-Rookie" or d["x"]["pos"] != "C")
                             and cl_n[d["x"]["ab"]] < tope(d["x"]["ab"])), key=lambda d: -d["c"])
            if not afuera:
                break
            b = afuera[0]
            miembros.append(b["x"]["pid"])
            CAMBIOS_EQ[q].append((s, f"**{s}**: entra **{quien(s, b['x']['pid'])}** (completa el equipo). Entra: {lugar_txt(m, b['x']['pid'])}; {nombre(b['x']['pid'])}: {b['x']['dato']}{b['x']['marcas']}", "completa"))
        # cambios: el mejor de afuera por el más flojo de adentro, si le gana en las dos miradas
        for _ in range(5):
            clubes = Counter(m[pid]["x"]["ab"] for pid in miembros if pid in m)
            afuera = [d for pid, d in m.items() if pid not in miembros and pid not in usados_q and (q == "All-Rookie" or d["x"]["pos"] != "C")]
            blandos = [pid for pid in miembros if pid not in fijos and pid in m]
            if not afuera or not blandos:
                break
            sale = min(blandos, key=lambda pid: m[pid]["c"])
            a = m[sale]
            ok = [d for d in afuera if d["zl"] > a["zl"] and d["zf"] > a["zf"] and d["c"] - a["c"] >= UMBRAL
                  and clubes[d["x"]["ab"]] - (1 if a["x"]["ab"] == d["x"]["ab"] else 0) < tope(d["x"]["ab"])]
            if not ok:
                break
            b = max(ok, key=lambda d: d["c"])
            miembros.remove(sale)
            miembros.append(b["x"]["pid"])
            CAMBIOS_EQ[q].append((s, f"**{s}**: entra **{quien(s, b['x']['pid'])}** por {quien(s, sale)}. Sale: {lugar_txt(m, sale)}; entra: {lugar_txt(m, b['x']['pid'])}. "
                                     f"{nombre(b['x']['pid'])}: {b['x']['dato']}{b['x']['marcas']}", "cambio"))
        FIN_EQ[(s, q)] = miembros
        if q != "All-Rookie":
            usados.update(miembros)

# ---------------------------------------------------------------------------
# Informe
ORDEN = ["MVP", "DPOY", "Golden Glove", "Golden Boot", "Playmaker", "FMVP", "ROY", "SUB", "MIP", "STR", "WNG", "N10", "MID", "FB", "CB"]
W = []
w = W.append
tot_ind = sum(1 for s in ANIOS for q in ORDEN if GANA[s].get(q))
camb_ind = sum(1 for s in ANIOS for q in ORDEN if GANA[s].get(q) and FINAL.get((s, q)) != GANA[s][q][0])
tot_eq = sum(len(GANA[s].get(q, [])) for s in ANIOS for q in EQUIPOS)
camb_eq = sum(len(set(FIN_EQ[(s, q)]) - set(GANA[s].get(q, []))) for s in ANIOS for q in EQUIPOS)
w("# Segunda revisión de los premios 1931-1989: fórmulas del juego y partidos, combinadas (17/12/2026)")
w("")
w("Propuesta, **sin aplicar**. Por premio y, dentro de cada uno, por año.")
w("")
w("Cómo se hizo:")
w("")
w("- Dos miradas sobre los mismos candidatos: la **fórmula del juego** con los partidos de cada año (`premios-formula.ts`) y la **lectura de los partidos** "
  "(goles, pases de gol, valla, puntos de su club con él, minutos, lugar del club, OVR del año, la lista mundial y mis listas anteriores; `premios-revision2.py`).")
w(f"- Cada mirada en desvíos dentro de los candidatos, sumadas. **Un ganador cambia solo si otro le gana en las dos miradas** y queda al menos {str(UMBRAL).replace('.', ',')} adelante en la suma. "
  "Si las miradas no coinciden, queda el tuyo; si la diferencia es grande, va como **duda**.")
w("- No se tocan: el **Golden Boot** (el que hizo más goles de verdad: la fórmula mira puntos del motor), los **MVP del Olimpia de Plata** (1967-1989, premio real; tampoco pierden el premio de su puesto) y el **FMVP** "
  "(el juego lo da con los partidos de la final; solo cambia si el MVP nuevo es del campeón).")
w("- **SUB antes de 1967** (tu regla): el que no fue titular habitual, entre un sexto y el 60 % de los partidos de su club, sin arqueros. "
  "Cuenta ese año, no la carrera (como tus SUB: Yudica 1960 jugó el 57 % y Menotti 1964 el 60 %).")
w("- Reglas de tus listas: el DPOY es el mejor de los que ganaron el premio de su puesto y entra a su equipo ideal (el mediocampista, al TOTS-M); "
  "el MVP o el premio de puesto que cambia lleva al nuevo a su equipo ideal (como en tus listas: 58 de tus 59 CB están en un equipo); sin arqueros en los equipos; un jugador en un solo equipo por año; como mucho 2 del mismo club entre los que entran (3 el campeón); el ROY, en el All-Rookie; el MIP nuevo tiene que haber subido de OVR; en 1931 (todos debutan) el ROY y el All-Rookie quedan como están. "
  "En los equipos ideales y el DPOY, la fórmula de cada uno se mide contra los de su puesto (antes de 1962 las líneas mezclan puestos que la fórmula pesa distinto).")
w("- \"Fórmula 3.º, partidos 1.º\": el lugar en cada mirada.")
w("")
w(f"**Resumen:** de {tot_ind} premios individuales, cambiarían {camb_ind}; en los equipos ideales, {camb_eq} de {tot_eq} lugares.")
w("")
w("| Premio | Cambia | Por una regla | Dudas | Queda |")
w("|---|---|---|---|---|")
for q in ORDEN:
    n = [s for s in ANIOS if GANA[s].get(q)]
    c = sum(1 for (s, t, _) in NOTAS[q] if t == "cambio")
    r = sum(1 for (s, t, _) in NOTAS[q] if t == "regla")
    d = sum(1 for (s, t, _) in NOTAS[q] if t in ("duda", "real"))
    w(f"| {q} | {c} | {r} | {d} | {len(n) - c - r} |")
for q in EQUIPOS:
    c = sum(1 for (s, _, t) in CAMBIOS_EQ[q] if t == "cambio")
    r = sum(1 for (s, _, t) in CAMBIOS_EQ[q] if t == "regla")
    w(f"| {q} (lugares) | {c} | {r} | — | {sum(len(GANA[s].get(q, [])) for s in ANIOS) - c - r} |")
w("")
for q in ORDEN:
    n = [s for s in ANIOS if GANA[s].get(q)]
    if not n:
        continue
    w(f"## {q}")
    w("")
    cambios = [t for (s, k, t) in NOTAS[q] if k in ("cambio", "regla")]
    dudas = [t for (s, k, t) in NOTAS[q] if k in ("duda", "real")]
    aparte = [t for (s, k, t) in NOTAS[q] if k == "aparte"]
    if q == "SUB" and SUB_FUERA:
        w("Tus SUB de antes de 1967 que no entran en la regla (titulares habituales): " + "; ".join(f"{s} {quien(s, pid)}" for s, pid in SUB_FUERA) + ".")
        w("")
    w(f"Cambia ({len(cambios)}):" if cambios else "Sin cambios.")
    for t in cambios:
        w(f"- {t}")
    if dudas:
        w("")
        w(f"Dudas, queda el tuyo ({len(dudas)}):")
        for t in dudas:
            w(f"- {t}")
    if aparte:
        w("")
        for t in aparte:
            w(f"- {t}")
    queda = [s for s in n if FINAL.get((s, q)) == GANA[s][q][0]]
    w("")
    w(f"Quedan ({len(queda)}): {', '.join(map(str, queda)) if queda else 'ninguno'}.")
    w("")
for q in EQUIPOS:
    w(f"## {q}")
    w("")
    cs = CAMBIOS_EQ[q]
    w(f"Cambia ({len(cs)} lugares):" if cs else "Sin cambios.")
    for (s, t, _) in cs:
        w(f"- {t}")
    queda = [s for s in ANIOS if GANA[s].get(q) and set(FIN_EQ[(s, q)]) == set(GANA[s][q])]
    w("")
    w(f"Quedan igual ({len(queda)} años): {', '.join(map(str, queda))}.")
    w("")
if DEC:
    # Lo que se aplica (la decisión del usuario), por premio
    W = []
    w = W.append
    camb_ind = sum(1 for s in ANIOS for q in ORDEN if GANA[s].get(q) and FINAL.get((s, q)) != GANA[s][q][0])
    camb_eq = sum(len(set(FIN_EQ[(s, q)]) - set(GANA[s].get(q, []))) for s in ANIOS for q in EQUIPOS)
    w("# Premios 1931-1989: lo que se aplica de la segunda revisión combinada (17/12/2026)")
    w("")
    w("Tu decisión sobre `premios/revision-combinada-2026-12-17.md` (tu mensaje tal cual: `premios/listas/2026-12-17-38-decision-revision-combinada.txt`; "
      "pasada a `premios/revision-combinada-decision-2026-12-17.json`). Lo que no nombraste queda como estaba. "
      "Los equipos ideales y el All-Rookie, con libertad creativa y el tope de 2 del mismo club por selección.")
    w("")
    w(f"**Resumen:** cambian {camb_ind} premios individuales y {camb_eq} lugares de los equipos ideales y el All-Rookie.")
    w("")
    if NO_NOMBRADOS:
        w("No los nombraste, quedan como estaban: " + "; ".join(
            f"{q} {s} ({quien(s, a) if a else 'nadie'}; la revisión decía {quien(s, c)})" for q, s, tipo, a, c in NO_NOMBRADOS) + ".")
        w("")
    if PROBLEMAS:
        w("**Para mirar:** " + "; ".join(PROBLEMAS) + ".")
        w("")
    for q in ORDEN:
        if not APLICADO[q]:
            continue
        w(f"## {q}")
        w("")
        for s, tipo, txt in APLICADO[q]:
            w(f"- {txt}")
        w("")
    for q in EQUIPOS:
        cs = CAMBIOS_EQ[q]
        if not cs:
            continue
        n = Counter(t for (_, _, t) in cs)
        w(f"## {q}")
        w("")
        w("Por qué: " + ", ".join(f"{v} {dict(cambio='por las dos miradas', regla='por un premio', tope='por el tope de 2 por club', completa='para completar el equipo').get(k, k)}" for k, v in n.items()) + ".")
        w("")
        for s, txt, _ in cs:
            w(f"- {txt}")
        w("")
open(INFORME, "w").write("\n".join(W) + "\n")

# Propuesta y lista
prop = {"_nota": "Segunda revisión combinada de los premios 1931-1989 (17/12/2026): fórmulas del juego y lectura de los partidos. "
                 "Sin aplicar: el archivo sigue con premios/a-mano.json hasta que el usuario la acepte.", "temporadas": {}}
lineas = ["(Propuesta de Claude, 17/12/2026, de la segunda revisión combinada de los premios 1931-1989 "
          "(premios/revision-combinada-2026-12-17.md). NO aplicada: se aplica con premios-lista.ts solo si el usuario dice que sí.)"]
if DEC:
    prop["_nota"] = ("Lo que se aplica de la segunda revisión combinada de los premios 1931-1989 (17/12/2026): la decisión del usuario "
                     "(premios/revision-combinada-decision-2026-12-17.json), las reglas que arrastra y los equipos ideales con el tope de 2 por club.")
    lineas = ["(17/12/2026: lo que acepta el usuario de la segunda revisión combinada de los premios 1931-1989 "
              "(premios/revision-combinada-aplicada-2026-12-17.md): sus cambios, las reglas que arrastran (DPOY, FMVP) y los equipos ideales "
              "y el All-Rookie con el tope de 2 del mismo club por selección; su mensaje tal cual en 2026-12-17-38-decision-revision-combinada.txt.)"]
NOMBRE_LISTA = {"MVP": "BDO", "Playmaker": "Playmaker Award"}
for s in ANIOS:
    d = {}
    bloque = []
    for q in ORDEN:
        if GANA[s].get(q) and FINAL.get((s, q)) != GANA[s][q][0] and FINAL.get((s, q)) is not None:
            pid = FINAL[(s, q)]
            d[q] = [{"pid": pid, "nombre": nombre(pid), "club": club_de(s, pid)}]
            bloque.append(f"{NOMBRE_LISTA.get(q, q)}: {quien(s, pid)}")
    for q in EQUIPOS:
        if set(FIN_EQ[(s, q)]) != set(GANA[s].get(q, [])):
            d[q] = [{"pid": pid, "nombre": nombre(pid), "club": club_de(s, pid)} for pid in FIN_EQ[(s, q)]]
            bloque.append(f"{q}: " + "; ".join(quien(s, pid) for pid in FIN_EQ[(s, q)]))
    if d:
        prop["temporadas"][str(s)] = d
        lineas += ["", f"PREMIOS {s}"] + bloque
json.dump(prop, open(PROPUESTA, "w"), ensure_ascii=False, indent=1)
open(LISTA, "w").write("\n".join(lineas) + "\n")
print(f"individuales {tot_ind}, cambian {camb_ind}; equipos {tot_eq} lugares, cambian {camb_eq}")
for q in ORDEN:
    print(f"  {q}: " + ", ".join(f"{k} {v}" for k, v in Counter(t for (s, t, _) in NOTAS[q]).items()))
for q in EQUIPOS:
    print(f"  {q}: " + ", ".join(f"{k} {v}" for k, v in Counter(t for (s, _, t) in CAMBIOS_EQ[q]).items()))
print(f"SUB de antes de 1967 fuera de la regla: {len(SUB_FUERA)}")
if DEC:
    print("Aplicado: " + ", ".join(f"{q} {len(v)}" for q, v in APLICADO.items() if v))
    print(f"No nombrados: {[(q, s) for q, s, *_ in NO_NOMBRADOS]}")
    print(f"Problemas: {PROBLEMAS}")
