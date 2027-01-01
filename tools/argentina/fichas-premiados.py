# Datos que faltan en la ficha de los premiados de 1931 a 2026 (10/12/2026; hasta
# el 19/12/2026, 1931-1989: desde entonces, todos los años con premios a mano; el
# usuario: "Te pedí que me avises siempre si falta cargarles datos a los
# jugadores"). Correrlo con cada lista y cada versión, y avisarle. Uso:
#
#   python3 tools/argentina/fichas-premiados.py ARCHIVO.json SALIDA.md
#   python3 tools/argentina/fichas-premiados.py ARCHIVO.json SALIDA.md --puesto
#   python3 tools/argentina/fichas-premiados.py ARCHIVO.json SALIDA.md --equipos
#   python3 tools/argentina/fichas-premiados.py ARCHIVO.json SALIDA.md --todos --por-premio
#
# Con --puesto, los premios por puesto (STR, WNG, N10, MID, FB, CB), con los
# que les falta foto o dorsal agrupados por premio (el usuario, 10/12: "Dame
# la lista de los jugadores ganadores de todos los premios de posición que
# faltan cargar"). Con --equipos, lo mismo con los equipos ideales (TOTS-A,
# TOTS-M y TOTS-D; el usuario, 11/12: "Dame la lista de los ... faltantes de
# TOTS-A y los 88 faltantes de TOTS-M y TOTS-D").
#
# Obligatorios, solo foto y dorsal (el usuario, 10/12: "Sobre la altura,
# nacimiento, peso, etcétera: vamos a dejar de contarlo como algo
# 'obligatorio' para remarcar... Los que a partir de ahora son obligatorios
# al 100% son foto y dorsal"). El dorsal, también en cada temporada (el juego
# lo toma de ahí).
import collections
import glob
import json
import re
import sys
from pathlib import Path

ULTIMA = json.load(open(Path(__file__).resolve().parents[2] / "data/argentina/historicos/ultima-temporada.json"))["ultima"]
HASTA = 2026  # (desde el 29/12/2026; desde el 19/12/2026, 2025; antes, 1989) los premios a mano llegan hasta 2026
ARCHIVO, SALIDA = sys.argv[1:3]
# Los premios ya trabajados con el usuario (10/12: "Estoy hablando de los
# premios que ya trabajamos en la sesión: BDO, FMVP, DPOY, etcétera"; los
# ROY, SUB, MIP, equipos ideales... "no tienen nada cargado. Es lógico").
# Con --todos, todos los premios.
TODOS = "--todos" in sys.argv
TRABAJADOS = {"Ballon d'Or", "Finals MVP", "Defender of the Year", "Golden Boot", "Playmaker of the Year", "Golden Glove"}
# (30/12/2026) también el ZPOY de cada zona, desde que se calculó para la
# historia (1967-1998 y 2026; el usuario: "Tenemos que calcular el ZPOY
# histórico tanto para Metropolitano como para Federal")
TRABAJADOS |= {"Player of the Year"}
PUESTO = "--puesto" in sys.argv
DE_PUESTO = [("STR", "Striker of the Year", "mejor delantero centro"), ("WNG", "Winger of the Year", "mejor extremo"),
             ("N10", "Number 10 of the Year", "mejor enganche"), ("MID", "Midfielder of the Year", "mejor volante"),
             ("FB", "Full-Back of the Year", "mejor lateral"), ("CB", "Center-Back of the Year", "mejor central")]
EQUIPOS = "--equipos" in sys.argv
DE_EQUIPO = [("TOTS-A", "All-Attack", "equipo ideal, ataque"), ("TOTS-M", "All-Midfield", "equipo ideal, mediocampo"),
             ("TOTS-D", "All-Defense", "equipo ideal, defensa")]
# Con --individuales (19/12/2026; el usuario: "devolveme una lista con todas las
# fichas de los ganadores de premios individuales mayores (MVP, DPOY, etc.) y
# menores (SUB, MIP, etc.) –no All-League– sin foto ni dorsal"), todos los
# premios individuales de la gala: los seis de siempre, ROY, SUB, MIP y los de
# puesto (sin equipos ideales, All-Rookie, Estrellas, títulos ni los de líder)
INDIVIDUALES = "--individuales" in sys.argv
MENORES = {"Breakthrough of the Year", "Super Sub of the Year", "Most Improved Player"}
if INDIVIDUALES:
    TRABAJADOS = TRABAJADOS | MENORES | {t for _, t, _ in DE_PUESTO}
if PUESTO:
    TRABAJADOS = {t for _, t, _ in DE_PUESTO}
if EQUIPOS:
    TRABAJADOS = {t for _, t, _ in DE_EQUIPO}
B = json.load(open(ARCHIVO))
dj = json.load(open("data/argentina/historicos/desde-juego.json"))["jugadores"]
ras = json.load(open("data/argentina/historicos/rasgos.json"))["jugadores"]
ley = {x["pid"]: x for x in json.load(open("data/argentina/leyendas.json"))["jugadores"]}
abbr = {t["tid"]: t["abbrev"] for t in B["teams"]}
NO = {"All-Star", "Won Championship", "Inducted into the Hall of Fame"}
CORTO = {"Ballon d'Or": "MVP", "Defender of the Year": "DPOY", "Finals MVP": "FMVP", "Golden Boot": "Golden Boot",
         "Playmaker of the Year": "PMK", "Golden Glove": "Guante", "Breakthrough of the Year": "ROY",
         "Super Sub of the Year": "SUB", "Most Improved Player": "MIP"}

tandas = collections.defaultdict(list)
for f in sorted(glob.glob("data/argentina/historicos/tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        tandas[f"{e['nombre']} {e['apellido']}".strip()].append(e)


def nombre(p):
    return f"{p['firstName']} {p['lastName']}".strip()


def tanda_de(p):
    es = tandas.get(nombre(p), [])
    for e in es:
        cl = {(c["temporada"], c["club"]) for c in e["carrera"]}
        if any((x["season"], abbr.get(x["tid"])) in cl for x in p.get("stats", []) if not x.get("playoffs")):
            return e
    return es[0] if len(es) == 1 else None


def ficha(p, e):
    for k in ([f"{nombre(p)} ({e['nacimiento']})"] if e else []) + [nombre(p)]:
        if k in dj:
            return dj[k], k
    return {}, None


filas = []
sin_numero = []
for p in B["players"]:
    # (desde el 12/12/2026, sin los lugares 2 a 5 de las votaciones: premios-lugares.ts)
    aw = [a for a in p.get("awards", []) if a["season"] <= HASTA and (a.get("type") or a.get("name")) not in NO
          and (a.get("numTeams") is not None or (a.get("rank") or 1) == 1)
          and (TODOS or (a.get("type") or a.get("name")) in TRABAJADOS)]
    # (desde el 29/12/2026, también los de hoy: los premiados de 2026)
    if p["tid"] == -2 or not aw:
        continue
    e = tanda_de(p)
    o, _ = ficha(p, e)
    esLey = p["pid"] in ley
    n = nombre(p)
    falta = []
    if not p.get("jerseyNumber") and not any(s.get("jerseyNumber") for s in p.get("stats", [])):
        # (desde el 01/01/2027, el retirado que solo jugó temporadas históricas y
        # quedó sin número va aparte: no es un dato para cargar, lo deciden las
        # reglas de dorsales-historicos.ts, un número por jugador en cada club)
        if p["tid"] == -3 and all(s.get("season", 9999) <= ULTIMA for s in p.get("stats", [])):
            sin_numero.append(n)
        else:
            falta.append("dorsal")
    # (desde el 21/12/2026 (5), las temporadas de 1931-1997 sin dorsal son a
    # propósito: el usuario, "#1 al #11 únicamente para los once jugadores con
    # más partidos... los demás sin dorsal"; las decide dorsales-historicos.ts;
    # desde el 25/12/2026, también 1998, y desde el 31/12/2026, 1999, de El Gráfico)
    elif any(not s.get("jerseyNumber") and s.get("season", 9999) > ULTIMA for s in p.get("stats", [])):
        falta.append("dorsal en alguna temporada")
    if not p.get("imgURL"):
        falta.append("foto")
    premios = collections.defaultdict(list)
    for a in sorted(aw, key=lambda a: a["season"]):
        tipo = a.get("type") or a.get("name")
        premios[CORTO.get(tipo, a.get("shortName") or tipo)].append(str(a["season"]))
    clubes = {}
    for a in aw:
        cl = [abbr.get(x["tid"], "?") for x in p.get("stats", []) if x["season"] == a["season"] and not x.get("playoffs") and x.get("gp", 0) > 0]
        clubes[a["season"]] = "/".join(dict.fromkeys(cl)) or "?"
    filas.append(dict(n=n, nac=p["born"]["year"], falta=falta, primero=min(a["season"] for a in aw),
                      premios="; ".join(f"{k} {', '.join(v)}" for k, v in premios.items()),
                      porTipo={(a.get("type") or a.get("name")): sorted(b["season"] for b in aw if (b.get("type") or b.get("name")) == (a.get("type") or a.get("name"))) for a in aw},
                      clubes=clubes))

cuenta = collections.Counter(f for x in filas for f in x["falta"])
if PUESTO or EQUIPOS:
    GRUPO = DE_PUESTO if PUESTO else DE_EQUIPO
    faltan = [x for x in filas if x["falta"]]
    if PUESTO:
        L = [f"# Premios por puesto de 1931-{HASTA}: ganadores sin foto o sin dorsal ({ARCHIVO.split('/')[-1]})", "",
             f"{len(filas)} retirados ganaron algún premio por puesto (STR, WNG, N10, MID, FB o CB); a {len(faltan)} les falta algo. "
             "Obligatorios: foto y dorsal (también en cada temporada). Cada jugador va en cada premio que ganó; "
             "\"también\" dice sus otros premios por puesto. El Guante de Oro (arqueros) va en la lista principal (sin --puesto).", ""]
    else:
        L = [f"# Equipos ideales de 1931-{HASTA}: jugadores sin foto o sin dorsal ({ARCHIVO.split('/')[-1]})", "",
             f"{len(filas)} retirados estuvieron en algún equipo ideal (TOTS-A, TOTS-M o TOTS-D); a {len(faltan)} les falta algo. "
             "Obligatorios: foto y dorsal (también en cada temporada). Cada jugador va en cada equipo ideal en el que estuvo; "
             "\"también\" dice los otros.", ""]
    for corto, tipo, que in GRUPO:
        xs = sorted((x for x in faltan if tipo in x["porTipo"]), key=lambda x: (x["porTipo"][tipo][0], x["n"]))
        tot = sum(1 for x in filas if tipo in x["porTipo"])
        L += [f"## {corto} ({que}): {len(xs)} de {tot}", ""]
        for x in xs:
            anios = ", ".join(f"{a} {x['clubes'][a]}" for a in x["porTipo"][tipo])
            otros = [f"{c} {', '.join(map(str, x['porTipo'][t]))}" for c, t, _ in GRUPO if t != tipo and t in x["porTipo"]]
            L.append(f"- {x['n']} ({x['nac']}): {anios}. Falta: {' y '.join(x['falta'])}." + (f" También: {'; '.join(otros)}." if otros else ""))
        L.append("")
    open(SALIDA, "w").write("\n".join(L))
    print(f"{len(filas)} premiados ({'por puesto' if PUESTO else 'en equipos ideales'}); les falta algo a {len(faltan)}: " + ", ".join(f"{k} {v}" for k, v in cuenta.most_common()))
    sys.exit()
# Con --por-premio (26/12/2026; el usuario: "separar por premios, no por año;
# porque los All-Rookie son demasiados y contaminan la lista"), una sección por
# premio, de los mayores a los menores, con el All-Rookie al final; cada
# jugador va en cada premio que ganó
PUESTO_TXT = {"C": "arquero", "FC": "central", "PF": "central", "GF": "lateral", "G": "volante central", "SG": "mediocampista", "PG": "enganche", "SF": "extremo", "F": "delantero"}
POR_PREMIO = "--por-premio" in sys.argv
ORDEN_PREMIOS = [("Ballon d'Or", "MVP"), ("Player of the Year", "ZPOY"), ("Finals MVP", "FMVP"), ("Defender of the Year", "DPOY"), ("Golden Glove", "Guante de Oro"),
                 ("Golden Boot", "Golden Boot"), ("Playmaker of the Year", "PMK"), ("Striker of the Year", "STR"),
                 ("Winger of the Year", "WNG"), ("Number 10 of the Year", "N10"), ("Midfielder of the Year", "MID"),
                 ("Full-Back of the Year", "FB"), ("Center-Back of the Year", "CB"), ("Breakthrough of the Year", "ROY"),
                 ("Super Sub of the Year", "SUB"), ("Most Improved Player", "MIP"), ("All-Defense", "TOTS-D"),
                 ("All-Midfield", "TOTS-M"), ("All-Attack", "TOTS-A"), ("League Rebounding Leader", "Líder de rebotes"),
                 ("League Steals Leader", "Líder de quites"), ("League Blocks Leader", "Líder de tapones"), ("All-Rookie", "TOTS-R")]
if POR_PREMIO:
    tipos = [t for t, _ in ORDEN_PREMIOS] + sorted({t for x in filas for t in x["porTipo"]} - {t for t, _ in ORDEN_PREMIOS})
    rot = dict(ORDEN_PREMIOS)
    faltan = [x for x in filas if x["falta"]]
    solo_ar = [x for x in faltan if set(x["porTipo"]) == {"All-Rookie"}]
    L = [f"# Datos que faltan en las fichas de los premiados de 1931-{HASTA}, por premio ({ARCHIVO.split('/')[-1]})", "",
         f"{len(filas)} jugadores con algún premio de 1931-{HASTA} (los retirados y, desde 2026, los de hoy) (todos los premios, sin contar Estrellas, títulos ni Salón de la Fama); "
         f"a {len(faltan)} les falta algo (foto {cuenta.get('foto', 0)}, dorsal {cuenta.get('dorsal', 0)}). Obligatorios: foto y dorsal "
         f"(también en cada temporada). Cada jugador va en cada premio que ganó, de los mayores a los menores; el TOTS-R, al final "
         f"({len(solo_ar)} de los {len(faltan)} solo tienen el TOTS-R).", "",
         *([f"Sin número por las reglas de los dorsales (uno por jugador en cada club y temporada), sin nada que cargar: {', '.join(sin_numero)}.", ""] if sin_numero else []),
         "| Premio | Les falta algo | Ganadores |", "|---|---|---|"]
    for t in tipos:
        tot = sum(1 for x in filas if t in x["porTipo"])
        if tot:
            L.append(f"| {rot.get(t, t)} | {sum(1 for x in faltan if t in x['porTipo'])} | {tot} |")
    L.append("")
    # (01/01/2027; el usuario: "Pasame la lista de los premiados sin ficha y las
    # cargo ahora") primero, la lista corrida: cada jugador una sola vez, sin
    # los que solo tienen el TOTS-R, por el año de su primer premio
    corrida = sorted((x for x in faltan if set(x["porTipo"]) != {"All-Rookie"}), key=lambda x: (x["primero"], x["n"]))
    L += [f"## Para cargar: los {len(corrida)}, cada uno una sola vez (sin los que solo tienen el TOTS-R)", ""]
    for x in corrida:
        pr = []
        for t in tipos:
            if t in x["porTipo"]:
                pr.append(f"{rot.get(t, t)} " + ", ".join(f"{a} {x['clubes'][a]}" for a in x["porTipo"][t]))
        L.append(f"- {x['n']} ({x['nac']}): {'; '.join(pr)}. Falta: {' y '.join(x['falta'])}.")
    L.append("")
    # (01/01/2027; el usuario: "¿Se pueden agregar los 36 jugadores sin nombre de
    # pila a la ficha de premiados? Para hacer todo más rápido y junto") los de la
    # última temporada con un solo nombre o una inicial
    sinNombre = []
    for p in B["players"]:
        tt = [s for s in p.get("stats", []) if not s.get("playoffs")]
        if p["tid"] == -3 and tt and max(s["season"] for s in tt) == ULTIMA and (not p["firstName"] or not p["lastName"] or re.fullmatch(r"\w{1,2}\.", p["firstName"])):
            u = [s for s in tt if s["season"] == ULTIMA]
            sinNombre.append((abbr.get(u[-1]["tid"], "?"), nombre(p), p["ratings"][-1].get("pos") or "?", sum(s["gp"] for s in u)))
    sinNombre.sort()
    if sinNombre:
        L += [f"## Para cargar: los {len(sinNombre)} de la temporada {ULTIMA} sin nombre de pila", ""]
        L += [f"- {n} ({c}): {PUESTO_TXT.get(pos, pos)}, {pj} {'partido' if pj == 1 else 'partidos'}. Falta: nombre de pila." for c, n, pos, pj in sinNombre]
        L.append("")
    for t in tipos:
        xs = sorted((x for x in faltan if t in x["porTipo"]), key=lambda x: (x["porTipo"][t][0], x["n"]))
        tot = sum(1 for x in filas if t in x["porTipo"])
        if not tot:
            continue
        L += [f"## {rot.get(t, t)}: a {len(xs)} de {tot} les falta algo", ""]
        for x in xs:
            anios = ", ".join(f"{a} {x['clubes'][a]}" for a in x["porTipo"][t])
            L.append(f"- {x['n']} ({x['nac']}): {anios}. Falta: {' y '.join(x['falta'])}.")
        if not xs:
            L.append("Todos con la ficha completa.")
        L.append("")
    open(SALIDA, "w").write("\n".join(L))
    print(f"{len(filas)} premiados; les falta algo a {len(faltan)} (solo TOTS-R: {len(solo_ar)}): " + ", ".join(f"{k} {v}" for k, v in cuenta.most_common()))
    sys.exit()
L = [f"# Datos que faltan en las fichas de los premiados de 1931-{HASTA} ({ARCHIVO.split('/')[-1]})", ""]
L.append(f"{len(filas)} jugadores con algún premio de 1931-{HASTA} (los retirados y, desde 2026, los de hoy) " + ("(todos los premios, sin contar Estrellas, títulos ni Salón de la Fama). " if TODOS else "(los individuales: MVP, FMVP, DPOY, Golden Boot, PMK, Guante de Oro, ROY, SUB, MIP y los de puesto, STR, WNG, N10, MID, FB y CB; sin equipos ideales ni All-Rookie). " if INDIVIDUALES else "(BDO, ZPOY, FMVP, DPOY, Golden Boot, Playmaker y Guante de Oro, los ya trabajados; con --todos, todos). ") +
         "Obligatorios: foto y dorsal (también en cada temporada).")
L += ["", "| Dato | Premiados sin él |", "|---|---|"]
for k in ["dorsal", "dorsal en alguna temporada", "foto"]:
    L.append(f"| {k} | {cuenta.get(k, 0)} |")
L += ["", "## Jugador por jugador (por el año de su primer premio)", ""]
completos = 0
for x in sorted(filas, key=lambda x: (x["primero"], x["n"])):
    if not x["falta"]:
        completos += 1
        continue
    L.append(f"- {x['n']} ({x['nac']}): {', '.join(x['falta'])}. Premios: {x['premios']}")
L += ["", f"Con la ficha completa: {completos}."]
open(SALIDA, "w").write("\n".join(L) + "\n")
print(f"{len(filas)} premiados; faltan: " + ", ".join(f"{k} {v}" for k, v in cuenta.most_common()) + f"; completos {completos}")
