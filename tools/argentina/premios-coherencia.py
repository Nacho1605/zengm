# Revisión de coherencia de los premios de 1931 a 1998 (25/12/2026; el
# usuario: "quiero que hagas una revisión extensiva de premios, nuevamente,
# desde 1931 hasta 1998, porque me di cuenta de que hay cosas extrañas,
# particularmente en los 'ternados no premiados', y otros detalles, como que
# Pedro Dellacha (defensor) es MVP en 1957 pero no es el DPOY. Tiene que haber
# consistencia y coherencia a lo largo de todo el archivo").
#
# Mide cada temporada con el archivo armado (el OVR del año, que ya trae los
# empujones de los premios, y los partidos de titular) y arregla los ganadores
# y los equipos ideales de premios/a-mano.json con estas reglas; las
# votaciones (lugares 2 a 5) las arma premios-lugares.ts al armar, con el
# mismo orden (ver su encabezado):
#
#  1. el MVP gana el premio de su puesto (el arquero, el Guante) y va al equipo
#     ideal de su línea; si es de un puesto defensivo (arquero, central,
#     lateral o volante central), también es el DPOY (nuevo: Dellacha 1957);
#  2. el DPOY gana el premio de su puesto y va al equipo ideal de su línea;
#  3. un premio de puesto por jugador y año, a uno que jugó ese puesto ese año;
#     cada ganador de un premio de puesto, en el equipo ideal de su línea;
#  4. si el MVP es del campeón, el FMVP es el MVP;
#  5. equipos ideales (TOTS-D, TOTS-M, TOTS-A): cinco de la línea de su
#     puesto, con la línea de cada época (hasta 1961, la 2-3-5: defensa los dos
#     zagueros, FC y PF; medios los tres half, GF, G y SG; ataque los cinco
#     delanteros, SF, PG y F; 1962-1966, la 4-2-4: los laterales a la defensa
#     y el PG en medios o ataque; desde 1967, defensa FC, PF y GF, medios G,
#     SG y PG, ataque SF y F), como mucho 2 del mismo club, cada jugador en un
#     solo equipo; "el All-NBA evalúa toda la campaña completa" (el usuario):
#     entra el que, con la mitad de los partidos del año o más, le gana en las
#     dos miradas (abajo) al más bajo del equipo que no tiene premio; el
#     suplente (regla del SUB del juego, en los años con titularidades reales)
#     no va;
#  6. All-Rookie: cinco debutantes (primera temporada en la liga; en 1931, los
#     de 21 años o menos), con el ROY, como mucho 2 del mismo club, con un
#     cuarto de los partidos y la misma medida;
#  7. SUB (desde el 25/12/2026 (2)): en los años con titularidades reales
#     (1970-1989, 1992 y 1998), la regla del juego: titular en menos de la
#     mitad de sus partidos; en los demás, el que no fue titular habitual
#     (entre un sexto y el 60 % de los partidos de su club) y no es un titular
#     que se perdió partidos (60 % o más el año anterior y el siguiente, o sin
#     siguiente); fuera de los equipos ideales; MIP: subió su OVR contra la
#     temporada anterior;
#  8. 1998 (sin premios todavía): todos, con las mismas reglas y el mismo
#     orden (propuesta; el usuario decide).
#
# Desde el 26/12/2026 (el usuario, con sus correcciones): el MVP no cambia
# ("los MVP los mantendremos, pues están basados tanto en el Olimpia de Plata
# como en el Rey de América"; 1998, Martín Palermo); los candidatos del ROY y
# el All-Rookie, el SUB y el MIP son los de premios/elegibles-1931-1998.json
# (premios-elegibles.py: debutantes de 1931 con lo que dijo el usuario, SUB
# con menos de 2/5 de titular en los partidos de su club durante su estadía o
# la mitad o más desde el banco, MIP un jugador en ascenso y no un regreso,
# contra sus últimas temporadas), y lo de arriba sobre el SUB y el MIP queda
# como historia; en 1998, los del Equipo Ideal de América con la mitad de los
# partidos van a su equipo ideal y Chilavert al Guante
# (premios/fuente/reconocimientos-1998-2026-12-26.txt).
#
# La medida del 17/12 (desde el 25/12/2026 (2); el usuario: "Rehacelos con la
# medida del 17/12" y "Los premios individuales están SIEMPRE abiertos a
# modificaciones"): dos miradas en desvíos dentro de los candidatos de cada
# premio y año, la fórmula del juego (premios-formula.ts) y la lectura de los
# partidos (premios-revision2.py, con El Gráfico desde 1990); contra los de su
# puesto en el MVP, DPOY, ROY, SUB, MIP, FMVP y los equipos ideales. Un
# ganador cambia si otro le gana en las dos (la lectura por medio desvío o más
# y la suma por UMBRAL o más); si gana en una sola, duda en el informe, sin
# cambiar nada. El MVP del Olimpia de Plata (1967-1989) queda salvo que lo
# superen así; Golden Boot, de los goles; Playmaker hasta 1966, de los pases.
# Como los premios mueven el OVR, aplicar, armar y repetir hasta 0 cambios.
#
# No toca premios/a-mano.json: escribe el informe y la lista para
# premios-lista.ts; con MEDIDA, el orden de cada temporada para las
# votaciones (premios/medida-1931-1998.json, lo lee premios-lugares.ts). Uso:
#
#   python3 -I tools/argentina/premios-revision2.py ARCHIVO D.json R.md R.json LECTURAS.json
#   node tools/argentina/premios-formula.ts ARCHIVO F.md FORMULA.json
#   python3 -I tools/argentina/premios-coherencia.py ARCHIVO.json INFORME.md LISTA.txt FORMULA.json LECTURAS.json [MEDIDA.json]
import json
import os
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ARCHIVO, INFORME, LISTA, FORMULA, LECTURAS = sys.argv[1:6]
# (con un sexto argumento, el orden de cada temporada para premios-lugares.ts:
# premios/medida-1931-1998.json)
MEDIDA = sys.argv[6] if len(sys.argv) > 6 else None
D = Path(__file__).resolve().parents[2] / "data/argentina"
DESDE, HASTA, NUEVO = 1931, 1998, 1998
# (desde el 25/12/2026 (2), la medida del 17/12: un cambio necesita que el otro
# gane en las dos miradas y que la suma de los dos desvíos lo deje al menos
# UMBRAL adelante; hasta entonces, 4 puntos de OVR y titularidades)
UMBRAL = 1.0
# (y la lectura de los partidos, por medio desvío o más: la fórmula del juego
# mide los puntos, que en fútbol son los goles, y a los defensores del archivo
# los mide con números de la conversión, no con cómo defendieron; sin esto,
# Dellacha quedaba debajo del promedio de los centrales y un MVP cambiaba por
# una décima de lectura)
LECTURA_MIN = UMBRAL / 2
L = json.load(open(ARCHIVO))
AMANO = json.load(open(D / "premios/a-mano.json"))["temporadas"]
# Candidatos del ROY (y el All-Rookie), el SUB y el MIP (26/12/2026): los de
# premios/elegibles-1931-1998.json (premios-elegibles.py, las reglas del
# usuario; ELEGIBLES=ARCHIVO en el entorno para otro)
ELEG = {int(t): {k: set(v) for k, v in x.items()} for t, x in json.load(open(os.environ.get("ELEGIBLES", D / "premios/elegibles-1931-1998.json")))["temporadas"].items()}
# El MVP no cambia (el usuario, 26/12/2026: "los MVP los mantendremos, pues
# están basados tanto en el Olimpia de Plata como en el Rey de América. Con
# este criterio, en 1998, el MVP iría al delantero centro de Boca, Martín
# Palermo")
MVP_FIJO = {1998: ("Martín Palermo", "BOC")}
# Los reconocimientos de afuera (premios/reconocidos.json, 26/12/2026): los del
# Equipo Ideal de América que el usuario puso o dejó en su equipo ideal
# (1986-1997, lista del 21/12; 1998, su mensaje del 26/12) van a su equipo
# ideal y sus premios ("premios": el Guante de Pumpido 1986 y Chilavert
# 1995-1998, el MID de Astrada 1997) no cambian
RECONOCIDOS = {int(t): {"equipo": [tuple(x) for x in v["equipo"]], **{k: tuple(x) for k, x in v["premios"].items()}}
               for t, v in json.load(open(D / "premios/reconocidos.json"))["temporadas"].items()}
# Lo que decide el usuario sobre una revisión (premios/decisiones-usuario.json,
# 26/12/2026 (2)): los premios que no cambian (STR 1981, MID 1984, SUB 1986 y
# N10 1989, como en la v3.11.0) y, en 1931, el ROY y el All-Rookie de la
# v3.11.0 ("En 1931 es imposible establecer con claridad la cuestión de los
# rookies"). FIJOS: los premios individuales de las dos listas, que la
# revisión no cambia (si una regla pide otro, queda como duda)
DECISIONES = {int(t): v for t, v in json.load(open(D / "premios/decisiones-usuario.json"))["temporadas"].items()}
FIJOS = defaultdict(dict)
for _s, _v in RECONOCIDOS.items():
    FIJOS[_s].update({k: x for k, x in _v.items() if k != "equipo"})
for _s, _v in DECISIONES.items():
    FIJOS[_s].update({k: tuple(x) for k, x in _v.items() if k != "All-Rookie"})
CAMP = {x["temporada"]: x["campeon"] for x in json.load(open(D / "campeones.json"))["temporadas"]}


def norm(s):
    return " ".join(unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower().split())


ABR = {t["tid"]: t["abbrev"] for t in L["teams"]}
TID = {v: k for k, v in ABR.items()}
nombre = lambda p: " ".join(x for x in (p["firstName"], p["lastName"]) if x)
P = {p["pid"]: p for p in L["players"]}
porNombre = defaultdict(list)
for p in L["players"]:
    porNombre[norm(nombre(p))].append(p)

# Partidos de cada club en cada temporada
GCLUB = defaultdict(dict)
for t in L["teams"]:
    for ts in t.get("seasons", []):
        g = (ts.get("won") or 0) + (ts.get("lost") or 0) + (ts.get("tied") or 0) + (ts.get("otl") or 0)
        if g:
            GCLUB[ts["season"]][t["tid"]] = g

# Lo de cada jugador en cada temporada (temporada regular)
T = defaultdict(dict)
primera = {}
OVR_T = {}
OVR_DE = lambda pid, t: OVR_T[(pid, t)]
for p in L["players"]:
    rat = {r["season"]: r for r in p.get("ratings", [])}
    for t, r in rat.items():
        OVR_T[(p["pid"], t)] = r["ovr"]
    for r in p.get("stats", []):
        if r["playoffs"] or not r.get("gp"):
            continue
        primera[p["pid"]] = min(primera.get(p["pid"], 9999), r["season"])
        s = r["season"]
        if s < DESDE or s > HASTA or s not in rat:
            continue
        x = T[s].setdefault(p["pid"], {"pid": p["pid"], "gp": 0, "gs": 0, "tids": Counter(), "ovr": rat[s]["ovr"], "pos": rat[s]["pos"]})
        x["gp"] += r["gp"]
        x["gs"] += r.get("gs") or 0
        x["tids"][r["tid"]] += r["gp"]
for s, d in T.items():
    G = max(GCLUB[s].values()) if GCLUB[s] else 30
    for x in d.values():
        x["club"] = x["tids"].most_common(1)[0][0]
        gc = GCLUB[s].get(x["club"], G)
        x["G"] = G
        x["share"] = min(1, x["gs"] / gc) if gc else 0
        x["deb"] = x["pid"] in ELEG[s]["ROY"]

# SUB (25/12/2026 (2); el usuario: "me hacen MUCHO ruido los galardones del
# SUB"): desde 1967, la regla del juego (processAwards.ts: titular en menos de
# la mitad de sus partidos, gs = 0 o gp / gs > 2); antes de 1967, sin cambios,
# el que no fue titular habitual (entre un sexto y el 60 % de los partidos de
# su club, el usuario, 17/12) y no es un titular que se perdió partidos: el 60 %
# o más la temporada anterior y la siguiente (o sin temporada siguiente en la
# liga: se fue o se retiró). Labruna 1947 (27 y 22 de 30 alrededor) o Ricagni
# 1953 (se fue a Italia) no son suplentes.
# (titularidades reales: 1970-1989 (formaciones de los anuarios; en 1967-1969 casi no registran entradas desde el banco: 0, 1 y 0 suplentes por la regla del juego), 1992 (las fichas de El Gráfico de cada fecha) y 1998 (las hojas "Sem."); en 1990-1991 y 1993-1997 son estimadas por los partidos del año (anuario_eg.py) y no distinguen al suplente: ahí, como antes de 1967, por partidos)
TITULARES_REALES = set(range(1970, 1990)) | {1992, 1998}


def cuota_pj(pid, t):
    x = T.get(t, {}).get(pid)
    return x["gp"] / max(GCLUB[t].get(x["club"], x["G"]), 1) if x else None


def titular_que_falto(pid, s):
    a, b = cuota_pj(pid, s - 1), cuota_pj(pid, s + 1)
    return a is not None and a >= 0.6 and (b is None or b >= 0.6)


EST = json.load(open(D / "premios/estadia-1931-1998.json"))["temporadas"]


def estadia(pid, s):
    """Partidos de su club (o sus clubes) mientras estuvo (premios-estadia.py)."""
    x = T[s][pid]
    tot = 0
    for tid, gp in x["tids"].items():
        e = EST.get(str(s), {}).get(ABR[tid], {}).get(norm(nombre(P[pid])))
        tot += e["estadia"] if e and not e.get("ambiguo") else GCLUB[s].get(tid, gp)
    return tot


def por_que_no_sub(pid, s):
    x = T[s][pid]
    e = estadia(pid, s)
    parte = "" if e >= sum(GCLUB[s].get(t, 0) for t in x["tids"]) else " mientras estuvo (llegó o se fue en el año)"
    if x["gs"] < 0.4 * e or x["gp"] - x["gs"] >= 0.5 * x["gp"]:
        a, b = cuota_pj(pid, s - 1), cuota_pj(pid, s + 1)
        if a is None:
            return f"llegó a mitad de año de afuera de la liga: titular en {x['gs']} de {x['gp']} y titular habitual el año siguiente ({b:.0%} de los partidos)"
        return (f"era titular habitual y se perdió partidos: titular en {x['gs']} de {x['gp']}, con el {a:.0%} de los partidos de su club el año anterior y "
                + (f"el {b:.0%} el siguiente" if b is not None else "sin año siguiente en la liga (se fue o se retiró)"))
    return (f"no era suplente: titular en {x['gs']} de los {e} partidos de su club{parte} (2/5 son {0.4 * e:g}) y "
            f"{x['gp'] - x['gs']} de sus {x['gp']} desde el banco (la regla del usuario, 26/12/2026)")


def por_que_no_mip(pid, s):
    o = OVR_DE(pid, s)
    prev = sorted(t for t in range(DESDE, s) if pid in T.get(t, {}))
    if not prev:
        return "no jugó antes en la liga"
    mejor = max(OVR_DE(pid, t) for t in prev)
    rec = [t for t in prev if T[t][pid]["gp"] >= 5][-3:] or prev[-3:]
    prom = sum(OVR_DE(pid, t) for t in rec) / len(rec)
    if primera[pid] == 1931 and len(prev) < 3 and pid not in ELEG[1931]["ROY"]:
        return f"ya jugaba en Primera antes de 1931: sus años de antes no están para medir la mejora (OVR {o}, el mejor desde 1931 {mejor})"
    if o <= mejor:
        return f"no es un jugador en ascenso: OVR {o}, ya había tenido {mejor} (es un regreso)"
    return f"no mejoró lo suficiente contra sus últimas temporadas: OVR {o}, promedio de {', '.join(map(str, rec))}: {prom:.1f}"


DEFENSIVOS = {"C", "FC", "PF", "GF", "G"}
# FMVP que el usuario dejó aparte (06/12/2026: "1936 Bernabé Ferreyra")
FMVP_APARTE = {1936}


def lineas(pos, s):
    if s <= 1961:
        m = {"FC": "D", "PF": "D", "GF": "M", "G": "M", "SG": "M", "PG": "A", "SF": "A", "F": "A"}
    elif s <= 1966:
        m = {"FC": "D", "PF": "D", "GF": "D", "G": "M", "SG": "M", "PG": "MA", "SF": "A", "F": "A"}
    else:
        m = {"FC": "D", "PF": "D", "GF": "D", "G": "M", "SG": "M", "PG": "M", "SF": "A", "F": "A"}
    return set(m.get(pos, ""))


def puestos(premio, s):
    return {"STR": {"F"}, "WNG": {"SF"}, "N10": {"PG"}, "MID": {"G", "SG"} | ({"GF"} if s < 1962 else set()),
            "FB": {"GF"} if s >= 1962 else set(), "CB": {"FC", "PF"}, "Golden Glove": {"C"}}[premio]


POSICIONALES = ["STR", "WNG", "N10", "MID", "FB", "CB", "Golden Glove"]


def premio_de_puesto(pos, s):
    return next((k for k in POSICIONALES if pos in puestos(k, s)), None)


EQUIPO = {"D": "TOTS-D", "M": "TOTS-M", "A": "TOTS-A"}
INDIVIDUALES = ["BDO", "FMVP", "DPOY", "Golden Boot", "Playmaker Award", "Golden Glove", "ROY", "SUB", "MIP", "STR", "WNG", "N10", "MID", "FB", "CB"]
EQUIPOS = ["TOTS-D", "TOTS-M", "TOTS-A", "All-Rookie"]
nombre_premio = {"BDO": "MVP"}
# ---------------------------------------------------------------------------
# La medida del 17/12 (25/12/2026 (2); el usuario: "Noto que hiciste los
# cambios basándote únicamente en el OVR de los jugadores y no en su
# rendimiento a lo largo de la temporada" y "Rehacelos con la medida del
# 17/12"): las dos miradas de premios-combinada.py, de 1931 a 1998:
# - la fórmula de cada premio en el juego, con los partidos del año
#   (premios-formula.ts, FORMULA.json);
# - la lectura de los partidos (premios-revision2.py, LECTURAS.json): goles,
#   pases de gol (hasta 1966), valla, puntos de su club con él, minutos,
#   club, OVR del año, lista mundial y, en 1990-1998, el promedio de puntajes
#   y los rankings de El Gráfico.
# Cada una en desvíos dentro de los candidatos del premio (la fórmula del DPOY
# y de los equipos ideales, contra los de su puesto); la medida es la suma.
F_ = json.load(open(FORMULA))
LEC = {int(k): v for k, v in json.load(open(LECTURAS)).items()}
FQ = {"MVP": "BDO", "Playmaker": "Playmaker Award", "DPOY*": "DPOY"}
FS = {(r["anio"], r["premio"]): {pid: sc for pid, sc in r["puntos"]} for r in F_["resultados"]}


def zs(vals):
    v = [x for x in vals if x is not None]
    if len(v) < 2:
        return [0.0 if x is not None else None for x in vals]
    mu = sum(v) / len(v)
    sd = (sum((x - mu) ** 2 for x in v) / len(v)) ** 0.5 or 1.0
    return [(x - mu) / sd if x is not None else None for x in vals]


def medir(s, q):
    rows = LEC.get(s, {}).get("premios", {}).get(q, [])
    fs = FS.get((s, FQ.get(q, q)), {})
    zl = zs([x["l"] for x in rows])
    # (contra los de su puesto: las fórmulas del juego pesan los puntos, que en
    # fútbol son los goles; sin esto, ningún defensor le gana a un goleador
    # en el MVP, el ROY, el SUB o el MIP. Así el 17/12 con el DPOY y los
    # equipos ideales; desde el 25/12/2026 (2), también estos)
    if q in ("DPOY*", "TOTS-D", "TOTS-M", "TOTS-A", "All-Rookie", "MVP", "ROY", "SUB", "MIP", "FMVP"):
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
        out[x["pid"]] = dict(zl=zl[i], zf=f, m=zl[i] + f, fuera=x.get("fuera", False))
    return out


MED = {s: {q: medir(s, q) for q in v.get("premios", {})} for s, v in LEC.items()}
# El orden de cada temporada (el de las votaciones, premios-lugares.ts): la
# medida de su equipo ideal (los titulares de su línea), la del Guante (los
# arqueros) o, si no es titular, la del ROY o la del SUB; sin ninguna, su OVR
# contra los del año, abajo de todos
for s, d in T.items():
    med = MED.get(s, {})
    vs = [x["ovr"] for x in d.values()]
    mu = sum(vs) / len(vs)
    sd = (sum((v - mu) ** 2 for v in vs) / len(vs)) ** 0.5 or 1.0
    for q, x in d.items():
        src = None
        fuentes = [EQ for EQ in ("TOTS-M", "TOTS-A", "TOTS-D") if {"TOTS-D": "D", "TOTS-M": "M", "TOTS-A": "A"}[EQ] in lineas(x["pos"], s)]
        fuentes += ["Golden Glove"] if x["pos"] == "C" else []
        for k in fuentes + ["ROY", "SUB"]:
            if q in med.get(k, {}):
                src = (k, med[k][q])
                break
        if src:
            x["S"], x["zl"], x["zf"], x["fuente"] = src[1]["m"], src[1]["zl"], src[1]["zf"], src[0]
        else:
            x["S"] = (x["ovr"] - mu) / sd - 3
            x["zl"] = x["zf"] = x["S"] / 2
            x["fuente"] = "OVR"


def resolver(s, g):
    """El jugador del archivo de un ganador de a-mano.json: nombre, club de esa
    temporada (y nacimiento, si lo trae)."""
    ps = [p for p in porNombre.get(norm(g["nombre"]), []) if p["pid"] in T[s] and (not g.get("club") or TID.get(g["club"]) in T[s][p["pid"]]["tids"])]
    if len(ps) > 1 and g.get("nac"):
        ps = [p for p in ps if p["born"]["year"] == g["nac"]]
    return ps[0]["pid"] if len(ps) == 1 else None


def texto(pid, s):
    p = P[pid]
    n = nombre(p)
    rep = len(porNombre[norm(n)]) > 1
    return f"{n}{f' ({p['born']['year']})' if rep else ''} ({ABR[T[s][pid]['club']]})"


def info(pid, s):
    x = T[s][pid]
    return f"{nombre(P[pid])} ({ABR[x['club']]}, {x['pos']}, OVR {x['ovr']}, {x['gs']} de titular en {x['gp']} PJ)"


cambios = defaultdict(list)  # s -> [(premio, antes, después, porqué)]
dudas = defaultdict(list)
lista = defaultdict(dict)  # s -> premio -> línea
resumen = Counter()

for s in range(DESDE, HASTA + 1):
    d = T[s]
    if not d:
        continue
    G = next(iter(d.values()))["G"]
    orden = sorted(d, key=lambda q: (-d[q]["S"], -d[q]["gs"], q))
    elig = lambda q, frac: d[q]["gp"] >= G * frac
    W = {}  # premio -> pid (individuales) o lista (equipos)
    antes = {}
    if s in (NUEVO,) and str(s) not in AMANO:
        nuevo = True
    else:
        nuevo = False
        for x in AMANO.get(str(s), []):
            pids = [resolver(s, g) for g in x["ganadores"]]
            if None in pids:
                raise SystemExit(f"{s} {x['premio']}: no encuentro a {[g['nombre'] for g, q in zip(x['ganadores'], pids) if q is None]}")
            W[x["premio"]] = pids if x["premio"] in EQUIPOS else pids[0]
        antes = {k: (list(v) if isinstance(v, list) else v) for k, v in W.items()}

    fijo_pid = {}
    for k, (nom, cl) in FIJOS.get(s, {}).items():
        q = resolver(s, {"nombre": nom, "club": cl})
        if q is None:
            raise SystemExit(f"{s} {k}: no encuentro a {nom} ({cl}) (premios/reconocidos.json o decisiones-usuario.json)")
        fijo_pid[k] = q

    def cambiar(premio, nuevo_pid, porque):
        viejo = W.get(premio)
        if viejo == nuevo_pid:
            return
        if premio in fijo_pid and nuevo_pid != fijo_pid[premio]:
            # (un premio fijo: tu decisión o un reconocimiento de afuera)
            if s not in DECISIONES or premio not in ("ROY", "All-Rookie") or s != 1931:
                dudas[s].append(f"{nombre_premio.get(premio, premio)}: queda {nombre(P[fijo_pid[premio]])} (fijo: tu decisión o un reconocimiento de afuera); la revisión pedía a {nombre(P[nuevo_pid]) if nuevo_pid is not None else 'nadie'} ({porque})")
            return
        W[premio] = nuevo_pid
        cambios[s].append((premio, viejo, nuevo_pid, porque))

    def mejor(cond, frac=0.5, excluir=()):
        for q in orden:
            if q not in excluir and elig(q, frac) and cond(d[q]):
                return q
        for q in orden:  # sin el mínimo de partidos, si no hay nadie
            if q not in excluir and cond(d[q]):
                return q
        return None

    # La medida de cada premio (las dos miradas)
    KQ = {"BDO": "MVP", "DPOY": "DPOY*", "Playmaker Award": "Playmaker"}
    m_de = lambda k: MED.get(s, {}).get(KQ.get(k, k), {})

    def mejor_m(k, cond=lambda x: True, excluir=()):
        m = m_de(k)
        c = [q for q in m if q in d and not m[q]["fuera"] and q not in excluir and cond(d[q])]
        return max(c, key=lambda q: (m[q]["m"], -q)) if c else None

    def retador(k, w, cond=lambda x: True):
        """El candidato que le gana al ganador en las dos miradas, con la suma
        al menos UMBRAL adelante (el de más medida, si hay varios)."""
        m = m_de(k)
        if w is None or w not in m:
            return None
        a = m[w]
        c = [q for q, b in m.items() if q != w and q in d and not b["fuera"] and cond(d[q]) and b["zl"] - a["zl"] >= LECTURA_MIN and b["zf"] > a["zf"] and b["m"] - a["m"] >= UMBRAL]
        return max(c, key=lambda q: (m[q]["m"], -q)) if c else None

    def por_que_sin(q, k="SUB"):
        b = m_de(k)[q]
        return f"el de más medida: fórmula del juego {b['zf']:+.1f}, lectura de los partidos {b['zl']:+.1f}"

    def por_que(k, w, q):
        a, b = m_de(k)[w], m_de(k)[q]
        return (f"le gana en las dos miradas: fórmula del juego {b['zf']:+.1f} contra {a['zf']:+.1f}, lectura de los partidos "
                f"{b['zl']:+.1f} contra {a['zl']:+.1f} (desvíos dentro de los candidatos; suma {b['m'] - a['m']:+.1f})")

    # Los ganadores, con la medida (todos abiertos: el usuario, 25/12/2026, "Los
    # premios individuales están SIEMPRE abiertos a modificaciones... siempre y
    # cuando estén pertinentemente justificados"). El MVP que viene del
    # Olimpia de Plata (1967-1989, el premio real de ese año) queda; el Golden
    # Boot es de los goles (lo dio el usuario con la tabla de goleadores); el
    # Playmaker hasta 1966, del que dio más pases de gol.
    olimpia = set(LEC.get(s, {}).get("olimpia", []))
    if not nuevo:
        conds = {"BDO": lambda x: True, "DPOY": lambda x: x["pos"] in DEFENSIVOS, "Golden Glove": lambda x: x["pos"] == "C"}
        for k in POSICIONALES:
            if puestos(k, s) and k != "Golden Glove":
                conds[k] = lambda x, k=k: x["pos"] in puestos(k, s)
        if s >= 1967:
            conds["Playmaker Award"] = lambda x: True
        for k, cond in conds.items():
            if k == "BDO" or k in fijo_pid:  # (el MVP no cambia: el usuario, 26/12/2026; ni los de premios/reconocidos.json y decisiones-usuario.json)
                continue
            q = retador(k, W.get(k), cond)
            if q is not None:
                cambiar(k, q, por_que(k, W[k], q))
        pm = W.get("Playmaker Award")
        rows = LEC.get(s, {}).get("premios", {}).get("Playmaker", []) if s <= 1966 else []
        pases = {x["pid"]: x["l"] for x in rows}
        if pm is not None and pases and max(pases.values()) > pases.get(pm, 0):
            q = max((q for q in pases if q in d), key=lambda q: (pases[q], d[q]["S"]))
            cambiar("Playmaker Award", q, f"dio más pases de gol ({pases[q]:g} contra {pases.get(pm, 0):g})")

    # los premios fijos: los reconocimientos de afuera (premios/reconocidos.json)
    # y tus decisiones (premios/decisiones-usuario.json)
    for k, q in fijo_pid.items():
        cambiar(k, q, "reconocimiento de afuera (premios/reconocidos.json)" if k in {kk for kk in RECONOCIDOS.get(s, {}) if kk != "equipo"} else "tu decisión (premios/decisiones-usuario.json)")
    # --- 1998: los ganadores desde cero, con la misma medida
    if s in MVP_FIJO:
        q = resolver(s, {"nombre": MVP_FIJO[s][0], "club": MVP_FIJO[s][1]})
        if q is None:
            raise SystemExit(f"{s}: no encuentro al MVP {MVP_FIJO[s]}")
        cambiar("BDO", q, "el MVP que dio el usuario (Olimpia de Plata y Rey de América)")
    elif nuevo:
        W["BDO"] = mejor_m("BDO") or mejor(lambda x: True)
    mvp = W["BDO"]
    pos_mvp = d[mvp]["pos"]
    # 1. MVP: su premio de puesto y, si es defensivo, el DPOY
    k = premio_de_puesto(pos_mvp, s)
    if k:
        cambiar(k, mvp, "el MVP gana el premio de su puesto")
    if pos_mvp in DEFENSIVOS:
        cambiar("DPOY", mvp, "el MVP es de un puesto defensivo: es también el DPOY")
    elif nuevo or "DPOY" not in W:
        W["DPOY"] = mejor_m("DPOY", lambda x: x["pos"] in DEFENSIVOS) or mejor(lambda x: x["pos"] in DEFENSIVOS)
    # 2. DPOY: su premio de puesto (si ese premio es del MVP, el DPOY pasa al
    # mejor defensivo de otro puesto)
    dp = W["DPOY"]
    k = premio_de_puesto(d[dp]["pos"], s)
    if k and k in fijo_pid and fijo_pid[k] != dp and "DPOY" not in fijo_pid and d[fijo_pid[k]]["pos"] in DEFENSIVOS:
        # (el premio de su puesto es fijo y es de otro, defensivo: el DPOY pasa
        # a él, que así es el mejor de su puesto; 1997: Astrada, el MID del
        # Equipo Ideal de América, y no Cravero)
        cambiar("DPOY", fijo_pid[k], f"el {nombre_premio.get(k, k)} es fijo ({nombre(P[fijo_pid[k]])}, de un puesto defensivo): el DPOY tiene que ser el mejor de su puesto")
        dp = W["DPOY"]
        k = premio_de_puesto(d[dp]["pos"], s)
    # (si el ganador de ese premio no es de un puesto defensivo, puede quedar
    # arriba del DPOY sin contradicción: los años del MID de Sastre, que el
    # usuario dejó aparte el 06/12, o un MVP mediocampista)
    if k and (W.get(k) is None or W[k] == dp or d[W[k]]["pos"] in DEFENSIVOS):
        cambiar(k, dp, "el DPOY gana el premio de su puesto")
    # 3. premios de puesto: del puesto, uno por jugador
    for k in POSICIONALES:
        if not puestos(k, s):
            if k in W:
                cambios[s].append((k, W.pop(k), None, "no hay premio de lateral antes de 1962"))
            continue
        fijos = {W.get("BDO"), W.get("DPOY")}
        g = W.get(k)
        otros = {W[j] for j in POSICIONALES if j != k and j in W}
        if g is None or d[g]["pos"] not in puestos(k, s) or (g in otros and g not in fijos):
            q = mejor_m(k, lambda x, k=k: x["pos"] in puestos(k, s), excluir=otros) or mejor(lambda x, k=k: x["pos"] in puestos(k, s), excluir=otros)
            cambiar(k, q, "nuevo (1998)" if nuevo else ("ganador de otro puesto ese año" if g is not None and d[g]["pos"] not in puestos(k, s) else "ya tenía otro premio de puesto"))
    # 4. FMVP
    camp = CAMP.get(s)
    if camp and d[mvp]["club"] == TID.get(camp) and s not in FMVP_APARTE:
        cambiar("FMVP", mvp, "el MVP es del campeón")
    elif nuevo or "FMVP" not in W:
        W["FMVP"] = mejor(lambda x: x["club"] == TID.get(camp))
    # 5. equipos ideales
    forzados = {}  # pid -> línea
    for k in ["BDO", "DPOY"] + POSICIONALES:
        q = W.get(k)
        if q is None or d[q]["pos"] == "C":
            continue
        ls = lineas(d[q]["pos"], s)
        if len(ls) > 1:  # PG en 1962-1966: el equipo en el que ya está
            ls = {li for li in ls if q in W.get(EQUIPO[li], [])} or {"M"}
        forzados[q] = next(iter(ls))
    # los del Equipo Ideal de América de ese año que mandó el usuario (con la
    # mitad de los partidos)
    for nom, cl in RECONOCIDOS.get(s, {}).get("equipo", []):
        q = resolver(s, {"nombre": nom, "club": cl})
        if q is None or not elig(q, 0.5):
            dudas[s].append(f"{nom} ({cl}), de los reconocimientos: " + ("no lo encuentro en el archivo" if q is None else f"{d[q]['gp']} partidos, menos de la mitad: no va a su equipo ideal"))
            continue
        if q not in forzados and d[q]["pos"] != "C":
            ls = lineas(d[q]["pos"], s)
            forzados[q] = next(iter(ls)) if len(ls) == 1 else ("M" if "M" in ls else next(iter(ls)))
    equipos = {li: [q for q in W.get(EQUIPO[li], []) if q in d] for li in "DMA"}
    if nuevo:
        equipos = {li: [] for li in "DMA"}
    usados = set()
    # (25/12/2026 (2): el suplente, por la regla del juego del SUB, no va a un
    # equipo ideal: Márcico 1981, 9 de titular en 40, o Rubén Ríos 1976, 9 en
    # 27, entraban y salían de una vuelta a la otra. Solo en los años con
    # titularidades reales)
    suplente = lambda q: s in TITULARES_REALES and (d[q]["gs"] == 0 or d[q]["gp"] > 2 * d[q]["gs"])
    for li in "DMA":
        e = equipos[li]
        # fuera de su línea, repetido en otro equipo o suplente
        for q in list(e):
            if li not in lineas(d[q]["pos"], s) or q in usados or (q in forzados and forzados[q] != li) or (suplente(q) and q not in forzados):
                e.remove(q)
                cambios[s].append((EQUIPO[li], q, None, f"jugó de {d[q]['pos']} ese año: no es de esta línea" if li not in lineas(d[q]["pos"], s) else f"fue suplente: titular en {d[q]['gs']} de sus {d[q]['gp']} partidos" if suplente(q) and q not in forzados else "va a otro equipo ideal"))
        usados |= set(e)
    def viol(cnt, li):
        # el tope de 2 del mismo club y, en el TOTS-D y el TOTS-M, un solo club
        # con dos (el usuario, 26/12/2026 (2): "deben haber jugadores de cuatro
        # equipos diferentes en el quinteto... un equipo no puede tener más de
        # dos jugadores en un quinteto, pero tampoco puede haber dos equipos con
        # dos jugadores")
        return sum(viol2(cnt, li))

    def viol2(cnt, li):
        # (las dos partes por separado: pasados del tope y clubes con dos de más)
        return (sum(max(0, n - 2) for n in cnt.values()), max(0, sum(1 for n in cnt.values() if n >= 2) - 1) if li in "DM" else 0)

    def con_cambio(cnt, sale, entra):
        c = Counter(cnt)
        if sale is not None:
            c[d[sale]["club"]] -= 1
        if entra is not None:
            c[d[entra]["club"]] += 1
        return +c
    # 1990-1998 (el usuario, 26/12/2026 (2): "una revisión un poco más ardua
    # del tema de los Equipos Ideales de El Gráfico según sus puntajes
    # promedio"): el promedio de El Gráfico de la temporada, con puntaje en el
    # 60 % de los partidos de su club o más (como sus equipos ideales: 12 de
    # 19); en 1996-97, los de "Mejores por puesto (temporada)" (las fichas no
    # traen promedio)
    EGS = LEC.get(s, {}).get("eg") if s >= 1990 else None

    def eg_ok(q):
        x = EGS.get(str(q)) if EGS else None
        if x is None or x.get("prom") is None:
            return False
        return x["fuente"] == "lista" or x["calif"] >= 0.6 * x["club_pj"]
    linea_de = lambda q, li: li in lineas(d[q]["pos"], s) and d[q]["pos"] != "C"

    def eg_txt(q, li, rk):
        x = EGS.get(str(q)) if EGS else None
        if x is None or x.get("prom") is None:
            return "no está entre los 5 mejores de su puesto de El Gráfico (en 1996-97 las fichas no traen promedio)" if s == 1997 else "sin promedio de El Gráfico"
        lugar = f", {rk.index(q) + 1}.º de la línea" if q in rk else ", sin puntaje en el 60 % de los partidos de su club"
        return f"promedio de El Gráfico {x['prom']:.2f} en {x['calif']} partidos calificados{lugar}"
    for li in "DMA":
        e = equipos[li]
        club = Counter(d[q]["club"] for q in e)
        if EGS and not nuevo:
            viejo = list(e)
            rk = sorted((q for q in d if linea_de(q, li) and eg_ok(q) and elig(q, 0.5) and not suplente(q)),
                        key=lambda q: (-EGS[str(q)]["prom"], -EGS[str(q)]["calif"], orden.index(q)))
            otros = set().union(*(equipos[l] for l in "DMA" if l != li))
            e = [q for q, lf in forzados.items() if lf == li]
            club = Counter(d[q]["club"] for q in e)
            for q in rk + [q for q in orden if q not in rk and linea_de(q, li) and elig(q, 0.5) and not suplente(q)]:
                if len(e) >= 5:
                    break
                if q in e or q in otros or q in forzados or viol(con_cambio(club, None, q), li) > viol(club, li):
                    continue
                e.append(q)
                club = con_cambio(club, None, q)
            sale = [q for q in viejo if q not in e]
            entra = [q for q in e if q not in viejo]
            for k in range(max(len(sale), len(entra))):
                m = sale[k] if k < len(sale) else None
                c = entra[k] if k < len(entra) else None
                por = []
                if c is not None:
                    por.append(f"entra {nombre(P[c])}: " + ("tiene premio (o es de un reconocimiento de afuera) y va a su equipo ideal" if c in forzados else eg_txt(c, li, rk)))
                if m is not None:
                    por.append(f"sale {nombre(P[m])}: {eg_txt(m, li, rk)}")
                cambios[s].append((EQUIPO[li], m, c, "; ".join(por)))
            equipos[li] = e
            if viol(club, li):
                dudas[s].append(f"{EQUIPO[li]}: no se cumple el tope por club ({', '.join(f'{n} de {ABR[cl]}' for cl, n in club.items() if n >= 2)}): los que tienen premio")
            W[EQUIPO[li]] = e
            continue
        for q, lf in forzados.items():
            if lf != li or q in e:
                continue
            # sale el más bajo sin premio que deja el quinteto dentro del tope
            # por club (si puede)
            if len(e) >= 5:
                cand = [m for m in e if m not in forzados]
                if cand:
                    m = min(cand, key=lambda m: (viol(con_cambio(club, m, q), li), d[m]["S"]))
                    e.remove(m)
                    club = con_cambio(club, m, None)
                    cambios[s].append((EQUIPO[li], m, q, f"entra {nombre(P[q])}: tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal"))
            elif not nuevo:
                cambios[s].append((EQUIPO[li], None, q, "tiene premio (o es del Equipo Ideal de América de ese año) y va a su equipo ideal"))
            e.append(q)
            club = con_cambio(club, None, q)
        todos = set().union(*equipos.values())
        # el tope por club: sale el que menos se pierde (el más bajo de un club
        # repetido, por el mejor de la línea de otro club)
        while viol(club, li) > 0:
            mejor_c = None
            for m in e:
                if m in forzados:
                    continue
                for c in orden:
                    if c in todos or not linea_de(c, li) or not elig(c, 0.5) or suplente(c):
                        continue
                    if viol(con_cambio(club, m, c), li) < viol(club, li):
                        if mejor_c is None or d[m]["S"] - d[c]["S"] < mejor_c[0]:
                            mejor_c = (d[m]["S"] - d[c]["S"], m, c)
                        break
            if mejor_c is None:
                break
            _, m, c = mejor_c
            antes_cl = ", ".join(f"{n} de {ABR[cl]}" for cl, n in club.items() if n >= 2)
            e.remove(m)
            e.append(c)
            club = con_cambio(club, m, c)
            todos.discard(m)
            todos.add(c)
            cambios[s].append((EQUIPO[li], m, c, ("cuatro clubes distintos en el quinteto (tu regla del 26/12)" if li in "DM" else "como mucho 2 del mismo club") + f": tenía {antes_cl}; sale el que menos se pierde"))
        # completar (1998 o si faltan) y cambiar por el que supera por 4 o más
        while len(e) < 5:
            q = next((q for q in orden if linea_de(q, li) and q not in todos and elig(q, 0.5) and viol(con_cambio(club, None, q), li) <= viol(club, li) and not suplente(q)), None)
            if q is None:
                break
            e.append(q)
            todos.add(q)
            club = con_cambio(club, None, q)
            if not nuevo:
                cambios[s].append((EQUIPO[li], None, q, "faltaba uno"))
        while not nuevo:
            mejora = None
            for c in orden:
                if c in todos or li not in lineas(d[c]["pos"], s) or not elig(c, 0.5) or suplente(c):
                    continue
                cand = [m for m in e if m not in forzados and viol(con_cambio(club, m, c), li) <= viol(club, li)]
                if not cand:
                    continue
                m = min(cand, key=lambda m: d[m]["S"])
                if d[c]["zl"] - d[m]["zl"] >= LECTURA_MIN and d[c]["zf"] > d[m]["zf"] and d[c]["S"] >= d[m]["S"] + UMBRAL:
                    mejora = (c, m)
                    break
            if not mejora:
                break
            c, m = mejora
            e.remove(m)
            e.append(c)
            club = con_cambio(club, m, c)
            todos.discard(m)
            todos.add(c)
            cambios[s].append((EQUIPO[li], m, c, f"le gana en las dos miradas al más bajo sin premio: fórmula del juego {d[c]['zf']:+.1f} contra {d[m]['zf']:+.1f}, lectura de los partidos {d[c]['zl']:+.1f} contra {d[m]['zl']:+.1f} (suma {d[c]['S'] - d[m]['S']:+.1f})"))
        if viol(club, li):
            dudas[s].append(f"{EQUIPO[li]}: no se cumple el tope por club ({', '.join(f'{n} de {ABR[cl]}' for cl, n in club.items() if n >= 2)}): los que tienen premio")
        equipos[li] = e
        W[EQUIPO[li]] = e
    en_equipo = set(W["TOTS-D"]) | set(W["TOTS-M"]) | set(W["TOTS-A"])
    # 7. SUB y MIP
    # (26/12/2026, la regla del usuario: titular en menos de 2/5 de los
    # partidos de su club durante su estadía, o la mitad o más de sus partidos
    # desde el banco; premios-elegibles.py)
    rot_base = lambda x: x["pid"] in ELEG[s]["SUB"]
    rot = lambda x: rot_base(x) and x["pid"] not in en_equipo
    sub = W.get("SUB")
    de_rotacion = rot_base
    if sub is None or not de_rotacion(d[sub]):
        q = mejor_m("SUB", rot) or next((q for q in orden if rot(d[q])), None)
        porque = "nuevo (1998)" if nuevo else por_que_no_sub(sub, s)
        cambiar("SUB", q, porque)
    elif not nuevo and m_de("SUB") and sub not in m_de("SUB"):
        # (sin medida: no está entre los candidatos de una de las dos miradas;
        # Jorge Chaves 1968, 9 partidos, el único suplente de ese año por la
        # regla del juego)
        q = mejor_m("SUB", rot)
        if q is not None:
            cambiar("SUB", q, "no está entre los candidatos de las dos miradas (" + por_que_sin(q) + ")")
    elif not nuevo:
        q = retador("SUB", sub, rot)
        if q is not None:
            cambiar("SUB", q, por_que("SUB", sub, q))
    # El orden de la temporada (el de premios-lugares.ts): cada ganador arriba de
    # los de su premio y cada integrante de un equipo ideal arriba de los de su
    # línea que no entraron (con la mitad de los partidos; los que quedaron
    # afuera por el tope de 2 del club, no). Con eso, el ROY no puede tener a
    # otro debutante arriba y el All-Rookie no puede dejar afuera a un
    # debutante que está arriba de uno de los cinco (25/12/2026: los ciclos de
    # 1931, 1941, 1945, 1954, 1956, 1961, 1966, 1988, 1990 y 1992)
    def grafo():
        arriba = defaultdict(set)
        conj = {"BDO": lambda x: True, "DPOY": lambda x: x["pos"] in DEFENSIVOS, "Golden Glove": lambda x: x["pos"] == "C", "SUB": lambda x: rot(x)}
        for kk in POSICIONALES:
            if puestos(kk, s):
                conj[kk] = lambda x, kk=kk: x["pos"] in puestos(kk, s)
        for kk, en in conj.items():
            w = W.get(kk)
            if w is None or w not in d:
                continue
            for q in d:
                if q != w and en(d[q]):
                    arriba[w].add(q)
        for li in "DMA":
            e = W[EQUIPO[li]]
            cl = Counter(d[m]["club"] for m in e)
            for q in d:
                x = d[q]
                if q in e or x["pos"] == "C" or li not in lineas(x["pos"], s) or q in en_equipo or not elig(q, 0.5):
                    continue
                # (arriba de él, los que podría reemplazar sin pasar el tope
                # por club: si su club ya tiene 2, esos dos; en el TOTS-D y el
                # TOTS-M, si otro club ya tiene 2 y el suyo 1, los de esos dos
                # clubes)
                base = viol2(cl, li)
                for m in e:
                    if all(x <= y for x, y in zip(viol2(con_cambio(cl, m, q), li), base)):
                        arriba[m].add(q)

        def debajo(q, vistos=None):
            # todos los que quedan debajo de q (también de a pasos)
            vistos = set() if vistos is None else vistos
            pila = [q]
            while pila:
                x = pila.pop()
                for y in arriba.get(x, ()):
                    if y not in vistos:
                        vistos.add(y)
                        pila.append(y)
            return vistos
        return {q: debajo(q) for q in d if d[q]["deb"] or q in arriba}, conj
    bajo, conj = grafo()
    MR = m_de("ROY")
    debs = sorted((q for q in orden if d[q]["deb"]), key=lambda q: (-MR[q]["m"] if q in MR else 99, orden.index(q)))
    # 6. ROY y All-Rookie
    deb = lambda x: x["deb"]
    roy = W.get("ROY")
    if roy is None or not d[roy]["deb"]:
        q = mejor_m("ROY", deb) or mejor(deb, 0.25)
        if q is not None:
            cambiar("ROY", q, "nuevo (1998)" if nuevo else "el ROY tiene que ser debutante")
        roy = q
    if roy is not None and not nuevo:
        q = retador("ROY", roy, deb)
        if q is not None:
            cambiar("ROY", q, por_que("ROY", roy, q))
            roy = q
    if roy is not None:
        arriba_del_roy = [q for q in debs if q != roy and roy in bajo.get(q, ())]
        if arriba_del_roy:
            libres = [q for q in debs if not any(q in bajo.get(o, ()) for o in debs if o != q)]
            q = next((q for q in libres if elig(q, 0.25)), libres[0] if libres else None)
            if q is not None and q != roy:
                porque = f"{nombre(P[arriba_del_roy[0]])} es debutante y queda arriba del ROY ({', '.join(sorted({kk for kk in conj if W.get(kk) == arriba_del_roy[0]} | {EQUIPO[li] for li in 'DMA' if arriba_del_roy[0] in W[EQUIPO[li]]}) or ['por otro premio'])})"
                cambiar("ROY", q, porque)
                roy = q
    MA = m_de("All-Rookie")
    sa = lambda q: MA[q]["m"] if q in MA else d[q]["S"] - 3
    ar = [q for q in W.get("All-Rookie", []) if q in d and d[q]["deb"]] if not nuevo else []
    for q in W.get("All-Rookie", []):
        if q not in ar and not nuevo:
            cambios[s].append(("All-Rookie", q, None, "no era debutante"))
    club = Counter(d[q]["club"] for q in ar)
    if roy is not None and roy not in ar:
        if len(ar) >= 5:
            m = min([m for m in ar if club[d[roy]["club"]] < 2 or d[m]["club"] == d[roy]["club"]] or ar, key=sa)
            ar.remove(m)
            club[d[m]["club"]] -= 1
            cambios[s].append(("All-Rookie", m, roy, "entra el ROY"))
        elif not nuevo:
            cambios[s].append(("All-Rookie", None, roy, "entra el ROY"))
        ar.append(roy)
        club[d[roy]["club"]] += 1
    while len(ar) < 5:
        q = next((q for q in sorted(orden, key=lambda q: -sa(q)) if d[q]["deb"] and q not in ar and elig(q, 0.25) and club[d[q]["club"]] < 2), None)
        if q is None:
            break
        ar.append(q)
        club[d[q]["club"]] += 1
        if not nuevo:
            cambios[s].append(("All-Rookie", None, q, "faltaba uno"))
    while not nuevo:
        mejora = None
        for c in orden:
            if c in ar or not d[c]["deb"] or not elig(c, 1 / 3):
                continue
            cand = [m for m in ar if m != roy and (club[d[c]["club"]] < 2 or d[m]["club"] == d[c]["club"])]
            if not cand or c not in MA:
                continue
            m = min(cand, key=sa)
            if m in MA and MA[c]["zl"] - MA[m]["zl"] >= LECTURA_MIN and MA[c]["zf"] > MA[m]["zf"] and MA[c]["m"] >= MA[m]["m"] + UMBRAL:
                mejora = (c, m)
                break
        if not mejora:
            break
        c, m = mejora
        ar.remove(m)
        ar.append(c)
        club[d[m]["club"]] -= 1
        club[d[c]["club"]] += 1
        cambios[s].append(("All-Rookie", m, c, f"le gana en las dos miradas al más bajo: fórmula del juego {MA[c]['zf']:+.1f} contra {MA[m]['zf']:+.1f}, lectura de los partidos {MA[c]['zl']:+.1f} contra {MA[m]['zl']:+.1f} (suma {MA[c]['m'] - MA[m]['m']:+.1f})"))
    for _ in range(50):
        club = Counter(d[q]["club"] for q in ar)
        par = None
        for c in debs:
            if c in ar or not elig(c, 1 / 3):
                continue
            # (si su club ya tiene 2, solo en lugar de uno de su club)
            m = [m for m in ar if m != roy and m in bajo.get(c, ()) and (club[d[c]["club"]] < 2 or d[m]["club"] == d[c]["club"])]
            if m:
                par = (c, min(m, key=sa))
                break
        if not par:
            break
        c, m = par
        # (si el que queda arriba es el SUB y el del All-Rookie es mejor, el que
        # cambia es el SUB: Sivori 1954, no Beraza al All-Rookie)
        MS = m_de("SUB")
        if W.get("SUB") == c and rot(d[m]) and (MS[m]["m"] if m in MS else d[m]["S"]) > (MS[c]["m"] if c in MS else d[c]["S"]):
            cambiar("SUB", m, f"{nombre(P[m])} está en el All-Rookie, es de rotación y tiene más medida en el SUB que {nombre(P[c])}")
            bajo, conj = grafo()
            continue
        ar.remove(m)
        ar.append(c)
        cambios[s].append(("All-Rookie", m, c, f"{nombre(P[c])} queda arriba de {nombre(P[m])} en el orden del año (por sus premios o su equipo ideal)"))
    W["All-Rookie"] = ar
    if DECISIONES.get(s, {}).get("All-Rookie"):
        # (tu decisión: el All-Rookie de la v3.11.0, sin tocar)
        W["All-Rookie"] = [resolver(s, {"nombre": n, "club": c}) for n, c in DECISIONES[s]["All-Rookie"]]
        if None in W["All-Rookie"]:
            raise SystemExit(f"{s}: no encuentro a uno del All-Rookie de decisiones-usuario.json")
        cambios[s] = [c for c in cambios[s] if c[0] != "All-Rookie"]
    prev = {q: P[q] for q in d}

    def suba(q):
        # (contra la última temporada que jugó, como premios-lugares.ts:
        # Cárdenas 1964, que no jugó en 1963)
        r = {x["season"]: x["ovr"] for x in P[q].get("ratings", [])}
        prev = [y for y in r if y < s and q in T.get(y, {})]
        return d[q]["ovr"] - r[max(prev)] if prev else None
    mip = W.get("MIP")
    MM = m_de("MIP")
    # (26/12/2026: un jugador en ascenso, no un regreso, contra sus últimas
    # temporadas; premios-elegibles.py)
    # (el MIP que también es MVP queda si cumple: Di Stéfano 1947; uno nuevo no
    # es el MVP)
    subio = lambda x: x["pid"] in ELEG[s]["MIP"] and x["pid"] != mvp
    if nuevo or mip not in d or mip not in ELEG[s]["MIP"]:
        cand = sorted((q for q in d if subio(d[q]) and elig(q, 1 / 3)), key=lambda q: (-(MM[q]["m"] if q in MM and not MM[q]["fuera"] else -99), -(suba(q) or 0), -d[q]["S"]))
        if cand:
            cambiar("MIP", cand[0], "nuevo (1998)" if nuevo else (por_que_no_mip(mip, s) if mip in d else "faltaba"))
    elif mip is not None:
        q = retador("MIP", mip, subio)
        if q is not None:
            cambiar("MIP", q, por_que("MIP", mip, q))
    # 1998: Guante, Golden Boot y Playmaker por el orden y los números
    if nuevo:
        W["Golden Glove"] = W.get("Golden Glove") or mejor(lambda x: x["pos"] == "C")
        # (goles y asistencias del año: Golden Boot y Playmaker los completa
        # premios-coherencia-1998.json más abajo, con los números de las tandas)
    # Dudas: el ganador que otro supera en la suma de las dos miradas por 1,5 o
    # más sin ganarle en las dos (no cambia: las miradas no coinciden), y el
    # MVP del Olimpia que la medida cambiaría
    for k in ["DPOY", "Golden Glove"] + POSICIONALES[:-1] + ["ROY", "SUB", "MIP"]:  # (el MVP no cambia: sin dudas)
        q = W.get(k)
        m = m_de(k)
        if q is None or nuevo or q not in m or (k in POSICIONALES and not puestos(k, s)) or k in fijo_pid:
            continue
        cond = (lambda x: True) if k == "BDO" else (lambda x: x["pos"] in DEFENSIVOS) if k == "DPOY" else deb if k == "ROY" else rot if k == "SUB" else subio if k == "MIP" else (lambda x: x["pos"] == "C") if k == "Golden Glove" else (lambda x, k=k: x["pos"] in puestos(k, s))
        top = mejor_m(k, cond)
        if top is None or top == q:
            continue
        a, b = m[q], m[top]
        olim = k == "BDO" and q in olimpia and b["zl"] - a["zl"] >= LECTURA_MIN and b["zf"] > a["zf"] and b["m"] - a["m"] >= UMBRAL
        if b["m"] - a["m"] >= 1.5 or olim:
            dudas[s].append(f"{nombre_premio.get(k, k)}: {info(q, s)}" + (" (Olimpia de Plata)" if q in olimpia else "") +
                            f"; {info(top, s)} suma {b['m'] - a['m']:+.1f} (fórmula {b['zf']:+.1f} contra {a['zf']:+.1f}, lectura {b['zl']:+.1f} contra {a['zl']:+.1f})")
    # líneas de la lista: los premios que cambian (en 1998, todos)
    for k in INDIVIDUALES + EQUIPOS:
        v = W.get(k)
        if v is None:
            continue
        a = antes.get(k)
        if nuevo or (sorted(v) if isinstance(v, list) else v) != (sorted(a) if isinstance(a, list) else a):
            lista[s][k] = "; ".join(texto(q, s) for q in v) if isinstance(v, list) else texto(v, s)
    # (lo que va y vuelve en la misma temporada y termina igual, no cuenta)
    cambios[s] = [c for c in cambios[s] if c[0] in lista[s]]
    for c in cambios[s]:
        resumen[c[0]] += 1

# Golden Boot y Playmaker de 1998: goles de las tandas y asistencias del archivo
if NUEVO in T:
    d = T[NUEVO]
    goles = Counter()
    for f in sorted((D / "historicos").glob("tanda-*.json")):
        for e in json.load(open(f))["jugadores"]:
            for c in e.get("carrera", []):
                if c.get("temporada") == NUEVO and c.get("goles"):
                    ps = [p for p in porNombre.get(norm(" ".join(x for x in (e["nombre"], e["apellido"]) if x)), []) if p["pid"] in d and TID.get(c["club"]) in d[p["pid"]]["tids"]]
                    if len(ps) == 1:
                        goles[ps[0]["pid"]] += c["goles"]
    ast = Counter()
    for p in L["players"]:
        for r in p.get("stats", []):
            if r["season"] == NUEVO and not r["playoffs"] and p["pid"] in d:
                ast[p["pid"]] += r.get("ast") or 0
    ya = {x["premio"]: resolver(NUEVO, x["ganadores"][0]) for x in AMANO.get(str(NUEVO), [])}
    if goles:
        q = max(goles, key=lambda q: (goles[q], d[q]["S"]))
        if ya.get("Golden Boot") != q:
            lista[NUEVO]["Golden Boot"] = texto(q, NUEVO)
            cambios[NUEVO].append(("Golden Boot", ya.get("Golden Boot"), q, f"el que hizo más goles ({goles[q]})"))
            resumen["Golden Boot"] += 1
    if ast:
        q = max(ast, key=lambda q: (ast[q], d[q]["S"]))
        if ya.get("Playmaker Award") != q:
            lista[NUEVO]["Playmaker Award"] = texto(q, NUEVO)
            cambios[NUEVO].append(("Playmaker Award", ya.get("Playmaker Award"), q, f"el de más asistencias ({ast[q]})"))
            resumen["Playmaker Award"] += 1

# El orden de cada temporada, para premios-lugares.ts
if MEDIDA:
    Path(MEDIDA).write_text(json.dumps({"_nota": "Orden de cada temporada para las votaciones (lugares 2 a 5): la medida del 17/12 (fórmula del juego + lectura de los partidos, en desvíos), de premios-coherencia.py (25/12/2026). La lee premios-lugares.ts.",
                                        "temporadas": {str(s): {str(q): round(x["S"], 3) for q, x in sorted(d.items())} for s, d in sorted(T.items())}}, separators=(",", ":")) + "\n")

# Lista para premios-lista.ts
out = []
for s in sorted(lista):
    if not lista[s]:
        continue
    out.append(f"PREMIOS {s}")
    for k in INDIVIDUALES + EQUIPOS:
        if k in lista[s]:
            out.append(f"{k}: {lista[s][k]}")
    out.append("")
Path(LISTA).write_text("\n".join(out))

nom = lambda q, s: "—" if q is None else (", ".join(nombre(P[x]) for x in q) if isinstance(q, list) else info(q, s))
R = ["# Revisión de coherencia de los premios 1931-1998", "",
     "Lo arma `tools/argentina/premios-coherencia.py` (25/12/2026) con el archivo armado. Reglas en su encabezado; las votaciones (lugares 2 a 5) salen del mismo orden, en `premios-lugares.ts`.", "",
     "## Cuántos cambios, por premio", ""]
R += [f"- {nombre_premio.get(k, k)}: {n}" for k, n in sorted(resumen.items(), key=lambda kv: -kv[1])]
R += ["", "## Cambios, por temporada", ""]
for s in sorted(cambios):
    if not cambios[s]:
        continue
    R.append(f"### {s}" + (" (nuevo: propuesta completa)" if s == NUEVO else ""))
    R.append("")
    for k, a, b, porque in cambios[s]:
        if isinstance(a, int) and isinstance(b, int) and k in EQUIPOS:
            R.append(f"- {nombre_premio.get(k, k)}: sale {nombre(P[a])}, entra {info(b, s)} — {porque}")
        elif k in EQUIPOS:
            R.append(f"- {nombre_premio.get(k, k)}: {'sale ' + nombre(P[a]) if a else 'entra ' + info(b, s)} — {porque}")
        else:
            R.append(f"- {nombre_premio.get(k, k)}: {nom(a, s)} → {nom(b, s)} — {porque}")
    R.append("")
R += ["## Dudas (no cambian nada)", "", "Ganadores a los que otro supera por 1,5 o más en la suma de las dos miradas, sin ganarles en las dos (las miradas no coinciden), y los MVP del Olimpia de Plata que la medida cambiaría:", ""]
for s in sorted(dudas):
    for x in dudas[s]:
        R.append(f"- {s} {x}")
Path(INFORME).write_text("\n".join(R) + "\n")
print(f"{sum(len(v) for v in cambios.values())} cambios en {sum(1 for v in cambios.values() if v)} temporadas; {sum(len(v) for v in dudas.values())} dudas; {sum(len(v) for v in lista.values())} líneas en la lista")
print(dict(resumen))
