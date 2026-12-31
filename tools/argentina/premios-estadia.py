# Partidos de su club durante su estadía, por jugador, temporada y club
# (26/12/2026), para la regla del SUB del usuario. El usuario: "A partir de
# 1967 se empieza a ver mucho el fenómeno de darle el SUB a un jugador que
# abandonó [o llegó] al equipo entre Torneo Nacional y Metropolitano, o entre
# Torneo Apertura y Clausura... A partir de ahora, será necesario tener, como
# titular, menos de 2/5 de los partidos totales del equipo para catalogar como
# SUB, o una cantidad sin límite de partidos siempre y cuando el 50% de los
# mismos haya entrado desde el banco" (su ejemplo: el que fue titular en 11 de
# 30 pero "llegó a mitad de año" no califica).
#
# La estadía: los partidos de su club en los torneos del año en que jugó al
# menos un partido con él (Metropolitano y Nacional en 1967-1985, Apertura y
# Clausura desde 1990/91, Copa de Honor y Copa Campeonato en 1936). Si en un
# torneo jugó con dos clubes, en cada uno cuentan solo los partidos que jugó
# ahí (se fue o llegó en el medio). Los años de un solo torneo, con un solo
# club: todo el año (no hay con qué saber si llegó tarde).
#
# Fuentes: las tablas del archivo (tablas-historicas/AÑO.json: partidos de
# cada club en cada torneo), la planilla de 1932-1966 (1936), la parte 2 de
# los anuarios 1967-1989 (hoja Jugadores, por torneo) y la de El Gráfico
# (Fichas: PJ Apertura y PJ Clausura; 1991-92 y 1997-98, de
# historicos/eg-1992-filas.json y eg-1998-filas.json). Cada fila va a su
# jugador de las tandas (nombre de la planilla, temporada y club).
#
# Uso: python3 -I tools/argentina/premios-estadia.py [SALIDA.json]
# (por defecto data/argentina/premios/estadia-1931-1998.json; lo lee
# tools/argentina/premios-elegibles.py). Rehacerlo si cambian las tandas.
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "data/argentina"
F = D / "tablas-historicas/fuente"
sys.path.insert(0, str(RAIZ / "tools/argentina"))
import anuario_eg  # noqa: E402
from anuario_unir import fila as unir  # noqa: E402

SALIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else D / "premios/estadia-1931-1998.json"
CLUBES = json.load(open(D / "clubes-anuarios.json"))["clubes"]
ULTIMA = json.load(open(D / "historicos/ultima-temporada.json"))["ultima"]
LIGAS67 = {"Campeonato Metropolitano", "Campeonato Nacional", "Campeonato de Primera División"}
norm = lambda s: " ".join(unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower().split())

# Partidos de cada club en cada torneo del año
TOR = {}  # s -> abrev -> torneo -> pj
for s in range(1931, ULTIMA + 1):
    t = json.load(open(D / f"tablas-historicas/{s}.json"))
    acc = defaultdict(dict)
    for tor in t.get("torneos", [t]):
        nom = tor.get("nombre") or tor.get("torneo") or "Temporada"
        for x in tor["filas"]:
            acc[x["abbrev"]][nom] = acc[x["abbrev"]].get(nom, 0) + x["general"]["pj"]
    TOR[s] = acc


def clave_torneo(s, nom):
    """El torneo de la tabla del año con ese nombre (Apertura/Clausura por el prefijo)."""
    noms = {n for c in TOR[s].values() for n in c}
    if nom in noms:
        return nom
    x = [n for n in noms if n.split()[0] == nom]
    if len(x) != 1:
        raise SystemExit(f"{s}: no encuentro el torneo {nom} en la tabla ({sorted(noms)})")
    return x[0]


# Por jugador (nombre de la planilla), temporada y club: partidos por torneo
PT = defaultdict(Counter)  # (anuario, s, abrev) -> torneo -> pj

# 1936: dos torneos (planilla 1932-1966)
wb = openpyxl.load_workbook(F / "jugadores_1932_1966.xlsx", read_only=True, data_only=True)
for r in wb["Jugadores"].iter_rows(min_row=2, values_only=True):
    r = unir(r)
    if r and r[0] == 1936 and r[6]:
        PT[(r[3], 1936, CLUBES[r[2]])][clave_torneo(1936, r[1])] += r[6]

# 1967-1989: parte 2, hoja Jugadores (por torneo)
wa = openpyxl.load_workbook(F / "anuarios_1967_1989_parte2.xlsx", read_only=True, data_only=True)
anios_p = defaultdict(Counter)
for r in wa["Partidos"].iter_rows(min_row=2, values_only=True):
    m = re.fullmatch(r"\d{2}/\d{2}/(\d{4})", str(r[3] or "")) if r and r[0] else None
    if m:
        anios_p[(r[0], r[1])][int(m.group(1))] += 1


def temporada67(a, torneo):
    m = re.fullmatch(r"(\d{4})/(\d{2})", str(a))
    if not m:
        return int(a)
    if torneo == "Campeonato Nacional":
        return anios_p[(a, torneo)].most_common(1)[0][0]
    return int(m.group(1)[:2] + m.group(2))


for r in wa["Jugadores"].iter_rows(min_row=2, values_only=True):
    r = unir(r)
    if not r or not r[0] or r[1] not in LIGAS67 or not r[6]:
        continue
    s = temporada67(r[0], r[1])
    PT[(r[3], s, CLUBES[r[2]])][clave_torneo(s, r[1])] += r[6]

# 1990-1998: El Gráfico (Fichas, por torneo; 1991-92 y 1997-98, de las fichas
# de la revista). Cada fila de El Gráfico va al jugador de las tandas como en
# premios-revision2-datos.py (sus formas del nombre y su enlace)
filas_eg, personas_eg, _ = anuario_eg.leer(F / "anuarios_el_grafico_1989_1997.xlsx")
canon = {f: n for n, p in personas_eg.items() for f in p["formas"]}
ENL = json.load(open(D / "historicos/eg-enlaces.json"))["enlaces"]
PT_EG = defaultdict(Counter)  # (s, abrev, nombre de El Gráfico) -> torneo -> pj
SIN_TORNEO = Counter()  # fichas sin PJ por torneo en un año de dos torneos
we = openpyxl.load_workbook(F / "anuarios_el_grafico_1989_1997.xlsx", read_only=True, data_only=True)
for r in we["Fichas"].iter_rows(min_row=2, values_only=True):
    if not r or not r[0]:
        continue
    s = anuario_eg.temporada(r[0])
    k = (s, CLUBES[r[1]], canon.get(r[5], r[5]))
    if r[21] is not None or r[26] is not None:
        if r[21]:
            PT_EG[k][clave_torneo(s, "Apertura")] += r[21]
        if r[26]:
            PT_EG[k][clave_torneo(s, "Clausura")] += r[26]
    elif r[15]:
        noms = sorted({n for c in TOR[s].values() for n in c})
        if len(noms) == 1:  # (con dos torneos y sin PJ por torneo, no se sabe: todo el año)
            PT_EG[k][noms[0]] += r[15]
        else:
            SIN_TORNEO[s] += 1
for anio, arch in ((a, f"eg-{a}-filas.json") for a in (1992, *range(1998, ULTIMA + 1))):
    for x in json.load(open(D / "historicos" / arch))["filas"]:
        # (las dos formas del mismo jugador, historicos/eg-mismo-jugador.json, desde el 26/12/2026)
        j = anuario_eg.mismo(anio, x["jugador"])
        k = (anio, x["abrev"], canon.get(j, j))
        if x.get("apertura"):
            PT_EG[k][clave_torneo(anio, "Apertura")] += x["apertura"]
        if x.get("clausura"):
            PT_EG[k][clave_torneo(anio, "Clausura")] += x["clausura"]

# Las tandas: cada fila de carrera con su jugador
TANDA = {}  # (anuario, s, abrev) -> (nombre del archivo, nacimiento)
por_club_eg = {}
for f in sorted((D / "historicos").glob("tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        n = norm(f"{e['nombre']} {e['apellido']}")
        for c in e.get("carrera", []):
            TANDA[(e["anuario"], c["temporada"], c["club"])] = (n, e.get("nacimiento"))
            if c["temporada"] >= 1990:
                por_club_eg[(c["temporada"], c["club"], e["anuario"])] = e["anuario"]


def de_eg(s, abrev, nombre):
    formas = [nombre] + sorted(personas_eg.get(nombre, {}).get("formas", set()) - {nombre})
    for n in formas:
        for a in (n, ENL.get(n, {}).get("anuario")):
            if a and (s, abrev, a) in por_club_eg:
                return a
    return None


sin_tanda = Counter()
for (s, ab, n), t in PT_EG.items():
    a = de_eg(s, ab, n)
    if a is None:
        sin_tanda[s] += 1
        continue
    PT[(a, s, ab)].update(t)

# La estadía de cada uno: los partidos del club en los torneos en que jugó (si
# en un torneo jugó con dos clubes, en cada uno, los que jugó ahí)
clubes_en = defaultdict(set)  # (anuario, s, torneo) -> clubes
for (a, s, ab), t in PT.items():
    for tor in t:
        clubes_en[(a, s, tor)].add(ab)
salida = defaultdict(lambda: defaultdict(dict))
repetidos = Counter()
n_filas = n_parcial = 0
for (a, s, ab), t in sorted(PT.items(), key=lambda kv: (kv[0][1], kv[0][2], kv[0][0])):
    tot = sum(TOR[s].get(ab, {}).values())
    if (a, s, ab) not in TANDA or not tot:
        sin_tanda[s] += 1
        continue
    n_filas += 1
    estadia = 0
    for tor, pj in t.items():
        estadia += pj if len(clubes_en[(a, s, tor)]) > 1 else TOR[s][ab].get(tor, pj)
    nombre, nac = TANDA[(a, s, ab)]
    if estadia >= tot:
        continue
    n_parcial += 1
    d = salida[str(s)][ab]
    if nombre in d:
        repetidos[s] += 1
        d[nombre]["ambiguo"] = True
        continue
    d[nombre] = {"estadia": estadia, "club": tot, "torneos": {k: v for k, v in sorted(t.items())}}

# Los años de un solo torneo con dos clubes en la temporada (sin planilla por
# torneo): en cada club, los partidos que jugó ahí
for f in sorted((D / "historicos").glob("tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        por_s = defaultdict(list)
        for c in e.get("carrera", []):
            por_s[c["temporada"]].append(c)
        for s, cs in por_s.items():
            if s > ULTIMA or len({c["club"] for c in cs}) < 2:
                continue
            if any((e["anuario"], s, c["club"]) in PT for c in cs):
                continue
            n = norm(f"{e['nombre']} {e['apellido']}")
            for c in cs:
                tot = sum(TOR[s].get(c["club"], {}).values())
                if not tot or c["pj"] >= tot:
                    continue
                d = salida[str(s)][c["club"]]
                if n in d:
                    d[n]["ambiguo"] = True
                    continue
                n_parcial += 1
                d[n] = {"estadia": c["pj"], "club": tot, "torneos": {"dos clubes en el año": c["pj"]}}

json.dump({"_nota": "Partidos de su club durante su estadía (los torneos del año en que jugó con él; con dos clubes en un torneo, los que jugó en cada uno), "
           "solo de los que no estuvieron todo el año: temporada -> club -> nombre (minúsculas, sin tildes) -> {estadia, club (partidos del club en el año), torneos}. "
           "Lo escribe tools/argentina/premios-estadia.py (26/12/2026, la regla del SUB del usuario: titular en menos de 2/5 de los partidos de su equipo, "
           "o la mitad o más de sus partidos desde el banco; el que llegó o se fue a mitad de año, con los partidos de su estadía).",
           "temporadas": {s: dict(v) for s, v in sorted(salida.items())}}, open(SALIDA, "w"), ensure_ascii=False, indent=0)
print(f"filas con torneos: {n_filas}; sin todo el año: {n_parcial}; filas sin su jugador en las tandas: {sum(sin_tanda.values())} {dict(sorted(sin_tanda.items()))}; nombres repetidos en un club: {sum(repetidos.values())}; fichas de El Gráfico sin PJ por torneo (todo el año): {dict(SIN_TORNEO)}")
