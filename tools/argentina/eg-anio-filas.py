# Una temporada de El Gráfico desde el anuario del usuario (desde 1999/00;
# 31/12/2026), con el método de eg-1999-filas.py: la planilla
# tablas-historicas/fuente/el_grafico_apertura_1998_a_clausura_2000.xlsx (las
# ediciones semanales, partido por partido) → una fila por jugador y club, para
# anuario_eg.py. Solo lee las planillas. 1998/99 no pasa por acá: es la que ya
# revisó el usuario (eg-1999-filas.py, con la planilla de esa entrega). Uso:
#
#   python3 -I tools/argentina/eg-anio-filas.py AÑO [SALIDA.json] [INFORME.md]
#   (por defecto historicos/eg-AÑO-filas.json y
#   tablas-historicas/fuente/CARPETA/cruza.md; las temporadas, en TEMPORADAS)
#
# - Quién es cada uno: el "ID jugador" de la planilla. Hasta 1811, la ficha del
#   anuario 1989-97. Los demás, el jugador que ese ID ya es en las temporadas
#   anteriores de la planilla (eg-1999-filas.json...: así cada uno conserva el
#   nombre que le puso el usuario y su pid); si no está, por el nombre entre los
#   de El Gráfico, y si no cuadra ninguno, nuevo. A_MANO y NO_ES, a mano.
# - Partidos sin formación en la revista (o suspendidos y completados otro
#   día): "extras", los autores de los goles según RSSSF (la planilla de RSSSF
#   del usuario, premios/fuente/rsssf-goles-1990-2025.json), con su partido.
#   Los demás que jugaron no se saben.
# - Línea, puestos (lugar en la formación), nacimiento, altura, peso y
#   procedencia: como en eg-1999-filas.py.
import itertools
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anuario_eg  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
# extras: (torneo, partido, club, ID de la planilla, titular, goles, de penal)
TEMPORADAS = {
    2000: {
        "torneos": ("Apertura 1999", "Clausura 2000"), "carpeta": "1999-00", "planilla": "el_grafico_apertura_1998_a_clausura_2000.xlsx",
        # Newell's 4-1 Chacarita (18ª) e Instituto 3-1 Gimnasia de Jujuy (19ª),
        # en ninguna edición; Chacarita 2-2 Vélez (15ª), suspendido a los 22' y
        # completado el 24/02/2000: Parisi y Camps no estaban en los 22'
        "extras": [
            ("Apertura 1999", "NOB-CHA", "Newell's Old Boys", 1576, 1, 2, 0), ("Apertura 1999", "NOB-CHA", "Newell's Old Boys", 1409, 1, 1, 1),
            ("Apertura 1999", "NOB-CHA", "Newell's Old Boys", 1572, 1, 1, 0), ("Apertura 1999", "NOB-CHA", "Chacarita Juniors", 1510, 1, 1, 0),
            ("Apertura 1999", "INS-GJU", "Instituto (Córdoba)", "Corti", 1, 3, 0), ("Apertura 1999", "INS-GJU", "Gimnasia y Esg. (Jujuy)", "Juárez", 1, 1, 0),
            ("Apertura 1999", "CHA-VEL", "Chacarita Juniors", 2533, 0, 1, 0), ("Apertura 1999", "CHA-VEL", "Vélez Sarsfield", 1075, 0, 1, 0),
        ],
    },
}
ANIO = int(sys.argv[1])
CONF = TEMPORADAS[ANIO]
SALIDA = sys.argv[2] if len(sys.argv) > 2 else str(DATOS / f"historicos/eg-{ANIO}-filas.json")
INFORME = sys.argv[3] if len(sys.argv) > 3 else str(DATOS / f"tablas-historicas/fuente/{CONF['carpeta']}/cruza.md")
NUEVA = DATOS / "tablas-historicas/fuente" / CONF["planilla"]
PLANILLA = DATOS / "tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx"
TORNEOS = CONF["torneos"]
LINEAS = ["ARQ", "DEF", "MED", "ATA"]
LINEA_PUESTO = {"Arquero": "ARQ", "Defensor": "DEF", "Volante": "MED", "Delantero": "ATA"}
# ID de la planilla → nombre del jugador de El Gráfico (o nuevo, "APELLIDO,
# Nombres"), con el porqué
NUEVO = "nuevo (la planilla, a mano)"
A_MANO = {
    2000: {
        # El Gráfico 4166 y 4192: "ALONSO, Diego" (una nota lo llama Daniel)
        2544: ("ALONSO, Diego", NUEVO),
        # Javier, no Juan Angel Molina (Gimnasia, 1997)
        2576: ("MOLINA, Javier", NUEVO),
        # nacido en Córdoba en 1976; el de Belgrano es Diego Alejandro (1975)
        2622: ("ALARCON, Diego Fernando", NUEVO),
        # el de Gimnasia de Jujuy y el de Rosario Central, en la misma fecha
        # del Apertura (la 10ª y la 13ª): son dos
        2604: ("ARIAS, Federico (GJU)", NUEVO),
        # "Osorio González" y "A. Osorio"; El Gráfico 4211: Alejandro, chileno
        2670: ("OSORIO GONZÁLEZ, Alejandro", NUEVO),
        2726: ("DI LORENZO", NUEVO),
        # sin nombre en la revista (con la inicial, podían ser Fabián Oscar o
        # Favio Damián Fernández, Rafael Norberto Díaz y Marcelo Delgado)
        2711: ("FERNÁNDEZ, F.", NUEVO), 2717: ("DÍAZ, R.", NUEVO), 2739: ("DELGADO, M.", NUEVO),
        # la guía: llegaron de Boca (debut 31/05/1998) y de Gimnasia y Tiro
        # (debut 13/09/1997), donde jugaron en 1997-98
        2539: ("FLORENTIN", "El Gráfico 1998 (solo el apellido; la guía: debut en Boca el 31/05/1998)"),
        2517: ("CERVERA", "El Gráfico 1998 (solo el apellido; la guía: llegó de Gimnasia y Tiro)"),
    },
}.get(ANIO, {})
# Lo que la revista dice en una nota (hoja "Datos sueltos") de los que no están
# en las guías: el país (Javier Delgado, uruguayo; Esteban Valencia, chileno;
# Alejandro Osorio González, chileno, 4211) y la edad (Diego González, 19 años
# el 07/03/2000)
LUGAR_A_MANO = {2000: {2668: "(Uruguay)", 2669: "(Chile)", 2670: "(Chile)"}}.get(ANIO, {})
NAC_A_MANO = {2000: {2671: 1980}}.get(ANIO, {})
# ID de la planilla que en una temporada anterior quedó en otro jugador: no
# vale (2510, Maximiliano Pellegrino: los dos partidos de 1998/99 eran de
# Mauricio, con ese ID en la entrega anterior)
NO_ES = {2510}
# (ID partido, club, jugador de la planilla) → ID del que fue en realidad (el
# usuario corrige a la revista o a la planilla en un partido)
EN_PARTIDO = {}


def sin(x):
    return "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn").upper()


def palabras(x):
    return [w for w in re.split(r"[\s,.]+", sin(x)) if w]


# La misma tabla que eg-1992.py y eg-1998-filas.py (lugar en la formación por
# los grupos)
def puestos_formacion(tam):
    if sum(tam) != 11 or tam[0] != 1 or len(tam) < 4:
        return None
    resto = list(tam[1:])
    d, resto = ([resto[0]], resto[1:]) if resto[0] >= 3 else (resto[:2], resto[2:])
    if len(resto) < 2 or resto[-1] > 3:
        return None
    ata, medio = resto[-1], resto[:-1]
    if len(d) == 2 and d[0] == 1:
        defensa = ["FC"] + {4: ["GF", "FC", "PF", "GF"], 3: ["GF", "PF", "GF"], 2: ["FC", "PF"]}.get(d[1], [None] * d[1])
    elif d == [2, 2]:
        defensa = ["FC", "PF", "GF", "GF"]
    else:
        defensa = {4: ["GF", "FC", "PF", "GF"], 3: ["FC", "FC", "PF"], 5: ["GF", "FC", "FC", "PF", "GF"]}.get(sum(d))
    if defensa is None or None in defensa:
        return None
    eng = len(medio) >= 2 and medio[-1] == 1
    piv = len(medio) >= 2 and medio[0] == 1
    m = sum(medio) - eng - piv
    if medio == [2, 2]:
        centro = ["G", "G", "X", "X"]
    elif m == 1:
        centro = ["X"] if piv else ["G"]
    elif m == 2:
        centro = ["SG", "X"] if piv else ["G", "SG"] if eng else ["G", "X"]
    elif m == 3:
        centro = ["SG", "X", "SG"] if piv else ["SG", "G", "SG"]
    elif m == 4:
        centro = ["SG", "SG", "X", "SG"] if piv else ["SG", "G", "SG", "SG"] if eng else ["SG", "G", "X", "X"]
    elif m == 5:
        centro = ["GF", "SG", "G", "X", "GF"] if len(defensa) <= 3 else ["SG", "SG", "G", "X", "SG"]
    elif m == 0:
        centro = []
    else:
        return None
    centro = (["G"] if piv else []) + centro + (["PG"] if eng else [])
    ataque = {1: ["F"], 2: ["F", "F"], 3: ["SF", "F", "SF"]}[ata]
    return ["C"] + defensa + centro + ataque


def particion(conocidas):
    """Lugares 2 a 11 → línea (1 defensa, 2 medio, 3 ataque), sin bajar de
    línea: la que menos contradice a los que tienen línea; empate, la más
    cerca de una 4-4-2 (como eg-1998-filas.py, pero solo con los dibujos de la
    época: de 3 a 5 defensores, de 3 a 5 volantes y de 1 a 3 delanteros; en
    1997-98 salían 3-6-1, 2-6-2, 6-2-2 o 4-2-4 por un volante de la guía que
    jugaba de delantero, como Sava en Gimnasia, y esos partidos quedaban sin
    puestos)."""
    tipico = [1, 1, 1, 1, 2, 2, 2, 2, 3, 3]
    mejor = None
    for a in range(3, 6):
        for b in range(a + 3, a + 6):
            x = [1] * a + [2] * (b - a) + [3] * (10 - b)
            if not 1 <= 10 - b <= 3:
                continue
            costo = (sum(1 for v, y in zip(conocidas, x) if v is not None and v != y), sum(abs(t - y) for t, y in zip(tipico, x)))
            if mejor is None or costo < mejor[0]:
                mejor = (costo, x)
    return mejor[1], mejor[0][0]


def hoja(wb, nombre):
    filas = list(wb[nombre].iter_rows(values_only=True))
    cab = filas[0]
    return [dict(zip(cab, r)) for r in filas[1:] if r and any(v is not None for v in r)]


# --- El Gráfico hasta 1997-98 (anuario_eg.py, con 1991-92 y 1997-98)
wa = openpyxl.load_workbook(DATOS / "tablas-historicas/fuente/anuarios_1967_1989_parte2.xlsx", read_only=True, data_only=True)
N67 = {r[3] for r in wa["Jugadores"].iter_rows(min_row=2, values_only=True) if r and r[3]}
_, personas, _ = anuario_eg.leer(PLANILLA, N67, hasta=ANIO - 1)
canon = {f: n for n, p in personas.items() for f in p["formas"]}
info = {}
for n, p in personas.items():
    fs = sorted(p["filas"], key=lambda f: f["temporada"])
    ult = fs[-1]["temporada"]
    clubes_98 = {f["abrev"] for f in fs if f["temporada"] == ANIO - 1}
    info[n] = {"ultima": ult, "linea": Counter(f["linea"] for f in fs if f["temporada"] == ult).most_common(1)[0][0], "clubes98": clubes_98,
               "nac": p.get("nacimiento"), "clubesUlt": {f["abrev"] for f in fs if f["temporada"] == ult}, "conComa": "," in n}
POR_APELLIDO = defaultdict(list)
for n in personas:
    POR_APELLIDO[" ".join(palabras(n.partition(",")[0]))].append(n)
wv = openpyxl.load_workbook(PLANILLA, read_only=True, data_only=True)
por_ficha = {}
for r in wv["Fichas"].iter_rows(min_row=2, values_only=True):
    if r and r[0]:
        por_ficha[r[7]] = canon[r[5]]
clubes = json.load(open(DATOS / "clubes-anuarios.json"))["clubes"]

# --- La planilla nueva
wn = openpyxl.load_workbook(NUEVA, read_only=True, data_only=True)
JUG = [r for r in hoja(wn, "Jugadores") if r["Torneo"] in TORNEOS]
FO = [r for r in hoja(wn, "Formaciones") if r["Torneo"] in TORNEOS]
PUN = [r for r in hoja(wn, "Puntajes") if r["Torneo"] in TORNEOS]
linea_pun = {}
for r in PUN:
    if r["Puesto"] in LINEA_PUESTO:
        linea_pun[(r["Torneo"], r["Club"], r["ID jugador"])] = LINEA_PUESTO[r["Puesto"]]
# La guía de la revista de esos dos torneos manda sobre la ficha del anuario
# 1989-97, que es de varios años antes (31/12/2026: Raúl Estévez, volante en la
# ficha y delantero en las guías de 1999/00); si una sola de las dos lo trae, vale
# para los dos torneos en ese club
guia_lin = defaultdict(dict)
for r in hoja(wn, "Guías"):
    if r["Torneo"] in TORNEOS and r["Puesto"] in LINEA_PUESTO and r["ID jugador"]:
        guia_lin[(r["Club"], r["ID jugador"])][r["Torneo"]] = LINEA_PUESTO[r["Puesto"]]
for (club_, id_), g_ in guia_lin.items():
    for t_ in TORNEOS:
        linea_pun[(t_, club_, id_)] = g_.get(t_) or next(iter(g_.values()))
# Lo que la planilla dice de cada ID (los dos torneos juntos)
# Procedencia de la guía → el nombre del club en el archivo (equipos.csv o la
# forma que ya usan otros jugadores; Central Córdoba es el de Santiago por
# Juan Domingo Contreras, y Juventud Unida, el de San Miguel por Zagharián)
PROCEDENCIA = {
    "River": "Club Atlético River Plate", "Independiente": "Club Atlético Independiente", "All Boys": "Club Atlético All Boys",
    "Almirante Brown": "Club Atlético Almirante Brown", "Nueva Chicago": "Club Atlético Nueva Chicago", "Quilmes": "Quilmes Atlético Club",
    "Morón": "Club Deportivo Morón", "Instituto (Córdoba)": "Instituto Atlético Central Córdoba", "Instituto de Córdoba": "Instituto Atlético Central Córdoba",
    "Estudiantes (BA)": "Club Atlético Estudiantes (Caseros)", "Cipolletti (Río Negro)": "Club Cipolletti", "San Martín (Tucumán)": "Club Atlético San Martín (Tucumán)",
    "San Miguel": "Club Atlético San Miguel", "Luján": "Club Luján", "Juventud Unida": "Club Deportivo y Social Juventud Unida",
    "Central Córdoba": "Club Atlético Central Córdoba (Santiago del Estero)", "Cañuelas": "Cañuelas Fútbol Club", "Rayo Vallecano (España)": "Rayo Vallecano",
    "Universitario (Perú)": "Universitario de Deportes", "Bolívar (Bolivia)": "Club Bolívar", "Alianza Lima (Perú)": "Alianza Lima", "Nacional (Uruguay)": "Club Nacional de Football",
    "Olimpia (Paraguay)": "Club Olimpia", "Huachipato (Chile)": "Huachipato", "Nuñorco (Tucumán)": "Ñuñorco", "Unión Florida (Córdoba)": "Club Unión Florida (Córdoba)",
    "Gral. Belgrano (La Pampa)": "General Belgrano (Santa Rosa)", "Shimitsu Pulse (Japón)": "Shimizu S-Pulse (Japón)", "Club Villa Carlos Paz (Cba)": "Club Villa Carlos Paz (Córdoba)",
    "Banco de Córdoba (Cba)": "Banco de Córdoba (Córdoba)",
    # (1999/00)
    "Aldosivi": "Club Atlético Aldosivi", "Aldosivi (Mar del Plata)": "Club Atlético Aldosivi", "Atlético Nacional (Colombia)": "Atlético Nacional",
    "Atlético Rafaela": "Asociación Mutual Social y Deportiva Atlético de Rafaela", "Bella Vista (Uruguay)": "Club Atlético Bella Vista",
    "D. Municipal (Perú)": "Deportivo Municipal (Lima)", "Defensa y Justicia": "Club Social y Deportivo Defensa y Justicia",
    "Deportivo Cali (Colombia)": "Asociación Deportivo Cali", "El Porvenir": "Club El Porvenir", "Instituto (Cba)": "Instituto Atlético Central Córdoba",
    "Inter (Italia)": "Football Club Internazionale Milano", "J. Antoniana (Salta)": "Club Juventud Antoniana", "Peñarol (Uruguay)": "Club Atlético Peñarol",
    "R. Central": "Rosario Central", "River Plate": "Club Atlético River Plate", "River Plate (Uruguay)": "Club Atlético River Plate (Montevideo)",
    "S. Cristal (Perú)": "Sporting Cristal", "Sportivo Belgrano (Cba.)": "Club Sportivo Belgrano", "U. San Vicente (Córdoba)": "Club Unión San Vicente (Córdoba)",
    "UNAM (México)": "Pumas UNAM", "Chacarita": "Chacarita Juniors", "Alas Argentinas (Córdoba)": "Alas Argentinas (Córdoba)",
}
# Las guías de cada torneo (peso, altura, procedencia), para los nuevos; las del
# año primero
GUIA = {}
GUIAS = hoja(wn, "Guías")
for r in sorted(GUIAS, key=lambda r: r["Torneo"] not in TORNEOS):
    if r["ID jugador"] is not None:
        g = GUIA.setdefault(r["ID jugador"], dict(r))
        for k in ("Altura (m)", "Peso (kg)", "Procedencia", "Fecha de nacimiento", "Lugar de nacimiento"):
            if g[k] is None:
                g[k] = r[k]
por_id = defaultdict(lambda: {"nombres": Counter(), "figura": set(), "completo": set(), "clubes": set(), "torneos": set(), "nac": set(), "lugar": set(), "pj": 0, "lineas": Counter()})
for r in JUG:
    x = por_id[r["ID jugador"]]
    x["nombres"][r["Jugador"]] += r["PJ"] or 0
    for f in (r["Como figura en la revista"] or "").split(" / "):
        if f:
            x["figura"].add(f)
    if r["Nombre completo"]:
        x["completo"].add(r["Nombre completo"])
    x["clubes"].add(clubes[r["Club"]])
    x["torneos"].add((r["Torneo"], r["Club"]))
    if r["Fecha de nacimiento"]:
        x["nac"].add(r["Fecha de nacimiento"].year)
    if r["Lugar de nacimiento"]:
        x["lugar"].add(re.sub(r",\s*\d+ años$", "", r["Lugar de nacimiento"]))
    x["pj"] += r["PJ"] or 0
    li = linea_pun.get((r["Torneo"], r["Club"], r["ID jugador"]))
    if li:
        x["lineas"][li] += r["PJ"] or 1


# "APELLIDO, Nombres" de la guía del Clausura y de los planteles (la revista
# separa ahí el apellido: "CAMBIASSO, Esteban Matías", "MOREL, Claudio")
COMA = defaultdict(Counter)
for h in ("Guías", "Planteles"):
    for r in GUIAS if h == "Guías" else hoja(wn, h):
        for col in ("Jugador (como figura)", "Jugador"):
            v = r.get(col)
            if r.get("ID jugador") is not None and isinstance(v, str) and "," in v and v.partition(",")[0].strip():
                COMA[r["ID jugador"]][v.partition(",")[0].strip()] += 1
for r in JUG:
    if "," in r["Jugador"]:
        COMA[r["ID jugador"]][r["Jugador"].partition(",")[0].strip()] += 1


def separar(completo, apellido):
    """El nombre completo partido donde empieza el apellido que da la revista
    (las iniciales del apellido, "F. DI ALESSIO", valen por la palabra de
    antes); None si no cuadra."""
    w = completo.split()
    aw = apellido.replace(".", ". ").split()
    ini = [p for p in aw if len(p.rstrip(".")) == 1 and p.endswith(".")]
    resto = [p for p in aw if p not in ini]
    if not resto:
        return None
    for i in range(len(w)):
        if sin(w[i]) == sin(resto[0]) and [sin(p) for p in w[i:i + len(resto)]] == [sin(p) for p in resto]:
            j = i
            for p in reversed(ini):
                if j > 0 and sin(w[j - 1])[0] == sin(p)[0]:
                    j -= 1
            if j == 0:
                return None
            return " ".join(w[j:]), " ".join(w[:j])
    return None


def nombre_nuevo(x, id_=None):
    """'APELLIDO, Nombres' con el nombre completo de la planilla; el apellido,
    como lo imprime la revista (el final del nombre completo que coincide con
    una forma de la revista). Con las tildes y la ñ de la planilla
    ("ANTUÑA", "GARCÉ"), que historicos-tanda.py pasa al nombre del juego."""
    completo = max(x["completo"], key=len) if x["completo"] else max(x["nombres"], key=lambda k: (x["nombres"][k], len(k)))
    if "," in completo:
        return completo.partition(",")[0].upper() + ", " + completo.partition(",")[2].strip()
    w = completo.split()
    if len(w) == 1:
        return w[0].upper()
    for ap, _ in COMA.get(id_, Counter()).most_common():
        par = separar(completo, ap)
        if par:
            return f"{par[0].upper()}, {par[1]}"
    # sin guía ni plantel: el apellido más corto con que la imprime la revista
    # (sin contar el nombre entero)
    ks = []
    for f in x["figura"]:
        fw = [p for p in f.split() if not (len(p) == 2 and p.endswith("."))]
        # (la forma entera es el final del nombre: "Cantoro", no "Lucas
        # Maximiliano Cantoro")
        if 0 < len(fw) < len(w) and [sin(p) for p in w[-len(fw):]] == [sin(p) for p in fw]:
            ks.append(len(fw))
    k = min(ks) if ks else 1
    NOMBRE_SIN_GUIA.append(completo)
    return f"{' '.join(w[-k:]).upper()}, {' '.join(w[:-k])}"


def compatibles(a, b):
    """Nombres de pila del mismo jugador: uno con iniciales ("G. A.") y las
    iniciales del otro; uno dentro del otro; o los mismos con una letra de
    diferencia (Christian y Cristian)."""
    if not a or not b:
        return False
    if all(len(p) == 1 for p in a) or all(len(p) == 1 for p in b):
        return all(i < len(b) and b[i][0] == p[0] for i, p in enumerate(a)) or all(i < len(a) and a[i][0] == p[0] for i, p in enumerate(b))
    if set(a) <= set(b) or set(b) <= set(a):
        return True
    return len(a) == len(b) and all(anuario_eg._parecido(x, y) for x, y in zip(a, b))


def candidatos(x):
    """Los jugadores de El Gráfico (hasta 1998) que pueden ser este ID."""
    formas = set(x["nombres"]) | x["completo"] | x["figura"]
    nac = x["nac"]
    salida = {}
    for forma in sorted(formas):
        w = palabras(forma)
        iniciales = [p for p in w if len(p) == 1]
        w = [p for p in w if len(p) > 1]
        for ap, ns in POR_APELLIDO.items():
            apw = ap.split()
            if not apw or not all(p in w for p in apw):
                continue
            # el apellido va al final de la forma (no un nombre de pila: "Juan
            # Pablo" no es PABLO)
            if w[-len(apw):] != apw:
                continue
            resto = [p for p in w if p not in apw]
            for n in ns:
                i = info[n]
                if i["ultima"] < ANIO - 3:
                    continue
                if nac and i["nac"] and min(abs(a - i["nac"]) for a in nac) > 1:
                    continue
                de_pila = palabras(n.partition(",")[2])
                mismo_club = bool(i["clubesUlt"] & x["clubes"])
                if not i["conComa"]:
                    # 1998, solo el apellido ("MARKIC"): el de su club; o, si
                    # nadie más tiene ese apellido, el de otro club con la
                    # misma línea (Barlatay, Gimnasia y Tiro y Huracán)
                    if mismo_club:
                        salida[n] = f"solo el apellido en {i['ultima']}, mismo club"
                    elif len(ns) == 1 and len(POR_APELLIDO[ap]) == 1 and (not x["lineas"] or x["lineas"].most_common(1)[0][0] == i["linea"]):
                        salida[n] = f"solo el apellido en {i['ultima']}, en {', '.join(sorted(i['clubesUlt']))}; apellido único"
                    continue
                if resto:
                    if not de_pila:
                        continue
                    if all(len(p) == 1 for p in de_pila):
                        # 1998 con iniciales ("NOCE, G."): las iniciales, en su club
                        if mismo_club and compatibles(resto, de_pila):
                            salida[n] = f"iniciales en {i['ultima']}, mismo club"
                        continue
                    if anuario_eg._parecido(resto[0], de_pila[0]) or (set(resto) & set(de_pila) and mismo_club):
                        salida[n] = "mismo nombre" if set(resto) <= set(de_pila) or set(de_pila) <= set(resto) else "nombre de pila parecido"
                elif iniciales:
                    if de_pila and de_pila[0][0] == iniciales[0]:
                        salida[n] = "inicial"
                elif mismo_club:
                    salida[n] = "solo el apellido, mismo club"
    return salida


NOMBRES_TANDAS = {}
for t in range(1, 6):
    for e in json.load(open(DATOS / f"historicos/tanda-{t}.json"))["jugadores"]:
        NOMBRES_TANDAS[sin(e["anuario"])] = e["anuario"]
quien, como, dudas, uniones = {}, {}, [], []
# Lo que ya es cada ID en las temporadas anteriores de la planilla (con las dos
# formas del mismo jugador ya juntas)
PREVIO, SIN_DATOS = {}, {}
for a_ in range(1999, ANIO):
    for y in json.load(open(DATOS / f"historicos/eg-{a_}-filas.json"))["filas"]:
        n_ = anuario_eg.mismo(a_, y["jugador"])
        for i_ in y["ids"]:
            PREVIO[i_] = canon.get(n_, n_)
            if any(q.startswith("nuevo") for q in y["como"]) and "altura" not in y:
                SIN_DATOS[i_] = True
NOMBRE_SIN_GUIA = []
for id_, x in por_id.items():
    if id_ in A_MANO:
        quien[id_], como[id_] = A_MANO[id_]
        if como[id_] == NUEVO and sin(quien[id_]) in NOMBRES_TANDAS:
            quien[id_] = NOMBRES_TANDAS[sin(quien[id_])]
        if como[id_] != NUEVO and quien[id_] not in info:
            raise SystemExit(f"A_MANO: {quien[id_]} no está en El Gráfico")
        continue
    if id_ in por_ficha:
        quien[id_], como[id_] = por_ficha[id_], "ficha del anuario 1989-97"
        continue
    if id_ in PREVIO and id_ not in NO_ES:
        quien[id_], como[id_] = PREVIO[id_], f"{ANIO - 1} o antes (el mismo ID)"
        ap_ = set(palabras(PREVIO[id_]))
        if not any(set(palabras(f)) & ap_ for f in set(x["nombres"]) | x["completo"] | x["figura"]):
            raise SystemExit(f"ID {id_}: {PREVIO[id_]} antes y {sorted(x['nombres'])} en {ANIO}: ¿cambió el ID?")
        continue
    c = candidatos(x)
    elegidos = sorted(c)
    if len(elegidos) > 1:
        # el de su club en 1998; si no, el de nombre completo
        mc = [n for n in elegidos if info[n]["clubesUlt"] & x["clubes"]]
        if len(mc) >= 1:
            elegidos = mc
        if len(elegidos) > 1:
            fuertes = [n for n in elegidos if c[n] == "mismo nombre"]
            if fuertes:
                elegidos = fuertes
    nombre_p = max(x["nombres"], key=lambda k: (x["nombres"][k], len(k)))
    # los de su club en 1998 con un nombre que cuadra con alguna forma de 1999:
    # el mismo jugador escrito de varias formas en 1998 (Castillo, Unión: "G.",
    # "G. A." y "Germán Pablo"); 1999 va con el de más partidos y se propone
    # unirlos
    pilas = [palabras(" ".join(p for p in f.split() if sin(p) not in set(" ".join(palabras(n.partition(',')[0])) for n in c)))
             for f in set(x["nombres"]) | x["completo"] | x["figura"]] if c else []
    mismos = sorted(o for o in c if info[o]["clubesUlt"] & x["clubes"] and (not info[o]["conComa"] or any(compatibles(palabras(o.partition(",")[2]), [p for p in pl if not all(p in palabras(o.partition(",")[0]) for _ in [0])]) for pl in pilas)))
    if len(mismos) >= 2:
        elegidos = [sorted(mismos, key=lambda k: (-sum(f["pj"] for f in personas[k]["filas"] if f["temporada"] == info[k]["ultima"]), k))[0]]
    if len(elegidos) == 1:
        n = elegidos[0]
        quien[id_], como[id_] = n, f"El Gráfico {info[n]['ultima']} ({c[n]})"
        if len(mismos) >= 2 and n in mismos:
            uniones.append((nombre_p, sorted(x["clubes"]), x["pj"], tuple(mismos), n))
        if len(c) > max(len(mismos), 1):
            dudas.append(f"- **{nombre_p}** ({', '.join(sorted(x['clubes']))}; {x['pj']} PJ): podía ser {' o '.join(sorted(c))}; queda {n} (su último club)")
        continue
    if len(elegidos) > 1:
        dudas.append(f"- **{nombre_p}** ({', '.join(sorted(x['clubes']))}; {x['pj']} PJ): podía ser {' o '.join(sorted(c))}; queda como jugador nuevo")
    n = nombre_nuevo(x, id_)
    # el mismo nombre que uno de El Gráfico de antes de 1996: el mismo jugador
    # si pasaron menos de 10 años (la regla de los homónimos de las tandas:
    # Horacio García, Talleres 1992 y Belgrano 1999)
    viejo = next((canon[f] for f in canon if sin(f) == sin(n)), None)
    if viejo and ANIO - info[viejo]["ultima"] < 10 and not (x["nac"] and info[viejo]["nac"] and min(abs(a - info[viejo]["nac"]) for a in x["nac"]) > 1):
        quien[id_], como[id_] = viejo, f"El Gráfico {info[viejo]['ultima']} (mismo nombre)"
        dudas.append(f"- **{nombre_p}** ({', '.join(sorted(x['clubes']))}; {x['pj']} PJ): el mismo nombre que {viejo}, en El Gráfico hasta {info[viejo]['ultima']}; queda como el mismo (menos de 10 años)")
        continue
    # (el nombre de uno de las tandas 1 a 5 va sin tildes, como en sus
    # planillas: anuarios-eg-enlaces.py lo separa como homónimo)
    if sin(n) in NOMBRES_TANDAS:
        n = NOMBRES_TANDAS[sin(n)]
    quien[id_], como[id_] = n, f"nuevo (la planilla, {ANIO})"

# Dos ID de la planilla en el mismo jugador de 1998 escrito solo con el
# apellido (Pereyra, River: Guillermo Ariel y Gabriel Ernesto): el de 1998 es
# el de más partidos en 1999; el otro, nuevo
por_quien0 = defaultdict(list)
for i, n in quien.items():
    por_quien0[n].append(i)
for n, ids in por_quien0.items():
    if len(ids) > 1 and n in info and not info[n]["conComa"]:
        ids = sorted(ids, key=lambda i: (-por_id[i]["pj"], i))
        for i in ids[1:]:
            quien[i], como[i] = nombre_nuevo(por_id[i], i), f"nuevo (la planilla, {ANIO})"
        dudas.append(f"- **{n}** (1998, solo el apellido): en 1999 hay {len(ids)} con ese apellido en su club; 1998 va con {max(por_id[ids[0]]['nombres'], key=lambda k: por_id[ids[0]]['nombres'][k])} (el de más partidos) y {', '.join(quien[i] for i in ids[1:])} queda nuevo")

# --- Partido por partido
partidos = defaultdict(list)
for r in FO:
    clave_p = (r["ID partido"], r["Club"], r["Jugador"])
    if clave_p in EN_PARTIDO:
        r = dict(r, **{"ID jugador": EN_PARTIDO[clave_p]})
    partidos[(r["ID partido"], r["Club"])].append(r)


def linea_de(r):
    li = linea_pun.get((r["Torneo"], r["Club"], r["ID jugador"]))
    if li:
        return li
    n = quien.get(r["ID jugador"])
    return info[n]["linea"] if n in info else None


def lineas_formacion(rs):
    tit = sorted((x for x in rs if x["Rol"] == "Titular"), key=lambda x: x["Orden"])
    if len(tit) != 11:
        return tit, None, None
    con = []
    for x in tit[1:]:
        li = linea_de(x)
        con.append(LINEAS.index(li) if li and li != "ARQ" else None)
    lin, choques = particion(con)
    return tit, [0] + lin, choques


gol_pj = defaultdict(lambda: [0, 0])
for r in FO:
    if r["Rol"] in ("Titular", "Entró"):
        gol_pj[r["ID jugador"]][0] += r["Goles"] or 0
        gol_pj[r["ID jugador"]][1] += 1
tasa = lambda i: gol_pj[i][0] / gol_pj[i][1] if gol_pj[i][1] else 0.0  # noqa: E731
puesto_lugar = {}
sin_11, choques_tot, particiones = [], 0, Counter()
for (pid, club), rs in partidos.items():
    tit, lin, ch = lineas_formacion(rs)
    if not lin:
        sin_11.append(f"partido {pid}, {club}: {len(tit)} titulares (sin puestos)")
        continue
    choques_tot += ch
    tam = [len(list(g)) for _, g in itertools.groupby(lin)]
    particiones["-".join(str(t) for t in tam[1:])] += 1
    ps = puestos_formacion(tam)
    if not ps:
        sin_11.append(f"partido {pid}, {club}: dibujo {tam} sin tabla (sin puestos)")
        continue
    ps = list(ps)
    if tam[-1] == 3:
        ata = list(range(8, 11))
        nueve = max(ata, key=lambda i: (tasa(tit[i]["ID jugador"]), i == 9))
        for i in ata:
            ps[i] = "F" if i == nueve else "Y"
    if len(tam) == 4 and tam[2] == 3 and ps[-tam[-1] - 1] == "SG":
        ps[-tam[-1] - 1] = "X"
    # en el medio de cinco con tres atrás, las puntas del orden no son por
    # fuerza los carrileros: "W" (lateral si es defensor; si no, volante o
    # enganche: lo decide historicos-ovr-temporada.py)
    if tam[1] == 3 and tam[2] == 5:
        ps = ["W" if p == "GF" else p for p in ps]
    for x, p in zip(tit, ps):
        puesto_lugar[(pid, club, x["Jugador"])] = p
# (LUGARES=ARCHIVO.json: el puesto de cada titular en cada partido, para
# compararlo con la carga a mano de la fecha 1)
import os  # noqa: E402
if os.environ.get("LUGARES"):
    json.dump([{"partido": pid, "club": clubes[club], "jugador": j, "id": next(x["ID jugador"] for x in partidos[(pid, club)] if x["Jugador"] == j), "puesto": p}
               for (pid, club, j), p in puesto_lugar.items()], open(os.environ["LUGARES"], "w"), ensure_ascii=False)
reemplazo = {}
for (pid, club), rs in partidos.items():
    for x in rs:
        if x["Rol"] == "Entró" and x["Entró por"]:
            reemplazo[(pid, club, x["Jugador"])] = x["Entró por"]

acc = {}
for (pid, club), rs in partidos.items():
    for x in rs:
        if x["Rol"] not in ("Titular", "Entró"):
            continue
        i = x["ID jugador"]
        n = quien[i]
        f = acc.setdefault((n, club), {"club": club, "abrev": clubes[club], "jugador": n, "pj": 0, "titular": 0, "entro": 0, "goles": 0, "apertura": 0, "clausura": 0,
                                       "revista": set(), "como": set(), "promSuma": 0.0, "calif": 0, "promSuma1": 0.0, "calif1": 0, "tit1": 0, "goles1": 0, "ids": set(), "puestos": Counter(), "puestosEntro": Counter()})
        f["pj"] += 1
        f["titular" if x["Rol"] == "Titular" else "entro"] += 1
        f["goles"] += x["Goles"] or 0
        f["apertura" if x["Torneo"].startswith("Apertura") else "clausura"] += 1
        if x["Torneo"].startswith("Apertura"):
            f["tit1"] += x["Rol"] == "Titular"
            f["goles1"] += x["Goles"] or 0
            if x["Puntaje El Gráfico"] is not None:
                f["promSuma1"] += x["Puntaje El Gráfico"]
                f["calif1"] += 1
        if x["Jugador (como figura)"]:
            f["revista"].add(x["Jugador (como figura)"])
        f["como"].add(como[i])
        f["ids"].add(i)
        if x["Puntaje El Gráfico"] is not None:
            f["promSuma"] += x["Puntaje El Gráfico"]
            f["calif"] += 1
        if x["Rol"] == "Titular" and (pid, club, x["Jugador"]) in puesto_lugar:
            f["puestos"][puesto_lugar[(pid, club, x["Jugador"])]] += 1
        elif x["Rol"] == "Entró":
            sale, vistos = reemplazo.get((pid, club, x["Jugador"])), 0
            while sale and (pid, club, sale) not in puesto_lugar and vistos < 5:
                sale, vistos = reemplazo.get((pid, club, sale)), vistos + 1
            if sale and (pid, club, sale) in puesto_lugar:
                f["puestosEntro"][puesto_lugar[(pid, club, sale)]] += 1

# Los partidos sin formación (CONF["extras"]): los autores de los goles
nombre_id = defaultdict(set)
for r in JUG:
    nombre_id[r["Club"]].add((r["ID jugador"], r["Jugador"]))
extras_txt = []
for tor, par, club, i, tit, gol, pen in CONF["extras"]:
    if isinstance(i, str):
        ms = sorted({q for q, n in nombre_id[club] if sin(i) in palabras(n)})
        if len(ms) != 1:
            raise SystemExit(f"extras: {i} ({club}): {[(q, n) for q, n in nombre_id[club] if sin(i) in palabras(n)]}")
        i = ms[0]
    f = acc[(quien[i], club)]
    f["pj"] += 1
    f["titular" if tit else "entro"] += 1
    f["goles"] += gol
    f["apertura" if tor.startswith("Apertura") else "clausura"] += 1
    if tor.startswith("Apertura"):
        f["tit1"] += tit
        f["goles1"] += gol
    extras_txt.append(f"- {tor}, {par}: {quien[i]} ({clubes[club]}), {gol} gol{'es' if gol > 1 else ''}{' (uno de penal)' if pen else ''}")

# Control: lo de los partidos contra la hoja "Jugadores" (por torneo, club e ID)
cuenta = Counter()
for r in FO:
    if r["Rol"] in ("Titular", "Entró"):
        cuenta[(r["Torneo"], r["Club"], r["ID jugador"], r["Rol"])] += 1
        cuenta[(r["Torneo"], r["Club"], r["ID jugador"], "goles")] += r["Goles"] or 0
for r in JUG:
    k = (r["Torneo"], r["Club"], r["ID jugador"])
    for rol, col in (("Titular", "Titular"), ("Entró", "Entró"), ("goles", "Goles")):
        if cuenta[k + (rol,)] != (r[col] or 0) and not EN_PARTIDO:
            raise SystemExit(f"{k}: {col} {r[col]} en la hoja Jugadores, {cuenta[k + (rol,)]} en los partidos")

tabla = json.load(open(DATOS / f"tablas-historicas/{ANIO}.json"))
pj_club = Counter()
for tor in tabla["torneos"]:
    for x in tor["filas"]:
        pj_club[x["abbrev"]] += x["general"]["pj"]
salida = []
for (n, club), f in sorted(acc.items(), key=lambda kv: (kv[1]["abrev"], kv[0][0])):
    li = Counter()
    for i in f["ids"]:
        li.update(por_id[i]["lineas"])
    # sin guía, ranking ni ficha: la línea de los lugares en que jugó (de
    # titular; si nunca, la del que salió); empate o sin dato, volante
    lugares = Counter()
    for q, v in (f["puestos"] or f["puestosEntro"] or {}).items():
        lugares["ARQ" if q == "C" else "DEF" if q in ("FC", "PF", "GF") else "ATA" if q in ("F", "SF", "Y") else "MED"] += v
    de_lugar = [q for q, v in lugares.items() if v == max(lugares.values())]
    linea = li.most_common(1)[0][0] if li else info[n]["linea"] if n in info else de_lugar[0] if len(de_lugar) == 1 else "MED"
    if f["pj"] > pj_club[f["abrev"]]:
        raise SystemExit(f"{n} ({club}): {f['pj']} partidos, más que su club ({pj_club[f['abrev']]})")
    x = {"club": club, "abrev": f["abrev"], "jugador": n, "linea": linea, "pj": f["pj"], "titular": f["titular"], "entro": f["entro"], "goles": f["goles"],
         "apertura": f["apertura"], "clausura": f["clausura"], "revista": sorted(f["revista"]), "como": sorted(f["como"]), "ids": sorted(f["ids"])}
    for kk in ("puestos", "puestosEntro"):
        if f[kk]:
            x[kk] = dict(sorted(f[kk].items()))
    if f["calif"]:
        x["prom"] = round(f["promSuma"] / f["calif"], 3)
        x["calif"] = f["calif"]
    # el Apertura, para la primera mitad de las Estrellas (primera-mitad.py)
    if f["apertura"]:
        x["mitad"] = {"titular": f["tit1"], "goles": f["goles1"], **({"prom": round(f["promSuma1"] / f["calif1"], 3), "calif": f["calif1"]} if f["calif1"] else {})}
    nac = set().union(*(por_id[i]["nac"] for i in f["ids"]))
    lugar = set().union(*(por_id[i]["lugar"] for i in f["ids"]))
    if len(nac) == 1:
        x["nacimiento"] = nac.pop()
    if len(lugar) == 1:
        x["lugar"] = lugar.pop()
    for i in f["ids"]:
        if i in LUGAR_A_MANO:
            x.setdefault("lugar", LUGAR_A_MANO[i])
        if i in NAC_A_MANO:
            x.setdefault("nacimiento", NAC_A_MANO[i])
    # (31/12/2026) los nuevos, con lo que da la guía del Clausura: altura (cm),
    # peso (kg) y procedencia (College, como en las otras tandas; "Inferiores"
    # es su club). Los que ya estaban, no: los suyos los mira el usuario
    # (desde 1999/00: y los nuevos de antes que no tenían esos datos)
    if any(c.startswith("nuevo") for c in x["como"]) or any(i in SIN_DATOS for i in f["ids"]):
        g = next((GUIA[i] for i in sorted(f["ids"]) if i in GUIA), None)
        if g:
            if g["Altura (m)"] and 1.55 <= g["Altura (m)"] <= 2.05:
                x["altura"] = round(g["Altura (m)"] * 100)
            if g["Peso (kg)"] and 50 <= g["Peso (kg)"] <= 110:
                x["peso"] = round(g["Peso (kg)"])
            if g["Procedencia"] and g["Procedencia"].strip() != "Inferiores":
                x["procedencia"] = PROCEDENCIA.get(g["Procedencia"].strip(), g["Procedencia"].strip())
            if "nacimiento" not in x and g["Fecha de nacimiento"]:
                x["nacimiento"] = g["Fecha de nacimiento"].year
            if "lugar" not in x and g["Lugar de nacimiento"]:
                x["lugar"] = g["Lugar de nacimiento"]
    salida.append(x)
# el mismo jugador no puede estar en dos clubes en el mismo torneo
for n in {x["jugador"] for x in salida}:
    tor = Counter()
    for x in salida:
        if x["jugador"] == n:
            tor["A"] += bool(x["apertura"])
            tor["C"] += bool(x["clausura"])
    if max(tor.values(), default=0) > 1:
        dudas.append(f"- **{n}**: en dos clubes en el mismo torneo ({', '.join(x['abrev'] for x in salida if x['jugador'] == n)}): revisar")
# dos IDs de la planilla en el mismo jugador de El Gráfico
por_quien = defaultdict(list)
for i, n in quien.items():
    por_quien[n].append(i)
for n, ids in por_quien.items():
    if len(ids) > 1:
        dudas.append(f"- **{n}**: la planilla lo tiene con {len(ids)} ID ({', '.join(str(i) for i in sorted(ids))}: {', '.join(sorted({k for i in ids for k in por_id[i]['nombres']}))})")
# nuevos con el apellido de uno de su club en 1998 (¿el mismo, con otro
# nombre o con la ficha de otro?)
mirar_nuevos = []
for i, n in quien.items():
    if not como[i].startswith("nuevo"):
        continue
    ap = " ".join(palabras(n.partition(",")[0]))
    for otro in POR_APELLIDO.get(ap, []):
        if info[otro]["clubes98"] & por_id[i]["clubes"]:
            mirar_nuevos.append(f"- {n} ({', '.join(sorted(por_id[i]['clubes']))}; {por_id[i]['pj']} PJ; nacido en {', '.join(str(a) for a in sorted(por_id[i]['nac'])) or '?'}): en {ANIO - 1} su club tenía a {otro} (nacido en {info[otro]['nac'] or '?'})")
# nacimiento de la planilla distinto del de El Gráfico
nacs = []
for i, n in quien.items():
    if n in info and info[n]["nac"] and por_id[i]["nac"] and min(abs(a - info[n]["nac"]) for a in por_id[i]["nac"]) >= 1:
        nacs.append(f"- {n}: {info[n]['nac']} antes, {', '.join(str(a) for a in sorted(por_id[i]['nac']))} en la planilla nueva")

Path(SALIDA).parent.mkdir(parents=True, exist_ok=True)
json.dump({
    "_nota": "" + f"Temporada {CONF['carpeta']} ({TORNEOS[0]} y {TORNEOS[1]}) desde la planilla de El Gráfico del usuario ({CONF['planilla']}, 31/12/2026)" + ", una fila por jugador y club como las de los anuarios (titular y entró reales; promedio y calificados de los puntajes). La escribe tools/argentina/eg-anio-filas.py y la lee anuario_eg.py. 'como': de dónde sale el nombre; 'revista': cómo lo escribe la revista; 'ids': el ID de la planilla; 'puestos' y 'puestosEntro': el lugar en la formación (de titular, y entrando el del que salió); 'nacimiento' y 'lugar': los de la planilla.",
    "filas": salida,
}, open(SALIDA, "w"), ensure_ascii=False, indent="\t")

enl = [(i, n) for i, n in quien.items() if como[i].startswith("El Gráfico")]
nuevos = [(i, n) for i, n in quien.items() if como[i].startswith("nuevo")]
prev = [i for i in quien if como[i].endswith("(el mismo ID)")]
L = [f"# {CONF['carpeta']} ({TORNEOS[0]} y {TORNEOS[1]}): quién es quién", "",
     f"Lo arma `tools/argentina/eg-anio-filas.py {ANIO}` con la planilla de El Gráfico del usuario (`{CONF['planilla']}`, 31/12/2026). No toca el archivo.", "",
     f"- {len(salida)} filas (jugador y club), {len({x['jugador'] for x in salida})} jugadores ({len(por_id)} ID de la planilla);",
     f"- {sum(1 for i in quien if como[i].startswith('ficha'))} con la ficha del anuario 1989-97;",
     f"- {len(prev)} que ya estaban en una temporada anterior de esta planilla (el mismo ID);",
     f"- {len(enl)} sin ficha que son un jugador de El Gráfico de antes (por el nombre);",
     f"- {len(nuevos)} nuevos (no jugaron antes o no se los encuentra);",
     f"- dibujos (defensa-medio-ataque) que salen de la partición: {', '.join(f'{k} {v}' for k, v in particiones.most_common())}; lugares que contradicen la línea de su jugador: {choques_tot};",
     f"- formaciones sin puestos: {len(sin_11)}.", "",
     "## Sin ficha que son un jugador de antes", ""]
L += sorted(f"- {max(por_id[i]['nombres'], key=lambda k: por_id[i]['nombres'][k])} ({', '.join(sorted(por_id[i]['clubes']))}; {por_id[i]['pj']} PJ) → **{n}** ({como[i].split('(')[1].rstrip(')')})" for i, n in enl)
L += ["", "## El mismo jugador escrito de varias formas (para unir)", ""]
UNIR = {}
for a, b, c, d, e in uniones:
    u = UNIR.setdefault(e, [a, b, c, set()])
    u[3] |= set(d)
L += sorted(f"- {a} ({', '.join(b)}; {c} PJ): {' y '.join(sorted(d))}; {ANIO} va con {e}" for e, (a, b, c, d) in UNIR.items()) or ["(ninguno)"]
L += ["", "## Casos para mirar", ""] + (sorted(dudas) or ["(ninguno)"])
L += ["", "## Nuevos con el apellido de uno de su club la temporada anterior", ""] + (sorted(mirar_nuevos) or ["(ninguno)"])
L += ["", "## Nombres nuevos sin la guía ni los planteles (el apellido, de la revista)", ""] + ([f"- {x}" for x in sorted(NOMBRE_SIN_GUIA)] or ["(ninguno)"])
L += ["", "## Nacimiento distinto", ""] + (sorted(nacs) or ["(ninguno)"])
L += ["", "## Formaciones sin puestos", ""] + (sin_11 or ["(ninguna)"])
L += ["", "## Partidos sin formación: los autores de los goles, de RSSSF (con su partido)", ""] + (extras_txt or ["(ninguno)"])
# --- Control de la planilla: los partidos contra AÑO.json (RSSSF)
PA = [r for r in hoja(wn, "Partidos") if r["Torneo"] in TORNEOS]
rs99 = [y for y in json.load(open(DATOS / f"partidos-historicos/{ANIO}.json"))["partidos"] if y["torneo"] in TORNEOS]
por_rs = defaultdict(list)
for y in rs99:
    por_rs[(y["torneo"], y["local"], y["visitante"])].append(y)
ctrl, usados = [], set()
for q in PA:
    k = (q["Torneo"], clubes[q["Local"]], clubes[q["Visitante"]])
    ys = [y for y in por_rs.get(k, []) if y["estado"] != "Anulado"] or por_rs.get(k, [])
    if not ys:
        ctrl.append(f"- {k[0]} {k[1]}-{k[2]}: no está en {ANIO}.json")
        continue
    y = ys[0]
    usados.add(id(y))
    g = [q["Goles local"], q["Goles visitante"]]
    if y["goles"] != g:
        ctrl.append(f"- {k[0]}, {q['Fecha nro']}.ª fecha, {k[1]}-{k[2]}: la planilla {g[0]}-{g[1]}, {ANIO}.json {y['goles']} ({y['estado']})")
for y in rs99:
    if id(y) not in usados:
        ctrl.append(f"- {y['torneo']}, {y['fecha']}.ª fecha, {y['local']}-{y['visitante']}: solo en {ANIO}.json ({y['estado']}, {y['goles']})")
L += ["", f"## Control: los partidos contra {ANIO}.json (RSSSF)", "", f"{len(PA)} partidos en la planilla, {len(rs99)} en {ANIO}.json; diferencias:", ""] + (ctrl or ["(ninguna)"])
L += ["", "## Nuevos", ""]
L += sorted(f"- {n} (planilla: {max(por_id[i]['nombres'], key=lambda k: por_id[i]['nombres'][k])}; {', '.join(sorted(por_id[i]['clubes']))}; {por_id[i]['pj']} PJ; nacido en {', '.join(str(a) for a in sorted(por_id[i]['nac'])) or '?'})" for i, n in nuevos)
L.append("")
Path(INFORME).parent.mkdir(parents=True, exist_ok=True)
open(INFORME, "w").write("\n".join(L))
print(f"{ANIO}: {len(prev)} con el mismo ID, {len(salida)} filas, {len({x['jugador'] for x in salida})} jugadores; ficha {sum(1 for i in quien if como[i].startswith('ficha'))}, por el nombre {len(enl)}, nuevos {len(nuevos)}; {len(UNIR)} para unir, {len(dudas)} casos para mirar, {len(nacs)} nacimientos distintos, {len(sin_11)} formaciones sin puestos")
