# Tablas de posiciones históricas desde la planilla del usuario (desde la
# v2.34.8: data/argentina/tablas-historicas/fuente/, 1932-1966). Uso:
#
#   python3 tools/argentina/tablas-desde-xlsx.py data/argentina/tablas-historicas/fuente/ARCHIVO.xlsx
#
# Lee la hoja "Todas" (Año, Torneo, Pos, Equipo, general, local, visitante y
# Observaciones) y la hoja "Notas anuario", y escribe un archivo por temporada
# en data/argentina/tablas-historicas/AÑO.json (lo lee titulos.ts). Si el
# archivo ya existe (1932 y 1936, copiados a mano de las capturas), comprueba
# que las filas sean las mismas y conserva lo que se agregó a mano: los
# totales de la captura, la final de 1936 y las notas.
#
# Controles, por torneo:
# - cada fila: G + E + P = PJ; local + visitante = general; puntos = 2 por
#   victoria + empates, menos el descuento si lo hubo (se guarda aparte);
# - la tabla: ganados = perdidos y goles a favor = goles en contra, y lo de
#   local de unos es lo de visitante de otros (ganados de local = perdidos de
#   visitante, goles de local = goles recibidos de visitante, etc.).
#
# Clubes: nombre del anuario → abreviatura del archivo (CLUBES). Las fusiones
# de 1934 van al primer club del nombre (propuesta de Claude, aceptada por el
# usuario el 01/12).

import json
import sys
from collections import OrderedDict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
DIR = RAIZ / "data/argentina/tablas-historicas"

CLUBES = {
    "Almagro": "ALM",
    "Argentino de Quilmes": "AQU",
    "Argentinos Juniors": "ARG",
    "Atlanta": "ATL",
    "Atlanta-Arg. Juniors": "ATL",  # fusión de 1934 (25 fechas): a Atlanta
    "Banfield": "BAN",
    "Boca Juniors": "BOC",
    "Central Córdoba (Ros.)": "CCR",
    "Chacarita Juniors": "CHA",
    "Colón": "COL",
    "Estudiantes (EP)": "EST",
    "Estudiantes (LP)": "EST",
    "Ferro Carril Oeste": "FCO",
    "Gimnasia y Esg. (EP)": "GIM",
    "Gimnasia y Esg. (LP)": "GIM",
    "Huracán": "HUR",
    "Independiente": "IND",
    "Lanús": "LAN",
    "Los Andes": "AND",
    "Newell's Old Boys": "NOB",
    "Platense": "PLA",
    "Quilmes": "QUI",
    "Racing Club": "RAC",
    "River Plate": "RIV",
    "Rosario Central": "ROS",
    "San Lorenzo": "SLO",
    "Talleres (R.E.)": "TRE",
    "Talleres (R.E.)-Lanús": "TRE",  # fusión de 1934: a Talleres de Escalada
    "Tigre": "TIG",
    "Vélez Sarsfield": "VEL",
}
CLAVES = ["pj", "g", "e", "p", "gf", "gc", "pts"]

wb = openpyxl.load_workbook(sys.argv[1], data_only=True)
filas = list(wb["Todas"].iter_rows(min_row=2, values_only=True))
notas = {}
for anio, torneo, nota in wb["Notas anuario"].iter_rows(min_row=2, values_only=True):
    if nota:
        notas.setdefault((anio, torneo), []).append(nota)

por_anio = OrderedDict()
for r in filas:
    anio, torneo, pos, equipo = r[0], r[1], r[2], r[3]
    if anio is None:
        continue
    g = dict(zip(CLAVES, r[4:11]))
    l = dict(zip(CLAVES, r[12:19]))
    v = dict(zip(CLAVES, r[19:26]))
    obs = r[26]
    if equipo not in CLUBES:
        raise SystemExit(f"{anio} {equipo}: club sin abreviatura")
    fila = {"pos": pos, "club": equipo, "abbrev": CLUBES[equipo], "general": g, "local": l, "visitante": v}
    descuento = 2 * g["g"] + g["e"] - g["pts"]
    if descuento:
        fila["descuento"] = descuento
    if obs:
        fila["observaciones"] = obs
    por_anio.setdefault(anio, OrderedDict()).setdefault(torneo, []).append(fila)

problemas = []
for anio, torneos in por_anio.items():
    for torneo, fs in torneos.items():
        nombre = f"{anio} {torneo}"
        for f in fs:
            G, L, V = f["general"], f["local"], f["visitante"]
            for parte, x in (("general", G), ("local", L), ("visitante", V)):
                if x["g"] + x["e"] + x["p"] != x["pj"]:
                    problemas.append(f"{nombre} {f['club']} ({parte}): G+E+P no da PJ")
            if 2 * L["g"] + L["e"] != L["pts"] or 2 * V["g"] + V["e"] != V["pts"]:
                problemas.append(f"{nombre} {f['club']}: puntos de local o visitante")
            for k in CLAVES[:-1]:
                if L[k] + V[k] != G[k]:
                    problemas.append(f"{nombre} {f['club']}: local + visitante no da el total ({k})")
            if L["pts"] + V["pts"] != G["pts"] + f.get("descuento", 0):
                problemas.append(f"{nombre} {f['club']}: puntos de local + visitante")
        s = lambda parte, k: sum(f[parte][k] for f in fs)
        for a, b in (("g", "p"), ("gf", "gc")):
            if s("general", a) != s("general", b):
                problemas.append(f"{nombre}: suma de {a} ≠ suma de {b}")
        for a, b in (("g", "p"), ("e", "e"), ("p", "g"), ("gf", "gc"), ("gc", "gf")):
            if s("local", a) != s("visitante", b):
                problemas.append(f"{nombre}: local {a} ≠ visitante {b}")
if problemas:
    raise SystemExit("\n".join(problemas))

FUENTE = "Planilla del usuario (01/12/2026), tablas de posiciones 1932-1966 de los anuarios 'Fútbol Argentino: Crónicas y Estadísticas' (hoja 'Todas'; notas de la hoja 'Notas anuario')."
escritos = []
for anio, torneos in por_anio.items():
    ruta = DIR / f"{anio}.json"
    viejo = json.load(open(ruta)) if ruta.exists() else None
    lista = []
    for torneo, fs in torneos.items():
        t = {"nombre": torneo, "filas": fs}
        if notas.get((anio, torneo)):
            t["notasAnuario"] = notas[(anio, torneo)]
        lista.append(t)
    if viejo:
        # Mismas filas que lo copiado a mano de las capturas
        viejos = viejo.get("torneos") or [viejo]
        for tv, tn in zip(viejos, lista):
            a = [(f["abbrev"], [f[p][k] for p in ("general", "local", "visitante") for k in CLAVES]) for f in tv["filas"]]
            b = [(f["abbrev"], [f[p][k] for p in ("general", "local", "visitante") for k in CLAVES]) for f in tn["filas"]]
            if a != b:
                raise SystemExit(f"{anio}: las filas de la planilla no son las de las capturas")
            for k in ("totales", "campeon", "pagina", "nota"):
                if tv.get(k):
                    tn[k] = tv[k]
    salida = OrderedDict(temporada=anio, puntosPorVictoria=2, fuente=FUENTE)
    if viejo:
        salida["fuenteCapturas"] = viejo.get("fuente")
        for k in ("final", "notas"):
            if viejo.get(k):
                salida[k] = viejo[k]
    if len(lista) == 1:
        salida.update(nombreTorneo=lista[0]["nombre"], **{k: v for k, v in lista[0].items() if k != "nombre"})
    else:
        salida["torneos"] = lista
    json.dump(salida, open(ruta, "w"), ensure_ascii=False, indent="\t")
    open(ruta, "a").write("\n")
    escritos.append(f"{anio} ({sum(len(t['filas']) for t in lista)} filas{', ' + str(len(lista)) + ' torneos' if len(lista) > 1 else ''})")
print(f"Tablas escritas: {len(escritos)}: " + ", ".join(escritos))
desc = [(a, f["club"], f["descuento"]) for a, ts in por_anio.items() for fs in ts.values() for f in fs if f.get("descuento")]
print("Descuentos de puntos:", desc)
