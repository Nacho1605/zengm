# Temporada 1997-98 de El Gráfico como un anuario más (el usuario, 25/12/2026:
# "Actualizado el anuario con Apertura 1997 y Clausura 1998... Con esto,
# armá"). Las hojas "Sem." de la planilla (las ediciones semanales de la
# revista, partido por partido: formación, puntaje, goles y cambios) → una fila
# por jugador y club, como las de 1991-92 (eg-1992-filas.py), que lee
# anuario_eg.py. Solo lee la planilla. Uso:
#
#   python3 -I tools/argentina/eg-1998-filas.py [SALIDA.json] [INFORME.md]
#   (por defecto data/argentina/historicos/eg-1998-filas.json y
#   data/argentina/tablas-historicas/fuente/1997-98/cruza.md)
#
# - Temporada 1998 = Apertura 1997 + Clausura 1998. Los partidos del Clausura
#   1997 de esas hojas (la última fecha) no se usan: ya están en el anuario
#   1996-97.
# - Partidos, titular, entró, goles, promedio y calificados: los de "Sem.
#   Jugadores por torneo" (los partidos transcriptos: faltan Racing-Platense y
#   Estudiantes-Español del Apertura y Lanús-Newell's del Clausura, que no
#   están en las ediciones recibidas; San Lorenzo-Huracán, suspendido, sin
#   puntajes).
# - Quién es cada uno: el jugador del anuario 1989-97 que da la planilla ("ID
#   jugador" hasta 1811, con el nombre unificado de anuario_eg.py). Los que la
#   planilla deja "sin ficha" (no están en el plantel 1996-97 de su club; el
#   mismo ID es el mismo jugador en los dos clubes) se buscan en todo el
#   anuario: el mismo apellido (y los nombres, si la revista los da; la
#   inicial, si da solo la inicial) entre los que jugaron en 1996 o 1997 (con
#   el nombre completo, desde 1994), de una línea que cuadre y sin jugar el
#   mismo torneo en otro club; si hay uno solo, es ese. Si no, es un jugador
#   nuevo, con el nombre de la revista (solo el apellido, si la revista no da
#   más: queda como "ALESSI" en 1991-92). A_MANO, los casos a mano.
# - Línea y puesto: las formaciones de la revista no separan las líneas (no
#   hay ";" como en 1991-92). El orden es arquero, defensa, medio y ataque:
#   con la línea que el anuario da a los que tienen ficha, cada formación se
#   parte en las cuatro líneas (la partición que menos los contradice) y el
#   lugar da el puesto, con la misma tabla de eg-1992.py (puestos_formacion);
#   el suplente toma el lugar del que salió. Los nuevos toman la línea de sus
#   formaciones.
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
SALIDA = sys.argv[1] if len(sys.argv) > 1 else str(DATOS / "historicos/eg-1998-filas.json")
INFORME = sys.argv[2] if len(sys.argv) > 2 else str(DATOS / "tablas-historicas/fuente/1997-98/cruza.md")
PLANILLA = DATOS / "tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx"
TORNEOS = ("Apertura 1997", "Clausura 1998")
LINEAS = ["ARQ", "DEF", "MED", "ATA"]
# (club, nombre en la revista) → nombre (de El Gráfico o de un retirado en
# pausa, que anuarios-eg-enlaces.py deja afuera: retirados/en-pausa.json)
A_MANO = {
    ("Boca Juniors", "Bermúdez"): ("BERMUDEZ, Jorge", "a mano: Jorge Bermúdez, retirado en pausa (llegó a Boca en 1997)"),
    ("Independiente", "Milito"): ("MILITO, Gabriel", "a mano: Gabriel Milito, retirado en pausa (debutó en Independiente en 1997)"),
    # Óscar Córdoba, el arquero de Boca (retirado en pausa), de tres formas
    ("Boca Juniors", "Oscar Eduardo Cordoba"): ("CORDOBA, Oscar Eduardo", "a mano: Óscar Córdoba, retirado en pausa"),
    ("Boca Juniors", "O. E. Córdoba"): ("CORDOBA, Oscar Eduardo", "a mano: Óscar Córdoba, retirado en pausa"),
    ("Boca Juniors", "Córdoba"): ("CORDOBA, Oscar Eduardo", "a mano: Óscar Córdoba, retirado en pausa (el arquero Córdoba de Boca)"),
    # Los mellizos: el anuario escribe "BARROS SCHELLOTTO, Guillermo"; la
    # revista, "Gmo." y "Gvo."
    ("Boca Juniors", "Guillermo Barros Schelotto"): ("BARROS SCHELLOTTO, Guillermo", "a mano: Guillermo Barros Schelotto (el anuario lo escribe con doble ele)"),
    ("Boca Juniors", "Gmo. Barros Schelotto"): ("BARROS SCHELLOTTO, Guillermo", "a mano: Gmo. = Guillermo"),
    ("Unión", "Gvo. Barros Schelotto"): ("BARROS SCHELOTTO, Gustavo", "a mano: Gvo. = Gustavo"),
    # Ricardo Rocha, el brasileño de Newell's (en el anuario 1996-97, con su
    # nombre completo entre paréntesis)
    ("Newell's Old Boys", "Ricardo Rocha"): ("RICARDO ROCHA (Ricardo Barreto Da Rocha)", "a mano: el Ricardo Rocha de Newell's 1996-97 (el brasileño)"),
    # Rambert: la planilla le da 1 partido en Boca en el Apertura 1997 (el de
    # la ficha 1996-97) y el de River queda sin ficha
    # Navas, de Boca en el Clausura 1998 (31/12/2026): Fernando Rodolfo, que
    # debutó el 02/05/1998 (guía del Clausura 1999), no Mauro Esteban, de Racing
    ("Boca Juniors", "Navas"): ("NAVAS, Fernando Rodolfo", "a mano: Fernando Rodolfo Navas (la guía del Clausura 1999: debut el 02/05/1998 en Boca)"),
    ("River Plate", "Rambert"): ("RAMBERT, Sebastián Pascual", "a mano: Sebastián Rambert (Boca en 1996-97)"),
}


def sin(x):
    return "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn").upper()


def palabras(x):
    return [w for w in re.split(r"[\s,.]+", sin(x)) if w]


# La misma tabla que eg-1992.py (lugar en la formación por los grupos)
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
    cerca de una 4-4-2."""
    tipico = [1, 1, 1, 1, 2, 2, 2, 2, 3, 3]
    mejor = None
    for a in range(1, 10):  # último defensor
        for b in range(a, 10):  # último medio
            x = [1] * a + [2] * (b - a) + [3] * (10 - b)
            if 3 not in x:
                continue
            costo = (sum(1 for v, y in zip(conocidas, x) if v is not None and v != y), sum(abs(t - y) for t, y in zip(tipico, x)))
            if mejor is None or costo < mejor[0]:
                mejor = (costo, x)
    return mejor[1], mejor[0][0]


wa = openpyxl.load_workbook(DATOS / "tablas-historicas/fuente/anuarios_1967_1989_parte2.xlsx", read_only=True, data_only=True)
N67 = {r[3] for r in wa["Jugadores"].iter_rows(min_row=2, values_only=True) if r and r[3]}
filas_eg, personas, _ = anuario_eg.leer(PLANILLA, N67, con_1998=False)
canon = {f: n for n, p in personas.items() for f in p["formas"]}
info = {}
for n, p in personas.items():
    fs = sorted(p["filas"], key=lambda f: f["temporada"])
    info[n] = {"ultima": fs[-1]["temporada"], "linea": Counter(f["linea"] for f in fs if f["temporada"] == fs[-1]["temporada"]).most_common(1)[0][0], "clubes": {f["temporada"]: f["abrev"] for f in fs}}
POR_APELLIDO = defaultdict(list)
for n in personas:
    POR_APELLIDO[" ".join(palabras(n.partition(",")[0]))].append(n)

wb = openpyxl.load_workbook(PLANILLA, read_only=True, data_only=True)
por_id = {r[7]: canon[r[5]] for r in wb["Fichas"].iter_rows(min_row=2, values_only=True) if r and r[0]}
JT = [r for r in wb["Sem. Jugadores por torneo"].iter_rows(min_row=2, values_only=True) if r and r[0] in TORNEOS]
FO = [r for r in wb["Sem. Formaciones"].iter_rows(min_row=2, values_only=True) if r and r[1] in TORNEOS]
clubes = json.load(open(DATOS / "clubes-anuarios.json"))["clubes"]


# Filas que la planilla lleva al jugador de otro club en el mismo torneo
# (torneo, club, nombre de la planilla) → el del anuario de ese club con el
# mismo apellido: en Racing jugaban Carlos Alberto Galván y Andrés Ernesto
# Gaitán, no los de Español y Central
CORREGIR = {
    ("Apertura 1997", "Racing Club", "GALVAN, Carlos Sebastián"): "GALVAN, Carlos Alberto",
    ("Clausura 1998", "Racing Club", "GAITAN, Gonzalo Daniel"): "GAITAN, Andrés Ernesto",
}
def clave(club, nombre, id_, torneo):
    if (torneo, club, nombre) in CORREGIR:
        return f"{torneo}|{club}|{nombre}"
    return id_ if id_ is not None else f"{club}|{nombre}"


# 1. Los que tienen ficha (ID del anuario)
quien = {}
como = {}
for r in JT:
    k = clave(r[1], r[2], r[4], r[0])
    if r[4] is not None and r[4] in por_id and not r[18].startswith("Sin ficha") and r[18] != "Mismo nombre completo que en otro club del semanario":
        quien[k] = por_id[r[4]]
        como[k] = "El Gráfico"
for (t, c, n), nuevo in CORREGIR.items():
    rs = [r for r in JT if (r[0], r[1], r[2]) == (t, c, n)]
    if len(rs) != 1:
        raise SystemExit(f"CORREGIR: {t} {c} {n}: {len(rs)} filas")
    k = f"{t}|{c}|{n}"
    quien[k], como[k] = nuevo, f"a mano: la planilla le da el de otro club en el mismo torneo ({n})"

# 2. Formaciones: la línea de cada lugar con los que ya se sabe quiénes son
partidos = defaultdict(list)
for r in FO:
    partidos[(r[0], r[3])].append(r)
lineas_de = defaultdict(Counter)  # clave → línea en las formaciones
puesto_lugar = {}  # (partido, club, orden) → puesto


def lineas_formacion(rs):
    tit = sorted((x for x in rs if x[6] == "Titular"), key=lambda x: x[7])
    if len(tit) != 11:
        return tit, None, None
    con = []
    for x in tit[1:]:
        n = quien.get(clave(x[3], x[8], x[10], x[1]))
        con.append(LINEAS.index(info[n]["linea"]) if n in info and info[n]["linea"] != "ARQ" else None)
    lin, choques = particion(con)
    return tit, [0] + lin, choques


for (pid, club), rs in partidos.items():
    tit, lin, _ = lineas_formacion(rs)
    if lin:
        for x, li in zip(tit, lin):
            lineas_de[clave(x[3], x[8], x[10], x[1])][LINEAS[li]] += 1
# 3. Los "sin ficha": el mismo jugador del anuario con otro club, si hay uno solo
torneos_de = defaultdict(set)  # nombre del anuario → (torneo, club) en 1998
pj_tc = Counter()
for r in JT:
    k = clave(r[1], r[2], r[4], r[0])
    if k in quien:
        torneos_de[quien[k]].add((r[0], r[1]))
        pj_tc[(quien[k], r[0], r[1])] += r[6] or 0
sin_ficha = defaultdict(lambda: {"nombres": Counter(), "torneos": set(), "pj": 0})
for r in JT:
    k = clave(r[1], r[2], r[4], r[0])
    if k not in quien:
        s = sin_ficha[k]
        s["nombres"][r[2]] += r[6] or 0
        s["torneos"].add((r[0], r[1]))
        s["pj"] += r[6] or 0
dudas, enlazados, nuevos, choques, pases = [], [], [], [], []
for k, s in sin_ficha.items():
    nombre = max(s["nombres"], key=lambda x: (s["nombres"][x], len(x)))
    club0 = sorted(s["torneos"])[0][1]
    if (club0, nombre) in A_MANO:
        quien[k], como[k] = A_MANO[(club0, nombre)]
        continue
    w = palabras(nombre)
    iniciales = [x for x in w if len(x) == 1]
    w = [x for x in w if len(x) > 1]
    lin = lineas_de[k].most_common(1)[0][0] if lineas_de[k] else None
    cands = []
    for ap, ns in POR_APELLIDO.items():
        apw = ap.split()
        if not apw or not all(x in w for x in apw):
            continue
        resto = [x for x in w if x not in apw]
        for n in ns:
            de_pila = palabras(n.partition(",")[2])
            mismo_club = info[n]["clubes"][info[n]["ultima"]] in {clubes[c] for _, c in s["torneos"]}
            if resto:
                # el primer nombre (con una letra de diferencia: Cristian y
                # Christian), salvo que sea de su club en su última temporada
                # (Gustavo Lionel Scaloni, de Estudiantes, es Lionel Sebastián)
                if not set(resto) & set(de_pila) or info[n]["ultima"] < 1994:
                    continue
                if not (de_pila and anuario_eg._parecido(resto[0], de_pila[0])) and not mismo_club:
                    continue
            else:
                if len(w) != len(apw) or info[n]["ultima"] < 1996:
                    continue
                # las iniciales: la primera siempre; las otras, salvo que sea
                # de su club
                if iniciales and not (de_pila and de_pila[0][0] == iniciales[0]):
                    continue
                if not mismo_club and any(i < len(de_pila) and de_pila[i][0] != x for i, x in enumerate(iniciales)):
                    continue
            if lin and info[n]["linea"] != lin and "ARQ" in (lin, info[n]["linea"]):
                continue
            if lin and {info[n]["linea"], lin} == {"DEF", "ATA"}:
                continue
            otro = {(t, c) for t, c in torneos_de[n] if (t, c) not in s["torneos"]}
            pisa = [(t, c) for t, c in otro if t in {t2 for t2, _ in s["torneos"]}]
            # un pase en el mismo torneo (las primeras fechas en un club y el
            # resto en otro: Placente, Samuel, Cardetti): vale si pisa un solo
            # torneo y en el otro club jugó 6 partidos o menos
            if len(pisa) == 1 and pj_tc[(n, *pisa[0])] <= 6 and s["pj"] > 0:
                pases.append(f"- {nombre} ({', '.join(sorted({c for _, c in s['torneos']}))}; {s['pj']} PJ) → **{n}**, con {pj_tc[(n, *pisa[0])]} PJ en {pisa[0][1]} en el {pisa[0][0]}")
            elif pisa:
                choques.append(f"- **{nombre}** ({', '.join(sorted({c for _, c in s['torneos']}))}; {s['pj']} PJ): sería {n}, pero la planilla ya lo pone en {', '.join(f'{c} ({t})' for t, c in sorted(otro))}; queda como jugador nuevo")
                continue
            cands.append(n)
    cands = sorted(set(cands))
    if len(cands) == 1:
        n = cands[0]
        quien[k], como[k] = n, f"El Gráfico (otro club: {info[n]['clubes'][info[n]['ultima']]} {info[n]['ultima']})"
        enlazados.append(f"- {nombre} ({', '.join(sorted({c for _, c in s['torneos']}))}; {s['pj']} PJ) → **{n}** ({', '.join(f'{c} {t}' for t, c in sorted(info[n]['clubes'].items())[-3:])})")
        continue
    # Nuevo: "APELLIDO, Nombres" con el nombre que da la revista
    partes = nombre.split()
    if len(w) >= 2 and not iniciales:
        nuevo = f"{sin(partes[-1])}, {' '.join(partes[:-1])}"
    elif iniciales:
        ini = [x for x in partes if x.endswith(".") and len(x) == 2]
        nuevo = f"{sin(' '.join(x for x in partes if x not in ini))}, {' '.join(ini)}"
    else:
        nuevo = sin(nombre)
    quien[k], como[k] = nuevo, "nuevo (solo la revista)"
    nuevos.append((nuevo, nombre, sorted({c for _, c in s["torneos"]}), s["pj"], lin))
    if len(cands) > 1:
        dudas.append(f"- **{nombre}** ({', '.join(sorted({c for _, c in s['torneos']}))}; {s['pj']} PJ): puede ser " + " o ".join(f"{n} ({info[n]['clubes'][info[n]['ultima']]} {info[n]['ultima']})" for n in cands) + "; queda como jugador nuevo")
# 4. Puesto de cada lugar, con todos ya identificados.
# (25/12/2026; el usuario: "noto errores graves como Martín Palermo marcado
# como extremo" y "Boca en 1998 jugaba mucho con 4-3-1-2, con Riquelme en el
# medio, como enganche... se afectaría a muchos equipos") La revista de 1998
# no separa las líneas (1991-92 sí, con el ";"): el orden dentro de una línea
# no dice quién es el 9 ni el enganche. Por eso, con tres de ataque, el
# centrodelantero es el de más goles por partido en la temporada (empate, el
# del medio) y los otros dos, "Y" (extremo o enganche: lo decide
# historicos-ovr-temporada.py con su carrera); y en un medio de tres sin
# pivote, el último (el más cerca del ataque), "X" (interior o enganche, como
# en 1991-92). Hasta entonces: extremo, 9, extremo y volante, pivote, volante
# por el orden (Palermo, último de la lista, salía extremo en 16 partidos).
gol_pj = defaultdict(lambda: [0, 0])
for r in JT:
    k = clave(r[1], r[2], r[4], r[0])
    if k in quien and r[6]:
        gol_pj[quien[k]][0] += r[10] or 0
        gol_pj[quien[k]][1] += r[6]
tasa = lambda n: gol_pj[n][0] / gol_pj[n][1] if n in gol_pj and gol_pj[n][1] else 0.0
for (pid, club), rs in partidos.items():
    tit, lin, _ = lineas_formacion(rs)
    if not lin:
        continue
    tam = [len(list(g)) for _, g in itertools.groupby(lin)]
    ps = puestos_formacion(tam)
    if not ps:
        continue
    ps = list(ps)
    if tam[-1] == 3:
        ata = list(range(8, 11))
        nueve = max(ata, key=lambda i: (tasa(quien.get(clave(tit[i][3], tit[i][8], tit[i][10], tit[i][1]))), i == 9))
        for i in ata:
            ps[i] = "F" if i == nueve else "Y"
    if len(tam) == 4 and tam[2] == 3 and ps[-tam[-1] - 1] == "SG":
        ps[-tam[-1] - 1] = "X"
    for x, p in zip(tit, ps):
        puesto_lugar[(pid, club, x[8])] = p
# 5. Las filas
acc = {}
for r in JT:
    k = clave(r[1], r[2], r[4], r[0])
    n = quien[k]
    if not (r[6] or 0):
        continue
    f = acc.setdefault((n, r[1]), {"club": r[1], "abrev": clubes[r[1]], "jugador": n, "pj": 0, "titular": 0, "entro": 0, "goles": 0, "apertura": 0, "clausura": 0, "revista": set(), "como": set(), "promSuma": 0.0, "calif": 0, "claves": set()})
    f["pj"] += r[6]
    f["titular"] += r[7]
    f["entro"] += r[8]
    f["goles"] += r[10] or 0
    f["apertura" if r[0].startswith("Apertura") else "clausura"] += r[6]
    f["revista"].add(r[3])
    f["como"].add(como[k])
    f["claves"].add(k)
    if r[14] is not None and r[15]:
        f["promSuma"] += r[14] * r[15]
        f["calif"] += r[15]
# puestos de titular y entrando (el del que salió)
reemplazo = {}
for (pid, club), rs in partidos.items():
    for x in rs:
        if x[6] == "Entró" and x[13]:
            reemplazo[(pid, club, x[8])] = x[13]
for (pid, club), rs in partidos.items():
    for x in rs:
        k = clave(x[3], x[8], x[10], x[1])
        n = quien.get(k)
        if not n or (n, club) not in acc:
            continue
        f = acc[(n, club)]
        if x[6] == "Titular" and (pid, club, x[8]) in puesto_lugar:
            f.setdefault("puestos", Counter())[puesto_lugar[(pid, club, x[8])]] += 1
        elif x[6] == "Entró":
            sale, vistos = reemplazo.get((pid, club, x[8])), 0
            while sale and (pid, club, sale) not in puesto_lugar and vistos < 5:
                sale, vistos = reemplazo.get((pid, club, sale)), vistos + 1
            if sale and (pid, club, sale) in puesto_lugar:
                f.setdefault("puestosEntro", Counter())[puesto_lugar[(pid, club, sale)]] += 1
# línea de cada fila: la del anuario o, en los nuevos, la de sus formaciones
tabla = json.load(open(DATOS / "tablas-historicas/1998.json"))
pj_club = Counter()
for tor in tabla["torneos"]:
    for x in tor["filas"]:
        pj_club[x["abbrev"]] += x["general"]["pj"]
salida = []
for (n, club), f in sorted(acc.items(), key=lambda kv: (kv[1]["abrev"], kv[0][0])):
    if n in info:
        li = info[n]["linea"]
    else:
        c = Counter()
        for k in f["claves"]:
            c.update(lineas_de[k])
        li = c.most_common(1)[0][0] if c else "MED"
    if f["pj"] > pj_club[f["abrev"]]:
        raise SystemExit(f"{n} ({club}): {f['pj']} partidos, más que su club ({pj_club[f['abrev']]})")
    if f["titular"] + f["entro"] != f["pj"]:
        raise SystemExit(f"{n} ({club}): titular + entró ≠ partidos")
    x = {"club": club, "abrev": f["abrev"], "jugador": n, "linea": li, "pj": f["pj"], "titular": f["titular"], "entro": f["entro"], "goles": f["goles"],
         "apertura": f["apertura"], "clausura": f["clausura"], "revista": sorted(f["revista"]), "como": sorted(f["como"])}
    for kk in ("puestos", "puestosEntro"):
        if kk in f:
            x[kk] = dict(sorted(f[kk].items()))
    if f["calif"]:
        x["prom"] = round(f["promSuma"] / f["calif"], 3)
        x["calif"] = f["calif"]
    salida.append(x)
# el mismo jugador no puede estar en dos clubes en el mismo torneo
for n in {x["jugador"] for x in salida}:
    tor = Counter()
    for x in salida:
        if x["jugador"] == n:
            if x["apertura"]:
                tor["Apertura"] += 1
            if x["clausura"]:
                tor["Clausura"] += 1
    if max(tor.values(), default=0) > 1:
        dudas.append(f"- **{n}**: en dos clubes en el mismo torneo ({', '.join(x['abrev'] for x in salida if x['jugador'] == n)}): revisar")
Path(SALIDA).parent.mkdir(parents=True, exist_ok=True)
json.dump({
    "_nota": "Temporada 1997-98 (Apertura 1997 y Clausura 1998) desde las hojas 'Sem.' de la planilla de El Gráfico (las ediciones semanales de la revista), una fila por jugador y club como las de los anuarios (titular y entró reales; promedio y calificados de los puntajes). La escribe tools/argentina/eg-1998-filas.py y la lee anuario_eg.py. 'como': de dónde sale el nombre; 'revista': cómo lo escribe la revista; 'puestos' y 'puestosEntro': el lugar en la formación (de titular, y entrando el del que salió), con las líneas partidas por la línea del anuario de los que tienen ficha.",
    "filas": salida,
}, open(SALIDA, "w"), ensure_ascii=False, indent="\t")
Path(INFORME).parent.mkdir(parents=True, exist_ok=True)
L = ["# 1997-98 (Apertura 1997 y Clausura 1998): quién es quién", "",
     "Lo arma `tools/argentina/eg-1998-filas.py` con las hojas \"Sem.\" de la planilla de El Gráfico (25/12/2026).", "",
     f"- {len(salida)} filas (jugador y club), {len({x['jugador'] for x in salida})} jugadores;",
     f"- {sum(1 for x in salida if 'El Gráfico' in x['como'])} filas con la ficha del anuario que da la planilla;",
     f"- {len(enlazados)} jugadores \"sin ficha\" que son uno del anuario en otro club;",
     f"- {len(nuevos)} nuevos (con el nombre de la revista; {sum(1 for x in nuevos if ',' not in x[0])} solo con el apellido);",
     f"- a mano: {', '.join(v[0] for v in A_MANO.values())} (retirados en pausa: quedan afuera).", "",
     "## Sin ficha que son uno del anuario en otro club", ""] + sorted(enlazados) + ["", "## Casos para mirar", ""] + (sorted(dudas) or ["(ninguno)"]) + ["", "## Pases en el mismo torneo (enlazados)", ""] + (sorted(set(pases)) or ["(ninguno)"]) + ["", "## Mismo apellido que uno que la planilla pone en otro club en el mismo torneo (quedan nuevos)", ""] + (sorted(choques) or ["(ninguno)"]) + ["", "## Nuevos", ""] + [f"- {a} (revista: {b}; {', '.join(c)}; {d} PJ; línea {e or '?'})" for a, b, c, d, e in sorted(nuevos)] + [""]
open(INFORME, "w").write("\n".join(L))
print(f"1998: {len(salida)} filas, {len({x['jugador'] for x in salida})} jugadores; sin ficha: {len(enlazados)} enlazados, {len(nuevos)} nuevos; {len(dudas)} casos para mirar")
