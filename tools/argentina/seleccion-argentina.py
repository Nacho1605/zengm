# Lista de jugadores de la Selección Argentina (02/01/2027), del anexo de Wikipedia
# que mandó el usuario ("Ahí tenés todos los datos de todos los jugadores alguna vez
# convocados a la selección nacional, que deberás utilizar de contexto"; copia del
# texto en tablas-historicas/fuente/wikipedia/): partidos, goles, años, títulos y
# planteles de los Mundiales, cruzada con los jugadores del archivo. No toca el
# archivo ni las tandas: los OVR que subieron por esto (seleccion/ovr-seleccion.json)
# están aplicados como "objetivo" en historicos/analisis-ovr-revision.json. Con un
# archivo de antes, escribe el informe de los cambios.
#   python3 -I tools/argentina/seleccion-argentina.py ARCHIVO.json INFORME.md [ANTES.json]
# Desde el 02/01/2027 (2), también los planteles campeones de la Copa América de las
# capturas del usuario (seleccion/copas-america-campeones.txt), con su once inicial,
# en "copasAmerica".
# Desde el 02/01/2027 (7), cada uno de los planteles de los Mundiales también lleva su
# jugador del archivo ("archivo"): estrellas.ts suma la Selección (MUNDIAL_A_MANO, los
# que el anexo escribe de dos formas; el que no está en el archivo, sin enlace).
# Escribe data/argentina/seleccion/lista.json. Cada uno se busca por el apellido y el
# nombre de pila (el del archivo y el del anuario) con los años a la vista; los
# homónimos, a mano (MANO). El enlace con el archivo va solo para los que jugaron en
# la Selección desde 1925 (algunos seguían en la liga en 1931); los de los últimos años,
# si están en los planteles de hoy o entre los libres.
import collections
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2] / "data/argentina"
ARCHIVO, INFORME = sys.argv[1:3]
TEXTO = (RAIZ / "tablas-historicas/fuente/wikipedia/futbolistas-seleccion-argentina-2027-01-02.wikitext").read_text(encoding="utf8")
DESDE, HASTA = 1925, 2026


def limpio(s):
    return re.sub(r"'''|''|<ref.*?</ref>|<ref[^>]*/>|<[^>]+>|&nbsp;", "", s).strip()


def numero(s):
    k = re.findall(r"-?\d+", limpio(s).replace("−", "-").replace("–", "-"))
    return int(k[0]) if k else None


def leer():
    t = TEXTO[TEXTO.index("== Lista de jugadores =="):TEXTO.index("== Véase también ==")]
    res = []
    for f in re.split(r"\n\|-[^\n]*", t[t.index("{|"):t.rindex("|}")])[2:]:
        f = f.strip()
        if not f:
            continue
        cel = re.split(r"\|\|", re.sub(r"\[\[[^\]]*\]\]", lambda x: x.group(0).replace("|", "¦"), f.lstrip("|")))
        m = re.search(r"\[\[([^\]¦]+)(?:¦([^\]]+))?\]\]", cel[0])
        art, nom = (m.group(1), m.group(2) or m.group(1)) if m else (None, limpio(cel[0]))
        logros = re.findall(r"link=\s*([^\]¦|]+)", cel[5]) if len(cel) > 5 else []
        res.append({"nombre": nom.strip(), "articulo": (art or "").strip(), "partidos": numero(cel[1]), "goles": numero(cel[2]),
                    "desde": numero(cel[3]), "hasta": numero(cel[4]), "logros": [re.sub(r"^Anexo:", "", x.strip()) for x in logros]})
    return res


def mundiales():
    t = TEXTO[TEXTO.index("=== Convocatorias ==="):TEXTO.index("== Estadísticas ==")]
    res = {}
    for m in re.finditer(r"==== .*?Copa Mundial de (\d{4}) ====(.*?)(?=\n==== |\Z)", t, re.S):
        linea, pl = None, []
        for l in m.group(2).split("\n"):
            x = re.search(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", l)
            if re.match(r"\*\s*'''", l):
                linea = (x and (x.group(2) or x.group(1))) or limpio(l)
            elif re.match(r"\*\*", l) and x and linea and "D.T" not in linea:
                pl.append({"nombre": re.sub(r" \(.*?\)", "", x.group(1)), "linea": linea})
        res[m.group(1)] = pl
    return res


def norm(s):
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z ]", " ", re.sub(r"\(.*?\)", "", s))).strip()


def suena(s):  # Yácono / Iacono, Esperón / Esperon, Díaz / Dias
    s = re.sub(r"(.)\1+", r"\1", s)
    for a, b in (("y", "i"), ("z", "s"), ("b", "v"), ("h", ""), ("ce", "se"), ("ci", "si")):
        s = s.replace(a, b)
    return s


LIGA = json.load(open(ARCHIVO))
AB = {t["tid"]: t["abbrev"] for t in LIGA["teams"]}
ANUARIO = collections.defaultdict(list)
for j in json.load(open(RAIZ / "retirados/retirados.json"))["jugadores"]:
    ANUARIO[norm(j["n"] + " " + j["a"]), j["nac"]].append(norm((j.get("an") or "").partition(",")[2]))
JUG, IDX = {}, collections.defaultdict(list)
for p in LIGA["players"]:
    r = [x for x in p["ratings"] if x["season"] <= 2026]
    if p["draft"]["year"] >= 2027 or not r:
        continue
    n, nac, club = (p["firstName"] + " " + p["lastName"]).strip(), p["born"]["year"], collections.Counter()
    for s in p.get("stats", []):
        if not s.get("playoffs"):
            club[AB.get(s["tid"], "?")] += s.get("gp", 0)
    años = [x["season"] for x in r]
    q = {"n": n, "nac": nac, "ln": norm(p["lastName"]) or norm(p["firstName"]), "ret": p["tid"] == -3,
         "pila": set(norm(p["firstName"]).split()) | set(" ".join(ANUARIO.get((norm(n), nac), [])).split()),
         "uno": [norm(p["firstName"]).split()[:1]] + [a.split()[:1] for a in ANUARIO.get((norm(n), nac), [])],
         "a0": min(años) if p["tid"] == -3 else p["draft"]["year"], "a1": max(años) if p["tid"] == -3 else 2026,
         "club": [c for c, _ in club.most_common(3)], "serie": {x["season"]: x["ovr"] for x in r},
         "pos": collections.Counter(x["pos"] for x in r).most_common(1)[0][0]}
    JUG.setdefault((n, nac), q)
    for k in {suena(q["ln"]), suena(q["ln"].split()[-1]), suena(q["ln"].split()[0])}:
        IDX[k].append(q)

MANO = {("Castro, José", 1979): ("José Antonio Castro", 1955), ("Cosso, Agustín", 1936): ("Agustín Cosso", 1909),
        ("Díaz, Ramón", 1979): ("Ramón Díaz", 1959), ("Díaz, Rubén", 1970): ("Rubén Díaz", 1946),
        ("Fossati, Domingo", 1931): ("Domingo Atilio Fossati", 1912), ("González, José", 1933): ("José María González", 1912),
        ("López, Carlos", 1979): ("Carlos Ángel López", 1952), ("López, Juan José", 1972): ("Juan José López", 1950),
        ("López, Miguel Ángel", 1967): ("Miguel Ángel López", 1942), ("Luppo, Oscar", 1932): ("Oscar Antonio Lupo", 1912),
        ("Mac Allister, Carlos", 1993): ("Carlos Mac Allister", 1969), ("Rodríguez, Juan", 1959): ("Yaya Rodríguez", 1937),
        ("Rodríguez, Mario", 1962): ("Mario Rodríguez Varela", 1937), ("Zorrilla, Juan", 1940): ("José Zorrilla", 1915),
        # (de 2002 en adelante: el que no está en el archivo se confundía con otro)
        ("Rodríguez, Maximiliano", 2003): ("Maximiliano Rodríguez", 1981), ("Gaitán, Nicolás", 2009): None,
        ("Gómez, José Luis", 2017): None, ("Rodríguez, Luis", 2009): None,
        ("García, R.", 1931): None, ("Del Felice, Antonio", 1931): None}


def buscar(w):
    k = (w["nombre"], w["desde"])
    if k in MANO:
        return JUG[MANO[k]] if MANO[k] else None
    ap, _, pi = w["nombre"].partition(",")
    ap, pi, art = norm(ap), norm(pi), norm(w["articulo"])
    des, has, out = w["desde"], w["hasta"] or 2026, []
    claves = {suena(ap), suena(ap.split()[-1]), suena(ap.split()[0])} | ({suena(art.split()[-1])} if art else set())
    for q in {id(q): q for c in claves for q in IDX.get(c, [])}.values():
        if q["nac"] > des - 15 or q["nac"] < has - 44 or des > q["a1"] + 14 or has < q["a0"] - 12:
            continue
        a = set(pi.split()) | set(art.split()) - set(ap.split())
        pila = 2 if a & q["pila"] else 1 if any(x[:4] == y[:4] for x in a for y in q["pila"] if len(x) > 3 and len(y) > 3) else 0
        pila += pi.split()[:1] in q["uno"]
        se_pisan = min(has, q["a1"] + 1) - max(des, q["a0"] - 1)
        if pila:
            out.append(((pila, suena(q["ln"]) == suena(ap), se_pisan >= 0, se_pisan), q))
    out.sort(key=lambda t: t[0], reverse=True)
    if not out or (len(out) > 1 and out[0][0][:3] == out[1][0][:3]):
        return None
    return out[0][1]


# Apellidos de las capturas que el anexo escribe de otra forma
COMO_EN_EL_ANEXO = {"SCHADLEIN": "SCHANDLEIN"}


def copas():
    """Planteles campeones: cada uno con su línea, si fue titular (y en qué puesto), su fila del anexo y su jugador del archivo"""
    res, aviso = {}, []
    for b in re.split(r"^== ", (RAIZ / "seleccion/copas-america-campeones.txt").read_text(encoding="utf8"), flags=re.M)[1:]:
        anio, campos = int(b[:4]), dict(l.split(": ", 1) for l in b.split("\n")[1:] if ": " in l)
        pl = []
        for linea in ("GK", "DF", "MF", "FW"):
            for x in campos[linea].split(", "):
                m = re.match(r"(?:(\d+) )?(.+?)(\*)?( \(C\))?$", x)
                pl.append({"nombre": m.group(2), "linea": linea, **({"numero": int(m.group(1))} if m.group(1) else {}), **({"destacado": True} if m.group(3) else {})})
        for x in campos["Once"].split(", "):
            puesto, quienes = x.split(" ", 1)
            for q in quienes.split(" / "):
                ini, _, ap = q.rpartition(". ")
                c = [y for y in pl if suena(norm(y["nombre"])).endswith(" " + suena(norm(ap))) and norm(y["nombre"]).startswith(norm(ini))]
                c = c or [y for y in pl if suena(norm(ap))[:-1] in suena(norm(y["nombre"]))]
                if len(c) != 1:
                    raise SystemExit(f"Copa América {anio}: {x} → {c}")
                c[0]["titular"] = puesto + (" (compartido)" if " / " in quienes else "")
        for y in pl:
            pi, ap = [], []
            for t in re.sub(r"'.*?'", "", y["nombre"]).split():
                (ap if t.isupper() else pi).append(t)
            pi, ap = " ".join(pi), COMO_EN_EL_ANEXO.get(" ".join(ap), " ".join(ap))
            c = [w for w in LISTA if w["desde"] <= anio + 1 and (w["hasta"] or 2026) >= anio - 2
                 and suena(norm(ap)) in (suena(norm(w["nombre"].partition(",")[0])), suena(norm(w["articulo"]))[-len(suena(norm(ap))):])]
            if len(c) > 1:
                c = [w for w in c if norm(pi).split()[0] in norm(w["nombre"] + " " + w["articulo"]).split()]
            w = c[0] if len(c) == 1 else None
            q = w.get("archivo") if w else None
            if w:
                y["anexo"] = w["nombre"]
            if not q:
                q = buscar({"nombre": f"{ap}, {pi}", "articulo": f"{pi} {ap}", "desde": anio, "hasta": anio})
                q = [q["n"], q["nac"]] if q else None
            if q:
                y["archivo"] = q
            if 1929 <= anio < 2000 and not q:  # (los de 2021 y 2024 que siguen afuera no están)
                aviso.append(f"{anio} {y['nombre']}: no está en el archivo")
        res[anio] = {"plantel": pl, **{k: v for k, v in campos.items() if k not in ("GK", "DF", "MF", "FW", "Once") and v != "-"}}
    return res, aviso


# El anexo escribe de otra forma a estos en el plantel de su Mundial
MUNDIAL_A_MANO = {"Daniel Alberto Carnevalli": "Daniel Carnevali", "José Luis Cucciufo": "José Luis Cuciuffo"}


def planteles_mundiales():
    """Los planteles de los Mundiales con el jugador del archivo: el del anexo con ese nombre en esos años o, si no jugó, el que está en la liga"""
    res, aviso = mundiales(), []
    for anio, pl in res.items():
        a = int(anio)
        for y in pl:
            n = MUNDIAL_A_MANO.get(y["nombre"], y["nombre"])
            w = suena(norm(n)).split()
            cerca = [x for x in LISTA if x["desde"] <= a + 1 and (x["hasta"] or 2026) >= a - 1]
            # el artículo del anexo o el nombre del archivo, entero; si no, el apellido y el primer nombre
            formas = lambda x: [suena(norm(f)) for f in (x["articulo"], x["nombre"].partition(",")[2] + " " + x["nombre"].partition(",")[0], (x.get("archivo") or [""])[0]) if f]
            c = [x for x in cerca if " ".join(w) in formas(x)]
            c = c or [x for x in cerca if any(f.split()[-1] == w[-1] and w[0] in f.split() for f in formas(x))]
            if len(c) > 1:
                raise SystemExit(f"Mundial {anio}: {y['nombre']} → {[x['nombre'] for x in c]}")
            q = c[0].get("archivo") if c else None
            # (1934: fue la liga amateur, que no está en el archivo; el que aparece con ese nombre es otro)
            if not c and a >= 1958:
                for k in range(1, len(n.split())):
                    x = buscar({"nombre": f"{' '.join(n.split()[k:])}, {' '.join(n.split()[:k])}", "articulo": n, "desde": a, "hasta": a})
                    if x and a in x["serie"]:
                        q = [x["n"], x["nac"]]
                        break
            if q:
                y["archivo"] = list(q)
            elif 1958 <= a <= 2000:
                aviso.append(f"{anio} {y['nombre']}: no está en el archivo" + ("" if c else " ni en el anexo"))
    return res, aviso


LISTA = leer()
n_mios = 0
for w in LISTA:
    q = buscar(w) if (w["hasta"] or 2026) >= DESDE and w["desde"] <= HASTA else None
    if q:
        w["archivo"] = [q["n"], q["nac"]]
        n_mios += 1
COPAS, AVISOS = copas()
MUNDIALES, AVISOS_M = planteles_mundiales()
json.dump({
    "_nota": "Jugadores de la Selección Argentina (partidos contra selecciones), del anexo de Wikipedia que mandó el usuario el 02/01/2027 (CC BY-SA). 'archivo': nombre y nacimiento en nuestro archivo, para los que jugaron en la Selección entre 1925 y 2001. Goles en negativo: recibidos (arqueros). Lo escribe tools/argentina/seleccion-argentina.py.",
    "jugadores": LISTA, "mundiales": MUNDIALES, "copasAmerica": COPAS}, open(RAIZ / "seleccion/lista.json", "w"), ensure_ascii=False, indent=0)
cand = [w for w in LISTA if (w["hasta"] or 2026) >= DESDE and w["desde"] <= HASTA]
print(f"{len(LISTA)} jugadores; {len(cand)} de {DESDE}-{HASTA}, {n_mios} en el archivo; planteles de {len(MUNDIALES)} Mundiales ({sorted(set(len(v) for v in MUNDIALES.values()))} jugadores; {sum('archivo' in y for v in MUNDIALES.values() for y in v)} enlazados)", *AVISOS_M, sep="\n  ")
camp = collections.Counter(re.search(r"\d{4}", x).group(0) for w in LISTA for x in w["logros"] if "Sudamericano" in x or "Copa América" in x)
print(f"Planteles de la Copa América: {len(COPAS)} ({sum(len(c['plantel']) for c in COPAS.values())} lugares)", *AVISOS, sep="\n  ")
print("Copas América:", len(camp), dict(sorted(camp.items())))

# Informe: los que cambiaron, contra un archivo de antes
if len(sys.argv) > 3:
    # (por pid: el nombre y el nacimiento pueden haber cambiado)
    nombre_de = {p["pid"]: ((p["firstName"] + " " + p["lastName"]).strip(), p["born"]["year"]) for p in json.load(open(ARCHIVO))["players"] if "pid" in p}
    antes = {nombre_de[p["pid"]]: {r["season"]: r["ovr"] for r in p["ratings"]} for p in json.load(open(sys.argv[3]))["players"] if p.get("pid") in nombre_de}
    # los que fueron campeones de América sin jugar contra otra selección no están en el anexo
    SIN = {"partidos": 0, "desde": "", "hasta": "", "logros": []}
    campeon = collections.defaultdict(set)
    for a, c in COPAS.items():
        for y in c["plantel"]:
            if y.get("archivo"):
                campeon[tuple(y["archivo"])].add(str(a))
    de, filas = {tuple(w["archivo"]): w for w in LISTA if w.get("archivo")}, []
    for p in json.load(open(RAIZ / "seleccion/ovr-seleccion.json"))["jugadores"]:
        k = p["nombre"], p["nacimiento"]
        q, w, v = JUG[k], de.get(k, SIN), antes[k]
        titulos = sorted(campeon[k] | {re.search(r"\d{4}", x).group(0) + (" (Mundial)" if "Mundial de F" in x else "") for x in w["logros"]
                          if "Sudamericano" in x or "Copa América" in x or ("Mundial de F" in x and re.search("1978|1986", x))})
        corto = [a for a, m in p["objetivo"].items() if abs(q["serie"][int(a)] - m) > 2]
        if corto:
            print("  lejos de la meta:", *k, {a: (p["objetivo"][a], q["serie"][int(a)]) for a in corto})
        if not any(v.get(int(a)) != q["serie"][int(a)] for a in p["objetivo"]):
            continue
        filas.append((w["partidos"], f"| {p['nombre']} | {'/'.join(q['club'])} | {w['partidos']} | {w['desde']}-{w['hasta'] or ''} | {', '.join(titulos) or '–'} | " + "; ".join(f"{a}: {v.get(int(a), '–')} → {q['serie'][int(a)]}" for a in p["objetivo"]) + f" | {max(v.values())} → {max(q['serie'].values())} |"))
    filas.sort(key=lambda t: -t[0])
    Path(INFORME).write_text("\n".join([
        "# OVR con el contexto de la Selección Argentina (02/01/2027)", "",
        "El usuario mandó el anexo de Wikipedia con todos los jugadores de la Selección (\"deberás utilizar de contexto\") y los planteles campeones de la Copa América (`seleccion/copas-america-campeones.txt`). "
        f"De los {len(cand)} que jugaron en la Selección entre {DESDE} y {HASTA}, {n_mios} están en el archivo. Estos son los {len(filas)} que cambian entre las dos versiones de abajo: los que, jugando en la liga, tenían un OVR bajo para lo que fueron en la Selección: casi todos defensores y mediocampistas, a los que los goles y los pases no les muestran el nivel. Los demás ya estaban en su lugar.", "",
        "- Solo suben, y en los años en que eran de la Selección (las temporadas de al lado acompañan un poco).",
        "- El anexo da los partidos de toda la carrera, no por año: a los que jugaron en la Selección sobre todo desde afuera (Simeone, Verón, Crespo, Caniggia...) se les sube poco.",
        "- Los valores los puso Claude mirando a cada uno (`seleccion/ovr-seleccion.json`): si alguno no cierra, el usuario lo corrige en la página de retirados.", "",
        f"Antes: `{Path(sys.argv[3]).name}`. Después: `{Path(ARCHIVO).name}`.", "",
        "| Jugador | Clubes | Partidos | Años | Campeón | Cambio | Su mejor año |", "|---|---|---|---|---|---|---|", *[f[1] for f in filas], ""]), encoding="utf8")
    print(f"informe: {len(filas)} jugadores")
