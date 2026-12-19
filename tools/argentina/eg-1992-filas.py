# Temporada 1991-92 de El Gráfico como un anuario más (el usuario, 19/12/2026:
# "Arrancá la cruza con los históricos y aplicá los OVR 1990-1997 con los
# puntajes de El Gráfico").
#
# Uso: python3 -I tools/argentina/eg-1992-filas.py LEIDO.json [SALIDA.json] [INFORME.md]
#   LEIDO.json: lo que escribe eg-1992.py --json (las 380 fichas de partido).
#   SALIDA.json: por defecto data/argentina/historicos/eg-1992-filas.json, que
#   lee anuario_eg.py (las filas de 1992, como las de las fichas de los otros
#   anuarios).
#   INFORME.md: por defecto data/argentina/tablas-historicas/fuente/1991-92/cruza.md
#
# Una fila por jugador y club, con lo mismo que una ficha del anuario: partidos,
# titular y entró (acá, los reales), goles, promedio de El Gráfico y partidos
# calificados (los puntajes de cada partido). Quién es cada uno:
# 1. el histórico que da eg-1992.py (el de su club en 1990-1993, el que jugó en
#    otro club cerca de esos años o una grafía), con el nombre de El Gráfico que
#    ya tiene (historicos/eg-enlaces.json) o, si no tiene, el de su tanda;
# 2. si no, el "Nombre por nombre" de su club (planteles-clausura-1992.json):
#    nombre completo y nacimiento; con ellos, el de El Gráfico o el de las
#    tandas que coincida en nombre y nacimiento; si no, un jugador nuevo, con ese
#    nombre y nacimiento;
# 3. si no está en el plantel del Clausura (se fue después del Apertura): el de
#    los anuarios de El Gráfico o de las tandas con el mismo apellido que jugó
#    en ese club en 1990, 1991 o 1993; si no, A_MANO; si no, un jugador nuevo
#    con el nombre de la revista.
# OJO (19/12/2026): eg-1992.py y este script tienen que correr con las tandas y
# eg-enlaces.json de antes de la cruza (commit e28591eb), no con las de ahora
# (que ya traen 1992 y los 76 nuevos de la tanda 6): con las de ahora cambia
# a quién se lleva cada nombre. Para rehacerlo: copiar esas tandas y ese
# eg-enlaces.json, correr los dos y volver a poner los de ahora (así se
# agregaron los puestos el 19/12: las 603 filas dieron iguales).
#
# Desde el 19/12/2026 cada fila lleva también "puestos" y "puestosEntro": el
# lugar en la formación de la revista (eg-1992.py, puestos_formacion; el
# suplente, el del que salió), que historicos-ovr-temporada.py usa para el
# puesto de 1990-1997.
# Las grafías del mismo jugador en la revista (Zermatten y Zermattén) quedan
# juntas porque llegan al mismo nombre. Un partido suspendido y continuado
# (Quilmes - Ferro) cuenta una vez.
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anuario_eg  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
LEIDO = sys.argv[1]
SALIDA = sys.argv[2] if len(sys.argv) > 2 else str(DATOS / "historicos/eg-1992-filas.json")
INFORME = sys.argv[3] if len(sys.argv) > 3 else str(DATOS / "tablas-historicas/fuente/1991-92/cruza.md")
PLANILLA = DATOS / "tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx"
LINEA_PL = {"Arqueros": "ARQ", "Defensores": "DEF", "Volantes": "MED", "Delanteros": "ATA"}
LINEA_N = {0: "ARQ", 1: "DEF", 2: "MED", 3: "ATA", 4: "ATA"}

# (club, nombre en la revista o clave de eg-1992.py) → nombre de El Gráfico,
# clave de las tandas ("APELLIDO, Nombres (nacimiento)") o nombre de otro
# nuevo, para los que las reglas no resuelven; con el porqué. Control: los
# partidos del Apertura que da el plantel del Clausura ("apertura91").
A_MANO = {
    ("FCO", "Alegre"): ("ALEGRE, Fabián Leonardo", "el plantel da 1956; El Gráfico, 1966 (Ferro 1990-91)"),
    ("FCO", "Fabián Leonardo Alegre"): ("ALEGRE, Fabián Leonardo", "el plantel da 1956; El Gráfico, 1966 (Ferro 1990-91)"),
    ("ARG", "Sánchez"): ("SANCHEZ, Enrique Omar (1961)", "mismo nombre que el histórico; el plantel da 1963"),
    ("RAC", "Núñez"): ("NUÑEZ, Daniel Omar (1967)", "mismo nombre que el histórico (UNI 1987); el plantel da 1964"),
    ("VEL", "Carlos Eduardo Vázquez"): ("VASQUEZ, Carlos Eduardo (1967)", "mismo nombre y nacimiento (Vásquez/Vázquez)"),
    ("QUI", "Avalos Acosta"): ("AVALOS, Víctor Hugo", "Víctor Hugo Avalos Acosta, del plantel"),
    ("QUI", "Víctor Hugo Avalos Acosta"): ("AVALOS, Víctor Hugo", "Víctor Hugo Avalos Acosta, del plantel"),
    ("BEL", "Marcelo Hugo Avalos"): ("AVALOS, Marcelo Gustavo", "el único Marcelo Avalos del plantel"),
    ("BEL", "Armando Roberto Gómez"): ("GOMEZ, Oscar Armando", "el plantel le da 7 partidos en el Apertura: 1 + 5 + 1 con las otras grafías"),
    ("BEL", "GOMEZ, Roberto Mario Carlos (1959)"): ("GOMEZ, Oscar Armando", "el plantel le da 7 partidos en el Apertura: 1 + 5 + 1 con las otras grafías"),
    ("IND", "Diego Aguirre"): ("AGUIRRE, Diego Vicente", "el mismo, con y sin segundo nombre"),
    ("IND", "Diego Vicente Aguirre"): ("AGUIRRE, Diego Vicente", "el mismo, con y sin segundo nombre"),
    ("EST", "Sergio Oscar Almirón"): ("ALMIRON, Sergio Omar (1957)", "el Almirón de Estudiantes en 1991-92 (Omar/Oscar)"),
    ("EST", "Pesoa"): ("PEZOA", "Pesoa/Pezoa"),
    ("NOB", "Juan César Gabrich"): ("GABRICH, Iván César", "el único Gabrich de Newell's"),
    ("QUI", "Cristian Alejandro Montenegro"): ("MONTENEGRO, Cristian Ernesto", "el único Cristian Montenegro del plantel"),
    ("TAL", "Joaquín González"): ("GONZÁLEZ, Joaquín Andrés", "el mismo, con y sin segundo nombre"),
    ("QUI", "Decout"): ("DECOUD, Darío Norberto (1968)", "Decout/Decoud, de Quilmes en el Apertura"),
    ("ROS", "Santoro"): ("SANTORO, Ariel Francisco", "el Santoro de Central en 1990-91 y 1991-92 (Claudio Vicente, solo 1989-90)"),
    ("GIM", "MIRANDA, Héctor Daniel (1966)"): ("MIRANDA, Gerardo William", "«Miranda» solo en Gimnasia es Gerardo William: el plantel le da los 19 del Apertura (Héctor Daniel jugó en Ferro y Huracán)"),
    ("EST", "ALMIRON, Favio Alberto (1969)"): ("ALMIRON, Sergio Omar (1957)", "«Almirón» solo en Estudiantes es Sergio Omar: el plantel le da 6 en el Apertura (3 + 1 + 2)"),
    ("QUI", "BENITEZ, Marcelo Javier (1971)"): ("BENITEZ, Marcelo Alfredo", "«Marcelo Benítez» en Quilmes es Marcelo Alfredo: el plantel de Racing le da 2 a Marcelo Javier, los 2 de Racing"),
    ("UNI", "MAURI, Jorge Marcelo (1968)"): ("MAURI, Sergio Hugo", "«Mauri» en Unión: el plantel le da 2 a Sergio Hugo"),
    ("MAN", "Muller"): ("MULLER, Roberto Ulrico", "el Muller de Mandiyú (1993-94 y 1994-95)"),
}


def sin(x):
    return "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn").upper()


def toks(x):
    return [w for w in re.split(r"[\s.,'’]+", sin(x)) if w]


def anio(nac):
    m = re.search(r"(\d+)\s*$", nac or "")
    if not m:
        return None
    a = int(m.group(1))
    return a + (1900 if a > 20 else 2000) if a < 100 else a


def lugar(nac):
    return nac.rpartition(",")[0].strip() if nac and "," in nac else None


def ape_pila(n):
    a, _, p = n.partition(",")
    return toks(a), toks(p)


def coincide_pila(resto, pila):
    """Lo que la revista pone antes del apellido es compatible con los nombres
    de pila (vacío, iniciales o nombres, en orden)."""
    if not resto:
        return True
    if not pila:
        return False
    i = 0
    for w in resto:
        while i < len(pila) and not (pila[i] == w or len(w) == 1 and pila[i].startswith(w) or anuario_eg._parecido(pila[i], w)):
            i += 1
        if i == len(pila):
            return False
        i += 1
    return True


def es_de(revista, nombre, flojo=False):
    """El nombre de la revista ("Fabián Leonardo Alegre", "Alegre") puede ser
    el de un "APELLIDO, Nombres"."""
    t = toks(revista)
    ap, pila = ape_pila(nombre)
    if len(t) < len(ap):
        return False
    fin = t[len(t) - len(ap):]
    if fin != ap and not (flojo and anuario_eg._parecido(" ".join(fin), " ".join(ap))):
        return False
    return coincide_pila(t[: len(t) - len(ap)], pila)


leido = json.load(open(LEIDO))
# Históricos de las tandas por la clave de eg-1992.py
TANDA = {}
for f in sorted((DATOS / "historicos").glob("tanda-*.json")):
    k = int(f.stem.split("-")[1])
    for e in json.load(open(f))["jugadores"]:
        TANDA[f"{e['anuario']} ({e['nacimiento']})"] = dict(e, tanda=k)
ENL = json.load(open(DATOS / "historicos/eg-enlaces.json"))
EG_DE = defaultdict(list)
for n, x in ENL["enlaces"].items():
    EG_DE[(x["anuario"], x.get("homonimo"))].append(n)
filas_eg, personas_eg, _ = anuario_eg.leer(PLANILLA, con_1992=False)
EG_NAC = {n: p["nacimiento"] for n, p in personas_eg.items()}
EG_CLUBES = defaultdict(set)
for f in filas_eg:
    EG_CLUBES[f["jugador"]].add((f["temporada"], f["abrev"]))
PLANTEL = json.load(open(DATOS / "tablas-historicas/fuente/1991-92/planteles-clausura-1992.json"))["clubes"]
CLUB_NOMBRE = {"EST": "Estudiantes (LP)", "GIM": "Gimnasia y Esg. (LP)"}
for k, v in json.load(open(DATOS / "clubes-anuarios.json"))["clubes"].items():
    CLUB_NOMBRE.setdefault(v, k)


def nombre_eg(clave):
    """Nombre de El Gráfico del histórico de las tandas (o el de su tanda)."""
    e = TANDA[clave]
    if e["tanda"] == 6:
        return e["anuario"], "El Gráfico"
    ns = EG_DE.get((e["anuario"], e.get("homonimo")), [])
    if len(ns) > 1:
        ns = sorted(ns, key=lambda n: -sum(1 for s, _ in EG_CLUBES[n] if s in (1991, 1993)))
    if ns:
        return ns[0], "El Gráfico"
    return e["anuario"], "tandas"


def buscar_nombre(completo, nac):
    """El "APELLIDO, Nombres" del plantel en El Gráfico o en las tandas."""
    s = sin(completo)
    eg = [n for n in personas_eg if sin(n) == s and (nac is None or EG_NAC[n] is None or abs(EG_NAC[n] - nac) <= 1)]
    if len(eg) == 1:
        return eg[0], "El Gráfico (plantel)"
    td = [k for k, e in TANDA.items() if sin(e["anuario"]) == s and (nac is None or abs(e["nacimiento"] - nac) <= 1)]
    if len(td) == 1:
        n, como = nombre_eg(td[0])
        return n, f"{como} (plantel)"
    if not eg and not td:
        # nombres de pila en otro orden o incompletos, mismo nacimiento
        ap, pila = ape_pila(completo)
        eg = [n for n in personas_eg if ape_pila(n)[0] == ap and EG_NAC[n] and nac and abs(EG_NAC[n] - nac) <= 1
              and set(ape_pila(n)[1]) & set(pila)]
        if len(eg) == 1:
            return eg[0], "El Gráfico (plantel, otra grafía)"
    return None, None


res = {}  # (club, revista) → (nombre, como, extra)
avisos, dudas = [], []
for j in leido["jugadores"]:
    club, rev = j["club"], j["jugador"]
    pl = PLANTEL[club]["jugadores"]
    if (club, rev) in A_MANO:
        dest, porque = A_MANO[(club, rev)]
        extra = {}
        if dest in TANDA:
            dest, como = nombre_eg(dest)
            if como == "tandas":
                extra = {"nacimiento": TANDA[A_MANO[(club, rev)][0]]["nacimiento"]}
        res[(club, rev)] = (dest, "a mano: " + porque, extra)
        continue
    if rev in TANDA:
        n, como = nombre_eg(rev)
        e = TANDA[rev]
        # control con el plantel: el mismo apellido y un nacimiento lejano
        mismos = [x for x in pl if es_de(" ".join(ape_pila(e["anuario"])[0]), x["nombre"]) and coincide_pila(ape_pila(e["anuario"])[1][:1], ape_pila(x["nombre"])[1])]
        for x in mismos:
            a = anio(x["nacimiento"])
            if a and abs(a - e["nacimiento"]) > 2 and not e.get("nacimientoEstimado"):
                avisos.append(f"{club} {rev}: el plantel da {x['nombre']}, nacido en {a}; el histórico, en {e['nacimiento']}")
        res[(club, rev)] = (n, como, {"nacimiento": e["nacimiento"]} if como == "tandas" else {})
        continue
    # 2. el plantel del Clausura
    cands = [x for x in pl if es_de(rev, x["nombre"])] or [x for x in pl if es_de(rev, x["nombre"], flojo=True)]
    if len(cands) > 1:
        dudas.append(f"{club} «{rev}»: en el plantel puede ser {' o '.join(x['nombre'] for x in cands)}")
        cands = []
    if cands:
        x = cands[0]
        nac = anio(x["nacimiento"])
        n, como = buscar_nombre(x["nombre"], nac)
        if n:
            res[(club, rev)] = (n, como, {"nacimiento": nac} if como.startswith("tandas") else {})
        else:
            res[(club, rev)] = (x["nombre"], "nuevo (plantel)", {"nacimiento": nac, "lugar": lugar(x["nacimiento"]), "procedencia": x.get("procedencia"), "lineaPlantel": LINEA_PL.get(x["linea"])})
        continue
    # 3. los de El Gráfico o de las tandas de ese club en 1990, 1991 o 1993
    eg = [n for n in personas_eg if (any((s, club) in EG_CLUBES[n] for s in (1990, 1991, 1993))) and es_de(rev, n, flojo=True)]
    if len(eg) == 1:
        res[(club, rev)] = (eg[0], "El Gráfico (club 1990-1993)", {})
        continue
    td = [k for k, e in TANDA.items() if any(c["club"] == club and 1985 <= c["temporada"] <= 1993 for c in e.get("carrera", [])) and es_de(rev, e["anuario"], flojo=True)]
    if len(eg) + len(td) > 1 or len(td) > 1:
        dudas.append(f"{club} «{rev}»: puede ser {' o '.join(eg + td)}")
    elif len(td) == 1:
        n, como = nombre_eg(td[0])
        res[(club, rev)] = (n, como + " (club 1985-1993)", {"nacimiento": TANDA[td[0]]["nacimiento"]} if como == "tandas" else {})
        continue
    t = toks(rev)
    nombre = rev.split()[-1] if len(t) == 1 else None
    # nombre de la revista como "Apellido, Nombres" (el apellido, la última
    # palabra; los de dos apellidos conocidos, a mano)
    partes = rev.split()
    nombre = f"{partes[-1].upper()}, {' '.join(partes[:-1])}".rstrip(", ") if len(partes) > 1 else partes[0].upper()
    res[(club, rev)] = (nombre, "nuevo (solo la revista)", {"nacimiento": None})

# Las filas
filas = defaultdict(lambda: {"pj": 0, "titular": 0, "entro": 0, "goles": 0, "minutos": 0, "puntos": 0, "calif": 0, "lineas": Counter(), "puestos": Counter(), "puestosEntro": Counter(), "revista": set(), "como": set(), "extra": {}, "apertura": 0, "clausura": 0})
for j in leido["jugadores"]:
    club, rev = j["club"], j["jugador"]
    n, como, extra = res[(club, rev)]
    f = filas[(n, club)]
    f["revista"].add(rev)
    f["como"].add(como)
    f["extra"].update({k: v for k, v in extra.items() if v is not None})
    vistos = set()
    for p in j["partidos"]:
        clave = (p["torneo"], p["fecha"], p["rival"])
        f["minutos"] += p["minutos"]
        f["goles"] += p["goles"]
        if p["puntaje"] is not None:
            f["puntos"] += p["puntaje"]
            f["calif"] += 1
        f["lineas"][LINEA_N.get(p["linea"], "MED")] += 1
        if clave in vistos or p.get("continuacion") and any(q["torneo"] == p["torneo"] and q["fecha"] == p["fecha"] and q["rival"] == p["rival"] and not q.get("continuacion") for q in j["partidos"]):
            continue
        vistos.add(clave)
        f["pj"] += 1
        f["titular" if p["titular"] else "entro"] += 1
        if p.get("puesto"):  # el lugar en la formación (eg-1992.py; el suplente, el del que salió)
            f["puestos" if p["titular"] else "puestosEntro"][p["puesto"]] += 1
        f["apertura" if p["torneo"].startswith("Apertura") else "clausura"] += 1

# El mismo jugador en dos filas del mismo club (dos grafías que llegan a nombres
# distintos): aviso
por_ape = defaultdict(list)
for (n, club) in filas:
    por_ape[(club, ape_pila(n)[0][-1] if ape_pila(n)[0] else n)].append(n)
for (club, ap), ns in por_ape.items():
    if len(ns) > 1:
        dudas.append(f"{club}: {len(ns)} jugadores con apellido {ap}: {' / '.join(sorted(ns))} (¿el mismo?)")

salida = []
for (n, club), f in sorted(filas.items()):
    linea = f["extra"].get("lineaPlantel") or f["lineas"].most_common(1)[0][0]
    fila = {"club": CLUB_NOMBRE[club], "abrev": club, "jugador": n, "linea": linea, "pj": f["pj"], "titular": f["titular"], "entro": f["entro"],
            "goles": f["goles"], "minutos": f["minutos"], "apertura": f["apertura"], "clausura": f["clausura"], "revista": sorted(f["revista"]), "como": sorted(f["como"])}
    for k in ("puestos", "puestosEntro"):
        if f[k]:
            fila[k] = dict(f[k].most_common())
    if f["calif"]:
        fila["prom"] = round(f["puntos"] / f["calif"], 4)
        fila["calif"] = f["calif"]
    for k in ("nacimiento", "lugar", "procedencia"):
        if k in f["extra"]:
            fila[k] = f["extra"][k]
    salida.append(fila)
json.dump({"_nota": "Temporada 1991-92 (Apertura 1991 y Clausura 1992) desde las fichas de partido de El Gráfico, una fila por jugador y club como las de los anuarios (titular y entró reales; promedio y calificados de los puntajes). La escribe tools/argentina/eg-1992-filas.py y la lee anuario_eg.py. 'como': de dónde sale el nombre; 'revista': cómo lo escribe la revista; 'puestos' y 'puestosEntro' (desde el 19/12/2026): el lugar en la formación de la revista, de titular y entrando (el del que salió; X = interior o enganche).",
           "filas": salida}, open(SALIDA, "w"), ensure_ascii=False, indent=1)

como = Counter()
for f in salida:
    como[f["como"][0].split(" (")[0]] += 1
nuevos = [f for f in salida if any(c.startswith("nuevo") for c in f["como"])]
L = ["# 1991-92: cruza con los históricos", "",
     f"Lo arma `tools/argentina/eg-1992-filas.py` con las fichas de partido (`eg-1992.py`). {len(salida)} filas (jugador y club), {len({f['jugador'] for f in salida})} jugadores.", "",
     "De dónde sale cada uno: " + ", ".join(f"{k} {v}" for k, v in como.most_common()) + ".", "",
     "## Jugadores nuevos (no estaban en ningún anuario)", ""]
for f in sorted(nuevos, key=lambda f: (f["abrev"], f["jugador"])):
    L.append(f"- {f['abrev']} **{f['jugador']}** ({f.get('nacimiento') or 'nacimiento ?'}; {f['pj']} PJ, {f['goles']} goles; revista: {' / '.join(f['revista'])}; {f['como'][0]})")
# Control: los partidos del Apertura que da el plantel del Clausura
L += ["", "## Control con el plantel del Clausura (partidos del Apertura)", ""]
dif = 0
for club, c in sorted(PLANTEL.items()):
    for x in c["jugadores"]:
        a91 = (x.get("apertura91") or {}).get("partidos")
        if a91 is None:
            continue
        ap, pila = ape_pila(x["nombre"])
        mias = [f for f in salida if f["abrev"] == club and ape_pila(f["jugador"])[0] == ap and (not pila or not ape_pila(f["jugador"])[1] or set(ape_pila(f["jugador"])[1]) & set(pila))]
        # el Apertura en otro club (el plantel cuenta todos sus partidos)
        mias += [f for f in salida if f["abrev"] != club and f["apertura"] and f["jugador"] in {g["jugador"] for g in mias}]
        nuestro = sum(f["apertura"] for f in mias)
        if nuestro != a91:
            dif += 1
            L.append(f"- {club} {x['nombre']}: el plantel da {a91}; acá {nuestro} ({' / '.join(f['abrev'] + ' ' + f['jugador'] for f in mias) or 'sin fila'})")
if not dif:
    L.append("Todos iguales.")
L += ["", "## Para mirar", ""] + [f"- {x}" for x in dudas + avisos] + [""]
Path(INFORME).write_text("\n".join(L), encoding="utf8")
print(f"{dif} diferencias con el plantel; {len(salida)} filas; " + ", ".join(f"{k} {v}" for k, v in como.most_common()) + f"; {len(nuevos)} nuevos; {len(dudas)} dudas; {len(avisos)} avisos")
