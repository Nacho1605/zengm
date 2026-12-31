# Anuarios de El Gráfico 1989-90 a 1996-97 (planilla del usuario del
# 18/12/2026; 1991-92, desde el 19/12, de las fichas de partido de la revista:
# eg-1992-filas.py; tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx).
# Lo usan historicos-ovr-temporada.py, historicos-tanda.py y
# anuarios-eg-enlaces.py (--1990). Solo lee.
#
# Desde la v3.8.0 (el usuario: "Hacé el armado del nuevo archivo con los nuevos
# anuarios (nueva versión, no parche) y dejo a tu criterio qué hacer con el caso
# Reinoso y arqueros 1989-90"):
# - temporada = el año en que termina (1989-90 → 1990), como las tablas;
# - una fila por jugador, temporada y club, con los partidos y los goles de los
#   dos torneos sumados (la hoja Fichas ya los suma desde 1992-93);
# - Reinoso (Racing, Clausura 1993): 0 goles. El anuario le da 16 en 16
#   partidos; es defensor, su trayectoria no suma goles y, sin esos 16, los
#   goleadores de Racing suman los 22 goles del club (control propio,
#   anuarios-eg-verificar.py). La planilla lo anota ("probable error");
# - arqueros sin goles recibidos (cinco clubes de 1989-90: "El anuario no da
#   goles recibidos"): quedan así. El archivo no usa los goles recibidos de
#   ningún arquero (el OVR sale de los partidos, el club y su año);
# - nombres: la planilla unió las grafías del mismo jugador cuando el nombre ya
#   estaba en 1967-1989; las otras (mismo nacimiento y apellido, con un nombre
#   de pila en común: "CIANCAGLINI"/"CIANCANGLINI", "NETTO, Carlos Javier" y
#   "NETTO, Javier Carlos") se juntan acá, en la forma de 1967-1989 o la de más
#   filas. Los mellizos Barros Schelotto (mismo nacimiento, ningún nombre en
#   común) siguen siendo dos;
# - partidos de más (Boca y Newell's 1990-91: 40 de 38, con la final): ningún
#   jugador pasa los partidos de la tabla de su club en el año; se resta de
#   los que entraron, después de los de titular;
# - titularidades: el anuario no las da. Se estiman con lo que muestran los
#   campeonatos de 1985/86 a 1988/89 (parte 2 de los anuarios 1967-1989): la
#   proporción de partidos de titular según los partidos del año (de 4 en 4),
#   aparte los arqueros;
# - promedio de El Gráfico (desde el 18/12/2026, después de la v3.8.0; el
#   usuario: "Usá el promedio de puntajes de El Gráfico para ayudar a calcular
#   el OVR – es una suerte de puntaje Sofascore primitivo"): "prom" y "calif"
#   en cada fila, el promedio de los partidos calificados de la temporada (desde
#   1992-93, de los dos torneos, cada uno por sus calificados; si la planilla no
#   da los calificados, sus partidos). 1996-97 no tiene promedios.
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
PLANILLA_67 = DATOS / "tablas-historicas/fuente/anuarios_1967_1989_parte2.xlsx"
LINEA = {"Arquero": "ARQ", "Defensor": "DEF", "Volante": "MED", "Delantero": "ATA"}
# (temporada, club, jugador) → columnas corregidas
CORRECCIONES = {
    ("1992-93", "Racing Club", "REINOSO, Jorge Federico"): {"golesC": 0},
}
# Mismo nacimiento y apellido con un nombre en común que NO son el mismo
# jugador (se revisan a mano con cada planilla nueva)
NO_UNIR = set()
# Las filas de 1991-92 y 1997-98 que escriben de dos formas al mismo jugador
# (desde el 26/12/2026, la lista del usuario de los de un solo nombre):
# historicos/eg-mismo-jugador.json, año → forma → {"es": la que queda}. La
# usan también premios-estadia.py y primera-mitad.py (mismo())
_MISMO = json.load(open(DATOS / "historicos/eg-mismo-jugador.json"))
MISMO_JUGADOR = {int(k): v for k, v in _MISMO.items() if k.isdigit()}
# Dos formas de las fichas que son el mismo jugador aunque la ficha dé otro
# nacimiento (desde el 28/12/2026; el usuario: Horacio Martín Arruabarrena,
# "un error del anuario de 1993", y Adrián Fornero): forma → {"es": la que queda}
FICHAS_MISMO = _MISMO.get("fichas", {})


# Las partes de cada fila junta (año, club, jugador) → [cada forma con sus
# números], que lee historicos-ovr-temporada.py: la vara de cada año se arma
# con las dos formas por separado, como con unir.json (así no se mueve nadie
# más); la llena leer()
PARTES = {}
# Las filas de 1991-92 y 1997-98 que vienen de otra forma del mismo jugador
# (desde el 28/12/2026): (año, jugador) → [línea, partidos, goles y lugares de
# esa forma], que historicos-ovr-temporada.py deja afuera del puesto de la
# carrera (así la forma que se junta no cambia el puesto de sus otras
# temporadas ni la vara de esos años: Garfagnoli, volante en 1990-1995 y
# lateral en las formaciones de 1997-98, como "GARFAGNOLI"); la llena leer()
ORIGEN = {}


def mismo(anio, jugador):
    """El nombre con que quedan las filas de 1991-92 y 1997-98 de un jugador
    escrito de dos formas (historicos/eg-mismo-jugador.json)."""
    return MISMO_JUGADOR.get(anio, {}).get(jugador, {}).get("es", jugador)



def temporada(s):
    m = re.fullmatch(r"(\d{4})-(\d{2})", s)
    return int(m.group(1)[:2] + m.group(2))


def sin_acento(x):
    return "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn").upper()


def _parecido(a, b):
    """Apellidos iguales salvo una letra (CIANCAGLINI/CIANCANGLINI,
    DE FELIPE/DE FELIPPE) o uno contenido en el otro (MORALES/MORALES SANTOS)."""
    a, b = sin_acento(a), sin_acento(b)
    if a == b or a.startswith(b + " ") or b.startswith(a + " "):
        return True
    if abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) <= 1
    corto, largo = sorted((a, b), key=len)
    return any(largo[:i] + largo[i + 1 :] == corto for i in range(len(largo)))


def _de_pila(n):
    return {w for w in re.split(r"[\s.]+", sin_acento(n.partition(",")[2])) if len(w) > 1}


def _parte_titular():
    """Proporción de titular por partidos del año (de 4 en 4), 1985/86-1988/89."""
    wa = openpyxl.load_workbook(PLANILLA_67, read_only=True, data_only=True)
    tem = defaultdict(lambda: [0, 0, False])
    for r in wa["Jugadores"].iter_rows(min_row=2, values_only=True):
        if r and str(r[0]) in ("1985/86", "1986/87", "1987/88", "1988/89") and "Campeonato" in str(r[1]):
            t = tem[(r[0], r[3])]
            t[0] += r[6] or 0
            t[1] += r[7] or 0
            t[2] = t[2] or r[5] == "Arquero"
    acc = defaultdict(lambda: [0, 0])
    for pj, tit, arq in tem.values():
        if pj:
            a = acc[(arq, min(pj, 38) // 4)]
            a[0] += pj
            a[1] += tit
    return {k: tit / pj for k, (pj, tit) in acc.items()}


def leer(planilla, nombres_1967_1989=(), con_1992=True, con_1998=True, con_1999=True, hasta=None):
    """Las fichas de la planilla: (filas, personas, avisos).

    filas: una por jugador, temporada y club: dict con temporada (int), club
    (como en clubes-anuarios.json), jugador (nombre unificado), linea (ARQ,
    DEF, MED, ATA), pj, titular, entro, goles.
    personas: por nombre unificado, lo que da la ficha (nacimiento, lugar,
    debut, procedencia, "figura" en 1967-1989) y sus formas.
    con_1992: suma las filas de 1991-92 (historicos/eg-1992-filas.json, de las
    fichas de partido de la revista; eg-1992-filas.py), si están.
    con_1998 (desde el 25/12/2026): lo mismo con 1997-98 (historicos/
    eg-1998-filas.json, de las hojas "Sem." de la planilla; eg-1998-filas.py).
    con_1999 (desde el 31/12/2026): lo mismo con 1998-99 (historicos/
    eg-1999-filas.json, del anuario 1998/99 del usuario; eg-1999-filas.py).
    Desde 2000 (31/12/2026), cada temporada de esa planilla (historicos/
    eg-AÑO-filas.json, eg-anio-filas.py) se suma sola; hasta=AÑO, solo hasta
    esa temporada."""
    PARTES.clear()
    ORIGEN.clear()
    wb = openpyxl.load_workbook(planilla, read_only=True, data_only=True)
    F = [r for r in wb["Fichas"].iter_rows(min_row=2, values_only=True) if r and r[0]]
    avisos = []
    # Grafías del mismo jugador: mismo nacimiento, apellido parecido y un nombre
    # de pila en común
    por_nac = defaultdict(set)
    filas_de = Counter(r[5] for r in F)
    for r in F:
        if r[9]:
            por_nac[r[9].date()].add(r[5])
    union = {}

    def raiz(n):
        while union.get(n, n) != n:
            n = union[n]
        return n

    for nac, ns in por_nac.items():
        ns = sorted(ns)
        for i, a in enumerate(ns):
            for b in ns[i + 1 :]:
                if (a, b) in NO_UNIR or (b, a) in NO_UNIR:
                    continue
                if _parecido(a.partition(",")[0], b.partition(",")[0]) and _de_pila(a) & _de_pila(b):
                    ra, rb = raiz(a), raiz(b)
                    if ra != rb:
                        union[rb] = ra
    # (las que junta el usuario: historicos/eg-mismo-jugador.json, "fichas")
    for a, d in FICHAS_MISMO.items():
        if a not in filas_de or d["es"] not in filas_de:
            raise SystemExit(f"eg-mismo-jugador.json, fichas: {a} → {d['es']} sin su ficha")
        ra, rb = raiz(a), raiz(d["es"])
        if ra != rb:
            union[ra] = rb
    queda = {d["es"] for d in FICHAS_MISMO.values()}
    grupos = defaultdict(set)
    for n in filas_de:
        grupos[raiz(n)].add(n)
    canon = {}
    for ns in grupos.values():
        en67 = [n for n in ns if n in nombres_1967_1989]
        if len(en67) > 1:
            raise SystemExit(f"El Gráfico: {sorted(en67)} serían el mismo jugador y son dos en 1967-1989")
        fijo = sorted(ns & queda)
        c = en67[0] if en67 else fijo[0] if fijo else max(sorted(ns), key=lambda n: (filas_de[n], len(n)))
        for n in ns:
            canon[n] = c
        if len(ns) > 1:
            avisos.append(f"mismo jugador escrito de {len(ns)} formas: {' / '.join(sorted(ns))} → {c}")

    parte = _parte_titular()
    clubes = json.load(open(DATOS / "clubes-anuarios.json"))["clubes"]
    # Partidos de cada club en la tabla del año (todos sus torneos)
    pj_club = {}
    for s in {temporada(r[0]) for r in F}:
        t = json.load(open(DATOS / f"tablas-historicas/{s}.json"))
        acc = Counter()
        for tor in t.get("torneos", [t]):
            for x in tor["filas"]:
                acc[x["abbrev"]] += x["general"]["pj"]
        pj_club[s] = acc
    usadas = set()
    filas = []
    personas = {}
    for r in F:
        clave = (r[0], r[1], r[5])
        c = CORRECCIONES.get(clave, {})
        if c:
            usadas.add(clave)
        s = temporada(r[0])
        nombre = canon[r[5]]
        if r[1] not in clubes:
            raise SystemExit(f"El Gráfico: club sin abreviatura: {r[1]}")
        if r[21] is not None or r[26] is not None:
            pj = (r[21] or 0) + (r[26] or 0)
            goles = c.get("golesA", r[22] or 0) + c.get("golesC", r[27] or 0)
        else:
            pj = r[15] or 0
            goles = c.get("goles", r[16] or 0)
        if pj != (r[15] or 0):
            raise SystemExit(f"El Gráfico: {clave}: partidos de los torneos ≠ partidos de la temporada")
        arq = r[4] == "Arquero"
        tit = round(pj * parte.get((arq, min(pj, 38) // 4), 1.0)) if pj else 0
        f = {"temporada": s, "club": r[1], "abrev": clubes[r[1]], "jugador": nombre, "linea": LINEA[r[4]], "pj": pj, "titular": tit, "entro": pj - tit, "goles": goles, "pagina": r[3]}
        # Promedio de El Gráfico: (promedio, calificados, partidos) de la
        # temporada o de cada torneo
        partes = [(r[24], r[25], r[21]), (r[29], r[30], r[26])] if r[24] is not None or r[29] is not None else [(r[19], r[20], r[15])]
        suma = n_cal = 0
        for prom, cal, pj_p in partes:
            if prom is None:
                continue
            n_p = cal if cal else (pj_p or 0)
            suma += prom * n_p
            n_cal += n_p
        if n_cal > 0:
            f["prom"] = suma / n_cal
            f["calif"] = n_cal
        tope = pj_club[s][clubes[r[1]]]
        if not tope:
            raise SystemExit(f"El Gráfico: {r[1]} no está en la tabla de {s}")
        if f["pj"] > tope:
            de_mas = f["pj"] - tope
            avisos.append(f"{s} {r[1]} {nombre}: {f['pj']} partidos y la tabla del club da {tope}: se restan {de_mas}")
            quita = min(de_mas, f["entro"])
            f["entro"] -= quita
            f["titular"] -= de_mas - quita
            f["pj"] = tope
        filas.append(f)
        p = personas.setdefault(nombre, {"formas": set(), "nacimientos": Counter(), "lugares": Counter(), "debut": Counter(), "procedencia": [], "figura": set(), "filas": []})
        p["formas"].add(r[5])
        if r[9]:
            p["nacimientos"][r[9].year] += 1
        if r[8]:
            p["lugares"][r[8]] += 1
        deb_anio = r[11]
        deb_club = r[12]
        if deb_anio is None and isinstance(deb_club, str):
            m = re.search(r",\s*(\d{4})\s*$", deb_club)
            if m:
                deb_anio, deb_club = int(m.group(1)), deb_club[: m.start()].strip()
        if deb_anio:
            p["debut"][(int(deb_anio), deb_club)] += 1
        if r[14]:
            p["procedencia"].append((s, r[14]))
        p["figura"].add(r[33])
        p["filas"].append(f)
    # 1991-92 (desde el 19/12/2026): las fichas de partido de la revista, una
    # fila por jugador y club (eg-1992-filas.py); titular y entró, reales
    # 1997-98 (desde el 25/12/2026): las hojas "Sem." de la planilla, igual
    # (eg-1998-filas.py)
    extra = []
    if con_1992:
        extra.append((1992, DATOS / "historicos/eg-1992-filas.json"))
    if con_1998:
        extra.append((1998, DATOS / "historicos/eg-1998-filas.json"))
    if con_1998 and con_1999:
        extra.append((1999, DATOS / "historicos/eg-1999-filas.json"))
        extra += sorted((int(f.name[3:7]), f) for f in (DATOS / "historicos").glob("eg-[0-9][0-9][0-9][0-9]-filas.json") if int(f.name[3:7]) >= 2000)
    if hasta is not None:
        extra = [(a, f) for a, f in extra if a <= hasta]
    for anio, f92 in extra:
        if not f92.exists():
            continue
        pj_club[anio] = Counter()
        t = json.load(open(DATOS / f"tablas-historicas/{anio}.json"))
        for tor in t.get("torneos", [t]):
            for x in tor["filas"]:
                pj_club[anio][x["abbrev"]] += x["general"]["pj"]
        juntas = {}  # (club, jugador) → su fila, para las dos formas del mismo (eg-mismo-jugador.json)
        formas_usadas = set()
        for x in json.load(open(f92))["filas"]:
            nombre = mismo(anio, x["jugador"])
            if x["jugador"] in MISMO_JUGADOR.get(anio, {}):
                formas_usadas.add(x["jugador"])
            nombre = canon.get(nombre, nombre)
            f = {"temporada": anio, "club": x["club"], "abrev": x["abrev"], "jugador": nombre, "linea": x["linea"], "pj": x["pj"],
                 "titular": x["titular"], "entro": x["entro"], "goles": x["goles"], "pagina": None}
            for k in ("puestos", "puestosEntro"):
                if k in x:
                    f[k] = dict(x[k])
            # (la línea y el lugar de esa fila, si la revista los da mal: Burella,
            # River 1992, que entró de arquero por un delantero)
            arreglo = MISMO_JUGADOR.get(anio, {}).get(x["jugador"], {})
            for k in ("linea", "puestos", "puestosEntro"):
                if k in arreglo:
                    f[k] = arreglo[k] if k == "linea" else dict(arreglo[k])
            if "prom" in x:
                f["prom"] = x["prom"]
                f["calif"] = x["calif"]
            if x["jugador"] != nombre:
                ORIGEN.setdefault((anio, nombre), []).append(
                    {"forma": x["jugador"], "linea": f["linea"], "pj": f["pj"], "goles": f["goles"], "puestos": dict(f.get("puestos", {})), "puestosEntro": dict(f.get("puestosEntro", {}))}
                )
            g = juntas.get((x["abrev"], nombre))
            if g is not None:
                parte = lambda y, forma: {"forma": forma, **{k: y.get(k) for k in ("linea", "pj", "titular", "entro", "goles", "prom", "calif")}}  # noqa: E731
                pk = (anio, x["abrev"], nombre)
                if pk not in PARTES:
                    PARTES[pk] = [parte(g, g["_forma"])]
                PARTES[pk].append(parte(f, x["jugador"]))
                # La otra forma del mismo jugador en el mismo club: una sola fila
                # (la línea, la de más partidos; el promedio, por los calificados)
                if f["pj"] > g["pj"]:
                    g["linea"] = f["linea"]
                for k in ("pj", "titular", "entro", "goles"):
                    g[k] += f[k]
                for k in ("puestos", "puestosEntro"):
                    if k in f:
                        d = g.setdefault(k, {})
                        for pu, v in f[k].items():
                            d[pu] = d.get(pu, 0) + v
                if "prom" in f:
                    c0 = g.get("calif", 0)
                    g["prom"] = (g.get("prom", 0) * c0 + f["prom"] * f["calif"]) / (c0 + f["calif"])
                    g["calif"] = c0 + f["calif"]
                if g["pj"] > pj_club[anio][x["abrev"]]:
                    raise SystemExit(f"El Gráfico {anio}: {nombre} ({x['abrev']}) con {g['pj']} partidos, más que su club")
            else:
                if f["pj"] > pj_club[anio][x["abrev"]]:
                    raise SystemExit(f"El Gráfico {anio}: {nombre} ({x['abrev']}) con {f['pj']} partidos, más que su club")
                juntas[(x["abrev"], nombre)] = f
                f["_forma"] = x["jugador"]
                filas.append(f)
            p = personas.setdefault(nombre, {"formas": set(), "nacimientos": Counter(), "lugares": Counter(), "debut": Counter(), "procedencia": [], "figura": set(), "filas": [], f"solo{anio}": True})
            p["formas"].add(nombre)
            if x.get("nacimiento") and not p["nacimientos"]:
                p["nacimientos"][x["nacimiento"]] += 1
            if x.get("lugar") and not p["lugares"]:
                p["lugares"][x["lugar"]] += 1
            if x.get("procedencia"):
                p["procedencia"].append((anio, x["procedencia"]))
            # (1998-99, los nuevos: de la guía del Clausura 1999)
            for k in ("altura", "peso"):
                if x.get(k):
                    p[k] = x[k]
            if not p["figura"]:
                p["figura"].add(None)
            if g is None:
                p["filas"].append(f)
        for g in juntas.values():
            del g["_forma"]
        sin_fila = set(MISMO_JUGADOR.get(anio, {})) - formas_usadas
        if sin_fila:
            raise SystemExit(f"eg-mismo-jugador.json: {anio}, sin su fila: {sorted(sin_fila)}")
    faltan = set(CORRECCIONES) - usadas
    if faltan:
        raise SystemExit(f"El Gráfico: correcciones sin su fila: {sorted(faltan)}")
    for n, p in personas.items():
        if len(p["figura"]) > 1:
            avisos.append(f"{n}: la planilla lo marca de las dos formas en 1967-1989; queda 'Sí'")
        p["figura"] = "Sí" in p["figura"]
        # El nacimiento: el año que más se repite; si empatan, el de un debut
        # entre los 16 y los 24 años
        deb = min((a for a, _ in p["debut"]), default=min(f["temporada"] for f in p["filas"]) - 1)
        p["debutAnio"] = deb
        p["debutClub"] = p["debut"].most_common(1)[0][0][1] if p["debut"] else None
        if p["nacimientos"]:
            orden = sorted(p["nacimientos"].items(), key=lambda kv: (-kv[1], not 16 <= deb - kv[0] <= 24, abs(deb - kv[0] - 20)))
            p["nacimiento"] = orden[0][0]
            # (los que solo están en 1991-92 no tienen debut: el estimado no sirve de control)
            if not 14 <= deb - p["nacimiento"] <= 36 and not (any(k.startswith("solo") for k in p) and not p["debut"]):
                avisos.append(f"{n}: nacimiento {p['nacimiento']} y debut {deb}: no cuadra; se estima el nacimiento con el debut")
                p["nacimiento"] = None
        else:
            p["nacimiento"] = None
        p["lugar"] = p["lugares"].most_common(1)[0][0] if p["lugares"] else None
    return filas, personas, avisos


# País por el lugar de nacimiento ("Montevideo (Uruguay)", "Medellín
# (Colombia)", "Asunción (Parag.)"); sin país entre paréntesis, la Argentina
# (salvo las capitales de afuera escritas solas: "Montevideo", "Asunción")
PAISES = {"Uruguay": "Uruguay", "Urug.": "Uruguay", "Uru.": "Uruguay", "Paraguay": "Paraguay", "Parag.": "Paraguay", "Brasil": "Brasil",
          "Chile": "Chile", "Perú": "Perú", "Peru": "Perú", "Bolivia": "Bolivia", "Colombia": "Colombia", "Ecuador": "Ecuador",
          "Venezuela": "Venezuela", "México": "México", "Mexico": "México", "España": "España", "Italia": "Italia", "Francia": "Francia",
          "Portugal": "Portugal", "EE.UU.": "Estados Unidos", "Estados Unidos": "Estados Unidos", "Alemania": "Alemania",
          "Costa Rica": "Costa Rica", "Honduras": "Honduras", "Guatemala": "Guatemala", "Panamá": "Panamá", "Ghana": "Ghana",
          "Nigeria": "Nigeria", "Camerún": "Camerún", "Bulgaria": "Bulgaria", "Sudáfrica": "Sudáfrica"}
SOLAS = {"Montevideo": "Uruguay", "Asunción": "Paraguay", "Medellín": "Colombia", "Malawi": "Malaui"}


def pais(lugar):
    if not lugar:
        return "Argentina"
    m = re.search(r"\(([^()]+)\)\s*$", lugar)
    if m:
        return PAISES.get(m.group(1).strip(), "Argentina")
    return SOLAS.get(lugar.strip(), "Argentina")
