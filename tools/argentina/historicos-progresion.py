# Prueba: progresión de OVR de jugadores históricos (1932-1989) con los datos
# de los anuarios (fase 3; pregunta del usuario del 02/12/2026: "¿Se puede
# calcular el OVR de los jugadores con progresión como hicimos con los
# retirados?"). Solo lee. Uso:
#
#   python3 tools/argentina/revision-datos.py ARCHIVO.json D.json
#   python3 tools/argentina/historicos-progresion.py D.json JUGADORES_1932_1966.xlsx ANUARIOS_1967_1989.xlsx "APELLIDO, Nombre" ...
#
# El modelo de los retirados (progresion-retirados.py) usa minutos,
# titularidades, goles y asistencias por 90', Sofascore, la fuerza del club,
# las copas, la edad y la capitanía, ajustado sobre los 870 de 2026. Para los
# históricos, la misma idea con solo lo que traen los anuarios:
# - minutos (titular 90', entró 25'; antes de los cambios, casi todos
#   titulares), titularidades y goles por 90' (sin asistencias ni Sofascore);
# - los goles, en la escala de 2026: por los goles por partido de esa
#   temporada contra los de 2026 (en los años 30 se hacían muchos más);
# - la fuerza del club: sus puntos por partido en las tablas de esa
#   temporada, con 3 por victoria como en 2026; campeón y subcampeón, como
#   las copas del modelo;
# - la edad: la del archivo si es leyenda; si no, se supone que debutó a los
#   20;
# - el puesto, de historicos/lista.json (las formaciones).
# Carga topeada en 34 partidos de titular, como en los retirados.
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
D = json.load(open(sys.argv[1]))
NOMBRES = sys.argv[4:]
G = {"C": "ARQ", "FC": "CEN", "PF": "CEN", "GF": "LAT", "G": "MED", "SG": "MED", "PG": "OFE", "SF": "OFE", "F": "DEL"}
CAMPEONATOS = ("Campeonato Metropolitano", "Campeonato Nacional", "Campeonato de Primera División")
NOMBRE = {"C": "arquero", "FC": "central", "PF": "central", "GF": "lateral o medio", "G": "centrojás", "SG": "volante", "PG": "insider", "SF": "puntero", "F": "centrodelantero"}


def feats(x):
    k = 2 if x["medio"] else 1
    m = x["min"] * k
    ms = min(m / 3600, 1.3)
    st = max(x["pj"] - x["entro"], 0) * k / 40
    g90 = x["goles"] / max(x["min"], 270) * 90
    e = x["edad"] - 27
    g = x["g"]
    f = [1, ms, ms**0.5, st, x["ppg"], x["copa"], e, e * e / 10, 1 if x["edad"] <= 20 else 0]
    if g != "ARQ":
        f += [1 if g == kk else 0 for kk in ("LAT", "MED", "OFE", "DEL")]
        f += [g90 if g in ("OFE", "DEL") else 0, g90 if g == "MED" else 0, g90 if g in ("CEN", "LAT") else 0]
    return f


B = {}
R2 = {}
for grupo in ("ARQ", "CAMPO"):
    xs = [d for d in D if (d["g"] == "ARQ") == (grupo == "ARQ")]
    A = np.array([feats(d) for d in xs], float)
    y = np.array([d["ovr"] for d in xs], float)
    lam = np.eye(A.shape[1])
    lam[0, 0] = 0
    B[grupo] = np.linalg.solve(A.T @ A + lam, A.T @ y)
    p = A @ B[grupo]
    R2[grupo] = (1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum(), float(np.sqrt(((y - p) ** 2).mean())))
modelo = lambda x: float(np.array(feats(x)) @ B["ARQ" if x["g"] == "ARQ" else "CAMPO"])

# Goles por partido de 2026 y de cada temporada histórica (partidos de liga)
t26 = json.load(open(DATOS / "tablas-2026.json"))["anual"]
gpm26 = sum(r["gf"] for r in t26) / (sum(r["j"] for r in t26) / 2)
gpm = {}
for f in (DATOS / "partidos-historicos").glob("*.json"):
    d = json.load(open(f))
    gs = [sum(p["goles"]) for p in d["partidos"] if p["tipo"] == "Liga" and p.get("campeonato") is not False and None not in p["goles"]]
    if gs:
        gpm[d["temporada"]] = sum(gs) / len(gs)

# Fuerza del club por temporada (puntos por partido con 3 por victoria) y campeón
ppg = {}
for f in (DATOS / "tablas-historicas").glob("[0-9]*.json"):
    t = json.load(open(f))
    acc = defaultdict(lambda: [0, 0, 0])
    for tor in t.get("torneos", [t]):
        for r in tor["filas"]:
            a = acc[r["club"]]
            a[0] += r["general"]["g"]
            a[1] += r["general"]["e"]
            a[2] += r["general"]["pj"]
    for club, (g, e, pj) in acc.items():
        ppg[(t["temporada"], club)] = (3 * g + e) / pj
CLUBES = json.load(open(DATOS / "clubes-anuarios.json"))["clubes"]
camp = {x["temporada"]: x for x in json.load(open(DATOS / "campeones.json"))["temporadas"]}

lista = {x["nombre"]: x for x in json.load(open(DATOS / "historicos/lista.json"))["jugadores"]}
leyendas = {e["nombreAnuario"]: e for e in json.load(open(DATOS / "leyendas.json"))["jugadores"] if e.get("nombreAnuario")}


def anio(a):
    m = re.fullmatch(r"(\d{4})/(\d{2})", str(a))
    return int(m.group(1)[:2] + m.group(2)) if m else int(a)


filas = defaultdict(list)
for ruta in sys.argv[2:4]:
    wb = openpyxl.load_workbook(ruta, read_only=True, data_only=True)
    for r in list(wb["Jugadores"].iter_rows(values_only=True))[1:]:
        if r and r[3] in NOMBRES and any(t.strip().startswith(("Campeonato", "Copa")) for t in str(r[1]).split("+")):
            filas[r[3]].append(r)

print(f"Modelo para los históricos (sin asistencias ni Sofascore), sobre los 870 de 2026: R² campo {R2['CAMPO'][0]:.2f} (error típico {R2['CAMPO'][1]:.1f}), arqueros {R2['ARQ'][0]:.2f} ({R2['ARQ'][1]:.1f}); goles por partido 2026 {gpm26:.2f}")
salida = {}
for nombre in NOMBRES:
    x = lista.get(nombre)
    rs = filas.get(nombre, [])
    if not x or not rs:
        print(f"\n{nombre}: no está en la lista")
        continue
    ley = leyendas.get(nombre)
    nac = ley["nacimiento"] if ley else x["desde"] - 20
    g = G[x["puesto"]] if x["puesto"] else None
    if not g:
        print(f"\n{nombre}: sin puesto (1967-1989: hace falta la parte 3)")
        continue
    tem = defaultdict(lambda: {"pj": 0, "tit": 0, "entro": 0, "goles": 0, "clubes": Counter()})
    for r in rs:
        s = anio(r[0])
        t = tem[s]
        t["pj"] += r[6] or 0
        t["tit"] += r[7] or 0
        t["entro"] += r[8] or 0
        t["goles"] += r[9] or 0
        t["clubes"][r[2]] += r[6] or 0
    print(f"\n{x['completo']} ({NOMBRE.get(x['puesto'], x['puesto'])}; nacido en {nac}{'' if ley else ', supuesto'}{'; en el archivo: OVR ' + str(ley['ovr']) if ley else ''})")
    serie = []
    for s in sorted(tem):
        t = tem[s]
        club = t["clubes"].most_common(1)[0][0]
        tit = min(t["tit"], 34)
        entro = min(t["entro"], max(34 - tit, 0))
        factor = (tit + entro) / max(t["pj"], 1)
        mi = tit * 90 + entro * 25
        goles = t["goles"] * factor * gpm26 / gpm.get(s, gpm26)
        c = camp.get(s, {})
        copa = 0.8 if c.get("campeon") == CLUBES.get(club) else 0.2 if CLUBES.get(club) in c.get("subcampeon", []) else 0.0
        d = dict(g=g, edad=s - nac, pj=tit + entro, min=mi, entro=entro, goles=goles, medio=False, ppg=ppg.get((s, club), 1.38), copa=copa)
        v = modelo(d)
        serie.append((s, round(v)))
        print(f"   {s} {club[:18]:18} {t['pj']:>2} PJ {t['goles']:>2} goles (en escala 2026: {goles:4.1f})  club {d['ppg']:.2f} pts/p{' campeón' if copa == 0.8 else ''}  → {v:5.1f}")
    pico = max(v for _, v in serie)
    print(f"   pico {pico} ({', '.join(str(s) for s, v in serie if v == pico)})")
    salida[nombre] = serie

