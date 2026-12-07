# Propuesta de premios 1967-1989 por algoritmo (07/12/2026). El usuario: "No
# podría ser yo quien eligiese al Playmaker del año; no tengo esa capacidad...
# los anuarios son extremadamente largos... ¿Crees que podríamos trabajarlos
# nosotros mismos a través de un algoritmo?" y, con la metodología aceptada:
# "1. Dejar bien en claro cuál es el algoritmo usado para elegir cada premio
# 2. Devolver el resultado en un MD para poder debatir 3. ... cinco nombres
# posibles y una cantidad indeterminada de menciones honoríficas... Para el
# FMVP dar solo tres nombres. 4. Para los equipos ideales (por puesto) y
# All-Rookie dar dos quintetos ideales, el titular y el suplente... 5. Hacer
# la comparación con estadísticas duras (anuarios) y la lista mundial de
# BigSoccer (1966-1994)." (fase3/pedido-usuario-2026-12-06-premios-1967-1989.md)
#
# Uso:
#   python3 tools/argentina/premios-1967-1989.py D.json SALIDA.md [LISTA.txt]
#
# D.json: el de revision-datos.py sobre la v3.3.4 (como premios-objetivos.py y
# historicos-tanda.py). LISTA.txt (opcional): los ganadores propuestos con el
# formato de premios-lista.ts, para cargarlos cuando el usuario los acepte
# (este script no toca el archivo de la liga ni premios/a-mano.json).
# Tarda un par de minutos (lee las planillas enteras).
#
# El algoritmo está explicado en el MD que escribe (sección "El algoritmo"),
# en el mismo orden que el código.
import json
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "data/argentina"
F = D / "tablas-historicas/fuente"
# --revisar LISTA_USUARIO.txt REVISION.md (desde el 07/12/2026): revisa una
# lista de premios del usuario contra el algoritmo (puesto de cada elegido en
# su ranking, reglas acordadas, huecos y el Olimpia de Plata)
REVISAR = None
if "--revisar" in sys.argv:
    _i = sys.argv.index("--revisar")
    REVISAR = (sys.argv[_i + 1], sys.argv[_i + 2])
    del sys.argv[_i:_i + 3]
D_JSON, SALIDA = sys.argv[1], sys.argv[2]
LISTA = sys.argv[3] if len(sys.argv) > 3 else None
P67 = F / "anuarios_1967_1989_parte2.xlsx"
P3 = F / "goles_formaciones_1967_1989.xlsx"
P32 = F / "jugadores_1932_1966.xlsx"
TEMPORADAS = range(1967, 1990)

# Márgenes de las menciones honoríficas: los que quedaron a menos de esto del
# quinto (o del último del quinteto suplente)
MENCION = 1.5  # puntos de puntaje
MENCION_VALLA = 0.08  # goles en contra cada 90 minutos
MENCION_PASES = 0.10  # 10 % de los pases estimados del quinto
K_DEF = 8.0  # puntos por gol en contra menos cada 90' (0,1 gol = 0,8 puntos)

# 1. El puntaje de cada temporada: el mismo con que se armó el OVR de los
# históricos (historicos-ovr-temporada.py), con la edad fija en 27, como en
# premios-objetivos.py. Lo corre entero (también 1932-1966: el MIP de 1967
# compara con 1966).
#
# Con un cambio más: los de referencia de cada temporada (contra los que se
# compara cada jugador) son los de 15 partidos o más, salvo que el que más
# jugó ese año no llegue a 30: entonces, los que jugaron la mitad que él (1985,
# un solo torneo de 15 partidos como mucho: con 15 fijos no quedaba nadie de
# referencia y casi nadie tenía puntaje).
src = (RAIZ / "tools/argentina/historicos-ovr-temporada.py").read_text()
for a, b in (("edad=s - nac", "edad=27"), ("pj >= REGULAR", "pj >= REG(s)"),
             ("REGULAR = 15\n", "REGULAR = 15\nMAXPJ = {}\nREG = lambda s: min(REGULAR, MAXPJ[s] / 2) if s in MAXPJ else REGULAR\n"),
             ('    arqueros = {r[3] for r in JA if r[5] == "Arquero"}\n',
              '    arqueros = {r[3] for r in JA if r[5] == "Arquero"}\n    _pj = Counter()\n    for _r in JA:\n        if campeonato(_r[1]):\n'
              '            _pj[(temporada(_r[0], campeonato(_r[1])), _r[3])] += _r[6] or 0\n    for (_s, _n), _v in _pj.items():\n        MAXPJ[_s] = max(MAXPJ.get(_s, 0), _v)\n')):
    assert a in src, a
    src = src.replace(a, b)
argv = sys.argv
sys.argv = ["historicos-ovr-temporada.py", D_JSON, str(P32), os.devnull, "--anuarios", str(P67), "--formaciones", str(P3)]
g = {"__name__": "__main__", "__file__": str(RAIZ / "tools/argentina/historicos-ovr-temporada.py")}
exec(compile(src, "historicos-ovr-temporada.py", "exec"), g)
sys.argv = argv
det67, arq, detalle = g["det67"], g["arq"], g["detalle"]
REF, REF67 = g["REF"], g["REF67"]
temporada, campeonato = g["temporada"], g["campeonato"]
JA, JUG = g["JA"], g["JUG"]
CLUBES = g["CLUBES"]  # nombre de la planilla -> abreviatura
ARQUEROS = g["arqueros"]

norm = lambda s: " ".join(unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower().replace("'", " ").split())
f1 = lambda x: f"{x:.1f}".replace(".", ",")
f2 = lambda x: f"{x:.2f}".replace(".", ",")


# 2. Los números de cada partido (parte 3): minutos, goles de su club y del
# rival con él en cancha, vallas invictas, goles propios
def leer_campo(xlsx, temp):
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    goles = defaultdict(list)
    for r in wb["Goles"].iter_rows(min_row=2, values_only=True):
        if not r or r[0] is None:
            continue
        k = (r[0], r[1], r[2], r[3], r[4])
        club = r[5]
        suma = club if r[8] != "en contra" else (r[4] if club == r[3] else r[3])
        goles[k].append((suma, r[7] if isinstance(r[7], int) else 45, r[6], r[8], club))
    form = defaultdict(list)
    for r in wb["Formaciones"].iter_rows(min_row=2, values_only=True):
        if r and r[0] is not None:
            form[(r[0], r[1], r[2], r[3], r[4])].append(r)
    E = defaultdict(Counter)
    for k, filas in form.items():
        s = temp(k[0], k[1])
        if s is None:
            continue
        gs = goles.get(k, [])
        total = Counter(x[0] for x in gs)
        for r in filas:
            tit = r[7] == "Titular"
            ent = r[8] if isinstance(r[8], int) else None
            if not tit and ent is None:
                continue
            a, b = (0 if tit else ent), 90
            for x in (r[9], r[10]):
                if isinstance(x, int):
                    b = min(b, x)
            b = max(a, b)
            club = r[5]
            rival = k[4] if club == k[3] else k[3]
            e = E[(s, r[6], club)]
            e["pj"] += 1
            e["tit"] += tit
            e["min"] += b - a
            e["exp"] += isinstance(r[10], int)
            for suma, m, autor, tipo, cautor in gs:
                if a < m <= b or (m > 90 and b >= 90) or (a == 0 and m == 0):
                    if suma == club:
                        e["gf"] += 1
                        e["gf_jug"] += autor != r[6] and tipo == "jugada" and cautor == club
                    elif suma == rival:
                        e["gc"] += 1
                if autor == r[6] and cautor == club and tipo != "en contra":
                    e["goles"] += 1
                    e["penales"] += tipo == "penal"
            if tit and b == 90:
                e["completos"] += 1
                e["invictas"] += total.get(rival, 0) == 0
    return E


temp67 = lambda a, t: temporada(a, campeonato(t)) if campeonato(t) else None
C67 = leer_campo(P3, temp67)
C32 = leer_campo(P32, lambda a, t: int(a))

# Goles por partido de cada club (promedio de la liga, por equipo) en los
# campeonatos de cada temporada, de la hoja Partidos de la parte 2
wp = openpyxl.load_workbook(P67, read_only=True, data_only=True)
gl = defaultdict(lambda: [0, 0])
for r in wp["Partidos"].iter_rows(min_row=2, values_only=True):
    if r and r[0] is not None and campeonato(r[1]) and r[9] == "Jugado" and isinstance(r[6], int):
        s = temp67(r[0], r[1])
        gl[s][0] += r[6] + r[7]
        gl[s][1] += 2
LIGA_GC = {s: a / b for s, (a, b) in gl.items()}
# Campeones de cada torneo (hoja Torneos) y goleadores de cada torneo (hoja Goleadores)
CAMP_TORNEO = defaultdict(list)
for r in wp["Torneos"].iter_rows(min_row=2, values_only=True):
    if r and r[0] is not None and campeonato(r[1]) and r[5]:
        CAMP_TORNEO[temp67(r[0], r[1])].append((r[1], r[5]))
GOLEADOR_TORNEO = defaultdict(list)
for r in wp["Goleadores"].iter_rows(min_row=2, values_only=True):
    if r and r[0] is not None and campeonato(r[1]) and r[2] == 1:
        GOLEADOR_TORNEO[temp67(r[0], r[1])].append((r[1], r[3], r[4], r[5], r[7]))
CAMPEON = {x["temporada"]: x["campeon"] for x in json.load(open(D / "campeones.json"))["temporadas"]}
ABREV_A_PLANILLA = defaultdict(set)
for k, v in CLUBES.items():
    ABREV_A_PLANILLA[v].add(k)

# 3. Las personas: las de las tandas de históricos (los homónimos ya están
# separados), las leyendas de la base que siguieron después de 1990 y, si
# falta alguno, el nombre del anuario solo
js = []
# (la tanda 4, las leyendas de la base que siguieron después de 1990, desde el
# 07/12/2026: con su puesto de cada temporada)
for n in sorted(int(f.stem.split("-")[1]) for f in (D / "historicos").glob("tanda-*.json")):
    js += json.load(open(D / f"historicos/tanda-{n}.json"))["jugadores"]
dj = json.load(open(D / "historicos/desde-juego.json"))["jugadores"]
ppt = json.load(open(D / "historicos/puestos-por-temporada.json"))["jugadores"]
pu = json.load(open(D / "historicos/puestos.json"))
LEY = json.load(open(D / "leyendas.json"))["jugadores"]


class Persona:
    def __init__(self, anuario, nombre, nac, pos_carrera, pos=None, fuente="tanda"):
        self.anuario, self.nombre, self.nac = anuario, nombre, nac
        self.pos_carrera, self.pos, self.fuente = pos_carrera, pos or {}, fuente
        self.temporadas = set()


PERS = []
por_anuario_temp = defaultdict(list)
for j in js:
    nom = " ".join(x for x in (j["nombre"], j["apellido"]) if x)
    nac = dj.get(nom, {}).get("nacimiento", j["nacimiento"])
    pt = ppt.get(j["anuario"] + "|" + str(j["nacimiento"]), {"temporadas": {}})
    pos = {int(k): v["pos"] for k, v in pt["temporadas"].items()}
    k = f"{nom} ({nac})"
    if k in pu["jugadores"]:
        pos = {s: pu["jugadores"][k] for s in pos}
    for r, v in pu["temporadas"].get(k, {}).items():
        if r == "carrera":
            continue
        a, b = (list(map(int, r.split("-"))) + [None])[:2]
        for s in range(a, (b or a) + 1):
            if s in pos:
                pos[s] = v.split("/")[0]
    p = Persona(j["anuario"], nom, nac, j["pos"], pos)
    p.clubes = defaultdict(set)
    for c in j["carrera"]:
        p.temporadas.add(c["temporada"])
        p.clubes[c["temporada"]].add(c.get("clubAnuario") or c["club"])
        por_anuario_temp[(j["anuario"], c["temporada"])].append(p)
    PERS.append(p)
nombres_ja = defaultdict(set)
for r in JA:
    if campeonato(r[1]):
        nombres_ja[r[3]].add(temp67(r[0], r[1]))
for r in JUG:
    nombres_ja[r[3]].add(int(r[0]))
for e in LEY:
    a = e.get("nombreAnuario")
    if not a or any(p.anuario == a for p in PERS):
        continue
    p = Persona(a, " ".join(x for x in (e["nombre"], e["apellido"]) if x), e["nacimiento"], e["pos"], fuente="leyenda")
    p.clubes = defaultdict(set)
    for s in nombres_ja[a]:
        p.temporadas.add(s)
        por_anuario_temp[(a, s)].append(p)
    PERS.append(p)
huerfanos = []


def persona(anuario, s, club=None):
    c = por_anuario_temp.get((anuario, s), [])
    if len(c) > 1 and club:
        c = [p for p in c if club in p.clubes.get(s, ())] or c
    if c:
        return c[0]
    p = Persona(anuario, " ".join(reversed(anuario.split(", "))).title() if ", " in anuario else anuario.title(), None, None, fuente="anuario")
    p.clubes = defaultdict(set)
    for t in nombres_ja[anuario]:
        p.temporadas.add(t)
        por_anuario_temp[(anuario, t)].append(p)
    PERS.append(p)
    huerfanos.append(anuario)
    return p


por_nombre = Counter(norm(p.nombre) for p in PERS if p.fuente != "anuario")

# 4. Cada temporada de cada persona: partidos (parte 2), números de campo
# (parte 3), puntaje, línea, titular
T = {}  # (temporada, id persona) -> datos
PJ_CLUB = defaultdict(Counter)  # (temporada, anuario) -> club -> pj
for r in JA:
    if campeonato(r[1]):
        PJ_CLUB[(temp67(r[0], r[1]), r[3])][r[2]] += r[6] or 0
for r in JUG:
    PJ_CLUB[(int(r[0]), r[3])][r[2]] += r[6] or 0
TOPE = defaultdict(int)
for (s, a), cs in PJ_CLUB.items():
    for c, n in cs.items():
        TOPE[(s, c)] = max(TOPE[(s, c)], n)
LINEA_CARRERA = {"C": "ARQ", "FC": "DEF", "PF": "DEF", "GF": "DEF", "G": "MED", "SG": "MED", "PG": "ATA", "SF": "ATA", "F": "ATA"}
DATOS = {}  # (s, anuario) -> dict
for (s, a), cs in PJ_CLUB.items():
    club = cs.most_common(1)[0][0]
    d = det67.get((s, a)) if s >= 1967 else None
    if s >= 1967:
        if (s, a) in arq:
            base, gr = arq[(s, a)]["base"], "ARQ"
        elif d and "base" in d:
            base, gr = d["base"], d["gr"]
        else:
            base, gr = None, None
    else:
        x = detalle.get((s, a))
        base, gr = (x["base"], x["gr"]) if x and "base" in x else (None, None)
    pj = sum(cs.values())
    DATOS[(s, a)] = dict(club=club, pj=pj, base=base, gr=gr, titular=pj >= TOPE[(s, club)] / 2, cuarto=pj >= TOPE[(s, club)] / 4)

J = []  # temporadas 1967-1989 con puntaje
for s in TEMPORADAS:
    for (ss, a), x in DATOS.items():
        if ss != s or x["base"] is None:
            continue
        p = persona(a, s, x["club"])
        c = Counter()
        for cl in PJ_CLUB[(s, a)]:
            c.update(C67.get((s, a, cl), {}))
        arquero = x["gr"] == "ARQ"
        pos = "C" if arquero else p.pos.get(s) or det67[(s, a)]["pos"]
        if pos == "C" and not arquero:
            pos = det67[(s, a)]["pos"]
        if arquero:
            media = REF["ARQ"][0]
        else:
            media = REF67[x["gr"]][0]
        J.append(dict(p=p, a=a, s=s, club=x["club"], ab=CLUBES.get(x["club"], x["club"][:3].upper()), pj=x["pj"], titular=x["titular"], cuarto=x["cuarto"],
                      base=x["base"], gr=x["gr"], sx0=x["base"] - media, pos=pos, arquero=arquero, c=c,
                      todos_clubes=list(PJ_CLUB[(s, a)])))
# Goles, titularidades y entradas de la parte 2 (las cifras oficiales del anuario)
P2 = defaultdict(Counter)
for r in JA:
    if campeonato(r[1]):
        k = (temp67(r[0], r[1]), r[3])
        P2[k]["pj"] += r[6] or 0
        P2[k]["tit"] += r[7] or 0
        P2[k]["entro"] += r[8] or 0
        P2[k]["goles"] += r[9] or 0
        P2[k]["penales"] += r[10] or 0
        P2[k]["exp"] += r[11] or 0
for x in J:
    x["p2"] = P2[(x["s"], x["a"])]
    m = max(x["c"]["min"], 1)
    x["min"] = x["c"]["min"]
    x["gc90"] = x["c"]["gc"] / m * 90 if x["c"]["min"] >= 450 else None
    x["gf90"] = x["c"]["gf"] / m * 90 if x["c"]["min"] >= 450 else None
    x["comp90"] = x["c"]["gf_jug"] / m * 90 if x["c"]["min"] >= 450 else 0.0
    x["debut"] = min(x["p"].temporadas | {x["s"]})
    x["deb"] = x["debut"] == x["s"] and x["cuarto"]

# 5. La lista mundial de BigSoccer (los 23 mejores del mundo de cada año). La
# lista N es de temporada europea (julio de N-1 a junio de N): hasta 1984 cubre
# la mitad de nuestra temporada N-1 y la mitad de la N; la temporada 1985 (el
# Nacional, de febrero a junio) queda entera en la lista 1985, y desde 1986
# nuestras temporadas son como las europeas (1985/86 = 1986): la lista N es la
# temporada N entera.
MUNDIAL = json.load(open(D / "premios/fuente/lista-mundial-1920-1994.json"))["anios"]
CL_MUNDIAL = {"Estudiantes de La Plata": "Estudiantes (LP)"}


def cobertura(N):
    """Temporadas nuestras que cubre la lista N y con qué peso."""
    if N <= 1984:
        return [(N - 1, 0.5), (N, 0.5)]
    if N == 1985:
        return [(1984, 0.5), (1985, 1.0)]
    return [(N, 1.0)]


por_ap = defaultdict(list)
for x in J:
    por_ap[norm(x["a"].partition(",")[0])].append(x)
NOMINADOS = defaultdict(list)  # (s, id persona) -> [(N, puesto en el podio o None, peso)]
NO_ENCONTRADOS, FUERA = [], []
for k, v in MUNDIAL.items():
    N = int(k)
    if not 1966 <= N <= 1994:
        continue
    for x in v["jugadores"]:
        if x["liga"] != "ARG":
            continue
        club = CL_MUNDIAL.get(x["club"], x["club"])
        cob = [(s, w) for s, w in cobertura(N) if s in TEMPORADAS]
        if not cob:
            FUERA.append(f"lista {N}: {x['nombre']} {x['apellido'].title()} ({x['club']})")
            continue
        ap = norm(x["apellido"]).split()
        pn = norm(x["nombre"]).split()
        c = [y for y in por_ap.get(" ".join(ap), []) + por_ap.get(ap[0], []) if (not pn or pn[0] in norm(y["a"].partition(",")[2]).split())]
        c = [y for y in c if club in y["todos_clubes"] and any(y["s"] == s for s, _ in cob)]
        if not c:
            NO_ENCONTRADOS.append(f"lista {N}: {x['nombre']} {x['apellido'].title()} ({x['club']})")
            continue
        puesto = next((i + 1 for i, pp in enumerate(v["podio"]) if ap[0] in norm(pp).split() and (not pn or pn[0] in norm(pp).split())), None)
        for y in {id(y): y for y in c}.values():
            for s, w in cob:
                if y["s"] == s:
                    NOMINADOS[(s, id(y["p"]))].append((N, puesto, w))
MAXMIN = defaultdict(int)
MAXMIN_ARQ = defaultdict(int)
for x in J:
    MAXMIN[x["s"]] = max(MAXMIN[x["s"]], x["c"]["min"])
    if x["arquero"]:
        MAXMIN_ARQ[x["s"]] = max(MAXMIN_ARQ[x["s"]], x["c"]["min"])
for x in J:
    ns = NOMINADOS.get((x["s"], id(x["p"])), [])
    x["listas"] = ns
    x["en_todas"] = sum(w for _, _, w in ns) >= 1  # en todas las listas que cubren su temporada
    x["podio_todas"] = x["en_todas"] and all(pp for _, pp, _ in ns)
    x["emp"] = sum(2 * w + (2 * w if pp else 0) for _, pp, w in ns) if x["titular"] else 0.0
    x["sc"] = x["base"] + x["emp"]
    x["sx"] = x["sx0"] + x["emp"]
    lg = LIGA_GC.get(x["s"], 1.2)
    # Lo de los goles en contra cuenta entero desde la mitad de los minutos del
    # que más jugó ese año; con menos, en proporción (una muestra chica no
    # decide un premio)
    peso = min(1.0, x["min"] / (MAXMIN[x["s"]] / 2))
    x["def"] = K_DEF * (lg - x["gc90"]) * peso if x["gc90"] is not None else 0.0
    x["sc_def"] = x["sc"] + x["def"]
    x["sx_def"] = x["sx"] + x["def"]

# 6. El Playmaker: los pases de gol estimados, con la fórmula que mejor
# acierta en 1932-1966 (ahí sí hay pases reales: historicos/pases-de-gol-1932-1966.json)
pases = json.load(open(D / "historicos/pases-de-gol-1932-1966.json"))["pases"]
PAS = Counter()
for k, v in pases.items():
    n, s, c = k.split("|")
    PAS[(int(s), n)] += v
pos32 = {}
for p in PERS:
    for s, v in p.pos.items():
        if s < 1967:
            pos32[(s, p.anuario)] = v
GPM = g["gpm"]
POS = ["FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
ATA = ("PG", "SF", "F")
filas32 = []
for (s, a), x in DATOS.items():
    if s >= 1967 or x["base"] is None or x["gr"] == "ARQ" or (s, a) not in pos32 or pos32[(s, a)] == "C" or x["pj"] < 10 or s not in GPM:
        continue
    c = Counter()
    for cl in PJ_CLUB[(s, a)]:
        c.update(C32.get((s, a, cl), {}))
    if c["min"] < 450:
        continue
    filas32.append(dict(s=s, a=a, pos=pos32[(s, a)], pj=x["pj"], titular=x["titular"], sc=x["base"], pas=PAS[(s, a)],
                        tm=c["gf_jug"] / c["min"] * 90 / (GPM[s] / 2)))
media32 = defaultdict(list)
for f in filas32:
    media32[f["s"]].append(f["pas"] / f["pj"])
for f in filas32:
    f["y"] = f["pas"] / f["pj"] / np.mean(media32[f["s"]])
xpm = lambda f: [1.0] + [1.0 if f["pos"] == q else 0.0 for q in POS[1:]] + [f["tm"] * (f["pos"] in ATA), f["sc"] * (f["pos"] in ATA)]
A = np.array([xpm(f) for f in filas32])
B_PM = np.linalg.lstsq(A, np.array([f["y"] for f in filas32]), rcond=None)[0]
pred32 = A @ B_PM
PRUEBA = dict(anios=0, real_en_5=0, elegido_en_5=0, aciertos=0, filas=[])
for s in sorted({f["s"] for f in filas32}):
    xs = [(f, q) for f, q in zip(filas32, pred32) if f["s"] == s and f["titular"]]
    reales = sorted(xs, key=lambda fq: -fq[0]["pas"])
    orden = sorted(xs, key=lambda fq: -fq[1] * fq[0]["pj"])
    corte = reales[4][0]["pas"]
    lugar = [fq[0]["a"] for fq in orden].index(reales[0][0]["a"]) + 1
    PRUEBA["anios"] += 1
    PRUEBA["real_en_5"] += lugar <= 5
    PRUEBA["elegido_en_5"] += orden[0][0]["pas"] >= corte
    PRUEBA["aciertos"] += orden[0][0]["pas"] >= reales[0][0]["pas"]
# Escala: los pases relativos al promedio de su año, por el promedio de los
# titulares de campo de la planilla 1932-1966 (pases que nombra el anuario:
# entre el 43 y el 65 % de los que hubo), para compararlos con esa tabla
PM_ESCALA = float(np.mean([f["pas"] / f["pj"] for f in filas32 if f["titular"]]))
for x in J:
    if x["arquero"]:
        x["pm"] = 0.0
        continue
    lg = LIGA_GC.get(x["s"], 1.2)
    f = dict(pos=x["pos"], tm=x["comp90"] / lg, sc=x["base"])
    x["pm_rel"] = max(float(np.array(xpm(f)) @ B_PM), 0.0)
    x["pm"] = x["pm_rel"] * x["pj"]  # pases estimados en la temporada (escala relativa × partidos)

# 7. Los premios, temporada por temporada
PREMIO_DEL_PUESTO = {"FC": "CB", "PF": "CB", "GF": "FB", "G": "MID", "SG": "MID", "PG": "N10", "SF": "WNG", "F": "STR", "C": "Golden Glove"}
GRUPO = {"CB": {"FC", "PF"}, "FB": {"GF"}, "MID": {"G", "SG"}, "N10": {"PG"}, "WNG": {"SF"}, "STR": {"F"}}
DEF_POS = {"FC", "PF", "GF"}
PUESTO_TXT = {"C": "arquero", "FC": "central", "PF": "central", "GF": "lateral", "G": "volante central", "SG": "volante", "PG": "enganche", "SF": "puntero", "F": "centrodelantero"}


def nombre(x):
    p = x["p"]
    n = p.nombre + (f" ({p.nac})" if por_nombre[norm(p.nombre)] > 1 and p.nac else "")
    return n


def txt(x):
    return f"{nombre(x)} ({x['ab']})"


def marca(x):
    m = ""
    if x["listas"]:
        m += " ★" if x["en_todas"] else " ☆"
    return m


def ranking(xs, clave, forzado=None):
    orden = sorted(xs, key=lambda x: -clave(x))
    if forzado is not None and forzado in orden:
        orden.remove(forzado)
        orden.insert(0, forzado)
    return orden


def con_menciones(orden, clave, margen, n=5, relativo=False):
    top = orden[:n]
    if len(orden) <= n:
        return top, []
    corte = clave(top[-1]) * (1 - margen) if relativo else clave(top[-1]) - margen
    men = [x for x in orden[n:] if clave(x) >= corte]
    return top, men


def un_quinteto(pool, clave, reglas, campeones, usados, forzados=()):
    """Un quinteto con las reglas de puestos [(puestos, mínimo, máximo)] y el
    reparto por club (2; 3 si su club salió campeón de un torneo ese año)."""
    eq = []
    cands = [x for x in sorted(pool, key=lambda x: -clave(x)) if id(x["p"]) not in usados]
    fz = [x for x in forzados if x in cands]
    cands = fz + [x for x in cands if x not in fz]

    def entra(x):
        if len(eq) >= 5 or any(y["p"] is x["p"] for y in eq):
            return False
        cc = Counter(y["club"] for y in eq)
        if cc[x["club"]] >= (3 if x["club"] in campeones else 2):
            return False
        falta = 0
        for ps, mn, mx in reglas:
            ya = sum(1 for y in eq + [x] if y["pos"] in ps)
            if ya > mx:
                return False
            falta += max(mn - ya, 0)
        return falta <= 5 - len(eq) - 1

    for x in cands:
        if entra(x):
            eq.append(x)
    return eq


R = {}  # temporada -> resultados
for s in TEMPORADAS:
    xs = [x for x in J if x["s"] == s]
    reg = [x for x in xs if x["titular"]]
    campeones = {c for _, c in CAMP_TORNEO[s]}
    campeon = CAMPEON.get(s)
    campeon_pl = ABREV_A_PLANILLA.get(campeon, set())
    r = {}
    # BDO
    bdo_forz = [x for x in reg if x["podio_todas"]]
    bdo_forz = sorted(bdo_forz, key=lambda x: (sum(pp for _, pp, _ in x["listas"]), -x["sx"]))[:1]
    orden = ranking(reg, lambda x: x["sx"], bdo_forz[0] if bdo_forz else None)
    r["BDO"] = (orden, lambda x: x["sx"], MENCION, False, "podio de la lista mundial" if bdo_forz else None)
    # DPOY (arqueros, centrales, laterales y volantes centrales)
    dp_pool = [x for x in reg if x["pos"] in DEF_POS | {"G", "C"}]
    dp_forz = sorted([x for x in dp_pool if x["en_todas"] and not x["arquero"]], key=lambda x: -x["sx_def"])[:1]
    orden = ranking(dp_pool, lambda x: x["sx_def"], dp_forz[0] if dp_forz else None)
    r["DPOY"] = (orden, lambda x: x["sx_def"], MENCION, False, "en la lista mundial todo el año" if dp_forz else None)
    dpoy = orden[0]
    # Golden Glove: la valla menos vencida con él en el arco
    gg_pool = [x for x in reg if x["arquero"] and x["gc90"] is not None and x["min"] >= MAXMIN_ARQ[s] / 2]
    clave_gg = lambda x: -x["gc90"] + x["c"]["invictas"] / 1000
    orden = ranking(gg_pool, clave_gg, dpoy if dpoy["arquero"] else None)
    nat = sorted(gg_pool, key=lambda x: -clave_gg(x))
    r["Golden Glove"] = (orden, clave_gg, MENCION_VALLA, False, "es el DPOY" if dpoy["arquero"] and nat and nat[0] is not dpoy else None)
    # Premios por puesto
    for prem, G in GRUPO.items():
        pool = [x for x in reg if x["pos"] in G and not x["arquero"]]
        clave = (lambda x: x["sc_def"]) if prem in ("CB", "FB") else (lambda x: x["sc"])
        forz = dpoy if (not dpoy["arquero"] and dpoy["pos"] in G) else None
        orden = ranking(pool, clave, forz)
        nat = sorted(pool, key=lambda x: -clave(x))
        r[prem] = (orden, clave, MENCION, False, "es el DPOY" if forz is not None and nat and nat[0] is not forz else None)
    # ROY
    deb = [x for x in xs if x["deb"]]
    r["ROY"] = (ranking(deb, lambda x: x["sx"]), lambda x: x["sx"], MENCION, False, None)
    # MIP: contra su última temporada de titular
    def mejora(x):
        antes = [t for t in x["p"].temporadas if t < s and DATOS.get((t, x["a"]), {}).get("titular") and DATOS[(t, x["a"])]["base"] is not None]
        if not antes:
            return None
        t = max(antes)
        return x["base"] - DATOS[(t, x["a"])]["base"], t
    mip = []
    for x in reg:
        m = mejora(x)
        if m and m[0] > 0:
            x["mejora"], x["mejora_desde"] = m
            mip.append(x)
    r["MIP"] = (ranking(mip, lambda x: x["mejora"]), lambda x: x["mejora"], MENCION, False, None)
    # SUB: el mejor de la rotación (entró desde el banco en la mitad de sus
    # partidos o más), con 8 partidos o más
    sub = [x for x in xs if not x["arquero"] and x["pj"] >= 8 and x["p2"]["entro"] * 2 >= x["p2"]["pj"]]
    r["SUB"] = (ranking(sub, lambda x: x["sx"]), lambda x: x["sx"], MENCION, False, None)
    # Playmaker
    pm = [x for x in reg if not x["arquero"]]
    r["Playmaker Award"] = (ranking(pm, lambda x: x["pm"]), lambda x: x["pm"], MENCION_PASES, True, None)
    # Golden Boot: el goleador (el dato del anuario); empate: menos partidos y menos penales
    gb = sorted([x for x in xs if x["p2"]["goles"] > 0], key=lambda x: (-x["p2"]["goles"], x["p2"]["pj"], x["p2"]["penales"]))
    r["Golden Boot"] = (gb, lambda x: x["p2"]["goles"], 0, False, None)
    # FMVP: el mejor del campeón; si el BDO es del campeón, el BDO
    fm = [x for x in reg if x["club"] in campeon_pl or any(c in campeon_pl for c in x["todos_clubes"] if PJ_CLUB[(s, x["a"])][c] >= TOPE[(s, c)] / 2)]
    bdo = r["BDO"][0][0]
    orden = ranking(fm, lambda x: x["sx"], bdo if bdo in fm else None)
    r["FMVP"] = (orden, lambda x: x["sx"], 0, False, "es el BDO" if bdo in fm and sorted(fm, key=lambda x: -x["sx"])[0] is not bdo else None)
    # Equipos ideales: TOTS-D (centrales y laterales: 2 y 2 como mínimo),
    # TOTS-M (volantes centrales, volantes y enganches: un volante central y un
    # volante como mínimo, dos enganches como mucho) y TOTS-A (enganches,
    # punteros y centrodelanteros: un puntero y un centrodelantero como
    # mínimo). Cada jugador en un solo quinteto por año. Primero los
    # titulares de las tres líneas y después los suplentes.
    forz_eq = [x for x in reg if x["en_todas"] and not x["arquero"]] + [x for x in (bdo, dpoy) if not x["arquero"]]
    lineas = {
        "TOTS-D": ([x for x in reg if x["pos"] in DEF_POS], lambda x: x["sc_def"], [({"GF"}, 2, 3), ({"FC", "PF"}, 2, 3)]),
        "TOTS-M": ([x for x in reg if x["pos"] in {"G", "SG", "PG"}], lambda x: x["sc"], [({"G"}, 1, 3), ({"SG"}, 1, 4), ({"PG"}, 0, 2)]),
        "TOTS-A": ([x for x in reg if x["pos"] in {"PG", "SF", "F"}], lambda x: x["sc"], [({"SF"}, 1, 3), ({"F"}, 1, 3)]),
    }
    ocup = set()
    eqs = defaultdict(list)
    for vuelta in range(2):
        for L in ("TOTS-D", "TOTS-M", "TOTS-A"):
            pool, clave, reglas = lineas[L]
            fz = [x for x in forz_eq if x in pool] if vuelta == 0 else []
            q = un_quinteto(pool, clave, reglas, campeones, ocup, fz)
            eqs[L].append(q)
            ocup |= {id(x["p"]) for x in q}
    for L in ("TOTS-D", "TOTS-M", "TOTS-A"):
        pool, clave, _ = lineas[L]
        t, sup = eqs[L]
        corte = min(clave(x) for x in (sup or t)) - MENCION if (sup or t) else 0
        r[L] = ((t, sup), clave, [x for x in sorted(pool, key=lambda x: -clave(x)) if id(x["p"]) not in ocup and clave(x) >= corte])
    # All-Rookie: los diez mejores debutantes, sin puestos, con el reparto por
    # club; el ROY en el titular
    roy = r["ROY"][0][0] if r["ROY"][0] else None
    clave_r = lambda x: x["sx"]
    t = un_quinteto(deb, clave_r, [], campeones, set(), [roy] if roy else [])
    sup = un_quinteto(deb, clave_r, [], campeones, {id(x["p"]) for x in t})
    usados = {id(x["p"]) for x in t + sup}
    corte = min(clave_r(x) for x in (sup or t)) - MENCION if (sup or t) else 0
    r["All-Rookie"] = ((t, sup), clave_r, [x for x in sorted(deb, key=lambda x: -clave_r(x)) if id(x["p"]) not in usados and clave_r(x) >= corte])
    R[s] = dict(r=r, campeones=CAMP_TORNEO[s], campeon=campeon, n_reg=len(reg), n_deb=len(deb))


# Control: partidos, titularidades y goles de la parte 3 contra la parte 2
ok = Counter()
J2 = defaultdict(Counter)
for r in JA:
    if campeonato(r[1]):
        k = (temp67(r[0], r[1]), r[3], r[2])
        J2[k]["pj"] += r[6] or 0
        J2[k]["tit"] += r[7] or 0
        J2[k]["goles"] += r[9] or 0
for k, v in J2.items():
    e = C67.get(k, Counter())
    for c, c3 in (("pj", "pj"), ("tit", "tit"), ("goles", "goles")):
        ok[c + (" igual" if e[c3] == v[c] else " distinto")] += 1

# 8. El MD
def dato(prem, x):
    """El número que decide el premio, y los datos duros que importan."""
    p2 = x["p2"]
    base = f"{p2['pj']} PJ"
    if prem == "Golden Glove":
        return f"{f2(x['gc90'])} goles en contra cada 90', {x['c']['invictas']} vallas invictas, {base}"
    if prem == "Golden Boot":
        return f"{p2['goles']} goles ({p2['penales']} de penal), {base}"
    if prem == "MIP":
        return f"{'+' if x['mejora'] >= 0 else ''}{f1(x['mejora'])} contra {x['mejora_desde']}, {base}"
    if prem == "Playmaker Award":
        return f"{f1(x['pm'] * PM_ESCALA)} pases estimados, {PUESTO_TXT[x['pos']]}, sus compañeros hicieron {f2(x['comp90'])} goles de jugada cada 90' con él, {base}"
    if prem in ("DPOY", "CB", "FB"):
        gc = f"{f2(x['gc90'])} en contra cada 90' con él" if x["gc90"] is not None else "sin minutos suficientes"
        v = x["sx_def"] if prem == "DPOY" else x["sc_def"]
        return f"{f1(v)} · {PUESTO_TXT[x['pos']]}, {gc}, {base}"
    v = x["sx"] if prem in ("BDO", "ROY", "SUB", "FMVP") else x["sc"]
    extra = f", {p2['goles']} goles" if not x["arquero"] else f", {f2(x['gc90'])} en contra cada 90'" if x["gc90"] is not None else ""
    return f"{f1(v)} · {PUESTO_TXT[x['pos']]}, {base}{extra}"


def corto(prem, x, clave):
    if prem == "Golden Glove":
        return f"{f2(x['gc90'])} en contra cada 90'"
    if prem == "Playmaker Award":
        return f"{f1(x['pm'] * PM_ESCALA)} pases estimados"
    if prem == "MIP":
        return f"+{f1(x['mejora'])}"
    return f1(clave(x))


def celda(prem, x):
    return f"**{txt(x)}**{marca(x)}: {dato(prem, x)}"


INDIVIDUALES = ["BDO", "Golden Glove", "DPOY", "CB", "FB", "MID", "N10", "WNG", "STR", "ROY", "MIP", "Playmaker Award", "SUB"]
EQUIPOS = ["TOTS-D", "TOTS-M", "TOTS-A", "All-Rookie"]
NOMBRE_PREMIO = {"BDO": "BDO (mejor jugador)", "Golden Glove": "Golden Glove (arquero)", "DPOY": "DPOY (mejor defensor)", "CB": "CB (central)", "FB": "FB (lateral)",
                 "MID": "MID (volante)", "N10": "N10 (enganche)", "WNG": "WNG (puntero)", "STR": "STR (centrodelantero)", "ROY": "ROY (debutante)", "MIP": "MIP (el que más mejoró)",
                 "Playmaker Award": "Playmaker (pases de gol, estimados)", "SUB": "SUB (mejor de la rotación)", "Golden Boot": "Golden Boot (goleador)", "FMVP": "FMVP (figura del campeón)",
                 "TOTS-D": "TOTS-D (defensores)", "TOTS-M": "TOTS-M (medios)", "TOTS-A": "TOTS-A (atacantes)", "All-Rookie": "All-Rookie (debutantes)"}
L = []
w = L.append
w("# Premios 1967-1989: propuesta por algoritmo (para debatir)")
w("")
w("Pedido del usuario del 06 y 07/12/2026 (tal cual en")
w("`fase3/pedido-usuario-2026-12-06-premios-1967-1989.md`). Lo arma")
w("`tools/argentina/premios-1967-1989.py` con las planillas de los anuarios")
w("1967-1989 (parte 2: tablas, partidos y jugadores; parte 3: goles y")
w("formaciones de cada partido) y la lista mundial de BigSoccer. **No está")
w("cargado en el archivo**: es la propuesta. Cuando la corrijas, se carga como")
w("las listas de 1932-1966.")
w("")
w("## Cómo leerlo")
w("")
w("- Cada premio tiene cinco candidatos en orden (el primero es el propuesto) y")
w("  las menciones honoríficas: los que quedaron cerca del quinto. Si la camada")
w("  es pareja hay muchas menciones; si no, ninguna.")
w("- Al lado de cada nombre, el número que decide el premio y los datos duros")
w("  del anuario (partidos, goles, goles en contra con él en cancha...). El número")
w("  es el puntaje de la temporada (medida 1 de abajo); en BDO, DPOY, ROY, SUB,")
w("  FMVP y All-Rookie, el puntaje sobre su línea (medida 2: 0 = un titular")
w("  promedio de su línea; los arqueros y defensores del DPOY, con lo de los")
w("  goles en contra sumado).")
w("- Los nombres y los clubes son los del archivo (ARG = Argentinos Juniors).")
w("- ★: está en la lista mundial de BigSoccer todo el año (en las dos listas")
w("  que cubren su temporada, o en la única que la cubre entera); ☆: en una de")
w("  las dos.")
w("- La temporada es la del archivo: hasta 1985, el Metropolitano y el Nacional")
w("  del año juntos (1985: solo el Nacional); desde 1986, la temporada europea")
w("  (1986 = 1985/86). Los partidos son los de los campeonatos (sin")
w("  Reclasificatorios, Promocionales ni Petit Torneo).")
w("")
w("## El algoritmo")
w("")
w("### Las medidas")
w("")
w("1. **Puntaje de la temporada.** Es el mismo número con que se armó el OVR de")
w("   cada temporada de los históricos: minutos, titularidades, goles (en la")
w("   escala de su época), puntos por partido de su club y si fue campeón,")
w("   comparado con los de su línea ese año (arqueros; defensores, con los")
w("   laterales; medios; atacantes, con el enganche) y llevado a la escala de")
w("   hoy. Sin la jerarquía, sin suavizar y sin la edad (todos con 27): mide la")
w("   temporada, no el nombre. Los premios de un puesto comparan este puntaje")
w("   entre los de ese puesto. Una diferencia con el OVR: en 1985 (solo el")
w("   Nacional, 15 partidos como mucho) los de referencia son los que jugaron 8")
w("   partidos o más; con los 15 de siempre no quedaba casi nadie con puntaje.")
w("2. **Puntaje sobre su línea.** Para los premios que mezclan puestos (BDO,")
w("   DPOY, ROY, SUB, FMVP, All-Rookie): el puntaje menos el del titular")
w("   promedio de su línea (si no, ganarían siempre los arqueros, que en la")
w("   escala de hoy tienen el promedio más alto).")
w("3. **Titular:** jugó la mitad de los partidos del que más jugó en su club ese")
w("   año, o más. Solo los titulares compiten (salvo ROY, SUB y All-Rookie).")
w("4. **Debutante:** su primera temporada en la Primera de la liga (desde 1932;")
w("   también el que llegó del exterior), con un cuarto de los partidos del que")
w(f"   más jugó en su club, o más. Debutantes estrictos, como pediste.")
w(f"5. **Goles en contra con él en cancha** (parte 3: los minutos de cada")
w(f"   gol, de cada cambio y de cada expulsión), cada 90 minutos. Es el dato duro")
w(f"   de los defensores: su puntaje casi solo ve sus minutos y la fuerza de su")
w(f"   club. A los defensores (y a los arqueros y volantes centrales en el DPOY)")
w(f"   se les suma {f1(K_DEF)} puntos por cada gol menos que el promedio de la")
w(f"   liga ese año (0,1 gol menos cada 90' = {f1(K_DEF / 10)} puntos). Cuenta entero desde")
w("   la mitad de los minutos del que más jugó ese año; con menos, en proporción")
w("   (una muestra chica no decide un premio).")
w("6. **Lista mundial de BigSoccer** (las listas 1966-1994: los 23 mejores del")
w("   mundo de cada año). La lista N es de temporada europea (julio de N−1 a")
w("   junio de N): hasta 1984, cada temporada nuestra queda mitad en una lista y")
w("   mitad en la siguiente; 1985 (el Nacional, de febrero a junio) queda entera")
w("   en la de 1985; desde 1986, la lista N es nuestra temporada N. Como en")
w("   1932-1966, es un **empujón**: 2 puntos por temporada entera en la lista (1")
w("   por cada media), 2 más si fue del podio, y solo si fue titular. Además:")
w("   el que fue podio todo el año es el BDO; el defensor (o volante central) que")
w("   está en la lista todo el año es el DPOY; y el titular que está en la")
w("   lista todo el año va al quinteto titular de su línea.")
w("")
w("### Cada premio")
w("")
w("- **BDO:** el mejor puntaje sobre su línea entre todos los titulares.")
w("- **Golden Glove:** el arquero titular con menos goles en contra cada 90")
w("  minutos con él en el arco (no la valla de su club: la suya), entre los que")
w("  atajaron la mitad de los minutos del arquero que más atajó ese año, o más")
w("  (así no gana el de un club que solo jugó el Nacional). Empate: más")
w(f"  vallas invictas. Menciones: a menos de {f2(MENCION_VALLA)} goles del quinto.")
w("- **DPOY:** centrales, laterales, volantes centrales y arqueros titulares,")
w("  por su puntaje sobre su línea más lo de los goles en contra (medida 5).")
w("- **CB, FB:** centrales / laterales, por su puntaje más lo de los goles en")
w("  contra. **MID** (volantes centrales y volantes), **N10** (enganches), **WNG**")
w("  (punteros) y **STR** (centrodelanteros): por su puntaje. El puesto es el de")
w("  esa temporada (`historicos/puestos-por-temporada.json`, del archivo del")
w("  proyecto Anuarios con tus correcciones).")
w("- **ROY:** el mejor debutante por su puntaje sobre su línea.")
w("- **MIP:** el titular que más subió su puntaje contra su última temporada de")
w("  titular (sin esto ganaría el que pasó de suplente a titular: los minutos")
w("  pesan mucho en el puntaje). Sin el empujón de la lista mundial.")
w("- **Playmaker:** no hay pases de gol de 1967-1989 (los anuarios solo dicen")
w("  el autor y la forma de cada gol), así que se **estiman**: pases por")
w("  partido según el puesto y, en enganches, punteros y centrodelanteros, los")
w("  goles de jugada que hicieron sus compañeros con él en cancha (y un poco su")
w("  puntaje), por los partidos que jugó. La fórmula se ajustó en 1932-1966, donde")
w("  sí hay pases (tu planilla de máximos asistentes). **Prueba en 1932-1966:**")
w(f"  el elegido por la fórmula estuvo entre los 5 que más pases dieron en")
w(f"  {PRUEBA['elegido_en_5']} de {PRUEBA['anios']} años (fue el que más dio en {PRUEBA['aciertos']}), y el que más pases")
w(f"  dio quedó entre los 5 candidatos de la fórmula en {PRUEBA['real_en_5']} de {PRUEBA['anios']}. Orienta, no")
w("  acierta: tomalo como la parte más débil de la propuesta.")
w("- **SUB:** el mejor de la rotación: los que entraron desde el banco en la")
w("  mitad de sus partidos o más, con 8 partidos o más, por")
w("  su puntaje sobre su línea (premia al suplente que más jugó y rindió). No lo")
w("  pediste, pero está en la gala de 1932-1966.")
w("- **Golden Boot:** el goleador de la temporada (los dos campeonatos del año")
w("  sumados), con el dato oficial del anuario. Empate: menos partidos, y después")
w("  menos penales. Se muestran también los goleadores de cada torneo.")
w("- **FMVP:** el mejor puntaje sobre su línea entre los titulares del campeón de")
w("  la temporada en el archivo (hasta 1985, el que ganó la llave entre el")
w("  campeón del Metropolitano y el del Nacional). Si el BDO es del campeón, el")
w("  FMVP es el BDO (como en 1932-1966). Tres nombres.")
w("- **Equipos ideales** (dos quintetos, titular y suplente, de cada línea):")
w("  - TOTS-D: centrales y laterales, por su puntaje más lo de los goles en")
w("    contra; al menos 2 laterales y 2 centrales.")
w("  - TOTS-M: volantes centrales, volantes y enganches, por su puntaje; al")
w("    menos un volante central y un volante, dos enganches como mucho.")
w("  - TOTS-A: enganches, punteros y centrodelanteros, por su puntaje; al menos")
w("    un puntero y un centrodelantero.")
w("  - Sin arqueros. Cada jugador en un solo quinteto por año (primero los")
w("    titulares de las tres líneas, después los suplentes). Dos del mismo club")
w("    por quinteto, tres si su club salió campeón de un torneo ese año. El BDO,")
w("    el DPOY y los que están en la lista mundial todo el año van al titular.")
w("- **All-Rookie:** los diez mejores debutantes por su puntaje sobre su línea,")
w("  sin puestos, con el mismo reparto por club; el ROY en el titular.")
w("- **Coherencia** (las reglas que pusiste para 1932-1966): el DPOY es también")
w("  el premio de su puesto (CB, FB, MID o Golden Glove) y va al TOTS titular de")
w("  su línea (salvo los arqueros, que no van a los equipos ideales); el FMVP es")
w("  el BDO si el BDO es del campeón. Cuando una regla le gana al número, se")
w("  avisa al lado (\"por coherencia\").")
w(f"- **Menciones honoríficas:** los que quedaron a menos de {f1(MENCION)} puntos del")
w(f"  quinto (en los equipos, del último del quinteto suplente); en el Playmaker,")
w(f"  a menos del {int(MENCION_PASES * 100)} % de sus pases estimados.")
w("")

# Resumen
w("## Resumen: los propuestos")
w("")
w("| Año | BDO | Golden Glove | DPOY | ROY | MIP | Playmaker | Golden Boot | FMVP |")
w("|---|---|---|---|---|---|---|---|---|")
for s in TEMPORADAS:
    r = R[s]["r"]
    c = lambda k: txt(r[k][0][0]) + marca(r[k][0][0]) if r[k][0] else "—"
    gbx = r["Golden Boot"][0][0]
    w(f"| {s} | {c('BDO')} | {c('Golden Glove')} | {c('DPOY')} | {c('ROY')} | {c('MIP')} | {c('Playmaker Award')} | {txt(gbx)} {gbx['p2']['goles']} | {c('FMVP')} |")
w("")
w("| Año | CB | FB | MID | N10 | WNG | STR | SUB |")
w("|---|---|---|---|---|---|---|---|")
for s in TEMPORADAS:
    r = R[s]["r"]
    c = lambda k: txt(r[k][0][0]) + marca(r[k][0][0]) if r[k][0] else "—"
    w(f"| {s} | {c('CB')} | {c('FB')} | {c('MID')} | {c('N10')} | {c('WNG')} | {c('STR')} | {c('SUB')} |")
w("")

DUDAS = defaultdict(list)
for s in TEMPORADAS:
    r = R[s]["r"]
    w(f"## {s}")
    w("")
    tor = "; ".join(f"{t.replace('Campeonato ', '')}: {c}" for t, c in R[s]["campeones"])
    w(f"Campeones: {tor}. Campeón de la temporada en el archivo: {R[s]['campeon']}. Titulares: {R[s]['n_reg']}; debutantes: {R[s]['n_deb']}.")
    w("")
    gls = "; ".join(f"{t.replace('Campeonato ', '')}: {' '.join(reversed(j.split(', '))).title()} ({c}), {gg} goles en {pj} PJ" for t, j, c, gg, pj in GOLEADOR_TORNEO[s])
    w(f"Goleadores de cada torneo (anuario): {gls}.")
    w("")
    w("### Premios individuales")
    w("")
    for prem in INDIVIDUALES + ["Golden Boot", "FMVP"]:
        orden, clave, margen, rel, nota = r[prem]
        n = 3 if prem == "FMVP" else 5
        top, men = con_menciones(orden, clave, margen, n, rel) if prem not in ("Golden Boot", "FMVP") else (orden[:n], [])
        if not top:
            w(f"**{NOMBRE_PREMIO[prem]}:** sin candidatos.")
            w("")
            continue
        w(f"**{NOMBRE_PREMIO[prem]}**" + (f" (por coherencia: {nota})" if nota else ""))
        w("")
        for i, x in enumerate(top):
            w(f"{i + 1}. {celda(prem, x)}")
        if men:
            w(f"- Menciones: " + "; ".join(f"{txt(x)}{marca(x)} ({corto(prem, x, clave)})" for x in men))
        w("")
        if prem not in ("Golden Boot",) and len(top) > 1 and not nota:
            d = clave(top[0]) - clave(top[1])
            lim = 0.02 if prem == "Golden Glove" else 0.03 * clave(top[0]) if prem == "Playmaker Award" else 0.5
            if d < lim:
                DUDAS[s].append(f"{prem} casi empatado ({nombre(top[0])} / {nombre(top[1])})")
        if prem == "Golden Boot" and len(top) > 1 and top[0]["p2"]["goles"] == top[1]["p2"]["goles"]:
            DUDAS[s].append(f"Golden Boot empatado en goles ({nombre(top[0])} / {nombre(top[1])}: lo define tener menos partidos)")
    w("### Equipos ideales")
    w("")
    for prem in EQUIPOS:
        (tit, sup), clave, men = r[prem]
        w(f"**{NOMBRE_PREMIO[prem]}**")
        w("")
        for nom, eq in (("Titular", tit), ("Suplente", sup)):
            w(f"- {nom}: " + "; ".join(f"{txt(x)}{marca(x)} ({PUESTO_TXT[x['pos']]}, {f1(clave(x))})" for x in eq))
        if men:
            w(f"- Menciones: " + "; ".join(f"{txt(x)}{marca(x)} ({PUESTO_TXT[x['pos']]}, {f1(clave(x))})" for x in men))
        w("")
    # Lista mundial de esta temporada
    ns = [x for x in J if x["s"] == s and x["listas"]]
    if ns:
        w("### Lista mundial (BigSoccer)")
        w("")
        for x in sorted(ns, key=lambda x: -x["sx"]):
            ls = ", ".join(f"lista {N}" + (f" ({pp}.º del podio)" if pp else "") + (" (media temporada)" if w_ < 1 else "") for N, pp, w_ in x["listas"])
            ganó = [p for p in INDIVIDUALES + ["Golden Boot", "FMVP"] if r[p][0] and r[p][0][0] is x]
            ganó += [f"{p} titular" for p in EQUIPOS if x in r[p][0][0]] + [f"{p} suplente" for p in EQUIPOS if x in r[p][0][1]]
            tt = "" if x["titular"] else " (no fue titular: sin empujón)"
            w(f"- {txt(x)}, {PUESTO_TXT[x['pos']]}: {ls}{tt}. En la propuesta: {', '.join(ganó) if ganó else 'nada'}.")
            if not ganó and x["titular"]:
                DUDAS[s].append(f"{nombre(x)} está en la lista mundial y no tiene ningún premio ni quinteto")
        w("")

w("## Contra la lista mundial (todas las temporadas)")
w("")
total = [(x, s) for s in TEMPORADAS for x in J if x["s"] == s and x["listas"]]
con_premio = 0
for x, s in total:
    r = R[s]["r"]
    if any(r[p][0] and r[p][0][0] is x for p in INDIVIDUALES + ["Golden Boot", "FMVP"]) or any(x in r[p][0][0] for p in EQUIPOS):
        con_premio += 1
w(f"- Temporadas de nominados de clubes argentinos: {len(total)}; con algún premio o en un quinteto titular: {con_premio}.")
w(f"- Nominados sin encontrar en las planillas: {len(NO_ENCONTRADOS)}" + (": " + "; ".join(NO_ENCONTRADOS) if NO_ENCONTRADOS else "."))
w(f"- Fuera de 1967-1989 (las listas cubren hasta 1994; los anuarios, hasta 1988/89): {len(FUERA)}" + (": " + "; ".join(FUERA) if FUERA else "."))
w("")
w("## Dudas que deja el algoritmo")
w("")
w("- **Playmaker:** en 1932-1966 los que más pases dieron fueron los punteros")
w("  (los centros), y la fórmula lo aprendió de ahí. En el 4-3-3 de 1967-1989 el")
w("  enganche pesa más como creador, y eso la fórmula no lo ve. Si te parece,")
w("  se puede limitar el Playmaker a los enganches.")
w("- **Puestos:** desde 1985/86 el anuario no publica las formaciones por")
w("  líneas; los puestos de esos años son los del archivo del proyecto Anuarios.")
if huerfanos:
    w(f"- {len(set(huerfanos))} jugadores de las planillas no están en las tandas ni en las leyendas (van con el nombre del anuario): " + ", ".join(sorted(set(huerfanos))[:30]) + ".")
w("- **Año por año** (premios donde el primero y el segundo quedaron a menos de")
w("  medio punto, o a menos de 0,02 goles en contra en el Golden Glove; y los de")
w("  la lista mundial que no recibieron nada):")
for t in TEMPORADAS:
    if DUDAS[t]:
        w(f"  - {t}: " + "; ".join(DUDAS[t]) + ".")
w("")
w("## Cómo se comprobó")
w("")
tot = sum(v for k, v in ok.items() if k.startswith("pj"))
w(f"- Los números de cada partido (parte 3) contra los totales de cada jugador")
w(f"  (parte 2), por jugador, temporada y club ({tot}): partidos iguales en {ok['pj igual']},")
w(f"  titularidades en {ok['tit igual']}, goles en {ok['goles igual']}. Las diferencias son de partidos")
w(f"  sin formación publicada o goles sin detalle en el anuario; los premios usan")
w(f"  los totales oficiales (parte 2) para partidos y goles, y la parte 3 para")
w(f"  minutos, goles en contra con él en cancha y vallas invictas.")
w(f"- Playmaker: la prueba en 1932-1966 está en \"Cada premio\".")
w(f"- Nominados de la lista mundial encontrados en las planillas: todos los de")
w(f"  1967-1989 ({len(total)} temporadas de jugador).")
w("- Los premios salen solo de las planillas, la lista mundial y el puntaje de")
w("  los históricos; nada de afuera.")
open(SALIDA, "w").write("\n".join(L) + "\n")

print("parte 3 contra parte 2 (jugador, temporada y club):", dict(ok))
print("Playmaker: coeficientes", dict(zip(["base"] + POS[1:] + ["compañeros (ata)", "puntaje (ata)"], np.round(B_PM, 3))), "prueba 1932-1966:", {k: v for k, v in PRUEBA.items() if k != "filas"})
print("sin persona:", len(set(huerfanos)), "nominados sin encontrar:", NO_ENCONTRADOS)

if LISTA:
    out = ["(Propuesta de Claude por algoritmo, premios-1967-1989.py; sin aplicar: el usuario la revisa primero.)", ""]
    for s in TEMPORADAS:
        r = R[s]["r"]
        out.append(f"PREMIOS {s}")
        for prem in ["BDO", "Golden Boot", "Playmaker Award", "Golden Glove", "DPOY", "ROY", "SUB", "MIP", "STR", "WNG", "N10", "MID", "FB", "CB", "FMVP"]:
            if r[prem][0]:
                out.append(f"{prem}: {txt(r[prem][0][0])}")
        for prem in EQUIPOS:
            out.append(f"{prem}: " + "; ".join(txt(x) for x in r[prem][0][0]))
        out.append("")
    open(LISTA, "w").write("\n".join(out))


# 9. Revisión de una lista del usuario (--revisar LISTA REVISION.md; desde el
# 07/12/2026, con su lista de 1967-1989: "¿Opiniones?... hacé una revisión,
# por las dudas"). Para cada premio: el lugar de su elegido en el ranking del
# algoritmo y la distancia al primero; las reglas acordadas en 1932-1966
# (reparto por club, un solo equipo ideal por año, debutantes estrictos,
# coherencia del DPOY y del FMVP, arqueros fuera de los equipos ideales); los
# huecos, con los candidatos del algoritmo; y el Olimpia de Plata (año
# calendario) contra las temporadas europeas de 1985/86 en adelante.
if REVISAR:
    import re

    LISTA_U, SALIDA_R = REVISAR
    CANON = {"bdo": "BDO", "goldenboot": "Golden Boot", "playmakeraward": "Playmaker Award", "goldenglove": "Golden Glove", "dpoy": "DPOY", "roy": "ROY",
             "sub": "SUB", "mip": "MIP", "str": "STR", "wng": "WNG", "n10": "N10", "mid": "MID", "fb": "FB", "cb": "CB", "lmvp": "LMVP", "fmvp": "FMVP",
             "totsd": "TOTS-D", "totsm": "TOTS-M", "totsa": "TOTS-A", "allrookie": "All-Rookie"}
    # Nombres corregidos después de la lista (el usuario, 07/12: "Pedro Alexi
    # González es en realidad Pedro Alexis")
    ALIAS = {"pedro alexi gonzalez": "Pedro Alexis González"}
    U = defaultdict(dict)
    temp = None
    for l in open(LISTA_U, encoding="utf-8"):
        l = l.strip()
        if not l or l.startswith("("):
            continue
        m = re.match(r"^PREMIOS\s+(\d{4})$", l, re.I)
        if m:
            temp = int(m.group(1))
            continue
        k, _, v = l.partition(":")
        prem = CANON[norm(k).replace(" ", "").replace("-", "")]
        gs = []
        for t in v.split(";"):
            t = t.strip()
            if t:
                m = re.match(r"^(.*?)\s*(?:\((\d{4})\))?\s*\(([A-Z0-9]+)\)$", t)
                gs.append((ALIAS.get(norm(m.group(1)), m.group(1)), int(m.group(2)) if m.group(2) else None, m.group(3)))
        U[temp][prem] = gs

    TANDA4 = {norm(" ".join(x for x in (e["nombre"], e["apellido"]) if x)) for e in json.load(open(D / "historicos/tanda-4.json"))["jugadores"]}
    IDX = defaultdict(list)
    for x in J:
        IDX[(x["s"], norm(x["p"].nombre))].append(x)

    def buscar(s, nom, nac, ab):
        c = [x for x in IDX[(s, norm(nom))] if nac is None or x["p"].nac == nac]
        if len(c) > 1:
            c = [x for x in c if x["ab"] == ab or any(CLUBES.get(k) == ab for k in x["todos_clubes"])] or c
        return c[0] if c else None

    def quien(x):
        return f"{nombre(x)} ({x['ab']})" + (" [recién cargado]" if norm(x["p"].nombre) in TANDA4 else "")

    def pjs(s, nom):
        ps = [p for p in PERS if norm(p.nombre) == norm(nom) and s in p.temporadas]
        return ps

    def clave_de(prem, s):
        if prem in ("LMVP", "FMVP"):
            return R[s]["r"]["FMVP"][1]
        return R[s]["r"][prem][1]

    def orden_de(prem, s):
        if prem in ("LMVP", "FMVP"):
            return R[s]["r"]["FMVP"][0]
        return R[s]["r"][prem][0]

    def num(prem, v):
        if prem == "Golden Glove":
            return f"{f2(abs(v))} goles en contra cada 90'"
        if prem == "Golden Boot":
            return f"{round(v)} goles"
        if prem == "Playmaker Award":
            return f"{f1(v * PM_ESCALA)} pases estimados"
        return f"{f1(v)} puntos"

    def por_que_no(prem, s, x):
        reg = x["titular"]
        if prem == "ROY":
            return f"no debutaba (debut: {x['debut']})" if x["debut"] != s else "debutó con menos de un cuarto de los partidos de su club"
        if prem == "SUB":
            return f"fue titular (entró desde el banco en {x['p2']['entro']} de {x['p2']['pj']})" if x["p2"]["entro"] * 2 < x["p2"]["pj"] else "jugó menos de 8 partidos"
        if not reg:
            return f"no fue titular ({x['pj']} PJ; el que más jugó en su club, {TOPE[(s, x['club'])]})"
        if prem in GRUPO and x["pos"] not in GRUPO[prem]:
            return f"su puesto ese año es {PUESTO_TXT[x['pos']]}"
        if prem == "Golden Glove":
            return "menos de la mitad de los minutos del arquero que más jugó" if x["arquero"] else "no es arquero"
        if prem == "MIP":
            return "no mejoró contra su última temporada de titular (o no tenía una antes)"
        if prem == "DPOY":
            return f"su puesto ese año es {PUESTO_TXT[x['pos']]}"
        if prem in ("LMVP", "FMVP"):
            return "no fue titular del campeón de la temporada"
        return "fuera del grupo del premio"

    INDIV = ["BDO", "Golden Boot", "Playmaker Award", "Golden Glove", "DPOY", "ROY", "SUB", "MIP", "STR", "WNG", "N10", "MID", "FB", "CB", "LMVP", "FMVP"]
    cuenta = Counter()
    reglas = []
    huecos = []
    detalle_s = defaultdict(list)
    no_encontrados = []
    for s in TEMPORADAS:
        u = U.get(s, {})
        r = R[s]["r"]
        campeones = {c for _, c in CAMP_TORNEO[s]}
        campeon_pl = ABREV_A_PLANILLA.get(CAMPEON.get(s), set())
        X = {}
        for prem, gs in u.items():
            xs = []
            for nom, nac, ab in gs:
                x = buscar(s, nom, nac, ab)
                if x is None:
                    no_encontrados.append(f"{s} {prem}: {nom} ({ab})")
                xs.append((nom, ab, x))
            X[prem] = xs
        # Individuales
        for prem in INDIV:
            if prem == "LMVP" and s > 1985 or prem == "FMVP" and s <= 1985:
                continue
            orden = orden_de(prem, s)
            clave = clave_de(prem, s)
            if prem not in u:
                if orden:
                    # En el orden natural del puntaje (sin los empujones de la
                    # propuesta: la lista mundial o el DPOY del algoritmo)
                    nat = sorted(orden, key=lambda x: -clave(x)) if prem != "Golden Boot" else orden
                    sug = ", ".join(f"{quien(x)}: {num(prem, clave(x))}" for x in nat[:3])
                    huecos.append((s, prem, sug))
                continue
            nom, ab, x = X[prem][0]
            if x is None:
                cuenta["sin puntaje"] += 1
                detalle_s[s].append(f"{prem} {nom} ({ab}): sin puntaje ese año (jugó poco o sin formación publicada)")
                continue
            if x in orden:
                k = orden.index(x)
                if k == 0:
                    cuenta["el primero"] += 1
                    continue
                cuenta["del 2.º al 5.º" if k < 5 else "del 6.º para abajo"] += 1
                d = clave(orden[0]) - clave(x)
                detalle_s[s].append(f"{prem}: {quien(x)} es {k + 1}.º de {len(orden)} ({num(prem, clave(x))}; el primero, {quien(orden[0])}, {num(prem, clave(orden[0]))})")
            else:
                cuenta["fuera del grupo del algoritmo"] += 1
                detalle_s[s].append(f"{prem}: {quien(x)} queda fuera del grupo del algoritmo: {por_que_no(prem, s, x)}" + (f" (el primero, {quien(orden[0])})" if orden else ""))
        # Reglas de los individuales
        for prem in ("STR", "WNG", "N10", "MID", "FB", "CB"):
            for nom, ab, x in X.get(prem, []):
                if x is not None and x["pos"] not in GRUPO[prem]:
                    reglas.append(f"{s} {prem} {quien(x)}: su puesto ese año es {PUESTO_TXT[x['pos']]}; con el premio, el archivo lo pasa a {PUESTO_TXT[min(GRUPO[prem])]} ese año")
        for nom, ab, x in X.get("SUB", []):
            if x is not None and x["arquero"]:
                reglas.append(f"{s} SUB {quien(x)}: es arquero (en 1932-1966 ningún arquero ganó el SUB)")
        for prem in ("ROY", "All-Rookie"):
            for nom, ab, x in X.get(prem, []):
                if x is not None and x["debut"] != s:
                    reglas.append(f"{s} {prem} {quien(x)}: no es debutante estricto (debut: {x['debut']})")
        if "ROY" in u and "All-Rookie" in u and X["ROY"][0][2] is not None and all(y is not X["ROY"][0][2] for _, _, y in X["All-Rookie"]):
            reglas.append(f"{s}: el ROY ({quien(X['ROY'][0][2])}) no está en el All-Rookie")
        for nom, ab, x in X.get("MIP", []):
            if x is not None:
                antes = [t for t in x["p"].temporadas if t < s and DATOS.get((t, x["a"]), {}).get("titular") and DATOS[(t, x["a"])]["base"] is not None]
                if antes and x["base"] - DATOS[(max(antes), x["a"])]["base"] <= 0:
                    reglas.append(f"{s} MIP {quien(x)}: no mejoró contra {max(antes)} ({f1(x['base'] - DATOS[(max(antes), x['a'])]['base'])} puntos)")
        if "DPOY" in u and X["DPOY"][0][2] is not None:
            x = X["DPOY"][0][2]
            de_puesto = "Golden Glove" if x["arquero"] else PREMIO_DEL_PUESTO.get(x["pos"])
            ganador = X.get(de_puesto, [(None, None, None)])[0][2] if de_puesto in X else None
            # Un premio de puesto le da ese puesto ese año (puestosPorPremios):
            # con cualquiera de ellos, el DPOY es el mejor de su puesto
            con_puesto = any(X.get(pp) and X[pp][0][2] is x for pp in ("CB", "FB", "MID", "N10", "WNG", "STR", "Golden Glove"))
            # 1970 Madurga sin el MID (Landucci): el usuario, 07/12, "por el
            # mismo motivo que Malazzo no ganó el MID de 1937" (Sastre)
            if de_puesto and ganador is not x and not con_puesto and s not in (1970,):
                reglas.append(f"{s} DPOY {quien(x)} ({PUESTO_TXT[x['pos']]}): no ganó el premio de su puesto ({de_puesto}" + (f": {quien(ganador)})" if ganador else ": vacío)"))
            # El DPOY va al equipo ideal de su línea: el mediocampista, al TOTS-M
            # (el usuario, 07/12: "Si el DPOY es mediocampista, va a TOTS-M, no a
            # TOTS-D: eso ya lo habíamos establecido con Antonio Rattín")
            linea = "TOTS-M" if x["pos"] in ("G", "SG") else "TOTS-D"
            if not x["arquero"] and all(y is not x for _, _, y in X.get(linea, [])):
                otro = next((L for L in ("TOTS-D", "TOTS-M", "TOTS-A") if L != linea and any(y is x for _, _, y in X.get(L, []))), None)
                reglas.append(f"{s} DPOY {quien(x)}: no está en el {linea}" + (f" (está en el {otro})" if otro else ""))
        if "BDO" in u and X["BDO"][0][2] is not None:
            b = X["BDO"][0][2]
            mv = "LMVP" if s <= 1985 else "FMVP"
            if b["club"] in campeon_pl and mv in u and X[mv][0][2] is not None and X[mv][0][2] is not b:
                reglas.append(f"{s}: el BDO ({quien(b)}) es del campeón de la temporada y el {mv} es otro ({quien(X[mv][0][2])})")
            if not b["arquero"] and all(y is not b for L in ("TOTS-D", "TOTS-M", "TOTS-A") for _, _, y in X.get(L, [])):
                reglas.append(f"{s}: el BDO ({quien(b)}) no está en ningún equipo ideal")
        if s > 1985 and "FMVP" in u and X["FMVP"][0][2] is not None and X["FMVP"][0][2]["club"] not in campeon_pl:
            reglas.append(f"{s} FMVP {quien(X['FMVP'][0][2])}: no es del campeón de la temporada ({CAMPEON.get(s)})")
        if "Golden Boot" in u and X["Golden Boot"][0][2] is not None:
            gb = r["Golden Boot"][0]
            x = X["Golden Boot"][0][2]
            if gb and x["p2"]["goles"] < gb[0]["p2"]["goles"]:
                reglas.append(f"{s} Golden Boot {quien(x)}: {x['p2']['goles']} goles en la temporada; el que más hizo, {quien(gb[0])}, {gb[0]['p2']['goles']} (si es el goleador de un torneo, está bien: avisame)")
        # Equipos ideales
        vistos = defaultdict(list)
        for L in EQUIPOS:
            if L not in u:
                continue
            (t, sup), clave, men = r[L]
            pool = sorted([x for x in J if x["s"] == s and x["titular"]] if L != "All-Rookie" else [x for x in J if x["s"] == s and x["deb"]], key=lambda x: -clave(x))
            cc = Counter(ab for _, ab, _ in X[L])
            for c, n in cc.items():
                pl = ABREV_A_PLANILLA.get(c, set())
                if n >= 4 or (n == 3 and not (pl & campeones)):
                    reglas.append(f"{s} {L}: {n} de {c}" + ("" if n >= 4 else f" ({c} no salió campeón ese año; 3 del mismo club, solo el campeón con la mejor línea)"))
            for nom, ab, x in X[L]:
                if x is None:
                    continue
                if L != "All-Rookie":
                    vistos[id(x["p"])].append(L)
                if x["arquero"] and L != "All-Rookie":
                    reglas.append(f"{s} {L} {quien(x)}: es arquero (los arqueros no van a los equipos ideales; el armado se frena)")
                if x in t:
                    cuenta["quinteto: en el titular del algoritmo"] += 1
                elif x in sup:
                    cuenta["quinteto: en el suplente del algoritmo"] += 1
                    detalle_s[s].append(f"{L}: {quien(x)} está en el quinteto suplente del algoritmo")
                elif x in men:
                    cuenta["quinteto: mención del algoritmo"] += 1
                    detalle_s[s].append(f"{L}: {quien(x)} es mención del algoritmo")
                elif x in pool:
                    cuenta["quinteto: más atrás"] += 1
                    linea = [y for y in pool if (L == "All-Rookie") or LINEA_CARRERA.get(y["pos"]) == LINEA_CARRERA.get(x["pos"])]
                    k = linea.index(x) if x in linea else None
                    detalle_s[s].append(f"{L}: {quien(x)} ({PUESTO_TXT[x['pos']]}) queda {k + 1}.º de su línea" if k is not None else f"{L}: {quien(x)} ({PUESTO_TXT[x['pos']]})")
                else:
                    cuenta["quinteto: fuera del grupo"] += 1
                    detalle_s[s].append(f"{L}: {quien(x)} queda fuera del grupo ({por_que_no('ROY' if L == 'All-Rookie' else 'BDO', s, x)})")
            if len(u[L]) < 5:
                ya = {id(y["p"]) for LL in EQUIPOS for _, _, y in X.get(LL, []) if y is not None}
                sug = sorted([x for x in list(t) + list(sup) + list(men) if id(x["p"]) not in ya and not x["arquero"]], key=lambda x: -clave(x))
                # Con el reparto por club (2; 3 si salió campeón ese año)
                sug = [x for x in sug if cc[x["ab"]] < (3 if x["club"] in campeones else 2)]
                huecos.append((s, f"{L} ({len(u[L])} de 5)", ", ".join(f"{quien(x)}: {f1(clave(x))}" for x in sug[:3]) or "sin candidatos"))
        for pid, ls in vistos.items():
            if len(ls) > 1:
                x = next(y for L in ls for _, _, y in X[L] if y is not None and id(y["p"]) == pid)
                reglas.append(f"{s}: {quien(x)} está en dos equipos ideales ({' y '.join(ls)})")

    # El Olimpia de Plata (año calendario) contra las temporadas
    oli = []
    for s in range(1984, 1990):
        orden, clave = R[s]["r"]["BDO"][0], R[s]["r"]["BDO"][1]
        top = ", ".join(f"{quien(x)} {f1(clave(x))}" for x in orden[:3])
        b = U.get(s, {}).get("BDO")
        linea = f"- **{s}**" + (" (Nacional 1985)" if s == 1985 else f" ({s - 1}/{str(s)[2:]})" if s >= 1986 else "") + f": los tres primeros del algoritmo, {top}."
        if b:
            nom, nac, ab = b[0]
            for t in (s, s + 1):
                if t in R:
                    x = buscar(t, nom, nac, None)
                    o = R[t]["r"]["BDO"][0]
                    if x is not None and x in o:
                        linea += f" Tu BDO, {quien(x)}: {o.index(x) + 1}.º en {t}."
        else:
            linea += " Sin BDO en tu lista."
        oli.append(linea)
    fab = []
    for t in (1987, 1988, 1989):
        x = buscar(t, "Néstor Fabbri", None, None)
        if x is not None:
            o = R[t]["r"]["BDO"][0]
            fab.append(f"{t}: {o.index(x) + 1}.º de {len(o)} ({f1(x['sx'])} puntos; {PUESTO_TXT[x['pos']]}, {x['p2']['pj']} PJ)" if x in o else f"{t}: no fue titular")

    W = []
    w2 = W.append
    w2("# Revisión de tu lista de premios 1967-1989 (07/12/2026)")
    w2("")
    w2(f"Lista revisada: `{Path(LISTA_U).name}`. La arma")
    w2("`tools/argentina/premios-1967-1989.py --revisar` con el mismo puntaje que")
    w2("la propuesta (`propuesta-1967-1989-2026-12-07.md`), con las leyendas que")
    w2("siguieron después de 1990 ya cargadas (marcadas \"recién cargado\"). Tu")
    w2("lista manda: esto son dudas para que decidas, nada se cambió.")
    w2("")
    w2("## Resumen")
    w2("")
    tot_ind = sum(v for k, v in cuenta.items() if not k.startswith("quinteto"))
    w2(f"- Premios individuales: {tot_ind}. " + "; ".join(f"{k}: {v}" for k, v in cuenta.items() if not k.startswith("quinteto")) + ".")
    w2(f"- Lugares en los equipos ideales: {sum(v for k, v in cuenta.items() if k.startswith('quinteto'))}. " + "; ".join(f"{k.split(': ')[1]}: {v}" for k, v in cuenta.items() if k.startswith("quinteto")) + ".")
    w2(f"- Nombres que no encontré en las planillas con puntaje ese año: {len(no_encontrados)}" + (": " + "; ".join(no_encontrados) if no_encontrados else "."))
    w2("")
    w2("## Reglas que no se cumplen (las de 1932-1966)")
    w2("")
    for x in reglas:
        w2(f"- {x}")
    w2("")
    w2("## Huecos (lo que dejaste vacío), con los tres primeros del algoritmo")
    w2("")
    for s, prem, sug in huecos:
        w2(f"- {s} {prem}: {sug}")
    w2("")
    w2("## El Olimpia de Plata (PD4)")
    w2("")
    w2("El Olimpia es del año calendario. Hasta 1984 nuestras temporadas también")
    w2("(Metropolitano y Nacional del mismo año), así que coinciden. Desde 1985/86")
    w2("las temporadas son europeas: el Olimpia de un año cubre la segunda mitad de")
    w2("una temporada y la primera de la siguiente (el mismo corrimiento que la")
    w2("lista mundial). El Olimpia 1985 cubre el Nacional 1985 y medio 1985/86.")
    w2("")
    for x in oli:
        w2(x)
    w2("")
    w2("Néstor Fabbri (Olimpia 1987 según vos): " + "; ".join(fab) + ".")
    w2("")
    w2("## Premio por premio (solo donde tu elegido no es el primero del algoritmo)")
    w2("")
    for s in TEMPORADAS:
        if detalle_s[s]:
            w2(f"**{s}**")
            w2("")
            for x in detalle_s[s]:
                w2(f"- {x}")
            w2("")
    open(SALIDA_R, "w").write("\n".join(W) + "\n")
    print("revisión:", dict(cuenta), "reglas:", len(reglas), "huecos:", len(huecos), "sin encontrar:", len(no_encontrados))
