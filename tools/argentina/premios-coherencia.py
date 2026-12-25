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
#     entra el que, con la mitad de los partidos del año o más, supera por 4
#     puntos o más (OVR del año y titularidades) al más bajo del equipo que no
#     tiene premio (el mismo umbral que la revisión objetiva del 06/12);
#  6. All-Rookie: cinco debutantes (primera temporada en la liga; en 1931, los
#     de 21 años o menos), con el ROY, como mucho 2 del mismo club, con un
#     cuarto de los partidos y el mismo umbral de 4;
#  7. SUB: de rotación (titular en menos del 60 % de los partidos de su club,
#     con un sexto de los partidos) y fuera de los equipos ideales; MIP: subió
#     su OVR contra la temporada anterior;
#  8. 1998 (sin premios todavía): todos, con las mismas reglas y el mismo
#     orden (propuesta; el usuario decide).
#
# Los ganadores que el usuario eligió se quedan salvo que una regla los mueva;
# las diferencias grandes de OVR entre un ganador y los que le siguen van al
# informe como dudas, sin cambiar nada.
#
# No toca premios/a-mano.json: escribe el informe y la lista para
# premios-lista.ts. Uso:
#
#   python3 -I tools/argentina/premios-coherencia.py ARCHIVO.json INFORME.md LISTA.txt
import json
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ARCHIVO, INFORME, LISTA = sys.argv[1:4]
D = Path(__file__).resolve().parents[2] / "data/argentina"
DESDE, HASTA, NUEVO = 1931, 1998, 1998
UMBRAL = 4
L = json.load(open(ARCHIVO))
AMANO = json.load(open(D / "premios/a-mano.json"))["temporadas"]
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
for p in L["players"]:
    rat = {r["season"]: r for r in p.get("ratings", [])}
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
        x["S"] = x["ovr"] + 4 * (x["share"] - 0.8)
        x["deb"] = primera[x["pid"]] == s and (s > 1931 or s - P[x["pid"]]["born"]["year"] <= 21)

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

    def cambiar(premio, nuevo_pid, porque):
        viejo = W.get(premio)
        if viejo == nuevo_pid:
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

    # --- 1998: los ganadores desde cero, con el mismo orden
    if nuevo:
        W["BDO"] = mejor(lambda x: True)
    mvp = W["BDO"]
    pos_mvp = d[mvp]["pos"]
    # 1. MVP: su premio de puesto y, si es defensivo, el DPOY
    k = premio_de_puesto(pos_mvp, s)
    if k:
        cambiar(k, mvp, "el MVP gana el premio de su puesto")
    if pos_mvp in DEFENSIVOS:
        cambiar("DPOY", mvp, "el MVP es de un puesto defensivo: es también el DPOY")
    elif nuevo or "DPOY" not in W:
        W["DPOY"] = mejor(lambda x: x["pos"] in DEFENSIVOS)
    # 2. DPOY: su premio de puesto (si ese premio es del MVP, el DPOY pasa al
    # mejor defensivo de otro puesto)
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
            q = mejor(lambda x, k=k: x["pos"] in puestos(k, s), excluir=otros)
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
    equipos = {li: [q for q in W.get(EQUIPO[li], []) if q in d] for li in "DMA"}
    if nuevo:
        equipos = {li: [] for li in "DMA"}
    usados = set()
    for li in "DMA":
        e = equipos[li]
        # fuera de su línea o repetido en otro equipo
        for q in list(e):
            if li not in lineas(d[q]["pos"], s) or q in usados or (q in forzados and forzados[q] != li):
                e.remove(q)
                cambios[s].append((EQUIPO[li], q, None, f"jugó de {d[q]['pos']} ese año: no es de esta línea" if li not in lineas(d[q]["pos"], s) else "va a otro equipo ideal"))
        usados |= set(e)
    for li in "DMA":
        e = equipos[li]
        club = Counter(d[q]["club"] for q in e)
        for q, lf in forzados.items():
            if lf != li or q in e:
                continue
            # sale el más bajo sin premio (del mismo club, si el club ya tiene 2)
            if len(e) >= 5:
                cand = [m for m in e if m not in forzados and (club[d[q]["club"]] < 2 or d[m]["club"] == d[q]["club"])]
                if not cand:
                    cand = [m for m in e if m not in forzados]
                m = min(cand, key=lambda m: d[m]["S"])
                e.remove(m)
                club[d[m]["club"]] -= 1
                cambios[s].append((EQUIPO[li], m, q, f"entra {nombre(P[q])}: tiene premio y va a su equipo ideal"))
            elif not nuevo:
                cambios[s].append((EQUIPO[li], None, q, "tiene premio y va a su equipo ideal"))
            e.append(q)
            club[d[q]["club"]] += 1
        # completar (1998 o si faltan) y cambiar por el que supera por 4 o más
        todos = set().union(*equipos.values())
        while len(e) < 5:
            q = next((q for q in orden if li in lineas(d[q]["pos"], s) and q not in todos and elig(q, 0.5) and club[d[q]["club"]] < 2), None)
            if q is None:
                break
            e.append(q)
            todos.add(q)
            club[d[q]["club"]] += 1
            if not nuevo:
                cambios[s].append((EQUIPO[li], None, q, "faltaba uno"))
        while not nuevo:
            mejora = None
            for c in orden:
                if c in todos or li not in lineas(d[c]["pos"], s) or not elig(c, 0.5):
                    continue
                cand = [m for m in e if m not in forzados and (club[d[c]["club"]] < 2 or d[m]["club"] == d[c]["club"])]
                if not cand:
                    continue
                m = min(cand, key=lambda m: d[m]["S"])
                if d[c]["S"] >= d[m]["S"] + UMBRAL:
                    mejora = (c, m)
                    break
            if not mejora:
                break
            c, m = mejora
            e.remove(m)
            e.append(c)
            club[d[m]["club"]] -= 1
            club[d[c]["club"]] += 1
            todos.discard(m)
            todos.add(c)
            cambios[s].append((EQUIPO[li], m, c, f"supera por {d[c]['S'] - d[m]['S']:.1f} al más bajo sin premio (OVR {d[c]['ovr']} contra {d[m]['ovr']})"))
        for cl, n in club.items():
            if n > 2:
                dudas[s].append(f"{EQUIPO[li]}: {n} de {ABR[cl]} (los que tienen premio)")
        W[EQUIPO[li]] = e
    en_equipo = set(W["TOTS-D"]) | set(W["TOTS-M"]) | set(W["TOTS-A"])
    # 7. SUB y MIP
    # (antes de 1967 no había cambios: "entre un sexto y el 60 % de los
    # partidos", como en premios-formula.ts; después, titular en menos del 60 %)
    if s < 1967:
        rot = lambda x: G / 6 <= x["gp"] <= 0.6 * GCLUB[s].get(x["club"], G) and x["pid"] not in en_equipo
    else:
        rot = lambda x: x["share"] < 0.6 and x["gp"] >= G / 6 and x["pid"] not in en_equipo
    sub = W.get("SUB")
    de_rotacion = lambda x: rot(x) or x["pid"] in en_equipo and rot(dict(x, pid=None))
    if sub is None or not de_rotacion(d[sub]):
        q = next((q for q in orden if rot(d[q])), None)
        porque = "nuevo (1998)" if nuevo else ("está en un equipo ideal" if sub in en_equipo else "no era de rotación (titular en el 60 % o más de los partidos de su club)")
        cambiar("SUB", q, porque)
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
                # (si su club ya tiene 2 en el equipo, arriba de él quedan esos dos)
                for m in e:
                    if cl[x["club"]] < 2 or d[m]["club"] == x["club"]:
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
    debs = [q for q in orden if d[q]["deb"]]
    # 6. ROY y All-Rookie
    deb = lambda x: x["deb"]
    roy = W.get("ROY")
    if roy is None or not d[roy]["deb"]:
        q = mejor(deb, 0.25)
        if q is not None:
            cambiar("ROY", q, "nuevo (1998)" if nuevo else "el ROY tiene que ser debutante")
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
    ar = [q for q in W.get("All-Rookie", []) if q in d and d[q]["deb"]] if not nuevo else []
    for q in W.get("All-Rookie", []):
        if q not in ar and not nuevo:
            cambios[s].append(("All-Rookie", q, None, "no era debutante"))
    club = Counter(d[q]["club"] for q in ar)
    if roy is not None and roy not in ar:
        if len(ar) >= 5:
            m = min([m for m in ar if club[d[roy]["club"]] < 2 or d[m]["club"] == d[roy]["club"]] or ar, key=lambda m: d[m]["S"])
            ar.remove(m)
            club[d[m]["club"]] -= 1
            cambios[s].append(("All-Rookie", m, roy, "entra el ROY"))
        elif not nuevo:
            cambios[s].append(("All-Rookie", None, roy, "entra el ROY"))
        ar.append(roy)
        club[d[roy]["club"]] += 1
    while len(ar) < 5:
        q = next((q for q in orden if d[q]["deb"] and q not in ar and elig(q, 0.25) and club[d[q]["club"]] < 2), None)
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
            if not cand:
                continue
            m = min(cand, key=lambda m: d[m]["S"])
            if d[c]["S"] >= d[m]["S"] + UMBRAL:
                mejora = (c, m)
                break
        if not mejora:
            break
        c, m = mejora
        ar.remove(m)
        ar.append(c)
        club[d[m]["club"]] -= 1
        club[d[c]["club"]] += 1
        cambios[s].append(("All-Rookie", m, c, f"supera por {d[c]['S'] - d[m]['S']:.1f} al más bajo (OVR {d[c]['ovr']} contra {d[m]['ovr']})"))
    for _ in range(50):
        club = Counter(d[q]["club"] for q in ar)
        par = None
        for c in debs:
            if c in ar or not elig(c, 1 / 3):
                continue
            # (si su club ya tiene 2, solo en lugar de uno de su club)
            m = [m for m in ar if m != roy and m in bajo.get(c, ()) and (club[d[c]["club"]] < 2 or d[m]["club"] == d[c]["club"])]
            if m:
                par = (c, min(m, key=lambda m: d[m]["S"]))
                break
        if not par:
            break
        c, m = par
        # (si el que queda arriba es el SUB y el del All-Rookie es mejor, el que
        # cambia es el SUB: Sivori 1954, no Beraza al All-Rookie)
        if W.get("SUB") == c and rot(d[m]) and d[m]["S"] > d[c]["S"]:
            cambiar("SUB", m, f"{nombre(P[m])} está en el All-Rookie, es de rotación y es mejor que {nombre(P[c])} (OVR {d[m]['ovr']} contra {d[c]['ovr']})")
            bajo, conj = grafo()
            continue
        ar.remove(m)
        ar.append(c)
        cambios[s].append(("All-Rookie", m, c, f"{nombre(P[c])} queda arriba de {nombre(P[m])} en el orden del año (por sus premios o su equipo ideal)"))
    W["All-Rookie"] = ar
    prev = {q: P[q] for q in d}

    def suba(q):
        # (contra la última temporada que jugó, como premios-lugares.ts:
        # Cárdenas 1964, que no jugó en 1963)
        r = {x["season"]: x["ovr"] for x in P[q].get("ratings", [])}
        prev = [y for y in r if y < s and q in T.get(y, {})]
        return d[q]["ovr"] - r[max(prev)] if prev else None
    mip = W.get("MIP")
    if nuevo or (mip is not None and (suba(mip) is None or suba(mip) <= 0)):
        cand = sorted((q for q in d if suba(q) is not None and suba(q) > 0 and elig(q, 1 / 3) and q != mvp), key=lambda q: (-suba(q), -d[q]["S"]))
        if cand:
            cambiar("MIP", cand[0], "nuevo (1998)" if nuevo else f"no subió su OVR ({suba(mip) if mip is not None else '—'})")
    # 1998: Guante, Golden Boot y Playmaker por el orden y los números
    if nuevo:
        W["Golden Glove"] = W.get("Golden Glove") or mejor(lambda x: x["pos"] == "C")
        # (goles y asistencias del año: Golden Boot y Playmaker los completa
        # premios-coherencia-1998.json más abajo, con los números de las tandas)
    # Dudas: ganadores con 6 o más de OVR debajo del mejor de su premio
    for k in ["BDO", "DPOY"] + POSICIONALES + ["ROY", "SUB"]:
        q = W.get(k)
        if q is None or nuevo or (k in POSICIONALES and not puestos(k, s)):
            continue
        cond = (lambda x: True) if k == "BDO" else (lambda x: x["pos"] in DEFENSIVOS) if k == "DPOY" else deb if k == "ROY" else rot if k == "SUB" else (lambda x, k=k: x["pos"] in puestos(k, s))
        top = mejor(cond, 1 / 3) if k in ("ROY", "SUB") else mejor(cond)
        if top is not None and d[top]["ovr"] - d[q]["ovr"] >= 6:
            dudas[s].append(f"{nombre_premio.get(k, k)}: {info(q, s)}; el de más OVR del premio es {info(top, s)}")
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
R += ["## Dudas (no cambian nada)", "", "Ganadores con 6 o más de OVR debajo del mejor de su premio (el usuario los eligió; las votaciones los ponen primeros igual):", ""]
for s in sorted(dudas):
    for x in dudas[s]:
        R.append(f"- {s} {x}")
Path(INFORME).write_text("\n".join(R) + "\n")
print(f"{sum(len(v) for v in cambios.values())} cambios en {sum(1 for v in cambios.values() if v)} temporadas; {sum(len(v) for v in dudas.values())} dudas; {sum(len(v) for v in lista.values())} líneas en la lista")
print(dict(resumen))
