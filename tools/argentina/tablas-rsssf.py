# Tablas de posiciones 1990-2025 (desde el 11/12/2026; el usuario: "Hacé la
# carga con todos los campeones y las tablas desde 1988 hasta 2025"). 1988 y
# 1989 ya estaban, de los anuarios del usuario, y no se tocan.
#
# Fuentes (copia tal cual en data/argentina/tablas-historicas/fuente/):
# - rsssf/arghist-pro1980s.html ... arghist-pro2020s.html: las páginas "Final
#   Tables Argentina" de RSSSF que mandó el usuario (la de 1981-1990, para
#   1989/90, es la que enlazan las otras);
# - 2025-capturas-usuario.json: 2025, de las capturas del usuario.
# - wikipedia/copa-de-la-liga-AÑO.wikitext (desde el 11/12/2026; el usuario mandó
#   los links de las cinco ediciones: "Acá están todas las ediciones de la Copa
#   de la Liga"): la fase de zonas de las Copas de la Liga 2020-2024 (RSSSF no
#   las trae), un torneo más de su temporada; la de 2020 (Copa Diego Armando
#   Maradona, octubre de 2020 a enero de 2021), en 2020, con sus dos fases
#   sumadas. Como en 2025, sin la fase final (cuartos, semis y final): el
#   campeón de la Copa entra en "campeonesDeTorneo".
#
# Una tabla por temporada, con el año en que termina (como las carreras):
# 1990/91 → 1991. La temporada suma sus torneos (Apertura y Clausura;
# 2012/13 y 2013/14, Inicial y Final; 2014 suma también la Transición, como
# decidió el usuario el 01/12). Las páginas no traen las tablas de local y
# visitante: "sinLocalVisitante" (titulos.ts las deja en cero), ni las Copas
# de la Liga (2020-2024). "campeonesDeTorneo": los campeones de cada torneo
# de la temporada; el campeón de campeones.json tiene que ser uno de ellos
# (regla de 1967-1985: el de más puntos en el año). "final": las reales que
# traen las páginas (1991, 2013 y 2016).
#
# Desde la v3.7.2 las tablas 1990-2025 las escribe rsssf-planilla.py, con los
# partidos de la planilla de RSSSF del usuario (y local y visitante); esta
# herramienta sigue leyendo las páginas: rsssf-planilla.py toma de acá los
# torneos, sus campeones, las finales y los puntos descontados, y controla
# cada tabla nueva contra estas.
#
# Uso: python3 -I tools/argentina/tablas-rsssf.py (solo controla y muestra;
# --escribir escribía las tablas hasta la v3.7.1 y ya no se usa)
import csv, html, json, re, sys, unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
FU = DATOS / "tablas-historicas/fuente"
FILA = re.compile(r"^\s*(?:(\d+)\.)?\s*([^\d\s][^\d]*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\b\s*(?:\(([^)]*)\))?")


def lineas(f):
    raw = (FU / "rsssf" / f).read_bytes().decode("latin1")
    return html.unescape(re.sub(r"<[^>]*>", "", raw)).replace("\r", "").split("\n")


def tablas_de(f):
    """Todas las tablas de una página, en orden: [(línea, [filas])]."""
    L = lineas(f)
    out = []
    i = 0
    limpiar = lambda s: re.sub(r"^\s*(19|20)\d\d/(19|20)\d\d\s{2,}(?=\d+\.)", " ", s)
    while i < len(L):
        m2 = re.search(r"\s(1\.\s?\S.*)$", L[i])
        m = FILA.match(limpiar(L[i])) or (m2 and FILA.match(m2.group(1)))
        if m and m.group(1) == "1":
            filas = []
            j = i
            while j < len(L):
                mm = FILA.match(limpiar(L[j])) if j > i else m
                if not mm:
                    break
                filas.append({"posPagina": int(mm.group(1)) if mm.group(1) else filas[-1]["posPagina"], "club": mm.group(2).strip(), "pj": int(mm.group(3)), "g": int(mm.group(4)), "e": int(mm.group(5)), "p": int(mm.group(6)), "gf": int(mm.group(7)), "gc": int(mm.group(8)), "pts": int(mm.group(9)), "ciudad": (mm.group(10) or "").strip(), "mayusculas": mm.group(2).strip() == mm.group(2).strip().upper()})
                j += 1
            out.append((i + 1, filas))
            i = j
            continue
        i += 1
    return out


def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"\s+", " ", s).strip(" .")


# Abreviaturas del archivo (equipos.csv)
EQ = list(csv.DictReader(open(DATOS / "equipos.csv", encoding="utf8")))
ABREV = {e["abreviatura"] for e in EQ}


def abrev(nombre, ciudad=""):
    n = norm(nombre)
    # "Club Atlético Tucumán": sin esto, al sacar "club atletico" queda solo
    # "tucuman"
    if "atletico tucuman" in n:
        return "ATU"
    n = re.sub(r"^(club atletico|club|ca|c\.|cd|aa|acca|amsyd|amdpd|csyd|cs)\s+", "", n)
    n = re.sub(r"\s+(ac|sc|afbc|acc)$", "", n)
    c = norm(ciudad)
    reglas = [
        ("independiente rivadavia", "INR"), ("independiente", "IND"), ("river plate", "RIV"), ("boca juniors", "BOC"),
        ("atletico racing", "CAR"), ("racing club", "RAC"), ("san lorenzo", "SLO"), ("velez", "VEL"), ("estudiantes", "EST"),
        ("gimnasia y tiro", "GYT"), ("newell", "NOB"), ("rosario central", "ROS"), ("argentinos", "ARG"),
        ("ferro carril oeste", "FCO"), ("talleres", "TAL"), ("platense", "PLA"), ("chaco for ever", "CFE"),
        ("mandiyu", "MAN"), ("deportivo espanol", "CDE"), ("union", "UNI"), ("lanus", "LAN"), ("belgrano", "BEL"),
        ("quilmes", "QUI"), ("banfield", "BAN"), ("colon", "COL"), ("almagro", "ALM"), ("los andes", "AND"),
        ("chacarita", "CHA"), ("instituto", "INS"), ("rafaela", "RAF"), ("nueva chicago", "NCH"), ("olimpo", "OLI"),
        ("godoy cruz", "GOD"), ("tigre", "TIG"), ("arsenal", "ARS"), ("all boys", "ALL"), ("sarmiento", "SAR"),
        ("temperley", "TEM"), ("aldosivi", "ALD"), ("patronato", "PAT"), ("defensa y justicia", "DYJ"),
        ("central cordoba", "CCO"), ("barracas", "BAR"), ("riestra", "RIE"), ("atletico tucuman", "ATU"),
    ]
    if "gimnasia y esgrima" in n:
        if "la plata" in n or "lp" in n.split(" ") or "(lp)" in n or "la plata" in c:
            return "GIM"
        return "GJU"
    if n.startswith("huracan"):
        if "tres arroyos" in n:
            return "HTA"  # desde la v3.7.1 (antes, None: no estaba en el archivo)
        if n == "huracan c":
            return "HCO"
        return "HUR"
    if "san martin" in n:
        if "tucuman" in n or "(t)" in n or "tucuman" in c:
            return "SMT"
        if "san juan" in n or "(sj)" in n or "san juan" in c or "concepcion" in c:
            return "SMJ"
        raise ValueError(f"San Martín sin ciudad: {nombre} {ciudad}")
    # Desde la v3.7.1 están en el archivo (los creó el usuario en el juego;
    # antes, None)
    if "tiro federal" in n:
        return "TIR"
    if "crucero del norte" in n:
        return "CDN"
    for clave, a in reglas:
        if clave in n:
            assert a in ABREV, a
            return a
    raise ValueError(f"Club sin abreviatura: {nombre} ({ciudad})")



# Qué tabla de cada página va en cada temporada (número de línea de la tabla
# en la página, contando desde 1, tal como la lee tablas_de) y el campeón de
# cada torneo según la página (el de 2025, de las capturas)
P80, P90, P00, P10, P20 = (f"arghist-pro{d}s.html" for d in ("1980", "1990", "2000", "2010", "2020"))
def ac(s, a, c, ca, cc):
    return [(a, f"Apertura {s - 1}", ca), (c, f"Clausura {s}", cc)]
TEMPORADAS = {
    1990: [((P80, 1443),), "Campeonato 1989/90", "RIV"],
}
ESPEC = {1990: [([(P80, 1443)], "Campeonato 1989/90", "RIV")]}
for s, (pag, a, c, ca, cc) in {
    1991: (P90, 51, 81, "NOB", "BOC"), 1992: (P90, 212, 248, "RIV", "NOB"), 1993: (P90, 355, 393, "BOC", "VEL"),
    1994: (P90, 455, 496, "RIV", "IND"), 1995: (P90, 549, 588, "RIV", "SLO"), 1996: (P90, 644, 686, "VEL", "VEL"),
    1997: (P90, 751, 790, "RIV", "RIV"), 1998: (P90, 862, 903, "RIV", "VEL"), 1999: (P90, 955, 992, "BOC", "BOC"),
    2000: (P90, 1062, 1108, "RIV", "RIV"), 2001: (P00, 59, 84, "BOC", "SLO"), 2002: (P00, 196, 221, "RAC", "RIV"),
    2003: (P00, 330, 355, "IND", "RIV"), 2004: (P00, 460, 489, "BOC", "RIV"), 2005: (P00, 598, 623, "NOB", "VEL"),
    2006: (P00, 733, 758, "BOC", "BOC"), 2007: (P00, 864, 898, "EST", "SLO"), 2008: (P00, 1015, 1040, "LAN", "RIV"),
    2009: (P00, 1116, 1174, "BOC", "VEL"), 2010: (P00, 1268, 1319, "BAN", "ARG"), 2011: (P10, 65, 118, "EST", "VEL"),
    2012: (P10, 208, 261, "BOC", "ARS"),
}.items():
    ESPEC[s] = [([(pag, a)], f"Apertura {s - 1}", ca), ([(pag, c)], f"Clausura {s}", cc)]
ESPEC[2013] = [([(P10, 324)], "Inicial 2012", "VEL"), ([(P10, 377)], "Final 2013", "NOB")]
ESPEC[2014] = [([(P10, 468)], "Inicial 2013", "SLO"), ([(P10, 494)], "Final 2014", "RIV"), ([(P10, 587)], "Transición 2014", "RAC")]
ESPEC[2015] = [([(P10, 619)], "Campeonato 2015", "BOC")]
# 2016: dos zonas de 15 con una fecha de clásicos entre zonas; un solo torneo
# (así cierran ganados y perdidos) y el campeón sale de la final
ESPEC[2016] = [([(P10, 720), (P10, 736)], "Campeonato 2016 (zonas 1 y 2)", None)]
ESPEC[2017] = [([(P10, 803)], "Campeonato 2016/17", "BOC")]
ESPEC[2018] = [([(P10, 881)], "Superliga 2017/18", "BOC")]
ESPEC[2019] = [([(P10, 962)], "Superliga 2018/19", "RAC")]
ESPEC[2020] = [([(P10, 1032)], "Superliga 2019/20", "BOC")]
ESPEC[2021] = [([(P20, 59)], "Liga Profesional 2021", "RIV")]
ESPEC[2022] = [([(P20, 97)], "Liga Profesional 2022", "BOC")]
ESPEC[2023] = [([(P20, 137)], "Liga Profesional 2023", "RIV")]
ESPEC[2024] = [([(P20, 177)], "Liga Profesional 2024", "VEL")]
del TEMPORADAS

# Finales reales que traen las páginas (el campeón de la temporada sale de
# ahí y no de los puntos)
FINALES = {
    1991: {"nombre": "Final del campeonato 1990/91 (Newell's, campeón del Apertura, contra Boca, campeón del Clausura)", "equipos": ["NOB", "BOC"], "partidos": [[1, 0], [0, 1]], "penales": [3, 1], "ganador": "NOB", "detalle": "Ida en Rosario: Newell's 1-0 Boca; vuelta en Buenos Aires: Boca 1-0 Newell's; penales 3-1 para Newell's (RSSSF)."},
    2013: {"nombre": "Superfinal 2012/13 (Vélez, campeón del Inicial, contra Newell's, campeón del Final)", "equipos": ["VEL", "NOB"], "goles": [1, 0], "ganador": "VEL", "detalle": "Vélez 1-0 Newell's, en cancha neutral (RSSSF)."},
    2016: {"nombre": "Final del Campeonato 2016 (los primeros de cada zona)", "equipos": ["LAN", "SLO"], "goles": [4, 0], "ganador": "LAN", "detalle": "Lanús 4-0 San Lorenzo (RSSSF)."},
}
CAMPEONES_DE_TORNEO_2025 = ["PLA", "EST"]

# Copas de la Liga (Wikipedia): línea de cada "Tabla de posiciones inicio" de
# la fase de zonas, con el nombre de la zona; en 2020, primero la fase
# clasificatoria (6 grupos) y después la fase Campeonato y la Complementación
# (se suman: una fila por club, con la zona de la segunda fase)
WIKI = FU / "wikipedia"
COPAS = {
    2020: {
        "nombre": "Copa Diego Armando Maradona 2020",
        "campeon": "BOC",
        "fases": [
            [(346, "Grupo A"), (537, "Grupo B"), (732, "Grupo C"), (929, "Grupo D"), (1122, "Grupo E"), (1317, "Grupo F")],
            [(1515, "Campeonato A"), (1724, "Campeonato B"), (2194, "Complementación A"), (2405, "Complementación B")],
        ],
        "final": "Final: Boca 1-1 Banfield (5-3 por penales), el 17/01/2021. La fase final no se cuenta en la tabla.",
    },
    2021: {"nombre": "Copa de la Liga Profesional 2021", "campeon": "COL", "fases": [[(294, "A"), (375, "B")]], "final": "Final: Colón 3-0 Racing, el 04/06/2021. La fase final (cuartos, semis y final) no se cuenta en la tabla."},
    2022: {"nombre": "Copa de la Liga Profesional 2022", "campeon": "BOC", "fases": [[(324, "A"), (406, "B")]], "final": "Final: Boca 3-0 Tigre, el 22/05/2022. La fase final (cuartos, semis y final) no se cuenta en la tabla."},
    2023: {"nombre": "Copa de la Liga Profesional 2023", "campeon": "ROS", "fases": [[(316, "A"), (398, "B")]], "final": "Final: Platense 0-1 Rosario Central, el 16/12/2023. La fase final (cuartos, semis y final) y el desempate por el descenso no se cuentan en la tabla."},
    2024: {"nombre": "Copa de la Liga Profesional 2024", "campeon": "EST", "fases": [[(313, "A"), (395, "B")]], "final": "Final: Estudiantes 1-1 Vélez (4-3 por penales), el 05/05/2024. La fase final (cuartos, semis y final) no se cuenta en la tabla."},
}
# Errores de la página que se corrigen con otra tabla de la misma página
CORRECCIONES_COPA = {
    (2023, "RAC"): {
        "gf": 22,
        "nota": "La tabla de la zona B le da a Racing 21 goles a favor; la 'Tabla general de la temporada 2023' de la misma página, menos la Liga Profesional 2023 (RSSSF), da 22, y con 22 las dos zonas cierran (goles a favor = goles en contra). Va 22.",
    },
}
EQ_WIKI = re.compile(r"eq=(?:''')?\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")


def filas_copa(s):
    """Filas de la fase de zonas de la Copa de la Liga de la temporada s."""
    cfg = COPAS[s]
    t = (WIKI / f"copa-de-la-liga-{s}.wikitext").read_text(encoding="utf8").split("\n")
    fases = []
    for fase in cfg["fases"]:
        filas = {}
        for li, zona in fase:
            if "Tabla de posiciones inicio" not in t[li - 1]:
                raise SystemExit(f"Copa {s}: no hay tabla en la línea {li}")
            k = li
            while not t[k].startswith("{{Tabla de posiciones fin"):
                l = t[k]
                k += 1
                if not l.startswith("{{Tabla de posiciones equipo"):
                    continue
                d = {c: int(re.search(r"\|" + c + r"=(-?\d+)", l).group(1)) for c in ("pos", "g", "e", "p", "gf", "gc")}
                if re.search(r"\|(ajuste|pts|dp)=", l):
                    raise SystemExit(f"Copa {s}: ajuste de puntos sin leer: {l}")
                m = EQ_WIKI.search(l)
                club = (m.group(2) or m.group(1)).strip()
                a = abrev(club)
                if a in filas:
                    raise SystemExit(f"Copa {s}: {a} dos veces en la misma fase")
                corr = CORRECCIONES_COPA.get((s, a), {})
                for c in ("g", "e", "p", "gf", "gc"):
                    if c in corr:
                        d[c] = corr[c]
                filas[a] = {"club": club, "zona": zona, "posPagina": d["pos"], **{c: d[c] for c in ("g", "e", "p", "gf", "gc")}}
        fases.append(filas)
    if len(fases) > 1 and set(fases[0]) != set(fases[1]):
        raise SystemExit(f"Copa {s}: las dos fases no tienen los mismos clubes")
    out = []
    for a, r in fases[-1].items():
        x = dict(r)
        if len(fases) > 1:
            x["zona"] = f"{fases[0][a]['zona']} y {r['zona']}"
            for c in ("g", "e", "p", "gf", "gc"):
                x[c] += fases[0][a][c]
        x["pj"] = x["g"] + x["e"] + x["p"]
        x["pts"] = 3 * x["g"] + x["e"]
        x["ciudad"] = ""
        out.append(x)
    return out

# Lo que las páginas anotan debajo de cada tabla y explica por qué no cierra
# (partidos dados por perdidos, puntos descontados) o un error de la fuente.
# "perdidoPorAmbos": partidos que se dieron por perdidos a los dos; "desbalance":
# lo que sobra de ganados menos perdidos y de goles a favor menos en contra,
# además de los perdidos por ambos; "descuentos": puntos descontados por club.
NOTAS = {
    (1990, "Campeonato 1989/90"): {
        "perdidoPorAmbos": 1,
        "descuentos": {"TAL": 2, "ROS": 2, "NOB": 2},
        "nota": "RSSSF: 'Instituto 4-2 Talleres (COR), abandoned. Talleres (COR), 2 points deducted' y 'Rosario Central 1-0 Newell's Old Boys abandoned and match awarded 0-1 against both teams. Both teams had 2 points deducted'.",
    },
    (1991, "Apertura 1990"): {
        "perdidoPorAmbos": 1,
        "nota": "RSSSF: 'Boca Juniors 0-1 San Lorenzo de Almagro, suspended at 45'. Later, both teams lost the match (0-1)'.",
    },
    (1992, "Clausura 1992"): {"descuentos": {"QUI": 2}, "nota": "RSSSF: 'Quilmes: 2 points deducted'."},
    (1993, "Apertura 1992"): {"descuentos": {"RIV": 2, "SMT": 2}, "nota": "RSSSF: 'River Plate and San Martín (T): 2 points deducted'."},
    (1995, "Apertura 1994"): {"descuentos": {"TAL": 2}, "nota": "RSSSF: 'Talleres (C): 2 points deducted'."},
    (1998, "Apertura 1997"): {
        "perdidoPorAmbos": 1,
        "nota": "RSSSF: 'San Lorenzo de Almagro 0-0 Huracán (BA): suspended at 22'. Later, both teams lost the points (0-1)'.",
    },
    (1999, "Clausura 1999"): {
        "desbalance": {"ganadosMenosPerdidos": -1, "golesMenosRecibidos": -1},
        "descuentos": {"COL": 3},
        "nota": "RSSSF: 'Colón 0-0 Unión (SF) abandoned at 63'. Later, it was awarded 0-0 to Unión (SF) and 0-1 to Colón' (una derrota de Colón sin ganador y un empate de Unión sin el del rival) y 'Colón: 3 points deducted'.",
    },
    (2000, "Apertura 1999"): {
        "descuentos": {"SLO": 3, "VEL": 3, "INS": 3, "BEL": 3},
        "nota": "RSSSF: San Lorenzo, Vélez, Instituto y Belgrano, 3 puntos descontados cada uno por incidentes.",
    },
    (2000, "Clausura 2000"): {"descuentos": {"BOC": 3, "LAN": 3}, "nota": "RSSSF: Boca y Lanús, 3 puntos descontados cada uno por incidentes."},
    (2001, "Clausura 2001"): {"descuentos": {"AND": 3}, "nota": "RSSSF: 'Los Andes (Lomas de Zamora): 3 points deducted'."},
    (2004, "Apertura 2003"): {"descuentos": {"CHA": 3}, "nota": "RSSSF: 'Chacarita Juniors 3 points deducted'."},
    (2005, "Clausura 2005"): {
        "perdidoPorAmbos": 1,
        "desbalance": {"golesMenosRecibidos": -1},
        "nota": "RSSSF: 'Almagro awd Boca Juniors [abandoned at 3-2; both teams lost points, awarded 2-3 Boca Juniors and Almagro 0-2]' (los dos perdieron, con un gol en contra de más que lo normal).",
    },
    (2014, "Inicial 2013"): {"descuentos": {"COL": 6}, "nota": "RSSSF: 'Colón 6 points deducted due to a debt claimed by Atlante (Mexico) to FIFA'."},
    (2014, "Transición 2014"): {
        "desbalance": {"golesMenosRecibidos": 1},
        "nota": "Error de la página: los goles a favor suman uno más que los goles en contra (sin nota que lo explique; no se puede saber en qué fila está). Se deja tal cual.",
    },
    (2018, "Superliga 2017/18"): {
        "descuentos": {"NOB": 1, "ARS": 2, "OLI": 1},
        "nota": "RSSSF: Arsenal 2 puntos y Olimpo 1 descontados; Newell's, 1 (lo que fijó el TAS el 28/06/2019).",
    },
}


def filas_rsssf(pag, li):
    for l, filas in tablas_de(pag):
        if l == li:
            return filas
    raise SystemExit(f"{pag}: no hay tabla en la línea {li}")


def armar():
    pv_de = lambda s: 3 if s >= 1996 or s == 1989 else 2
    camp = {x["temporada"]: x for x in json.load(open(DATOS / "campeones.json"))["temporadas"]}
    salida, avisos = {}, []
    for s in range(1990, 2026):
        pv = pv_de(s)
        torneos = []
        if s == 2025:
            cap = json.load(open(FU / "2025-capturas-usuario.json"))
            for clave, nombre in (("apertura", "Apertura 2025"), ("clausura", "Clausura 2025")):
                filas = []
                for z in ("zonaA", "zonaB"):
                    for r in cap[clave][z]:
                        filas.append({"zona": "A" if z == "zonaA" else "B", "posZona": r["pos"], "club": r["club"], "pj": r["pj"], "g": r["pg"], "e": r["pe"], "p": r["pp"], "gf": r["gf"], "gc": r["gc"], "pts": r["pts"], "ciudad": ""})
                torneos.append((nombre, None, filas, "capturas"))
        else:
            for partes, nombre, campeon in ESPEC[s]:
                filas = []
                for k, (pag, li) in enumerate(partes):
                    fs = filas_rsssf(pag, li)
                    if len(partes) > 1:
                        for r in fs:
                            r["zona"] = str(k + 1)
                    filas += fs
                torneos.append((nombre, campeon, filas, "rsssf"))
            if s in COPAS:
                torneos.append((COPAS[s]["nombre"], None, filas_copa(s), "wikipedia"))
        tors = []
        for nombre, campeon, filas, origen in torneos:
            pj = {r["pj"] for r in filas}
            if len(pj) != 1:
                avisos.append(f"{s} {nombre}: partidos jugados distintos {sorted(pj)}")
            out, vistos, pos_ant = [], set(), 0
            for i, r in enumerate(filas):
                a = abrev(r["club"], r["ciudad"])
                if a is not None:
                    if a in vistos:
                        raise SystemExit(f"{s} {nombre}: {a} dos veces")
                    vistos.add(a)
                g = {k: r[k] for k in ("pj", "g", "e", "p", "gf", "gc", "pts")}
                if g["g"] + g["e"] + g["p"] != g["pj"]:
                    raise SystemExit(f"{s} {nombre} {r['club']}: no cierran los partidos")
                fila = {"pos": None, "club": r["club"], "abbrev": a, "general": g}
                if "zona" in r:
                    fila["zona"] = r["zona"]
                    if origen == "capturas":
                        fila["pos"] = r["posZona"]
                    if origen == "wikipedia":
                        fila["pos"] = r["posPagina"]
                d = pv * g["g"] + g["e"] - g["pts"]
                if d:
                    fila["descuento"] = d
                out.append(fila)
            # Posiciones: las de la página (dentro de cada zona; los empatados,
            # con la del primero, como la página); las de 2025, las de las
            # capturas
            if origen == "rsssf":
                for f, r in zip(out, filas):
                    f["pos"] = r["posPagina"]
            G = sum(f["general"]["g"] for f in out) - sum(f["general"]["p"] for f in out)
            GF = sum(f["general"]["gf"] for f in out) - sum(f["general"]["gc"] for f in out)
            tor = {"nombre": nombre}
            if campeon:
                mx = max(f["general"]["pts"] for f in out)
                pc = next(f["general"]["pts"] for f in out if f["abbrev"] == campeon)
                if pc == mx:
                    tor["campeon"] = campeon
                else:
                    avisos.append(f"{s} {nombre}: el campeón {campeon} no es el de más puntos ({pc} y {mx})")
            nota = dict(NOTAS.get((s, nombre), {}))
            if origen == "wikipedia":
                corr = [c["nota"] for (cs, _), c in CORRECCIONES_COPA.items() if cs == s]
                nota["nota"] = " ".join([f"Wikipedia, '{nombre}' (página que mandó el usuario el 11/12/2026; copia en tablas-historicas/fuente/wikipedia/): fase de zonas.", COPAS[s]["final"], *corr])
            for k in ("perdidoPorAmbos", "desbalance", "nota"):
                if k in nota:
                    tor[k] = nota[k]
            n = nota.get("perdidoPorAmbos", 0)
            db = nota.get("desbalance", {})
            if G != -2 * n + db.get("ganadosMenosPerdidos", 0) or GF != -2 * n + db.get("golesMenosRecibidos", 0):
                avisos.append(f"{s} {nombre}: ganados − perdidos {G}, goles a favor − en contra {GF} (perdidos por ambos {n}, desbalance {db})")
            desc = {f["abbrev"] or f["club"]: f["descuento"] for f in out if "descuento" in f}
            if desc != nota.get("descuentos", {}):
                avisos.append(f"{s} {nombre}: descuentos {desc}, anotados {nota.get('descuentos', {})}")
            tor["filas"] = out
            tors.append(tor)
        tabla = {
            "temporada": s,
            "puntosPorVictoria": pv,
            "fuente": "Capturas del usuario (11/12/2026), tablas de la fase regular del Apertura y el Clausura 2025: tablas-historicas/fuente/2025-capturas-usuario.json" if s == 2025 else "RSSSF, 'Argentina - Final Tables' (páginas que mandó el usuario el 11/12/2026, copia en tablas-historicas/fuente/rsssf/), con tools/argentina/tablas-rsssf.py" + ("; la Copa de la Liga, de Wikipedia (página que mandó el usuario el 11/12/2026, copia en tablas-historicas/fuente/wikipedia/)" if s in COPAS else ""),
            "sinLocalVisitante": True,
        }
        cdt = CAMPEONES_DE_TORNEO_2025 if s == 2025 else [c for _, _, c in ESPEC[s] if c]
        if s in COPAS:
            cdt = cdt + [COPAS[s]["campeon"]]
        if s in FINALES:
            tabla["final"] = FINALES[s]
        else:
            tabla["campeonesDeTorneo"] = cdt
        c = camp.get(s, {}).get("campeon")
        if c is None:
            avisos.append(f"{s}: sin campeón en campeones.json")
        elif s in FINALES:
            if FINALES[s]["ganador"] != c:
                avisos.append(f"{s}: el campeón de campeones.json ({c}) no ganó la final")
        elif c not in cdt:
            avisos.append(f"{s}: el campeón de campeones.json ({c}) no ganó ningún torneo {cdt}")
        tabla["torneos"] = tors
        salida[s] = tabla
    return salida, avisos


if __name__ == "__main__":
    salida, avisos = armar()
    for s, t in salida.items():
        print(s, " · ".join(f"{x['nombre']} ({len(x['filas'])}{', ' + x['campeon'] if 'campeon' in x else ''})" for x in t["torneos"]), "· final" if "final" in t else f"· campeones de torneo {t['campeonesDeTorneo']}")
    print(f"\n{len(avisos)} avisos")
    for a in avisos:
        print(" -", a)
    if "--escribir" in sys.argv:
        raise SystemExit("Desde la v3.7.2 las tablas las escribe rsssf-planilla.py (con local y visitante): no escribo nada")
        if avisos:
            raise SystemExit("Hay avisos: no escribo nada")
        for s, t in salida.items():
            (DATOS / f"tablas-historicas/{s}.json").write_text(json.dumps(t, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
        print(f"Escritas {len(salida)} tablas ({min(salida)}-{max(salida)})")
