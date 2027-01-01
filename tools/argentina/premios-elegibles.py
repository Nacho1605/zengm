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
#   Desde el 31/12/2026 (el usuario: "Revisar los top 5 de los MIP hasta el
#   momento – hay muchos que no cumplen la regla, como Palermo MIP-3 en un año
#   en el cual tuvo menos goles que el anterior"), además:
#   - el enganche, el extremo o el delantero no puede hacer menos goles que en
#     su temporada anterior, en total (si las dos temporadas duraron parecido)
#     ni, un 10 % menos, por partido; goles reales, de las tandas;
#   - nada de regresos: su última temporada en la liga, a lo sumo dos años
#     antes, y las que se comparan, de los últimos cuatro años, con 10 partidos
#     entre todas;
#   - 29 años o menos (en ascenso);
#   - la mitad de los partidos del año y, como mínimo, el OVR del titular típico
#     de ese año (la mediana de los que jugaron la mitad de los partidos).
#   Si no llegan a 5 candidatos, se aflojan los partidos (un tercio) y el
#   nivel (5 puntos menos), nunca lo demás. El orden de la votación ("mejora"):
#   lo que mejoró más la mitad de lo que supera al titular típico (el que mejor
#   acompaña a los ganadores que eligió el usuario). Los ganadores no cambian:
#   los que quedan afuera se le muestran.
#
# Desde el 31/12/2026 (2), una sola regla para los tres premios, igual todos los
# años y sin elecciones a mano (el usuario: "el SUB, MIP y ROY no son tan
# importantes para mí, así que mis elecciones a mano no importan tanto. Solo
# busco que sigan un criterio linear e idéntico para cada uno de los años, sin
# variaciones de metodología innecesarias" y "Recalculá ROY, SUB y MIP de 1931 a
# 2000"). Esta herramienta da el orden de cada premio ("orden") y su ganador
# ("ganadores"); premios-coherencia.py los toma como fijos y premios-lugares.ts
# saca de ese orden los lugares 2 a 5.
# - ARCHIVO se arma SIN esos premios ni el All-Rookie, así nadie corre con la
#   ventaja que el premio le da en el OVR (premios-valores.ts) y el resultado no
#   depende de quién lo tenía antes:
#     python3 -I tools/argentina/premios-elegibles.py --sin-tres SIN.json
#     PREMIOS_A_MANO=SIN.json HASTA_PASO=estrellas tools/argentina/armar-v2.sh BASE.json
#     python3 -I tools/argentina/premios-elegibles.py BASE.json --lista LISTA.txt
# - La temporada de cada uno (ROY y SUB), con datos que están en todos los años
#   (sin la lista mundial, los pases de gol de 1931-1966, los puntajes de El
#   Gráfico ni mis propuestas de 1967-1989, que son de algunos años):
#     OVR contra los titulares de su puesto ese año (en desvíos)
#     + producción contra los titulares de su puesto (goles por partido de
#       ofensivos y delanteros; goles recibidos por su club de arqueros y
#       defensores; los volantes, mitad y mitad; con pocos partidos vale menos:
#       partidos / (partidos + 8), y hasta 2,5 desvíos)
#     + la parte de los partidos de su club que jugó (la entrada desde el banco,
#       0,4 de partido).
# - ROY: el debutante con la mejor temporada, con la mitad de los partidos de su
#   club y el 45 % de los del club que más jugó ese año (lo mismo se le pide al
#   MIP). Si un debutante está en un equipo ideal del año (o tiene el Guante),
#   sale de ahí.
# - SUB: la mejor temporada entre los suplentes (la regla del 26/12), con un
#   cuarto de los partidos del año, sin los arqueros (como en la gala del juego)
#   ni los de los equipos ideales.
# - MIP: el que más mejoró contra el promedio de sus últimas temporadas (empate,
#   el de más OVR), con las reglas de arriba y además:
#   - la temporada anterior jugó un tercio de los partidos de su club o más;
#   - no era figura: antes de ese año, ningún premio grande (MVP, ZPOY, FMVP,
#     DPOY, Golden Boot, Playmaker, Guante o uno de puesto), ningún equipo ideal
#     y, como mucho, un All-Star;
#   - no es el MVP de ese año ni fue MIP antes.
#   Ya no se afloja nada si hay pocos candidatos.
#   Desde el 01/01/2027 (el usuario: "Salvo en las primeras temporadas, el
#   jugador tiene que tener por lo menos tres temporadas en la liga para
#   calificar; y tampoco podemos seleccionar a jugadores que estén en el Top 5
#   del draft de un determinado año, porque allí el crecimiento del jugador se
#   califica como 'crecimiento esperado'"), además:
#   - tres temporadas en la liga antes de la del premio (PREVIAS); en 1932 y
#     1933, todas las que hubo (una y dos);
#   - no es de los cinco mejores de su draft (TOP5): los del mismo año de draft
#     con club, por el promedio de sus tres mejores OVR (empate, el mejor; los
#     que no jugaron tres temporadas, después). El número de pick del archivo no
#     sirve para esto: salvo las leyendas, que van primero, sale del orden
#     alfabético de la planilla (Boyé, 13.º de 1940; Artime, 7.º de 1958).
#
# Uso: python3 -I tools/argentina/premios-elegibles.py BASE.json [SALIDA.json] [--lista LISTA.txt] [--detalle DETALLE.md]
# (SALIDA, por defecto data/argentina/premios/elegibles-1931-1998.json; LISTA,
# los cambios contra premios/a-mano.json, para premios-lista.ts; con --contra
# OTRO.json, el informe compara con esos premios en lugar de a-mano.json)
import json
import statistics
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "data/argentina"
TRES = ("ROY", "SUB", "MIP")
_args = sys.argv[1:]


def opcion(k):
    if k not in _args:
        return None
    i = _args.index(k)
    v = _args[i + 1]
    del _args[i : i + 2]
    return v


SIN_TRES, LISTA, DETALLE, CONTRA = opcion("--sin-tres"), opcion("--lista"), opcion("--detalle"), opcion("--contra")
if CONTRA and LISTA:
    raise SystemExit("--contra es solo para el informe: la lista sale de los cambios contra premios/a-mano.json")
AMANO = json.load(open(CONTRA or D / "premios/a-mano.json"))
if SIN_TRES:
    for st, xs in AMANO["temporadas"].items():
        if int(st) <= json.load(open(D / "historicos/ultima-temporada.json"))["ultima"]:
            AMANO["temporadas"][st] = [x for x in xs if x["premio"] not in (*TRES, "All-Rookie")]
    json.dump(AMANO, open(SIN_TRES, "w"), ensure_ascii=False)
    print(f"Sin ROY, SUB, MIP ni All-Rookie: {SIN_TRES}")
    raise SystemExit(0)
ARCHIVO = _args[0]
SALIDA = Path(_args[1]) if len(_args) > 1 else D / "premios/elegibles-1931-1998.json"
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


def del_club(q, s):
    """Partidos que jugó su club ese año (con dos clubes, el que más jugó)."""
    return max(GCLUB[s].get(t, 0) for t in T[s][q]["tids"]) or T[s][q]["gp"]


def regular(q, s, G):
    """La mitad de los partidos de su club y el 45 % de los del club que más
    jugó ese año (en 1967-1985 hay clubes de un solo torneo, de 14 partidos)."""
    return T[s][q]["gp"] >= del_club(q, s) / 2 and T[s][q]["gp"] >= 0.45 * G


def falto(q, s):
    a, b = cuota(q, s - 1), cuota(q, s + 1)
    if a is not None and a >= 0.6 and (b is None or b >= 0.6):
        return True
    return a is None and s - P[q]["born"]["year"] >= 23 and b is not None and b >= 0.6


# Goles reales de cada temporada y club (las tandas), para el MIP
GOL = defaultdict(lambda: [0, 0])
for f in (D / "historicos").glob("tanda-*.json"):
    for e in json.load(open(f))["jugadores"]:
        n = norm(f"{e['nombre']} {e['apellido']}")
        for c in e["carrera"]:
            g = GOL[(n, c["temporada"], c["club"])]
            g[0] += c["pj"]
            g[1] += c.get("goles") or 0
POS = {(q, r["season"]): r["pos"] for q, p in P.items() for r in p["ratings"]}


def goles(q, s):
    xs = [GOL.get((norm(nombre(P[q])), s, ABR[tid]), (0, 0)) for tid in T[s][q]["tids"]]
    return sum(x[0] for x in xs), sum(x[1] for x in xs)


# Los cinco mejores de cada draft, que no pueden ser MIP (01/01/2027)
PREVIAS = 3
CAMADA = defaultdict(list)
for q, p in P.items():
    if p["draft"]["tid"] >= 0:
        v = sorted((OVR[(q, t)] for t in T if q in T[t]), reverse=True)
        CAMADA[p["draft"]["year"]].append((len(v) < 3, -round(sum(v[:3]) / len(v[:3]), 2), -v[0], -sum(T[t][q]["gp"] for t in T if q in T[t]), q))
TOP5 = {x[-1]: i + 1 for xs in CAMADA.values() for i, x in enumerate(sorted(xs)[:5])}


# Lo que no cumple del MIP (31/12/2026), y su mejora
def mip_no(q, s, G, titular):
    x = T[s][q]
    prev = sorted(t for t in range(DESDE, s) if q in T.get(t, {}))
    if not prev:
        return ["debutante"], 0
    no = []
    o = OVR[(q, s)]
    if primera[q] == 1931 and not debutante(q, 1931) and len(prev) < 3:
        no.append("jugaba antes de 1931")
    if not regular(q, s, G):
        no.append(f"pocos partidos ({x['gp']})")
    if o <= max(OVR[(q, t)] for t in prev):
        no.append("ya había tenido ese nivel")
    if prev[-1] < s - 2:
        no.append(f"regreso (no jugaba desde {prev[-1]})")
    cerca = [t for t in prev if t >= s - 4]
    rec = [t for t in cerca if T[t][q]["gp"] >= 5][-3:] or cerca[-3:] or prev[-3:]
    if sum(T[t][q]["gp"] for t in cerca) < 10:
        no.append("casi no había jugado")
    mejora = o - sum(OVR[(q, t)] for t in rec) / len(rec)
    if mejora < MEJORA_MIN:
        no.append("no mejoró 2 puntos")
    if s - P[q]["born"]["year"] > 29:
        no.append(f"{s - P[q]['born']['year']} años")
    if POS[(q, s)] in ("PG", "SF", "F"):
        t = next((t for t in reversed(prev) if T[t][q]["gp"] >= 5), prev[-1])
        (pj, g), (pja, ga) = goles(q, s), goles(q, t)
        parecidas = abs(G - max(GCLUB[t].values())) <= 0.2 * G
        if (parecidas and g < ga) or (pj and pja >= 5 and g / pj < 0.9 * ga / pja):
            no.append(f"menos goles ({g} en {pj} PJ; en {t}, {ga} en {pja})")
    if o < titular:
        no.append(f"nivel bajo ({o}; el titular típico, {titular:g})")
    # (31/12/2026 (2))
    if prev[-1] >= s - 2 and (cuota(q, prev[-1]) or 0) < 1 / 3:
        no.append(f"casi no jugó en {prev[-1]} ({T[prev[-1]][q]['gp']} PJ)")
    antes = [k for t, k in PREMIOS[q] if t < s]
    grandes = sorted({k for k in antes if k in GRANDES})
    if grandes:
        no.append(f"ya era figura ({', '.join(grandes)})")
    if antes.count("All-Star") >= 2:
        no.append(f"ya tenía {antes.count('All-Star')} All-Star")
    if (s, "MVP") in PREMIOS[q]:
        no.append("MVP ese año")
    if q in FUE_MIP:
        no.append("ya fue MIP")
    # (01/01/2027)
    if len(prev) < min(PREVIAS, s - DESDE):
        no.append(f"menos de tres temporadas antes ({len(prev)})")
    if q in TOP5:
        no.append(f"entre los cinco mejores de su draft ({TOP5[q]}.º de {P[q]['draft']['year']})")
    return no, round(mejora, 1)


# Los premios de cada uno en el archivo (sin ROY, SUB, MIP ni All-Rookie)
EQUIPO_IDEAL = {"TOTSD", "TOTSM", "TOTSA"}
GRANDES = {"MVP", "ZPOY", "FMVP", "DPOY", "GoldenBoot", "PMK", "GoldenGlove", "STR", "WNG", "N10", "MID", "FB", "CB"} | EQUIPO_IDEAL
PREMIOS = defaultdict(list)
for p in L["players"]:
    for a in p.get("awards", []):
        if a.get("rank", 1) == 1:
            PREMIOS[p["pid"]].append((a["season"], a.get("shortName") or a.get("type")))
if any(k in ("ROY", "SUB", "MIP", "TOTSR", "AllRookie") for xs in PREMIOS.values() for t, k in xs if t <= HASTA):
    raise SystemExit(f"{ARCHIVO} tiene ROY, SUB, MIP o All-Rookie: hay que armarlo sin ellos (encabezado)")
FUE_MIP = set()

# Goles recibidos por partido de cada club (las tablas de cada año)
RECIBE = defaultdict(dict)
for s in range(DESDE, HASTA + 1):
    t_ = json.load(open(D / f"tablas-historicas/{s}.json"))
    suma = defaultdict(lambda: [0, 0])
    for y in t_.get("torneos") or [t_]:
        for f_ in y["filas"]:
            suma[f_["abbrev"]][0] += f_["general"]["gc"]
            suma[f_["abbrev"]][1] += f_["general"]["pj"]
    RECIBE[s] = {ab: gc / pj for ab, (gc, pj) in suma.items() if pj}


def principal(q, s):
    x = T[s][q]["tids"]
    return max(x, key=lambda k: (x[k][0], -k))


def produccion(q, s):
    """Goles (los de arriba), goles recibidos por su club (los de atrás) o las
    dos cosas (los del medio), por partido."""
    pj, g = goles(q, s)
    g = g / max(pj, 3)
    v = RECIBE[s].get(ABR[principal(q, s)], statistics.mean(RECIBE[s].values()))
    pos = POS[(q, s)]
    if pos == "C":
        return -v
    if pos in ("FC", "PF", "GF"):
        return -v + 0.3 * g
    if pos == "G":
        return -0.6 * v + 0.6 * g
    if pos == "SG":
        return -0.4 * v + 0.8 * g
    return g


def presencia(q, s):
    x = T[s][q]
    return min(1, (x["gs"] + 0.4 * (x["gp"] - x["gs"])) / del_club(q, s))


def temporada(s):
    """El puntaje de la temporada de cada jugador (encabezado): pid → [total,
    OVR, producción, presencia]."""
    out = {}
    por_pos = defaultdict(list)
    for q in T[s]:
        por_pos[POS[(q, s)]].append(q)
    for pos, qs in por_pos.items():
        tit = [q for q in qs if presencia(q, s) >= 0.4]
        tit = tit if len(tit) >= 3 else qs

        def desvios(f):
            v = [f(q) for q in tit]
            mu, sd = statistics.mean(v), statistics.pstdev(v) or 1
            return lambda q: (f(q) - mu) / sd

        zo, zp = desvios(lambda q: OVR[(q, s)]), desvios(lambda q: produccion(q, s))
        for q in qs:
            n = T[s][q]["gp"]
            a, b, c = zo(q), max(-2.5, min(2.5, zp(q))) * n / (n + 8), presencia(q, s)
            out[q] = [round(a + b + c, 3), round(a, 2), round(b, 2), round(c, 2)]
    return out


salida = {}
ORDEN = {}  # s -> premio -> [[pid, puntaje]...], el orden de la votación
GANADORES = {}
PUNTAJE = {}
MIP_NO = {}
for s in range(DESDE, HASTA + 1):
    d = T.get(s)
    if not d:
        continue
    G = max(GCLUB[s].values())
    pt = PUNTAJE[s] = temporada(s)
    en_ideal = {q for q in d if any(t == s and k in EQUIPO_IDEAL for t, k in PREMIOS[q])}
    guante = {q for q in d if (s, "GoldenGlove") in PREMIOS[q]}
    deb = sorted(q for q in d if debutante(q, s))
    sub = []
    for q, x in d.items():
        est = sum(estadia(q, s, tid) or gp for tid, (gp, gs) in x["tids"].items())
        if x["gp"] >= G / 4 and (x["gs"] < 0.4 * est or x["gp"] - x["gs"] >= 0.5 * x["gp"]) and POS[(q, s)] != "C" and q not in en_ideal and not falto(q, s):
            sub.append(q)
    titular = statistics.median(OVR[(q, s)] for q in d if regular(q, s, G))
    mip = {}
    MIP_NO[s] = {}
    for q in d:
        no, mejora = mip_no(q, s, G, titular)
        MIP_NO[s][q] = (no, mejora)
        if not no:
            mip[q] = mejora
    salida[str(s)] = {"ROY": deb, "SUB": sorted(sub), "MIP": sorted(mip)}
    ORDEN[s] = {
        "SUB": [[q, pt[q][0]] for q in sorted(sub, key=lambda q: (-pt[q][0], -d[q]["gp"], q))],
        "MIP": [[q, mip[q]] for q in sorted(mip, key=lambda q: (-mip[q], -OVR[(q, s)], -d[q]["gp"], q))],
    }
    if mip:
        FUE_MIP.add(ORDEN[s]["MIP"][0][0])
    ORDEN[s]["_ideal"] = en_ideal | guante

# En 1931 los candidatos del ROY son los cinco del All-Rookie que quedaron
# fijos ("En 1931 es imposible establecer con claridad la cuestión de los
# rookies", el usuario, 26/12/2026)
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


salida["1931"]["ROY"] = sorted({resolver(1931, n, c) for n, c in DECISIONES["1931"]["All-Rookie"]})
for s in ORDEN:
    ideal = ORDEN[s].pop("_ideal")
    G = max(GCLUB[s].values())
    pt = PUNTAJE[s]
    # primero los de los equipos ideales, después los que jugaron seguido
    # (regular) y al final el resto
    ORDEN[s]["ROY"] = [[q, pt[q][0]] for q in sorted(salida[str(s)]["ROY"], key=lambda q: (q not in ideal, not regular(q, s, G), -pt[q][0], q))]
    GANADORES[s] = {k: ORDEN[s][k][0][0] if ORDEN[s][k] else None for k in TRES}

sin_usar = sum(len(v) for s, cs in EST.items() for ab, v in cs.items()) - len(usadas)
etiqueta = lambda q, s: [nombre(P[q]), ABR[principal(q, s)]]
json.dump({"_nota": "Quiénes pueden ganar el ROY (y el All-Rookie), el SUB y el MIP en cada temporada (pid del archivo), el orden de cada votación y el ganador: reglas en el "
           "encabezado de tools/argentina/premios-elegibles.py. La leen premios-formula.ts, premios-revision2.py, premios-coherencia.py y premios-lugares.ts.",
           "archivo": Path(ARCHIVO).name, "temporadas": salida, "orden": {str(s): {k: v[k][:40] for k in TRES} for s, v in ORDEN.items()},
           "ganadores": {str(s): {k: etiqueta(q, s) + [q] for k, q in v.items() if q is not None} for s, v in GANADORES.items()}}, open(SALIDA, "w"), ensure_ascii=False)
n = {k: sum(len(v[k]) for v in salida.values()) for k in TRES}
print(f"{len(salida)} temporadas; candidatos ROY {n['ROY']}, SUB {n['SUB']} (el año de menos, {min(len(v['SUB']) for v in salida.values())}), MIP {n['MIP']} "
      f"(desde 1932, el año de menos, {min(len(v['MIP']) for st, v in salida.items() if st != '1931')}); estadías parciales sin su jugador en el archivo: {sin_usar}")

# Los cambios contra a-mano.json, para premios-lista.ts, y el informe
porNombre = defaultdict(list)
for q, p in P.items():
    porNombre[norm(nombre(p))].append(q)


def cargado(s, g):
    c = [q for q in porNombre.get(norm(g["nombre"]), []) if q in T[s] and (not g.get("club") or TID.get(g["club"]) in T[s][q]["tids"])]
    if len(c) > 1 and g.get("nac"):
        c = [q for q in c if P[q]["born"]["year"] == g["nac"]]
    if len(c) != 1:
        raise SystemExit(f"{s}: no encuentro a {g} de a-mano.json")
    return c[0]


def texto(q, s):
    rep = len({x["pid"] for x in L["players"] if norm(nombre(x)) == norm(nombre(P[q]))}) > 1
    return f"{nombre(P[q])}{' (' + str(P[q]['born']['year']) + ')' if rep else ''} ({ABR[principal(q, s)]})"


def linea(q, s, k):
    x = T[s][q]
    pj, g = goles(q, s)
    r = f"{nombre(P[q])} ({'/'.join(ABR[t] for t in x['tids'])}, {POS[(q, s)]}, {s - P[q]['born']['year']} años, OVR {OVR[(q, s)]}, {x['gs']} de titular en {x['gp']} PJ, {g} goles"
    if k == "MIP":
        antes = [t for t in range(s - 4, s) if q in T.get(t, {})][-3:]
        r += "; antes " + ", ".join(f"{OVR[(q, t)]} en {t} ({goles(q, t)[1]} g)" for t in antes) + f"; +{MIP_NO[s][q][1]:g}"
    else:
        a = PUNTAJE[s][q]
        r += f"; {a[0]:.1f} = OVR {a[1]:+.1f}, producción {a[2]:+.1f}, partidos {a[3]:.1f}"
    return r + ")"


lineas, informe, cuantos = [], [], defaultdict(lambda: [0, 0])
for s, v in GANADORES.items():
    hoy = {x["premio"]: [cargado(s, g) for g in x["ganadores"]] for x in AMANO["temporadas"].get(str(s), []) if x["premio"] in (*TRES, "All-Rookie")}
    cambia = {}
    informe += [f"## {s}", ""]
    for k in TRES:
        q = v[k]
        w = (hoy.get(k) or [None])[0]
        cuantos[k][q != w] += 1
        if q is None:
            informe.append(f"- **{k}**: no hay" + (f" (estaba {linea(w, s, k)})" if w is not None else ""))
            if w is not None:
                cambia[k] = ""
            continue
        informe.append(f"- **{k}**: {linea(q, s, k)}" + (" · el mismo" if q == w else f" · estaba {linea(w, s, k) if k != 'MIP' or MIP_NO[s][w][1] else nombre(P[w])}" if w is not None else ""))
        if w is not None and q != w and k == "MIP" and MIP_NO[s][w][0]:
            informe.append(f"  - no cumplía: {'; '.join(MIP_NO[s][w][0])}")
        informe.append("  - siguen: " + "; ".join(f"{nombre(P[o])} ({ABR[principal(o, s)]}, {m:.1f})" for o, m in ORDEN[s][k][1:5]))
        if q != w:
            cambia[k] = texto(q, s)
    # el ROY va en el All-Rookie: sale el de peor temporada de los cinco (si con
    # el ROY quedan tres de un club, el de ese club)
    ar = hoy.get("All-Rookie", [])
    if ar and v["ROY"] not in ar:
        cl = ABR[principal(v["ROY"], s)]
        suyos = [q for q in ar if ABR[principal(q, s)] == cl]
        sale = min(suyos if len(suyos) >= 2 else ar, key=lambda q: PUNTAJE[s][q][0])
        nuevo_ar = [v["ROY"] if q == sale else q for q in ar]
        cambia["All-Rookie"] = "; ".join(texto(q, s) for q in nuevo_ar)
        informe.append(f"- TOTS-R: entra {nombre(P[v['ROY']])}, sale {nombre(P[sale])}")
        cuantos["All-Rookie"][1] += 1
    informe.append("")
    if cambia:
        lineas += [f"PREMIOS {s}"] + [f"{k}: {x}" for k, x in cambia.items()] + [""]
resumen = "; ".join(f"{k}: {a} iguales, {b} cambian" for k, (a, b) in cuantos.items())
print(resumen)
if LISTA:
    Path(LISTA).write_text("\n".join(lineas))
REGLA = f"""**La regla, igual en todas las temporadas** (detalle en el encabezado de `tools/argentina/premios-elegibles.py`):

- **Temporada de cada jugador** (ROY y SUB): su OVR contra los titulares de su puesto ese año, su producción contra los de su puesto (goles de los de arriba, goles recibidos por su club de los de atrás, las dos cosas de los volantes) y los partidos que jugó. Solo datos que están en todos los años, y sin el empujón que el premio da al OVR.
- **ROY:** el debutante con la mejor temporada, con la mitad de los partidos de su club y el 45 % de los del club que más jugó. Si un debutante está en un equipo ideal del año, sale de ahí.
- **SUB:** la mejor temporada entre los suplentes (titular en menos de 2/5 de los partidos de su club, o la mitad de sus partidos desde el banco), con un cuarto de los partidos del año, sin arqueros ni los de los equipos ideales.
- **MIP:** el que más mejoró contra el promedio de sus últimas temporadas (hasta 3), hasta 29 años, jugando seguido ese año y sin faltar el anterior, sin bajar los goles si es de ataque, con el nivel de un titular típico, y que no fuera figura (premios grandes, equipos ideales o dos All-Star), ni MIP antes, ni el MVP de ese año. Desde el 01/01/2027, con tres temporadas en la liga antes de esa (en 1932 y 1933, todas las que hubo) y sin los cinco mejores de cada draft (por sus tres mejores temporadas): su crecimiento es "crecimiento esperado".
- **1931:** sin MIP (no hay temporada anterior) y con los cinco debutantes que confirmó el usuario.""".split("\n")
if DETALLE:
    Path(DETALLE).write_text("\n".join(["# ROY, SUB y MIP de 1931 a 2000 con una sola regla", "", resumen, "", *REGLA, "", *informe]))
