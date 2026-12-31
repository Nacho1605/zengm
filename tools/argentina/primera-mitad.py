#!/usr/bin/env python3
# Primera mitad de cada temporada 1931-1998, para el All-Star (25/12/2026; el
# usuario: "Para el All-Star, cambiamos el criterio. En la NBA, el All-Star se
# decide a mitad de la temporada regular, mientras que el All-NBA evalúa toda
# la campaña completa. Si un jugador explota después del parón, vuelve de una
# lesión o su equipo levanta en el tramo final, entra en el radar de fin de
# año").
#
# - 1931-1989: los partidos de la temporada (partidos-historicos/AÑO.json, los
#   de liga) por fecha; el corte es la mitad (la fecha del partido del medio).
#   De cada partido de la primera mitad, las formaciones (titular o entró) y
#   los goles de las planillas de los anuarios (anuario_1931.xlsx,
#   jugadores_1932_1966.xlsx y goles_formaciones_1967_1989.xlsx).
# - 1990-1998: la primera mitad es el Apertura (hoja "Puntajes" de la planilla
#   de El Gráfico: partidos, goles y promedio de El Gráfico de cada torneo;
#   1991-92, de historicos/eg-1992-filas.json, solo partidos; 1997-98, de
#   historicos/eg-1998-filas.json y la hoja "Sem. Jugadores por torneo").
#   1989-90 fue un solo torneo: sin corte (el All-Star de 1990 queda con la
#   temporada entera). 1990-91 y 1996-97: la planilla no separa los torneos de
#   los jugadores (1990-91, un solo renglón; 1996-97, sin el Apertura): el
#   corte es solo el de los clubes.
# - Los clubes: partidos, ganados, empatados, goles a favor y en contra de la
#   primera mitad y de la temporada (los partidos de liga).
#
# Cada jugador va con el nombre de la tanda (nombre, apellido y nacimiento),
# para que estrellas.ts lo encuentre en el archivo (como premios-lugares.ts).
# Los de El Gráfico pasan por historicos/eg-enlaces.json.
#
# Uso: python3 -I tools/argentina/primera-mitad.py [SALIDA.json]
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import openpyxl

D = Path(__file__).resolve().parents[2] / "data/argentina"
ULTIMA = json.load(open(D / "historicos/ultima-temporada.json"))["ultima"]
F = D / "tablas-historicas/fuente"
SALIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else D / "historicos/primera-mitad.json"
CLUB = json.load(open(D / "clubes-anuarios.json"))["clubes"]

# Las tandas: anuario + club + temporada → jugador
TANDA = {}
for f in sorted((D / "historicos").glob("tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        for c in e.get("carrera", []):
            TANDA[(e.get("anuario"), c["club"], c["temporada"])] = e
ENL = json.load(open(D / "historicos/eg-enlaces.json"))
DE_EG = {k: v["anuario"] for k, v in ENL["enlaces"].items() if v.get("anuario")}


def quien(anuario, club, s):
    e = TANDA.get((anuario, club, s)) or TANDA.get((DE_EG.get(anuario), club, s))
    if not e:
        return None
    return {"nombre": e["nombre"], "apellido": e["apellido"], "nacimiento": e.get("nacimiento")}


def dia(x):
    return datetime.strptime(x, "%d/%m/%Y") if isinstance(x, str) else x


T = {}
# --- clubes y corte, de los partidos de liga
for s in range(1931, ULTIMA + 1):
    f = D / f"partidos-historicos/{s}.json"
    if not f.exists():
        continue
    # (los de liga; en 1985, también la ronda de perdedores, "temporadaRegular")
    ps = [p for p in json.load(open(f))["partidos"] if (p.get("tipo") == "Liga" or p.get("temporadaRegular")) and p.get("dia") and p.get("goles") and None not in p["goles"]]
    if not ps:
        continue
    ps.sort(key=lambda p: dia(p["dia"]))
    if s >= 1990:
        torneos = []
        for p in ps:
            if p["torneo"] not in torneos:
                torneos.append(p["torneo"])
        primera = {torneos[0]} if len(torneos) > 1 else None
        en1 = (lambda p: p["torneo"] in primera) if primera else None
        corte = torneos[0] if primera else None
    else:
        medio = dia(ps[len(ps) // 2]["dia"])
        en1 = lambda p, medio=medio: dia(p["dia"]) < medio
        corte = medio.strftime("%d/%m/%Y")
    clubes = defaultdict(lambda: Counter())
    for p in ps:
        a, b = p["goles"]
        for club, gf, gc in ((p["local"], a, b), (p["visitante"], b, a)):
            for k in (["", "1"] if en1 and en1(p) else [""]):
                x = clubes[club]
                x["pj" + k] += 1
                x["g" + k] += gf > gc
                x["e" + k] += gf == gc
                x["gf" + k] += gf
                x["gc" + k] += gc
    clave = {(p["torneo"], p["fecha"], p["clubLocal"], p["clubVisitante"]): p for p in ps}
    # (sin la fecha, si el cruce es uno solo en el torneo: la numeración de
    # algunas fases no coincide)
    sin_fecha = Counter((p["torneo"], p["clubLocal"], p["clubVisitante"]) for p in ps)
    for p in ps:
        k = (p["torneo"], p["clubLocal"], p["clubVisitante"])
        if sin_fecha[k] == 1:
            clave[k] = p
    T[s] = {"corte": corte, "en1": en1, "clave": clave, "clubes": clubes, "jug": defaultdict(Counter)}

# --- jugadores 1931-1989, de las formaciones y los goles
sin_partido = Counter()
sin_tanda = Counter()


def leer(planilla, hojas=("Formaciones", "Goles")):
    wb = openpyxl.load_workbook(F / planilla, read_only=True)
    for hoja in hojas:
        ws = wb[hoja]
        cab = None
        for r in ws.iter_rows(values_only=True):
            if cab is None:
                cab = {k: i for i, k in enumerate(r)}
                continue
            if not r or r[0] is None:
                continue
            a = str(r[cab["Año"]])
            s = int(a[:2] + a[-2:]) if "/" in a else int(a)  # 1985/86 → 1986
            if a == "1985/86" and r[cab["Torneo"]] == "Campeonato Nacional":
                s = 1985  # (el Nacional 1985 está en el anuario 1985/86)
            t = T.get(s)
            if s >= 1990 or t is None or t["en1"] is None:
                continue
            p = t["clave"].get((r[cab["Torneo"]], r[cab["Fecha"]], r[cab["Local"]], r[cab["Visitante"]])) or t["clave"].get((r[cab["Torneo"]], r[cab["Local"]], r[cab["Visitante"]]))
            if p is None:
                sin_partido[s] += 1
                continue
            club = CLUB.get(r[cab["Club"]])
            j = r[cab["Jugador"]]
            x = t["jug"][(j, club)]
            mitad = ["", "1"] if t["en1"](p) else [""]
            if hoja == "Formaciones":
                tit = r[cab["Titular o suplente"]] == "Titular"
                if not tit and r[cab["Entró"]] in (None, "", 0, "No"):
                    continue
                for k in mitad:
                    x["pj" + k] += 1
                    x["tit" + k] += tit
            else:
                for k in mitad:
                    x["goles" + k] += 1


leer("anuario_1931.xlsx")
leer("jugadores_1932_1966.xlsx")
leer("goles_formaciones_1967_1989.xlsx")

# --- 1990-1998, por torneo
wb = openpyxl.load_workbook(F / "anuarios_el_grafico_1989_1997.xlsx", read_only=True)


def de_torneo(s, torneo, club, j, pj, tit, goles, prom, k=None):
    t = T.get(s)
    if t is None or t["corte"] is None:
        return
    x = t["jug"][(j, CLUB.get(club, club))]
    for k in ([k] if k is not None else ["", "1"] if torneo == t["corte"] else [""]):
        x["pj" + k] += pj or 0
        if tit is not None:
            x["tit" + k] += tit
        x["goles" + k] += goles or 0
        if prom:
            x["prom" + k] += prom * (pj or 0)
            x["promPj" + k] += pj or 0


# 1993-1996: Apertura y Clausura (1989-90 y 1990-91 vienen como un solo
# torneo: sin corte de los jugadores)
for r in wb["Puntajes"].iter_rows(min_row=2, values_only=True):
    if not r or not r[0] or r[1].startswith("Temporada"):
        continue
    s = int(r[0][:2] + r[0][-2:])
    de_torneo(s, r[1], r[2], r[4], r[5], None, r[6], r[7])
# 1997-98 (hoja "Sem. Jugadores por torneo")
SEM = []
cab = None
for r in wb["Sem. Jugadores por torneo"].iter_rows(values_only=True):
    if cab is None:
        cab = {k: i for i, k in enumerate(r)}
        continue
    if r and r[0]:
        SEM.append({k: r[i] for k, i in cab.items()})
# (el nombre del jugador en las fichas, por su número de la planilla: así lo
# encuentran las tandas)
POR_ID = {}
for r in wb["Fichas"].iter_rows(min_row=2, values_only=True):
    if r and r[0] and r[7] is not None:
        POR_ID.setdefault(r[7], r[5])


def nombre_sem(x, club, s):
    j = x["Jugador"]
    if (j, club, s) in TANDA or (DE_EG.get(j), club, s) in TANDA:
        return j
    return POR_ID.get(x["ID jugador"], j)


# (1996-97: la planilla no tiene el Apertura 1996 y del Clausura 1997 tiene
# solo dos fechas: sin corte de los jugadores, como 1989-90 y 1990-91)
# 1991-92 y 1997-98, de las filas de El Gráfico (partidos de cada torneo); en
# 1997-98, los goles, titularidades y el promedio del Apertura, de la hoja Sem.
for anio, archivo in ((a, f"eg-{a}-filas.json") for a in (1992, *range(1998, ULTIMA + 1))):
    t = T.get(anio)
    if t is None or t["corte"] is None:
        continue
    # (las dos formas del mismo jugador, historicos/eg-mismo-jugador.json,
    # desde el 26/12/2026: una sola)
    mismo = json.load(open(D / "historicos/eg-mismo-jugador.json")).get(str(anio), {})
    for x in json.load(open(D / "historicos" / archivo))["filas"]:
        y = t["jug"][(mismo.get(x["jugador"], {}).get("es", x["jugador"]), x["abrev"])]
        y["pj"] += x["pj"]
        y["pj1"] += x.get("apertura", 0)
        y["tit"] += x.get("titular", 0)
        y["goles"] += x.get("goles", 0)
        # (1998-99, desde el 31/12/2026: el Apertura viene en la fila)
        m = x.get("mitad")
        if m:
            y["tit1"] += m["titular"]
            y["goles1"] += m["goles"]
            if m.get("calif"):
                y["prom1"] += m["prom"] * m["calif"]
                y["promPj1"] += m["calif"]
if 1998 in T:
    t = T[1998]
    _m98 = json.load(open(D / "historicos/eg-mismo-jugador.json")).get("1998", {})
    es98 = lambda n: _m98.get(n, {}).get("es", n)  # noqa: E731
    for x in SEM:
        if x["Torneo"] != "Apertura 1997":
            continue
        club = CLUB.get(x["Club"], x["Club"])
        # (con el nombre que queda de las dos formas, eg-mismo-jugador.json:
        # desde el 28/12/2026, el Ciglic de Lanús es otro, Dante)
        y = t["jug"].get((es98(x["Jugador"]), club)) or t["jug"].get((es98(POR_ID.get(x["ID jugador"])), club))
        if y is None:
            continue
        y["tit1"] += x["Titular"] or 0
        y["goles1"] += x["Goles"] or 0
        if x["Promedio El Gráfico"]:
            y["prom1"] += x["Promedio El Gráfico"] * (x["PJ"] or 0)
            y["promPj1"] += x["PJ"] or 0

# --- salida
out = {"_nota": "Primera mitad de cada temporada 1931-1998 para el All-Star (tools/argentina/primera-mitad.py, 25/12/2026): el corte (la fecha del partido del medio o el primer torneo), los clubes y los jugadores (con el nombre de la tanda).", "temporadas": {}}
resumen = []
for s, t in sorted(T.items()):
    if t["en1"] is None:
        out["temporadas"][str(s)] = {"corte": None}
        resumen.append(f"{s}: sin corte (un solo torneo)")
        continue
    if not any(x["pj1"] for x in t["jug"].values()):
        out["temporadas"][str(s)] = {"corte": t["corte"], "clubes": {c: dict(x) for c, x in sorted(t["clubes"].items())}, "jugadores": None}
        resumen.append(f"{s}: corte {t['corte']} de los clubes; los jugadores sin corte (un solo torneo en la planilla)")
        continue
    js = []
    for (j, club), x in sorted(t["jug"].items(), key=lambda kv: (kv[0][1] or "", kv[0][0] or "")):
        q = quien(j, club, s)
        if q is None:
            sin_tanda[s] += 1
            continue
        fila = {**q, "club": club, **{k: x[k] for k in ("pj", "pj1", "tit", "tit1", "goles", "goles1")}}
        if x["promPj"]:
            fila["prom"] = round(x["prom"] / x["promPj"], 3)
        if x["promPj1"]:
            fila["prom1"] = round(x["prom1"] / x["promPj1"], 3)
        js.append(fila)
    out["temporadas"][str(s)] = {"corte": t["corte"], "clubes": {c: dict(x) for c, x in sorted(t["clubes"].items())}, "jugadores": js}
    resumen.append(f"{s}: corte {t['corte']}, {len(js)} jugadores" + (f", {sin_tanda[s]} sin su jugador en las tandas" if sin_tanda[s] else "") + (f", {sin_partido[s]} filas sin partido" if sin_partido[s] else ""))
SALIDA.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
print("\n".join(resumen))
print(f"Total: {sum(len(v.get('jugadores') or []) for v in out['temporadas'].values())} filas de jugadores; {sum(sin_tanda.values())} sin su jugador en las tandas; {sum(sin_partido.values())} filas de las planillas sin partido")
