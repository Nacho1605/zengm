# Lista de los jugadores históricos "importantes" de 1932-1989, de las
# planillas del proyecto "Anuarios" del usuario (fase 3; pedido del usuario del
# 02/12/2026: "las leyendas más los importantes"). Solo lee. Uso:
#
#   python3 -I tools/argentina/historicos-lista.py JUGADORES_1932_1966.xlsx ANUARIOS_1967_1989.xlsx
#
# Escribe data/argentina/historicos/lista.json y
# data/argentina/fase3/historicos-lista.md.
#
# Entra el que cumple una de estas (criterio de Claude, a revisar con el
# usuario):
# - leyenda del archivo (leyendas.json, por su "nombreAnuario");
# - 200 partidos o más en Primera (campeonatos);
# - 100 goles o más;
# - goleador de un campeonato.
# El mismo nombre en las dos planillas es el mismo jugador si sus temporadas
# se tocan (a 3 años o menos); si no, son homónimos.
# Puesto: en 1932-1966, el lugar más frecuente en las formaciones (el anuario
# las escribe en el orden clásico: 1 arquero, 2-3 backs, 4-6 medios, 7-11
# delanteros); en 1967-1989, "Arquero" si la planilla lo marca (las
# formaciones llegan en la parte 3).
# Títulos: campeonatos que ganó su club con 5 partidos o más suyos en ese
# torneo (1932-1966: campeones.json; 1967-1989: la hoja Torneos).
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
CAMPEONATOS = ("Campeonato Metropolitano", "Campeonato Nacional", "Campeonato de Primera División")
CLUBES = json.load(open(DATOS / "clubes-anuarios.json"))["clubes"]


def leer(ruta, hojas):
    wb = openpyxl.load_workbook(ruta, read_only=True, data_only=True)
    return {h: [r for r in list(wb[h].iter_rows(values_only=True))[1:] if r and r[0] is not None and r[1] is not None] for h in hojas if h in wb.sheetnames}


A = leer(sys.argv[1], ["Jugadores", "Goleadores", "Formaciones"])
B = leer(sys.argv[2], ["Jugadores", "Goleadores", "Torneos"])


def anio(a, torneo=""):
    m = re.fullmatch(r"(\d{4})/(\d{2})", str(a))
    if not m:
        return int(a)
    return int(m.group(1)[:2] + m.group(2))


def cuenta(torneo):
    """¿Torneo de campeonato? (las filas "A + B" cuentan si alguno lo es)"""
    return any(t.strip() in CAMPEONATOS or t.strip().startswith("Campeonato") or t.strip().startswith("Copa") for t in str(torneo).split("+"))


# Puesto por el orden de las formaciones (1932-1966)
PUESTO = {1: "C", 2: "FC", 3: "PF", 4: "GF", 5: "G", 6: "GF", 7: "SF", 8: "PG", 9: "F", 10: "PG", 11: "SF"}
NOMBRE_PUESTO = {"C": "Arquero", "FC": "Central", "PF": "Central", "GF": "Lateral/medio", "G": "Centrojás", "SG": "Volante", "PG": "Insider", "SF": "Puntero", "F": "Centrodelantero"}
lugares = defaultdict(Counter)
orden = defaultdict(list)
for r in A.get("Formaciones", []):
    if r[7] == "Titular":
        orden[(r[0], r[1], r[2], r[3], r[4], r[5])].append(r[6])
for k, v in orden.items():
    if len(v) == 11:
        for i, j in enumerate(v):
            lugares[j][i + 1] += 1

# Campeones
campeones = {x["temporada"]: x["campeon"] for x in json.load(open(DATOS / "campeones.json"))["temporadas"]}
camp_torneo = {}
for r in B["Torneos"]:
    if r[1] in CAMPEONATOS and r[5]:
        camp_torneo[(r[0], r[1])] = r[5]

# Jugadores: una entrada por persona
filas = defaultdict(list)
for origen, J in (("1932-1966", A["Jugadores"]), ("1967-1989", B["Jugadores"])):
    for r in J:
        if not cuenta(r[1]):
            continue
        filas[(origen, r[3])].append(r)
personas = {}
for (origen, nombre), rs in filas.items():
    personas[(origen, nombre)] = rs
# Unir el mismo nombre si las temporadas se tocan
unidos = {}
for (origen, nombre), rs in personas.items():
    if origen == "1967-1989" and ("1932-1966", nombre) in personas:
        ult = max(anio(r[0]) for r in personas[("1932-1966", nombre)])
        pri = min(anio(r[0]) for r in rs)
        if pri - ult <= 3:
            unidos[("1932-1966", nombre)] = ("1967-1989", nombre)
grupo = {}
for k in personas:
    if k in unidos.values():
        continue
    grupo[k] = list(personas[k]) + (personas[unidos[k]] if k in unidos else [])

# Goleadores, por persona (nombre y planilla): un homónimo de otra época no
# hereda los títulos de goleo
goleador = defaultdict(list)
for origen, G in (("1932-1966", A["Goleadores"]), ("1967-1989", B["Goleadores"])):
    for r in G:
        if r[2] == 1 and (origen == "1932-1966" or r[1] in CAMPEONATOS):
            goleador[(origen, r[3])].append(f"{r[0]}" + ("" if origen == "1932-1966" else f" {r[1].replace('Campeonato ', '')[:5]}."))

leyendas = {e["nombreAnuario"]: e for e in json.load(open(DATOS / "leyendas.json"))["jugadores"] if e.get("nombreAnuario")}

lista = []
for (origen, nombre), rs in grupo.items():
    pj = sum(r[6] or 0 for r in rs)
    tit = sum(r[7] or 0 for r in rs)
    goles = sum(r[9] or 0 for r in rs)
    anios = sorted({anio(r[0]) for r in rs})
    clubes = Counter()
    for r in rs:
        clubes[r[2]] += r[6] or 0
    titulos = []
    for r in rs:
        if (r[6] or 0) < 5:
            continue
        s = anio(r[0])
        if isinstance(r[0], int) and s <= 1966 and campeones.get(s) and CLUBES.get(r[2]) == campeones[s]:
            titulos.append(str(s))
        for t in str(r[1]).split(" + "):
            if camp_torneo.get((r[0], t.strip())) == r[2]:
                titulos.append(f"{r[0]} {t.strip().replace('Campeonato ', '')[:5]}.")
    titulos = sorted(set(titulos))
    gol = goleador.get((origen, nombre), []) + (goleador.get(unidos[(origen, nombre)], []) if (origen, nombre) in unidos else [])
    ley = leyendas.get(nombre)
    motivos = [m for m, ok in (("leyenda", ley), ("200 PJ", pj >= 200), ("100 goles", goles >= 100), ("goleador", gol)) if ok]
    if not motivos:
        continue
    lug = lugares.get(nombre)
    pos = ley["pos"] if ley else (PUESTO[lug.most_common(1)[0][0]] if lug else ("C" if any(r[5] == "Arquero" for r in rs) else None))
    lista.append({
        "nombre": nombre,
        "completo": max((r[4] or r[3] for r in rs), key=len),
        "desde": anios[0], "hasta": anios[-1], "temporadas": len(anios),
        "clubes": [c for c, _ in clubes.most_common()],
        "pjPorClub": dict(clubes.most_common()),
        "pj": pj, "titular": tit, "goles": goles,
        "titulos": titulos, "goleador": gol,
        "puesto": pos, "puestoOrigen": "leyenda" if ley else ("formaciones" if lug else ("planilla" if pos else None)),
        "lugares": dict(lug.most_common(3)) if lug else None,
        "leyenda": bool(ley), "motivos": motivos,
    })
lista.sort(key=lambda x: (-x["pj"], -x["goles"]))
json.dump({"_nota": "Jugadores históricos importantes 1932-1989 (historicos-lista.py, 02/12/2026): leyendas, 200 PJ, 100 goles o goleador de un campeonato. De las planillas de los anuarios del usuario.", "jugadores": lista}, open(DATOS / "historicos/lista.json", "w"), ensure_ascii=False, indent="\t")

c = Counter(m for x in lista for m in x["motivos"])
porDecada = Counter(x["desde"] // 10 * 10 for x in lista)
md = ["# Los jugadores históricos importantes, 1932-1989 (02/12/2026)", "",
      "Pedido del usuario: \"las leyendas más los importantes\". De las planillas de los",
      "anuarios (`jugadores_1932_1966.xlsx` y `anuarios_1967_1989_parte2.xlsx`), con",
      "`tools/argentina/historicos-lista.py`; los datos, en `data/argentina/historicos/lista.json`.", "",
      "**Entra el que cumple una de estas** (criterio de Claude, para revisar):",
      "- leyenda del archivo (de las 64, las que están en los anuarios);",
      "- 200 partidos o más en Primera;",
      "- 100 goles o más;",
      "- goleador de un campeonato.", "",
      "Cuentan solo los campeonatos (no el Reclasificatorio, el Promocional, las",
      "liguillas, etc.). Si el mismo nombre está en las dos planillas, es el mismo",
      "jugador cuando sus temporadas se tocan; si no, son homónimos.", "",
      f"**Total: {len(lista)} jugadores.**",
      f"- {c['leyenda']} leyendas;",
      f"- {c['200 PJ']} con 200 partidos o más;",
      f"- {c['100 goles']} con 100 goles o más;",
      f"- {c['goleador']} goleadores de un campeonato.", "",
      "Uno puede cumplir varias condiciones.",
      f"Por la década en que debutaron: " + ", ".join(f"{d}: {n}" for d, n in sorted(porDecada.items())) + ".", "",
      "**Puesto:**",
      "- 1932-1966: el lugar más frecuente en las formaciones, en el orden",
      "  clásico (1 arquero; 2 y 3 backs; 4 y 6 medios; 5 centrojás; 7 y 11",
      "  punteros; 8 y 10 insiders; 9 centrodelantero);",
      "- 1967-1989: solo los arqueros, hasta que lleguen las formaciones de la",
      "  parte 3 (\"?\").", "",
      "**Títulos:** campeonatos que ganó su club con 5 partidos suyos o más.", "",
      "| # | Jugador | Años | Puesto | Clubes (PJ) | PJ | Goles | Títulos | Goleador | Por qué |",
      "|---|---|---|---|---|---|---|---|---|---|"]
for i, x in enumerate(lista, 1):
    clubes = ", ".join(f"{k} {v}" for k, v in list(x["pjPorClub"].items())[:3]) + (" …" if len(x["pjPorClub"]) > 3 else "")
    nom = x["completo"] + (" ⭐" if x["leyenda"] else "")
    md.append(f"| {i} | {nom} | {x['desde']}-{x['hasta']} | {NOMBRE_PUESTO.get(x['puesto'], '?') if x['puesto'] else '?'} | {clubes} | {x['pj']} | {x['goles']} | {len(x['titulos']) or ''} | {', '.join(x['goleador'])} | {', '.join(x['motivos'])} |")
md += ["", "⭐ = leyenda que ya está en el archivo."]
open(DATOS / "fase3/historicos-lista.md", "w").write("\n".join(md) + "\n")
print(f"{len(lista)} jugadores; {dict(c)}; por década {dict(sorted(porDecada.items()))}")
print("sin puesto:", sum(1 for x in lista if not x["puesto"]), "| unidos entre planillas:", len(unidos))
