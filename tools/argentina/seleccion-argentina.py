# Lista de jugadores de la Selección Argentina (02/01/2027), del anexo de Wikipedia
# que mandó el usuario ("Ahí tenés todos los datos de todos los jugadores alguna vez
# convocados a la selección nacional, que deberás utilizar de contexto"; copia del
# texto en tablas-historicas/fuente/wikipedia/): partidos, goles, años, títulos y
# planteles de los Mundiales, cruzada con los jugadores del archivo. No toca el
# archivo ni las tandas: los OVR que subieron por esto (seleccion/ovr-seleccion.json)
# están aplicados como "objetivo" en historicos/analisis-ovr-revision.json. Con un
# archivo de antes, escribe el informe de los cambios.
#   python3 -I tools/argentina/seleccion-argentina.py ARCHIVO.json INFORME.md [ANTES.json]
# Escribe data/argentina/seleccion/lista.json. Cada uno se busca por el apellido y el
# nombre de pila (el del archivo y el del anuario) con los años a la vista; los
# homónimos, a mano (MANO). El enlace con el archivo va solo para los que jugaron en
# la Selección hasta 2001 (la historia cargada llega a 2000).
import collections
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2] / "data/argentina"
ARCHIVO, INFORME = sys.argv[1:3]
TEXTO = (RAIZ / "tablas-historicas/fuente/wikipedia/futbolistas-seleccion-argentina-2027-01-02.wikitext").read_text(encoding="utf8")
HASTA = 2001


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
        ("Fossati, Domingo", 1931): ("Domingo Fossatti", 1911), ("González, José", 1933): ("José María González", 1912),
        ("López, Carlos", 1979): ("Carlos Ángel López", 1952), ("López, Juan José", 1972): ("Juan José López", 1950),
        ("López, Miguel Ángel", 1967): ("Miguel Ángel López", 1942), ("Luppo, Oscar", 1932): ("Oscar Luppo", 1911),
        ("Mac Allister, Carlos", 1993): ("Carlos Mac Allister", 1969), ("Rodríguez, Juan", 1959): ("Yaya Rodríguez", 1937),
        ("Rodríguez, Mario", 1962): ("Mario Rodríguez Varela", 1937), ("Zorrilla, Juan", 1940): ("José Zorrilla", 1915),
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


LISTA = leer()
n_mios = 0
for w in LISTA:
    q = buscar(w) if (w["hasta"] or 2026) >= 1931 and w["desde"] <= HASTA else None
    if q:
        w["archivo"] = [q["n"], q["nac"]]
        n_mios += 1
json.dump({
    "_nota": "Jugadores de la Selección Argentina (partidos contra selecciones), del anexo de Wikipedia que mandó el usuario el 02/01/2027 (CC BY-SA). 'archivo': nombre y nacimiento en nuestro archivo, para los que jugaron en la Selección entre 1931 y 2001. Goles en negativo: recibidos (arqueros). Lo escribe tools/argentina/seleccion-argentina.py.",
    "jugadores": LISTA, "mundiales": mundiales()}, open(RAIZ / "seleccion/lista.json", "w"), ensure_ascii=False, indent=0)
cand = [w for w in LISTA if (w["hasta"] or 2026) >= 1931 and w["desde"] <= HASTA]
print(f"{len(LISTA)} jugadores; {len(cand)} de 1931-{HASTA}, {n_mios} en el archivo; planteles de {len(mundiales())} Mundiales ({sorted(set(len(v) for v in mundiales().values()))} jugadores)")
camp = collections.Counter(re.search(r"\d{4}", x).group(0) for w in LISTA for x in w["logros"] if "Sudamericano" in x or "Copa América" in x)
print("Copas América:", len(camp), dict(sorted(camp.items())))

# Informe: los que cambiaron, contra un archivo de antes
if len(sys.argv) > 3:
    antes = {((p["firstName"] + " " + p["lastName"]).strip(), p["born"]["year"]): {r["season"]: r["ovr"] for r in p["ratings"]} for p in json.load(open(sys.argv[3]))["players"]}
    de, filas = {tuple(w["archivo"]): w for w in LISTA if w.get("archivo")}, []
    for p in json.load(open(RAIZ / "seleccion/ovr-seleccion.json"))["jugadores"]:
        k = p["nombre"], p["nacimiento"]
        q, w, v = JUG[k], de[k], antes[k]
        titulos = sorted({re.search(r"\d{4}", x).group(0) + (" (Mundial)" if "Mundial de F" in x else "") for x in w["logros"]
                          if "Sudamericano" in x or "Copa América" in x or ("Mundial de F" in x and re.search("1978|1986", x))})
        corto = [a for a, m in p["objetivo"].items() if abs(q["serie"][int(a)] - m) > 2]
        if corto:
            print("  lejos de la meta:", *k, {a: (p["objetivo"][a], q["serie"][int(a)]) for a in corto})
        filas.append((w["partidos"], f"| {p['nombre']} | {'/'.join(q['club'])} | {w['partidos']} | {w['desde']}-{w['hasta'] or ''} | {', '.join(titulos) or '–'} | " + "; ".join(f"{a}: {v[int(a)]} → {q['serie'][int(a)]}" for a in p["objetivo"]) + f" | {max(v.values())} → {max(q['serie'].values())} |"))
    filas.sort(key=lambda t: -t[0])
    Path(INFORME).write_text("\n".join([
        "# OVR con el contexto de la Selección Argentina (02/01/2027)", "",
        "El usuario mandó el anexo de Wikipedia con todos los jugadores de la Selección: \"deberás utilizar de contexto\". "
        f"De los {len(cand)} que jugaron en la Selección entre 1931 y {HASTA}, {n_mios} están en el archivo. Estos son los {len(filas)} que, jugando en la liga, tenían un OVR bajo para lo que fueron en la Selección: casi todos defensores y mediocampistas, a los que los goles y los pases no les muestran el nivel. Los demás ya estaban en su lugar.", "",
        "- Solo suben, y en los años en que eran de la Selección (las temporadas de al lado acompañan un poco).",
        "- El anexo da los partidos de toda la carrera, no por año: a los que jugaron en la Selección sobre todo desde afuera (Simeone, Verón, Crespo, Caniggia...) se les sube poco.",
        "- Los valores los puso Claude mirando a cada uno (`seleccion/ovr-seleccion.json`): si alguno no cierra, el usuario lo corrige en la página de retirados.", "",
        f"Antes: `{Path(sys.argv[3]).name}`. Después: `{Path(ARCHIVO).name}`.", "",
        "| Jugador | Clubes | Partidos | Años | Campeón | Cambio | Su mejor año |", "|---|---|---|---|---|---|---|", *[f[1] for f in filas], ""]), encoding="utf8")
    print(f"informe: {len(filas)} jugadores")
