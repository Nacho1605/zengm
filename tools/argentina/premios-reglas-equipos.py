#!/usr/bin/env python3
"""Control de las reglas de los equipos ideales 1931-1998 en un archivo armado
(26/12/2026 (5); el usuario: "Revisar si con estos cambios se siguen
cumpliendo todas las reglas").

    python3 -I tools/argentina/premios-reglas-equipos.py ARCHIVO.json INFORME.md

Lee los premios del archivo (los de rank 1 de cada temporada) y, por año y
quinteto (TOTS-D, TOTS-M, TOTS-A), mira:
  - tope de 2 del mismo club, salvo "sinTope" (1931 TOTS-A: Zozaya, Scopelli
    y Guaita, el usuario: "Cambiá a Alberino por Guaita");
  - TOTS-D y TOTS-M con cuatro clubes distintos (como mucho un club con 2),
    salvo las excepciones del usuario ("sinCuatroClubes" de
    premios/decisiones-usuario.json);
  - TOTS-D desde 1962 con tres centrales (FC o PF) y dos laterales (GF);
  - cada uno de la línea del quinteto (por su puesto de ese año), sin arqueros
    y en un solo equipo ideal;
  - la mitad de los partidos del año, salvo "sinMitad" (1985, temporada de
    lockout: "Francescoli se queda porque 1985 es una lockout season", el
    usuario), y, en los años con titularidades reales (1970-1989, 1992 y
    1998), titular en la mitad de sus partidos;
  - los premiados en su quinteto: MVP (si no es arquero), DPOY (los
    mediocampistas en el TOTS-M) y los premios de puesto (STR, WNG, N10, MID,
    FB, CB), salvo los que el usuario saca ("fuera") y el WNG desde 1990;
  - coherencia del puesto: si el ganador de un premio de puesto no está en
    ningún equipo ideal, ningún otro de ese puesto está en el quinteto de su
    línea (el usuario, 1931: "si el que entra en el TOTS-A al sacar a Guaita
    es Peucelle, entonces debemos darle el WNG a Peucelle, o elegir un
    delantero centro para reemplazar a Guaita"), salvo "sinPuesto" (1997
    TOTS-A, Barros Schelotto: "su posición es bastante ambigua").
No toca el archivo.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ARCHIVO, INFORME = sys.argv[1], sys.argv[2]
DEC = json.load(open("data/argentina/premios/decisiones-usuario.json"))["temporadas"]
L = json.load(open(ARCHIVO))
ABR = {t["tid"]: t["abbrev"] for t in L["teams"]}
ULTIMA = json.load(open(Path(__file__).resolve().parents[2] / "data/argentina/historicos/ultima-temporada.json"))["ultima"]
TITULARES_REALES = set(range(1970, 1990)) | {1992, *range(1998, ULTIMA + 1)}
EQ = {"TOTSD": "TOTS-D", "TOTSM": "TOTS-M", "TOTSA": "TOTS-A"}
LI = {"TOTS-D": "D", "TOTS-M": "M", "TOTS-A": "A"}


def lineas(pos, s):
    if s <= 1961:
        m = {"FC": "D", "PF": "D", "GF": "M", "G": "M", "SG": "M", "PG": "A", "SF": "A", "F": "A"}
    elif s <= 1966:
        m = {"FC": "D", "PF": "D", "GF": "D", "G": "M", "SG": "M", "PG": "MA", "SF": "A", "F": "A"}
    else:
        m = {"FC": "D", "PF": "D", "GF": "D", "G": "M", "SG": "M", "PG": "M", "SF": "A", "F": "A"}
    return m.get(pos, "")


def puestos(premio, s):
    return {"STR": {"F"}, "WNG": {"SF"}, "N10": {"PG"}, "MID": {"G", "SG"} | ({"GF"} if s < 1962 else set()),
            "FB": {"GF"} if s >= 1962 else set(), "CB": {"FC", "PF"}}[premio]


GCLUB = defaultdict(dict)
for t in L["teams"]:
    for ts in t.get("seasons", []):
        g = (ts.get("won") or 0) + (ts.get("lost") or 0) + (ts.get("tied") or 0) + (ts.get("otl") or 0)
        if g:
            GCLUB[ts["season"]][t["tid"]] = g

d = defaultdict(dict)      # temporada -> pid -> datos
gan = defaultdict(dict)    # temporada -> premio -> [pid]
for p in L["players"]:
    rat = {r["season"]: r for r in p.get("ratings", [])}
    nom = (p.get("firstName", "") + " " + p.get("lastName", "")).strip()
    for r in p.get("stats", []):
        s = r["season"]
        if r["playoffs"] or not r.get("gp") or not 1931 <= s <= ULTIMA or s not in rat:
            continue
        x = d[s].setdefault(p["pid"], {"nombre": nom, "gp": 0, "gs": 0, "tids": Counter(), "pos": rat[s]["pos"]})
        x["gp"] += r["gp"]
        x["gs"] += r.get("gs") or 0
        x["tids"][r["tid"]] += r["gp"]
    for a in p.get("awards", []):
        s = a.get("season")
        if a.get("rank") == 1 and a.get("shortName") and s and 1931 <= s <= ULTIMA:
            gan[s].setdefault(EQ.get(a["shortName"], a["shortName"]), []).append(p["pid"])

problemas = defaultdict(list)
n_eq = 0
for s in range(1931, ULTIMA + 1):
    if s not in d:
        continue
    G = max(GCLUB[s].values())
    for x in d[s].values():
        x["club"] = ABR[x["tids"].most_common(1)[0][0]]
    fuera = {(n, c) for v in DEC.get(str(s), {}).get("fuera", {}).values() for n, c in v}
    sin4 = set(DEC.get(str(s), {}).get("sinCuatroClubes", []))
    sintope = set(DEC.get(str(s), {}).get("sinTope", []))
    sinpuesto = set(DEC.get(str(s), {}).get("sinPuesto", []))
    sinmitad = set(DEC.get(str(s), {}).get("sinMitad", []))  # 1985, temporada de lockout (el usuario, 26/12/2026 (9))
    en_eq = {}
    for k in ("TOTS-D", "TOTS-M", "TOTS-A"):
        for q in gan[s].get(k, []):
            if q in en_eq:
                problemas[s].append(f"{k}: {d[s][q]['nombre']} también está en el {en_eq[q]}")
            en_eq[q] = k
    nom = lambda q: f"{d[s][q]['nombre']} ({d[s][q]['club']}, {d[s][q]['pos']})"
    for k in ("TOTS-D", "TOTS-M", "TOTS-A"):
        e = gan[s].get(k, [])
        if not e:
            continue
        n_eq += 1
        if len(e) != 5:
            problemas[s].append(f"{k}: {len(e)} jugadores")
        cnt = Counter(d[s][q]["club"] for q in e)
        if max(cnt.values()) > 2 and k not in sintope:
            problemas[s].append(f"{k}: más de 2 de {', '.join(c for c, n in cnt.items() if n > 2)}")
        if k != "TOTS-A" and sum(1 for n in cnt.values() if n >= 2) > 1:
            if k in sin4:
                pass
            else:
                problemas[s].append(f"{k}: {sum(1 for n in cnt.values() if n >= 2)} clubes con dos ({', '.join(c for c, n in cnt.items() if n >= 2)})")
        if k == "TOTS-D" and s >= 1962:
            c = sum(1 for q in e if d[s][q]["pos"] in ("FC", "PF"))
            if c != 3 or len(e) - c != 2:
                problemas[s].append(f"{k}: {c} centrales y {len(e) - c} laterales")
        for q in e:
            x = d[s][q]
            if x["pos"] == "C":
                problemas[s].append(f"{k}: {nom(q)} es arquero")
            elif LI[k] not in lineas(x["pos"], s):
                problemas[s].append(f"{k}: {nom(q)} no es de la línea")
            if x["gp"] < 0.5 * G and k not in sinmitad:
                problemas[s].append(f"{k}: {nom(q)} jugó {x['gp']} de {G}")
            if s in TITULARES_REALES and (x["gs"] == 0 or x["gp"] > 2 * x["gs"]):
                problemas[s].append(f"{k}: {nom(q)} fue suplente ({x['gs']} de titular en {x['gp']})")
    # premiados en su quinteto
    for k in ("MVP", "DPOY", "STR", "WNG", "N10", "MID", "FB", "CB"):
        for q in gan[s].get(k, []):
            if q not in d[s] or d[s][q]["pos"] == "C" or (d[s][q]["nombre"], d[s][q]["club"]) in fuera:
                continue
            if k == "WNG" and s >= 1990:
                continue
            li = lineas(d[s][q]["pos"], s)
            if k == "DPOY" and d[s][q]["pos"] in ("G", "SG", "PG") or (k == "DPOY" and s < 1962 and d[s][q]["pos"] == "GF"):
                li = "M"
            if q not in en_eq:
                problemas[s].append(f"{k} {nom(q)} no está en ningún equipo ideal")
            elif LI[en_eq[q]] not in li:
                problemas[s].append(f"{k} {nom(q)} está en el {en_eq[q]}")
    # coherencia del puesto
    for k in ("STR", "WNG", "N10", "MID", "FB", "CB"):
        for w in gan[s].get(k, []):
            if w not in d[s] or w in en_eq:
                continue
            for q, eq in en_eq.items():
                if d[s][q]["pos"] in puestos(k, s) and eq not in sinpuesto:
                    problemas[s].append(f"{eq}: {nom(q)} es del puesto del {k} y el ganador, {d[s][w]['nombre']} ({d[s][w]['club']}), no está en ningún equipo ideal")

with open(INFORME, "w") as f:
    f.write(f"# Reglas de los equipos ideales 1931-{ULTIMA}\n\n`{ARCHIVO.rsplit('/', 1)[-1]}`: {n_eq} quintetos de {len([s for s in d])} temporadas; ")
    f.write(f"{sum(len(v) for v in problemas.values())} problemas.\n\n")
    for s in sorted(problemas):
        f.write(f"## {s}\n\n" + "".join(f"- {x}\n" for x in problemas[s]) + "\n")
print(f"{n_eq} quintetos; {sum(len(v) for v in problemas.values())} problemas")
for s in sorted(problemas):
    for x in problemas[s]:
        print(s, x)
