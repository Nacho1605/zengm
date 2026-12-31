# Datos de cada jugador en cada temporada de 1931 a 1989, para la segunda
# revisión de los premios (13/12/2026; el usuario: "hacemos una segunda
# revisión extensiva de los premiados no guiándose únicamente por el OVR" y
# "Yo me refería a los premiados de 1931-1989, no solo de 1985").
#
# Sale todo de las planillas del usuario, partido por partido:
# - 1931: anuario_1931.xlsx (Partidos, Formaciones, Goles, Asistencias);
# - 1932-1966: jugadores_1932_1966.xlsx (Formaciones, Goles; los resultados,
#   de partidos-historicos/AÑO.json, que salen de la misma planilla) y los
#   pases de gol de maximos_asistentes_1932_1989.xlsx ("Por temporada");
# - 1967-1989: la parte 2 (Partidos) y la parte 3 (Formaciones y Goles), solo
#   los campeonatos (Metropolitano, Nacional y Primera División, con sus
#   eliminatorias, finales y desempates).
#
# Por jugador y temporada: partidos, titularidades, entradas desde el banco,
# minutos, goles (de penal y en contra aparte), pases de gol (hasta 1966),
# resultados de su club en sus partidos, goles a favor y en contra con él en
# cancha (por el minuto de cada gol), partidos al arco, vallas invictas y los
# partidos de eliminación, finales y desempates. Por club y temporada:
# partidos, puntos, goles, lugar en la tabla del año, campeón y subcampeón.
#
# Uso: python3 -I tools/argentina/premios-revision2-datos.py SALIDA.json
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "tools/argentina"))
from anuario_unir import filas as unir  # noqa: E402

D = RAIZ / "data/argentina"
F = D / "tablas-historicas/fuente"
SALIDA = sys.argv[1]
CLUBES = json.load(open(D / "clubes-anuarios.json"))["clubes"]  # nombre de la planilla -> abreviatura
CAMPEONES = {x["temporada"]: x for x in json.load(open(D / "campeones.json"))["temporadas"]}
LIGAS67 = {"Campeonato Metropolitano", "Campeonato Nacional", "Campeonato de Primera División"}
norm = lambda s: " ".join(unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower().split())


def libro(n):
    return openpyxl.load_workbook(F / n, read_only=True, data_only=True)


def hoja(wb, nombre):
    it = unir(wb[nombre].iter_rows(values_only=True))
    cab = next(it)
    return {k: i for i, k in enumerate(cab)}, [r for r in it if r and r[0] is not None]


# Partidos: clave (año de la planilla, torneo, fecha, local, visitante) ->
# [partido], con su página para separar los que se repiten
PARTIDOS = defaultdict(list)


def agregar(anio, torneo, fecha, local, visit, pag, gl, gv, tipo, s, fase=None):
    PARTIDOS[(str(anio), torneo, str(fecha), local, visit)].append(
        dict(pag=pag, gl=gl, gv=gv, tipo=tipo, s=s, fase=fase, local=local, visit=visit, jug={}, goles=[]))


# 1931
w31 = libro("anuario_1931.xlsx")
I, rows = hoja(w31, "Partidos")
for r in rows:
    if r[I["Goles local"]] is None:
        continue
    agregar(r[I["Año"]], r[I["Torneo"]], r[I["Fecha"]], r[I["Local"]], r[I["Visitante"]], r[I["Página del anuario"]],
            r[I["Goles local"]], r[I["Goles visitante"]], r[I["Tipo"]], 1931)
# 1932-1966: los partidos cargados (la misma planilla)
for f in sorted((D / "partidos-historicos").glob("*.json")):
    d = json.load(open(f))
    if not 1932 <= d["temporada"] <= 1966:
        continue
    for p in d["partidos"]:
        if None in p["goles"]:
            continue
        agregar(p["temporada"], p["torneo"], p["fecha"], p["clubLocal"], p["clubVisitante"], p.get("pagina"),
                p["goles"][0], p["goles"][1], p["tipo"], p["temporada"])
# 1967-1989: la parte 2, solo los campeonatos
w2 = libro("anuarios_1967_1989_parte2.xlsx")
I, rows = hoja(w2, "Partidos")
anios_p = defaultdict(Counter)
for r in rows:
    m = re.fullmatch(r"\d{2}/\d{2}/(\d{4})", str(r[I["Día"]] or ""))
    if m:
        anios_p[(r[I["Año"]], r[I["Torneo"]])][int(m.group(1))] += 1


def temporada67(a, torneo):
    m = re.fullmatch(r"(\d{4})/(\d{2})", str(a))
    if not m:
        return int(a)
    if torneo == "Campeonato Nacional":
        return anios_p[(a, torneo)].most_common(1)[0][0]
    return int(m.group(1)[:2] + m.group(2))


for r in rows:
    if r[I["Torneo"]] not in LIGAS67 or r[I["Goles local"]] is None:
        continue
    s = temporada67(r[I["Año"]], r[I["Torneo"]])
    agregar(r[I["Año"]], r[I["Torneo"]], r[I["Fecha"]], r[I["Local"]], r[I["Visitante"]], r[I["Página del anuario"]],
            r[I["Goles local"]], r[I["Goles visitante"]], r[I["Tipo"]], s, r[I["Zona o fase"]])


def partido(r, I):
    k = (str(r[I["Año"]]), r[I["Torneo"]], str(r[I["Fecha"]]), r[I["Local"]], r[I["Visitante"]])
    c = PARTIDOS.get(k)
    if not c:
        return None
    if len(c) == 1:
        return c[0]
    x = [m for m in c if m["pag"] == r[I["Página"]]]
    return x[0] if len(x) == 1 else None


SIN_PARTIDO = Counter()
w3 = libro("goles_formaciones_1967_1989.xlsx")
w32 = libro("jugadores_1932_1966.xlsx")
for wb, periodo in ((w31, "1931"), (w32, "1932-1966"), (w3, "1967-1989")):
    I, rows = hoja(wb, "Formaciones")
    orden_club = Counter()
    for r in rows:
        m = partido(r, I)
        if m is None:
            if periodo != "1967-1989" or r[I["Torneo"]] in LIGAS67:
                SIN_PARTIDO[periodo] += 1
            continue
        tit = r[I["Titular o suplente"]] == "Titular"
        ent, sal = r[I["Entró"]], r[I["Salió"]]
        if not tit and not isinstance(ent, int):
            continue
        club = r[I["Club"]]
        # El arquero: el primero de la formación (Orden 1 donde lo hay)
        n_club = orden_club[(id(m), club)] = orden_club[(id(m), club)] + (1 if tit else 0)
        orden = r[I["Orden"]] if "Orden" in I and isinstance(r[I["Orden"]], int) else (n_club if tit else None)
        m["jug"][r[I["Jugador"]]] = dict(club=club, tit=tit, ini=0 if tit else ent, fin=sal if isinstance(sal, int) else 90,
                                       arq=tit and orden == 1, exp=bool(r[I["Expulsado"]]))
    I, rows = hoja(wb, "Goles")
    for r in rows:
        m = partido(r, I)
        if m is None:
            continue
        club = r[I["Club"]]
        contra = r[I["Tipo"]] == "en contra"
        para = (m["visit"] if club == m["local"] else m["local"]) if contra else club
        mi = r[I["Minuto"]] if isinstance(r[I["Minuto"]], int) else 45
        m["goles"].append((mi, para, r[I["Jugador"]], r[I["Tipo"]]))

# Pases de gol: 1931 y 1932-1966
PASES = Counter()
I, rows = hoja(w31, "Asistencias")
for r in rows:
    PASES[(1931, r[I["Jugador"]], r[I["Club"]])] += r[I["Pases de gol"]] or 0
wa = libro("maximos_asistentes_1932_1989.xlsx")
I, rows = hoja(wa, "Por temporada")
for r in rows:
    if isinstance(r[I["Año"]], int) and r[I["Año"]] <= 1966:
        PASES[(r[I["Año"]], r[I["Jugador"]], r[I["Club"]])] += r[I["Pases de gol"]] or 0

# Acumular
J = defaultdict(lambda: dict(pj=0, tit=0, entro=0, min=0, goles=0, pen=0, ec=0, W=0, E=0, P=0, gf=0, gc=0, gfc=0, gcc=0,
                             arq=0, arq_min=0, arq_gc=0, invictas=0, exp=0, clubes=Counter(), elim=0, elim_goles=0,
                             elim_tit=0, elim_min=0, elim_gc=0, final=0, final_goles=0))
C = defaultdict(lambda: dict(pj=0, W=0, E=0, P=0, gf=0, gc=0))
for lista in PARTIDOS.values():
    for m in lista:
        s = m["s"]
        # eliminación, finales y desempates (también las finales reales de
        # 1932, 1936 y 1951; los desempates por el descenso no los juega el
        # campeón)
        elim = m["tipo"] not in ("Liga",)
        es_final = m["tipo"] == "Final" or (m["fase"] or "").startswith("Final")
        for club, gf, gc in ((m["local"], m["gl"], m["gv"]), (m["visit"], m["gv"], m["gl"])):
            c = C[(s, club)]
            c["pj"] += 1
            c["gf"] += gf
            c["gc"] += gc
            c["W" if gf > gc else "E" if gf == gc else "P"] += 1
        for n, j in m["jug"].items():
            x = J[(s, n)]
            club = j["club"]
            gf = m["gl"] if club == m["local"] else m["gv"]
            gc = m["gv"] if club == m["local"] else m["gl"]
            mins = max(j["fin"] - j["ini"], 0)
            x["pj"] += 1
            x["tit"] += j["tit"]
            x["entro"] += not j["tit"]
            x["min"] += mins
            x["exp"] += j["exp"]
            x["clubes"][club] += 1
            x["gf"] += gf
            x["gc"] += gc
            x["W" if gf > gc else "E" if gf == gc else "P"] += 1
            gfc = sum(1 for mi, para, _, _ in m["goles"] if para == club and (j["ini"] <= mi <= j["fin"] or (j["fin"] == 90 and mi > 90)))
            gcc = sum(1 for mi, para, _, _ in m["goles"] if para != club and (j["ini"] <= mi <= j["fin"] or (j["fin"] == 90 and mi > 90)))
            # sin goles detallados del partido: el resultado, en proporción a sus minutos
            if len(m["goles"]) != m["gl"] + m["gv"]:
                gfc, gcc = gf * mins / 90, gc * mins / 90
            x["gfc"] += gfc
            x["gcc"] += gcc
            if j["arq"]:
                x["arq"] += 1
                x["arq_min"] += mins
                x["arq_gc"] += gcc
                x["invictas"] += gc == 0 and mins >= 90
            if elim:
                x["elim"] += 1
                x["elim_tit"] += j["tit"]
                x["elim_min"] += mins
                x["elim_gc"] += gcc
                x["final"] += es_final
        for mi, para, jug, tipo in m["goles"]:
            if jug in m["jug"]:
                x = J[(s, jug)]
                if tipo == "en contra":
                    x["ec"] += 1
                    continue
                x["goles"] += 1
                x["pen"] += tipo == "penal"
                if elim:
                    x["elim_goles"] += 1
                    x["final_goles"] += es_final

# Tabla del año: lugar por puntos por partido (3 por victoria para comparar)
lugar = {}
for s in sorted({s for s, _ in C}):
    cl = sorted([c for (t, c) in C if t == s], key=lambda c: (-(3 * C[(s, c)]["W"] + C[(s, c)]["E"]) / C[(s, c)]["pj"], -(C[(s, c)]["gf"] - C[(s, c)]["gc"])))
    for i, c in enumerate(cl):
        lugar[(s, c)] = (i + 1, len(cl))

salida = {"jugadores": [], "clubes": [], "sin_partido": dict(SIN_PARTIDO)}
for (s, n), x in J.items():
    club = x["clubes"].most_common(1)[0][0]
    pases = sum(v for (t, jn, cl), v in PASES.items() if t == s and jn == n) if s <= 1966 else None
    salida["jugadores"].append(dict(s=s, n=n, club=club, ab=CLUBES.get(club), clubes=dict(x["clubes"]), pases=pases,
                                    **{k: (round(v, 2) if isinstance(v, float) else v) for k, v in x.items() if k != "clubes"}))
for (s, c), x in C.items():
    cp = CAMPEONES.get(s, {})
    ab = CLUBES.get(c)
    salida["clubes"].append(dict(s=s, club=c, ab=ab, lugar=lugar[(s, c)][0], de=lugar[(s, c)][1],
                                 campeon=cp.get("campeon") == ab, sub=ab in (cp.get("subcampeon") or []), **x))

# ---------------------------------------------------------------------------
# 1990-1998 (25/12/2026; el usuario: "amplialo hasta 1998 con la lectura de El
# Gráfico"). No hay planilla partido por partido: cada jugador sale de las
# tandas (partidos, titular, entró, goles y minutos estimados de los anuarios
# de El Gráfico y, en 1991-92 y 1997-98, de las fichas de la revista); lo que
# solo da el partido (resultados con él en cancha, goles con él en cancha,
# vallas invictas) se reparte con los de su club en proporción a sus partidos
# y minutos. Más el promedio de puntajes de El Gráfico ("prom", "calif") y sus
# rankings ("egRank": top ten, equipo ideal, mejores por puesto y mejor de su
# club, como premios-1990-1997.py).
sys.path.insert(0, str(RAIZ / "tools/argentina"))
import anuario_eg  # noqa: E402

EG = range(1990, json.load(open(D / "historicos/ultima-temporada.json"))["ultima"] + 1)
TAB = {}
for s in EG:
    t = json.load(open(D / f"tablas-historicas/{s}.json"))
    acc = defaultdict(Counter)
    for tor in t.get("torneos", [t]):
        for x in tor["filas"]:
            g = x["general"]
            acc[x["abbrev"]].update({"pj": g["pj"], "W": g["g"], "E": g["e"], "P": g["p"], "gf": g["gf"], "gc": g["gc"]})
    inv = Counter()
    for m in json.load(open(D / f"partidos-historicos/{s}.json"))["partidos"]:
        if None in m["goles"]:
            continue
        if m["goles"][1] == 0:
            inv[m["local"]] += 1
        if m["goles"][0] == 0:
            inv[m["visitante"]] += 1
    orden = sorted(acc, key=lambda c: (-(3 * acc[c]["W"] + acc[c]["E"]) / acc[c]["pj"], -(acc[c]["gf"] - acc[c]["gc"])))
    TAB[s] = {c: dict(acc[c], inv=inv[c], lugar=orden.index(c) + 1, de=len(orden)) for c in acc}
filas_eg, personas_eg, _ = anuario_eg.leer(F / "anuarios_el_grafico_1989_1997.xlsx")
ENL = json.load(open(D / "historicos/eg-enlaces.json"))["enlaces"]
EGJ = {}  # (s, anuario) -> fila
por_club = {}
for f in sorted((D / "historicos").glob("tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        temp = {t["temporada"]: t for t in e["temporadas"]}
        car = defaultdict(list)
        for c in e.get("carrera", []):
            if c["temporada"] in EG:
                car[c["temporada"]].append(c)
        for s, cs in car.items():
            if s not in temp:
                continue
            k = (s, e["anuario"])
            if k in EGJ:
                continue
            pj = sum(c["pj"] for c in cs)
            if not pj:
                continue
            mins = temp[s].get("min") or sum(85 * c.get("titular", 0) + 25 * c.get("entro", 0) for c in cs)
            x = dict(s=s, n=e["anuario"], clubes={c["clubAnuario"]: c["pj"] for c in cs}, pases=None, pj=pj,
                     tit=sum(c.get("titular", 0) for c in cs), entro=sum(c.get("entro", 0) for c in cs), min=mins,
                     goles=sum(c.get("goles", 0) for c in cs), pen=0, ec=0, exp=0, elim=0, elim_goles=0, elim_tit=0, elim_min=0,
                     elim_gc=0, final=0, final_goles=0, arq=0, arq_min=0, arq_gc=0, invictas=0)
            arquero = (temp[s].get("posEG") or e["pos"]) == "C"
            for k2 in ("W", "E", "P", "gf", "gc", "gfc", "gcc"):
                x[k2] = 0.0
            for c in cs:
                t = TAB[s].get(c["club"])
                if not t:
                    continue
                parte = c["pj"] / t["pj"]
                mpart = mins * c["pj"] / pj / (t["pj"] * 90)
                for k2 in ("W", "E", "P", "gf", "gc"):
                    x[k2] += t[k2] * parte
                x["gfc"] += t["gf"] * mpart
                x["gcc"] += t["gc"] * mpart
                if arquero:
                    x["arq"] += c["pj"]
                    x["arq_min"] += mins * c["pj"] / pj
                    x["arq_gc"] += t["gc"] * mpart
                    x["invictas"] += t["inv"] * mpart
            x["club"] = max(cs, key=lambda c: c["pj"])["clubAnuario"]
            x["ab"] = max(cs, key=lambda c: c["pj"])["club"]
            EGJ[k] = x
            for c in cs:
                por_club[(s, c["club"], e["anuario"])] = k


def de_eg(s, abrev, nombre):
    # como premios-1990-1997.py: todas las formas del nombre y su enlace
    formas = [nombre] + sorted(personas_eg.get(nombre, {}).get("formas", set()) - {nombre})
    for n in formas:
        for a in (n, ENL.get(n, {}).get("anuario")):
            if a and (s, abrev, a) in por_club:
                return por_club[(s, abrev, a)]
    return None


prom = defaultdict(lambda: [0.0, 0])
for f in filas_eg:
    k = de_eg(f["temporada"], f["abrev"], f["jugador"])
    if k and f.get("prom") is not None and f.get("calif"):
        prom[k][0] += f["prom"] * f["calif"]
        prom[k][1] += f["calif"]
for k, (sm, n) in prom.items():
    EGJ[k]["prom"] = round(sm / n, 3)
    EGJ[k]["calif"] = n
wb = openpyxl.load_workbook(F / "anuarios_el_grafico_1989_1997.xlsx", read_only=True, data_only=True)
lugar_rk = Counter()
RK = defaultdict(float)
# (26/12/2026) cada lista de El Gráfico en la que aparece, con su promedio y
# sus partidos calificados ("egListas"; los usa premios-coherencia.py para los
# equipos ideales de 1990-1998: en 1996-97 las fichas no traen promedio y el
# de la temporada sale de "Mejores por puesto (temporada)")
LISTAS = defaultdict(list)
for r in wb["Rankings"].iter_rows(min_row=2, values_only=True):
    if not r[0]:
        continue
    s = anuario_eg.temporada(r[0])
    lista = r[2]
    grupo = (r[0], r[1], lista) if lista in ("Top ten", "Mejor de cada club") else (r[0], r[1], lista, r[3], r[4])
    lugar_rk[grupo] += 1
    orden = r[4] if lista.startswith(("Ranking por puesto", "Mejores por puesto")) and isinstance(r[4], int) else lugar_rk[grupo]
    nombre = next(iter(n for n, p in personas_eg.items() if r[5] in p["formas"]), r[5])
    k = de_eg(s, CLUBES.get(r[7]), nombre)
    if not k:
        continue
    LISTAS[k].append({"torneo": r[1], "lista": lista, "puesto": r[3], "orden": orden, "prom": r[9], "calif": r[10]})
    if lista == "Top ten":
        RK[k] += 1.5 if orden <= 3 else 1.0
    elif lista.startswith("Equipo ideal") and orden == 1:
        RK[k] += 1.0
    elif lista.startswith(("Ranking por puesto", "Mejores por puesto")) and orden <= 2:
        RK[k] += 1.0 if orden == 1 else 0.5
    elif lista == "Mejor de cada club":
        RK[k] += 0.5
# 1991-92: el top ten por el promedio de las fichas (no hay hoja de rankings)
cal92 = [x for x in EGJ.values() if x["s"] == 1992 and x.get("calif", 0) >= 20]
for i, x in enumerate(sorted(cal92, key=lambda x: -x["prom"])[:10]):
    RK[(1992, x["n"])] += 1.5 if i < 3 else 1.0
for k, x in EGJ.items():
    x["egRank"] = min(RK.get(k, 0.0), 2.5)
    if LISTAS.get(k):
        x["egListas"] = LISTAS[k]
    salida["jugadores"].append({kk: (round(v, 2) if isinstance(v, float) else v) for kk, v in x.items()})
AB_EG = {}
for f in sorted((D / "historicos").glob("tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        for c in e.get("carrera", []):
            if c["temporada"] in EG:
                AB_EG[(c["temporada"], c["clubAnuario"])] = c["club"]
for (s, cl), ab in sorted(AB_EG.items()):
    t = TAB[s].get(ab)
    if not t:
        continue
    cp = CAMPEONES.get(s, {})
    salida["clubes"].append(dict(s=s, club=cl, ab=ab, lugar=t["lugar"], de=t["de"], campeon=cp.get("campeon") == ab,
                                 sub=ab in (cp.get("subcampeon") or []), pj=t["pj"], W=t["W"], E=t["E"], P=t["P"], gf=t["gf"], gc=t["gc"]))

# Control: goles de los clubes contra los de los jugadores
json.dump(salida, open(SALIDA, "w"), ensure_ascii=False)
temps = sorted({j["s"] for j in salida["jugadores"]})
print(f"temporadas {temps[0]}-{temps[-1]} ({len(temps)}); jugadores-temporada {len(salida['jugadores'])}; clubes-temporada {len(salida['clubes'])}; filas sin partido {dict(SIN_PARTIDO)}")
