# Control propio de una planilla de jugadores del proyecto "Anuarios" del
# usuario (hojas Goleadores, Jugadores, Goles, Formaciones y Clubes; la de
# 1932-1966 llegó el 02/12/2026). Solo lee. Uso:
#
#   python3 -I tools/argentina/anuarios-jugadores-verificar.py PLANILLA.xlsx
#
# Controla, sin mirar la hoja "Controles" del proyecto:
# 1. Goles: en cada partido, los goles de la hoja suman el resultado del
#    partido de data/argentina/partidos-historicos/ (los en contra, para el
#    rival).
# 2. Formaciones: 11 titulares por club en cada partido; el PJ de la hoja
#    Jugadores contra las veces que el jugador figura en las formaciones.
# 3. Jugadores: los goles de cada club en cada torneo contra los de sus
#    partidos.
# 4. Goleadores: contra la hoja Jugadores.
# 5. Contra la tabla de goleadores históricos del usuario
#    (conversion/goleadores-historicos.json): los goles de 1932-1966 de los que
#    jugaron esos años no pueden pasar su total de carrera.
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

DATOS = Path(__file__).resolve().parents[2] / "data/argentina"
CLUBES = json.load(open(DATOS / "clubes-anuarios.json"))["clubes"]
wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
hoja = lambda n: [r for r in list(wb[n].iter_rows(values_only=True))[1:] if r and r[0] is not None and r[1] is not None]
JUG, GOL, FOR, GOLEADORES = hoja("Jugadores"), hoja("Goles"), hoja("Formaciones"), hoja("Goleadores")


def norm(s):
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower())


# Partidos del repositorio: (año, local, visitante, fecha) -> goles
partidos = {}
for f in sorted((DATOS / "partidos-historicos").glob("*.json")):
    d = json.load(open(f))
    for p in d["partidos"]:
        partidos[(p["temporada"], p["clubLocal"], p["clubVisitante"], str(p["fecha"]))] = p["goles"]

# 1. Goles por partido
goles = defaultdict(lambda: [0, 0])
for r in GOL:
    anio, torneo, fecha, local, visita, club = r[0], r[1], r[2], r[3], r[4], r[5]
    k = (anio, local, visita, str(fecha))
    tipo = str(r[8] or "")
    a_favor = club if tipo != "en contra" else (visita if club == local else local)
    goles[k][0 if a_favor == local else 1] += 1
sin_partido = [k for k in goles if k not in partidos]
distintos = [(k, goles[k], partidos[k]) for k in goles if k in partidos and partidos[k][0] is not None and list(goles[k]) != list(partidos[k])]
con_goles = [k for k, g in partidos.items() if k[0] <= 1966 and g[0] is not None and sum(g) > 0]
sin_detalle = [k for k in con_goles if k not in goles]

# 2. Formaciones
titulares = Counter()
pj_form = Counter()
for r in FOR:
    k = (r[0], r[3], r[4], str(r[2]))
    if r[7] == "Titular":
        titulares[(k, r[5])] += 1
    pj_form[(r[0], r[1], r[5], r[6])] += 1
no11 = [(k, n) for k, n in titulares.items() if n != 11]
pj_dif = [(r[0], r[2], r[3], r[6], pj_form.get((r[0], r[1], r[2], r[3]), 0)) for r in JUG if (r[6] or 0) != pj_form.get((r[0], r[1], r[2], r[3]), 0)]

# 3. Goles de los jugadores contra los del club
gf = Counter()
for (anio, local, visita, fecha), g in partidos.items():
    if anio <= 1966 and g[0] is not None:
        gf[(anio, local)] += g[0]
        gf[(anio, visita)] += g[1]
gj = Counter()
for r in JUG:
    gj[(r[0], r[2])] += r[9] or 0
dif_club = [(k, gj[k], gf[k]) for k in gj if abs(gj[k] - gf[k]) > 2]

# 4. Goleadores contra Jugadores
idx = Counter()
for r in JUG:
    idx[(r[0], r[1], r[2], norm(r[3]))] += r[9] or 0
dif_gol = [r for r in GOLEADORES if idx.get((r[0], r[1], r[4], norm(r[3]))) != r[5]]

# 5. Contra la tabla de goleadores históricos
hist = json.load(open(DATOS / "conversion/goleadores-historicos.json"))["goleadores"]
tot = Counter()
for r in JUG:
    tot[norm(str(r[3]).split(",")[0])] += r[9] or 0
cruce = []
for g in hist:
    ap = norm(g["jugador"].split()[-1])
    cruce.append((g["jugador"], g["goles"], tot.get(ap)))

print(f"Goles: {len(GOL)} filas en {len(goles)} partidos; sin partido en el repositorio: {len(sin_partido)}; no dan el resultado: {len(distintos)}; partidos con goles sin detalle: {len(sin_detalle)} de {len(con_goles)}")
for x in distintos[:15]:
    print("   ", x)
print(f"Formaciones: {len(FOR)} filas; clubes con titulares distintos de 11: {len(no11)} de {len(titulares)}")
for x in no11[:10]:
    print("   ", x)
print(f"Jugadores: {len(JUG)} filas; PJ distinto de las formaciones: {len(pj_dif)}")
print(f"Goles de los jugadores contra los del club (club y año): {len(gj)}; con más de 2 de diferencia: {len(dif_club)}")
for x in dif_club[:15]:
    print("   ", x)
print(f"Goleadores: {len(GOLEADORES)} filas; distintos de la hoja Jugadores: {len(dif_gol)}")
for r in dif_gol[:10]:
    print("   ", r[:6])
print("Tabla de goleadores históricos (total de carrera) contra los goles 1932-1966 del mismo apellido (pueden sumar homónimos):")
for j, g, t in cruce[:25]:
    print(f"    {j}: carrera {g}, 1932-1966 {t}")
