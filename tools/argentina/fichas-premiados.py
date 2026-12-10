# Datos que faltan en la ficha de los premiados de 1931-1989 (10/12/2026; el
# usuario: "Te pedí que me avises siempre si falta cargarles datos a los
# jugadores"). Correrlo con cada lista y cada versión, y avisarle. Uso:
#
#   python3 tools/argentina/fichas-premiados.py ARCHIVO.json SALIDA.md
#
# Falta = el juego no tiene el dato (dorsal en ningún lado, foto,
# personalidad) o queda el que estimó Claude sin anotar (nacimiento; altura y
# peso, solo si no anotó ninguno de los dos, como pidió el usuario; muerte
# vacía de un nacido antes de 1940). Los rasgos no son obligatorios pero se
# avisan (el usuario: "de no tenerlos, también avisa"). Las leyendas de la
# base cuentan con sus datos de 2023.
import collections
import glob
import json
import sys

ARCHIVO, SALIDA = sys.argv[1:3]
# Los premios ya trabajados con el usuario (10/12: "Estoy hablando de los
# premios que ya trabajamos en la sesión: BDO, FMVP, DPOY, etcétera"; los
# ROY, SUB, MIP, equipos ideales... "no tienen nada cargado. Es lógico").
# Con --todos, todos los premios.
TODOS = "--todos" in sys.argv
TRABAJADOS = {"Ballon d'Or", "Finals MVP", "Defender of the Year", "Golden Boot", "Playmaker of the Year", "Golden Glove"}
B = json.load(open(ARCHIVO))
dj = json.load(open("data/argentina/historicos/desde-juego.json"))["jugadores"]
ras = json.load(open("data/argentina/historicos/rasgos.json"))["jugadores"]
ley = {x["pid"]: x for x in json.load(open("data/argentina/leyendas.json"))["jugadores"]}
abbr = {t["tid"]: t["abbrev"] for t in B["teams"]}
NO = {"All-Star", "Won Championship", "Inducted into the Hall of Fame"}
CORTO = {"Ballon d'Or": "BDO", "Defender of the Year": "DPOY", "Finals MVP": "FMVP", "Golden Boot": "Golden Boot",
         "Playmaker of the Year": "Playmaker", "Golden Glove": "Guante", "Breakthrough of the Year": "ROY",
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
for p in B["players"]:
    aw = [a for a in p.get("awards", []) if a["season"] <= 1989 and (a.get("type") or a.get("name")) not in NO
          and (TODOS or (a.get("type") or a.get("name")) in TRABAJADOS)]
    if p["tid"] != -3 or not aw:
        continue
    e = tanda_de(p)
    o, _ = ficha(p, e)
    esLey = p["pid"] in ley
    n = nombre(p)
    falta = []
    if not p.get("jerseyNumber") and not any(s.get("jerseyNumber") for s in p.get("stats", [])):
        falta.append("dorsal")
    elif any(not s.get("jerseyNumber") for s in p.get("stats", [])):
        falta.append("dorsal en alguna temporada")
    if not p.get("imgURL"):
        falta.append("foto")
    if not p.get("moodTraits"):
        falta.append("personalidad")
    if not esLey and not ("nacimiento" in o or "nacimientoConfirmado" in o):
        falta.append("nacimiento (estimado)")
    if not esLey and "altura" not in o and "peso" not in o:
        falta.append("altura y peso (estimados)")
    if p.get("diedYear") is None and p["born"]["year"] < 1940 and "muerte" not in o and not o.get("muerteSorteo"):
        falta.append("muerte (vacía, nacido antes de 1940)")
    tiene_rasgos = bool((ley[p["pid"]].get("rasgos") if esLey else None) or ras.get(n) or (e and ras.get(f"{n} ({e['nacimiento']})")))
    if not tiene_rasgos:
        falta.append("rasgos")
    premios = collections.defaultdict(list)
    for a in sorted(aw, key=lambda a: a["season"]):
        tipo = a.get("type") or a.get("name")
        premios[CORTO.get(tipo, a.get("shortName") or tipo)].append(str(a["season"]))
    filas.append(dict(n=n, nac=p["born"]["year"], falta=falta, primero=min(a["season"] for a in aw),
                      premios="; ".join(f"{k} {', '.join(v)}" for k, v in premios.items())))

cuenta = collections.Counter(f for x in filas for f in x["falta"])
L = [f"# Datos que faltan en las fichas de los premiados de 1931-1989 ({ARCHIVO.split('/')[-1]})", ""]
L.append(f"{len(filas)} retirados con algún premio de 1931-1989 " + ("(todos los premios, sin contar Estrellas, títulos ni Salón de la Fama). " if TODOS else "(BDO, FMVP, DPOY, Golden Boot, Playmaker y Guante de Oro, los ya trabajados; con --todos, todos). ") +
         "Falta = el juego no tiene el dato, o queda el que estimó Claude sin que lo anotes. Las leyendas de la base cuentan con sus datos de 2023.")
L += ["", "| Dato | Premiados sin él |", "|---|---|"]
for k in ["dorsal", "dorsal en alguna temporada", "foto", "personalidad", "nacimiento (estimado)", "altura y peso (estimados)", "muerte (vacía, nacido antes de 1940)", "rasgos"]:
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
