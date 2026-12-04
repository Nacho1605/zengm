# Progresión de OVR de los retirados, temporada por temporada (desde la
# v2.34.6, pedido del usuario del 01/12/2026; análisis en
# data/argentina/progresion-retirados-2026-12-01.md). Uso:
#
#   python3 tools/argentina/revision-datos.py ARCHIVO.json D.json
#   python3 tools/argentina/progresion-retirados.py D.json [--detalle]
#
# Escribe data/argentina/progresion-retirados.json (lo lee libres.ts: una fila
# de ratings por temporada y el OVR del retirado = el de su última temporada).
#
# - Modelo general de las revisiones (el mismo de los libres), sin valor de
#   mercado, ajustado sobre los 870 de los planteles de D.json.
# - Una temporada = lo que jugó en esa temporada (año en que termina), con los
#   números de su carrera (data/argentina/carreras/). Los años afuera no
#   cuentan, salvo su última temporada si fue afuera (el usuario: "el OVR del
#   retirado es el de su última temporada en general, no solo de Argentina").
# - El club: campeón (lista del usuario) como Boca hoy; subcampeón como Vélez;
#   el resto de Primera, mitad de tabla; segunda división, como ERC y 3 menos;
#   tercera, 6 menos; un club de afuera, como lo diga "ubicacionAfuera" en la
#   carrera.
# - Contra el inflado (el usuario: "el modelo está siendo un poco generoso"):
#   el Sofascore solo si se conoce (en 2026 el usuario da el de los que pasan
#   la barrera de 6,90: suponer uno era suponerlos buenos), y la carga de una
#   temporada topeada en una temporada completa sin copas (34 partidos de
#   titular, 90' cada uno): las temporadas de 50 partidos con copas de antes
#   no tienen par en 2026.
# - Arqueros: tope de 70 (el usuario, 01/12, "salvo que se aclare").
# - "ovrFijado" en la carrera (desde la v2.34.7): valores fijados por el usuario
#   (su mejor año, con "vecinos") o temporadas sin números ("sinDatos").
# - La propuesta: el modelo en las temporadas con 20 partidos o más; las de
#   menos, interpoladas entre la anterior y la siguiente con 20 o más; si es la
#   última, a mitad de camino entre la anterior y el modelo; antes de la
#   primera con 20 o más (juvenil), el modelo sin bajar de un año al otro.

import glob
import json
import math
import re
import sys
from collections import Counter, OrderedDict
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
D = json.load(open(sys.argv[1]))
DETALLE = "--detalle" in sys.argv

TOPE_ARQUERO = 70
PJ_COMPLETA = 34  # una temporada completa sin copas
CASTIGO = {"2.ª": 3, "3.ª": 6}
UBICACION = {
    "campeón": (1.97, 0.8),
    "subcampeón": (1.75, 0.2),
    "Primera": (1.38, 0.0),
    "2.ª": (0.44, 0.0),
    "3.ª": (0.44, 0.0),
    # clubes de afuera (ubicación como un club de acá)
    "Riestra": (0.72, 0.5),
    "Banfield": (1.03, 0.6),
    "mitad": (1.38, 0.0),
}
G = {"C": "ARQ", "FC": "CEN", "PF": "CEN", "GF": "LAT", "G": "MED", "SG": "MED", "PG": "OFE", "SF": "OFE", "F": "DEL"}


def feats(x):
    # Las mismas variables del modelo de los libres (sin valor de mercado)
    k = 2 if x["medio"] else 1
    m = x["min"] * k
    ms = min(m / 3600, 1.3)
    st = max(x["pj"] - x["entro"], 0) * k / 40
    ga90 = (x["goles"] + x["asist"]) / max(x["min"], 270) * 90
    sofa = (x["sofa"] - 6.9) if x["sofa"] else 0
    e = x["edad"] - 27
    g = x["g"]
    f = [1, ms, ms**0.5, st, sofa, 1 if x["sofa"] else 0, x["ppg"], x["copa"], e, e * e / 10, 1 if x["capitan"] else 0, 1 if x["edad"] <= 20 else 0]
    if g != "ARQ":
        f += [1 if g == kk else 0 for kk in ("LAT", "MED", "OFE", "DEL")]
        f += [ga90 if g in ("OFE", "DEL") else 0, ga90 if g == "MED" else 0, ga90 if g in ("CEN", "LAT") else 0]
    return f


B = {}
for grupo in ("ARQ", "CAMPO"):
    xs = [d for d in D if (d["g"] == "ARQ") == (grupo == "ARQ")]
    A = np.array([feats(d) for d in xs], float)
    y = np.array([d["ovr"] for d in xs], float)
    lam = np.eye(A.shape[1])
    lam[0, 0] = 0
    B[grupo] = np.linalg.solve(A.T @ A + lam, A.T @ y)


def modelo(x):
    return float(np.array(feats(x)) @ B["ARQ" if x["g"] == "ARQ" else "CAMPO"])


# Minutos y titularidades por partido de cada puesto en 2026 (para las tablas
# que no los traen)
PROM = {}
for g in ("ARQ", "CEN", "LAT", "MED", "OFE", "DEL"):
    xs = [d for d in D if d["g"] == g and d["pj"] > 0]
    PROM[g] = (sum(d["min"] for d in xs) / sum(d["pj"] for d in xs), sum(d["pj"] - d["entro"] for d in xs) / sum(d["pj"] for d in xs))


def anio(t):
    m = re.match(r"^(\d{2}|\d{4})[/-](\d{2})$", t)
    if not m:
        return int(t)
    i = int(m[1]) if len(m[1]) == 4 else 2000 + int(m[1])
    f = i // 100 * 100 + int(m[2])
    return f + 100 if f < i else f


def division(r):
    if r.get("division"):
        return r["division"]
    c = r["competicion"]
    if re.search(r"Tercera|Argentino A", c):
        return "3.ª"
    if re.search(r"B Nacional|Prim\. Nacional|Reducido", c):
        return "2.ª"
    return "1.ª"


equipos = {l.split(",")[1] for l in open(DATOS / "equipos.csv", encoding="utf8").read().splitlines()[1:]}
campeones = json.load(open(DATOS / "campeones.json"))["temporadas"]
CAMP = {x["temporada"]: x["campeon"] for x in campeones}
SUB = {x["temporada"]: x["subcampeon"] for x in campeones}
libres = {e.get("carrera"): e for e in json.load(open(DATOS / "libres-2026.json"))["jugadores"] if e.get("carrera")}
POS = {e["carrera"]: e["pos"] for e in libres.values()}

salida = OrderedDict()
for ruta in sorted(glob.glob(str(DATOS / "carreras/*.json"))):
    nombre = Path(ruta).stem
    c = json.load(open(ruta))
    e = libres.get(nombre)
    if not e:
        continue
    nac = e.get("nuevoNacimiento", e["nacimiento"])
    g = G[POS[nombre]]
    sofas = {int(k): v for k, v in c.get("sofascore", {}).items()}
    afuera = c.get("ubicacionAfuera", {})
    tem = OrderedDict()
    for r in c["filas"]:
        if not r.get("pj"):
            continue
        s = anio(r["temporada"])
        x = tem.setdefault(s, {"pj": 0, "min": 0, "minOk": True, "entro": 0, "entroOk": True, "goles": 0, "asist": 0, "clubes": Counter(), "div": Counter(), "afuera": Counter()})
        x["pj"] += r["pj"]
        if g != "ARQ":
            x["goles"] += r.get("goles") or 0
            x["asist"] += r.get("asistencias") or 0
        if r.get("minutos") is None:
            x["minOk"] = False
        else:
            x["min"] += r["minutos"]
        if r.get("sinTitularidades") or "entro" not in r:
            x["entroOk"] = False
        else:
            x["entro"] += r.get("entro") or 0
        if r["club"] in equipos:
            x["clubes"][r["club"]] += r["pj"]
            x["div"][division(r)] += r["pj"]
        else:
            x["afuera"][r["club"]] += r["pj"]
    # Solo temporadas en clubes de acá, más la última si fue afuera
    temporadas = [s for s in tem if tem[s]["clubes"]]
    ultima = max(tem) if tem else None
    if ultima is not None and ultima not in temporadas:
        temporadas.append(ultima)
    filas = []
    for s in sorted(temporadas):
        x = tem[s]
        mpp, spp = PROM[g]
        mi = x["min"] if x["minOk"] and x["min"] > 0 else round(x["pj"] * mpp)
        en = x["entro"] if x["entroOk"] else round(x["pj"] * (1 - spp))
        if x["clubes"]:
            club = x["clubes"].most_common(1)[0][0]
            div = x["div"].most_common(1)[0][0]
            ubic = "campeón" if CAMP.get(s) == club else "subcampeón" if club in SUB.get(s, []) else ("Primera" if div == "1.ª" else div)
        else:
            club = "+".join(x["afuera"])
            div = "afuera"
            ubic = afuera.get(str(s), "mitad")
        ppg, copa = UBICACION[ubic]
        # Carga topeada en una temporada completa sin copas
        tit = min(x["pj"] - en, PJ_COMPLETA)
        mi_t = min(mi, PJ_COMPLETA * 90)
        factor = mi_t / max(mi, 1)
        d = dict(g=g, edad=s - nac, pj=tit + min(en, max(PJ_COMPLETA - tit, 0)), min=mi_t, entro=min(en, max(PJ_COMPLETA - tit, 0)), goles=x["goles"] * factor, asist=x["asist"] * factor, sofa=sofas.get(s), medio=False, ppg=ppg, copa=copa, capitan=False)
        v = modelo(d) - CASTIGO.get(div, 0)
        filas.append(dict(temporada=s, clubes=" + ".join(f"{k} {n}" for k, n in (x["clubes"] + x["afuera"]).items()), division=div, ubicacion=ubic, edad=s - nac, pj=x["pj"], min=mi, minEstimados=not (x["minOk"] and x["min"] > 0), entro=en, goles=x["goles"], asist=x["asist"], sofa=sofas.get(s), modelo=round(v, 1)))
    # Valores fijados (desde la v2.34.7): "ovrFijado" en la carrera, {temporada:
    # {ovr, origen, vecinos, sinDatos, nota}}. Los del usuario (su mejor año)
    # mandan aunque pasen el tope de los arqueros; con "vecinos", las
    # temporadas de al lado (de 20 partidos o más) suben o bajan la mitad,
    # para que no quede un pico aislado. "sinDatos": una temporada sin
    # números (el retiro en un club amateur o del ascenso) con ese OVR
    fijados = {int(k): v for k, v in c.get("ovrFijado", {}).items()}
    for s, v in sorted(fijados.items()):
        if v.get("sinDatos"):
            filas.append(dict(temporada=s, clubes=v.get("club", "sin datos"), division="sin datos", ubicacion="", edad=s - nac, pj=0, min=0, minEstimados=False, entro=0, goles=0, asist=0, sofa=None, modelo=None))
    filas.sort(key=lambda f: f["temporada"])
    rep = [f["pj"] >= 20 for f in filas]
    prim = next((i for i, r in enumerate(rep) if r), None)
    tope = (lambda x: min(x, TOPE_ARQUERO)) if g == "ARQ" else (lambda x: x)
    prop = [tope(f["modelo"]) if r else None for f, r in zip(filas, rep)]
    for i, f in enumerate(filas):
        v = fijados.get(f["temporada"])
        if not v:
            continue
        if v.get("vecinos") and prop[i] is not None:
            delta = v["ovr"] - prop[i]
            for j in (i - 1, i + 1):
                if 0 <= j < len(filas) and rep[j] and filas[j]["temporada"] not in fijados:
                    prop[j] = tope(prop[j] + delta / 2)
        prop[i] = v["ovr"]
        rep[i] = True
    # Sin ninguna temporada de 20 partidos o más (Godín: 8 y 14 en Vélez), la
    # primera fijada hace de primera (desde la v3.3.4; a los demás no los toca)
    if prim is None:
        prim = next((i for i, r in enumerate(rep) if r), None)
    mx = 0
    for i in range(0, prim if prim is not None else len(filas)):
        mx = max(mx, filas[i]["modelo"])
        prop[i] = mx
    for i, f in enumerate(filas):
        if prop[i] is not None:
            continue
        a = max(j for j in range(i) if rep[j])
        if f["modelo"] is None:
            raise SystemExit(f"{nombre} {f['temporada']}: temporada sin datos y sin OVR fijado")
        # Una temporada sin datos (el retiro en un club amateur) no sirve para
        # interpolar las anteriores: la anterior queda como la última
        b = next((j for j in range(i + 1, len(filas)) if rep[j] and filas[j]["modelo"] is not None), None)
        if b is None:
            prop[i] = (prop[a] + f["modelo"]) / 2
        else:
            sa, sb = filas[a]["temporada"], filas[b]["temporada"]
            prop[i] = prop[a] + (prop[b] - prop[a]) * (f["temporada"] - sa) / (sb - sa)
    for f, p in zip(filas, prop):
        v = fijados.get(f["temporada"])
        f["propuesta"] = v["ovr"] if v else (min(round(p), TOPE_ARQUERO) if g == "ARQ" else round(p))
        if v:
            f["fijado"] = v.get("origen", "usuario")
    salida[nombre] = {"jugador": c["jugador"], "pid": c["pid"], "pos": POS[nombre], "retirado": e["retirado"], "filas": filas, "ovrFinal": filas[-1]["propuesta"]}

json.dump(
    {"_nota": "Progresión de OVR de los retirados (tools/argentina/progresion-retirados.py). Una fila de ratings por temporada ('propuesta'); el OVR del retirado es el de su última temporada. Lo lee libres.ts.", "jugadores": salida},
    open(DATOS / "progresion-retirados.json", "w"),
    ensure_ascii=False,
    indent="\t",
)
for n, v in salida.items():
    pico = max(v["filas"], key=lambda f: f["propuesta"])
    print(f"{v['jugador']:24} pico {pico['propuesta']} ({pico['temporada']}), final {v['ovrFinal']} ({v['filas'][-1]['temporada']})")
    if DETALLE:
        for f in v["filas"]:
            print(f"    {f['temporada']} {f['clubes']:28} {f['division']:6} {f['ubicacion']:10} {f['edad']}a {f['pj']:3}PJ {f['min']:5}'{'*' if f['minEstimados'] else ' '} {f['goles']}+{f['asist']} sofa {f['sofa']} → {f['modelo']} → {f['propuesta']}{' (fijado: ' + f['fijado'] + ')' if f.get('fijado') else ''}")
