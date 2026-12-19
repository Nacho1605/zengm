# Votaciones (lugares 2 a 5) de los premios individuales de 1990-1997
# (19/12/2026; el usuario: "recuerda colocar las votaciones de cada uno de los
# premios"). Como premios/lugares-revision2.json para 1931-1989: el orden de
# cada premio y año, que premios-lugares.ts pone primero (sin el ganador, con
# como mucho 2 del mismo club entre los cinco) y, si no alcanza, completa con
# su medida de siempre (el OVR del año entre los de su puesto).
#
# El orden es el de la propuesta de premios de 1990-1997 (premios-1990-1997.py,
# la que viste): el puntaje del año (OVR, promedio de El Gráfico, campeón,
# lista mundial y rankings de la revista), primero los de 15 partidos o más y
# después los demás (5 o más):
# - MVP: todos; DPOY: arqueros, centrales, laterales y pivotes, con la valla del
#   club; Golden Glove: arqueros, con la valla; de puesto: los de ese puesto del
#   año (el de las tandas);
# - Golden Boot: los goles; Playmaker: las asistencias del archivo;
# - ROY: debutantes (10 partidos o más); MIP: lo que subió el OVR contra el año
#   anterior (15 partidos o más en los dos);
# - SUB: en 1991-92, los que entraron desde el banco más veces de las que
#   fueron titulares; los otros años, por los partidos sin calificación de El
#   Gráfico, como en la propuesta; 1996-97, sin calificaciones: la medida de
#   siempre de premios-lugares.ts (titulares en menos del 60 % de los partidos).
# - WNG: detrás de los punteros, los delanteros que también jugaban de puntero
#   (5 lugares de puntero o más en las formaciones de 1991-92, o puntero en
#   otra temporada de 1990-1997): casi no hubo punteros (1997: uno).
# El FMVP no tiene votación (el usuario, 14/12: "tiene que haber uno solo").
#
# Uso: python3 -I tools/argentina/premios-lugares-1990-1997.py ARCHIVO.json data/argentina/premios/lugares-1990-1997.json
import json
import runpy
import sys
from collections import defaultdict
from pathlib import Path

ARCHIVO, SALIDA = sys.argv[1], sys.argv[2]
sys.argv = [sys.argv[0], ARCHIVO, "/dev/null"]
g = runpy.run_path(str(Path(__file__).resolve().parent / "premios-1990-1997.py"))
filas, MIN_PJ, sin, TABLA = g["filas"], g["MIN_PJ"], g["anuario_eg"].sin_acento, g["TABLA"]
liga = g["liga"]
ANIOS = range(1990, 1998)
LARGO = 8  # cuántos por premio (premios-lugares.ts toma 4 sin el ganador, con el tope por club)

# El jugador del archivo de cada fila: nombre y una fila de estadísticas en
# ese club esa temporada (si hay dos, el año de nacimiento)
ab = {t["tid"]: t["abbrev"] for t in liga["teams"]}
por_nombre = defaultdict(list)
for p in liga["players"]:
    por_nombre[sin(f"{p.get('firstName', '')} {p.get('lastName', '')}".strip())].append(p)


def pid_de(r):
    ps = [p for p in por_nombre.get(sin(r["nombre"]), []) if any(st["season"] == r["s"] and not st.get("playoffs") and ab[st["tid"]] in r["clubes"] for st in p.get("stats", []))]
    if len(ps) > 1:
        ps = [p for p in ps if p["born"]["year"] == r["nac"]]
    return ps[0]["pid"] if len(ps) == 1 else None


def orden(cands, clave, minimo=MIN_PJ):
    a = sorted((r for r in cands if r["pj"] >= minimo), key=lambda r: (-clave(r), -r["ovr"], r["nombre"]))
    b = sorted((r for r in cands if 5 <= r["pj"] < minimo), key=lambda r: (-clave(r), -r["ovr"], r["nombre"]))
    return (a + b)[:LARGO]


# Los delanteros que también jugaban de puntero
lugares92 = defaultdict(lambda: defaultdict(float))
for f in g["filas_eg"]:
    if f["temporada"] == 1992:
        for k, v in f.get("puestos", {}).items():
            lugares92[f["jugador"]][k] += v
        for k, v in f.get("puestosEntro", {}).items():
            lugares92[f["jugador"]][k] += 0.5 * v
ENL = json.load(open(Path(__file__).resolve().parents[2] / "data/argentina/historicos/eg-enlaces.json"))["enlaces"]
PUNTEROS = {ENL.get(n, {}).get("anuario", n) for n, c in lugares92.items() if c.get("SF", 0) >= 5}
PUNTEROS |= {r["anuario"] for r in filas.values() if r["pos"] == "SF"}

P = lambda r: r["puntaje"]
V = lambda r: r["puntaje"] + r["defensa"]
PUESTO = {"STR": ("F",), "WNG": ("SF",), "N10": ("PG",), "MID": ("G", "SG"), "FB": ("GF",), "CB": ("FC", "PF")}
salida = {}
faltan = []
for s in ANIOS:
    R = [r for r in filas.values() if r["s"] == s and "puntaje" in r]
    x = {}
    x["MVP"] = orden(R, P)
    x["DPOY"] = orden([r for r in R if r["pos"] in ("C", "FC", "PF", "GF", "G")], V)
    x["Golden Glove"] = orden([r for r in R if r["pos"] == "C"], V)
    x["Golden Boot"] = sorted((r for r in R if r["goles"]), key=lambda r: (-r["goles"], r["pj"], r["nombre"]))[:LARGO]
    x["Playmaker"] = sorted((r for r in R if r.get("ast") and r["pj"] >= MIN_PJ), key=lambda r: (-r["ast"], -r["ovr"], r["nombre"]))[:LARGO]
    for k, ps in PUESTO.items():
        x[k] = orden([r for r in R if r["pos"] in ps], P)
    # WNG: en la 4-3-1-2 de los noventa casi no hay punteros (1997: uno con
    # 15 partidos); detrás de ellos, los delanteros que también jugaban de
    # puntero (5 lugares de puntero o más en las formaciones de 1991-92, o
    # puntero en otra temporada de 1990-1997), con 15 partidos o más
    # (los punteros de menos de 15 partidos, mezclados con ellos por el puntaje)
    pocos = [r for r in R if r["pos"] == "SF" and 5 <= r["pj"] < MIN_PJ]
    otros = [r for r in R if r["pos"] != "SF" and r["linea"] == "ATA" and r["pj"] >= MIN_PJ and r["anuario"] in PUNTEROS]
    x["WNG"] = ([r for r in x["WNG"] if r["pj"] >= MIN_PJ] + sorted(pocos + otros, key=lambda r: (-r["puntaje"], -r["ovr"], r["nombre"])))[:LARGO]
    x["ROY"] = orden([r for r in R if r["debut"]], P, minimo=10)
    if s == 1992:
        x["SUB"] = orden([r for r in R if r["pj"] >= 10 and r["titular"] * 2 < r["pj"] and r["pos"] != "C"], P, minimo=10)
    elif any("calif" in r for r in R):
        cob = defaultdict(lambda: [0, 0])
        for r in R:
            cob[r["club"]][0] += r.get("calif", 0)
            cob[r["club"]][1] += r["pj"]
        x["SUB"] = orden([r for r in R if r["pj"] >= 10 and r.get("calif", 0) >= 1 and len(r["clubes"]) == 1 and cob[r["club"]][0] >= 0.85 * cob[r["club"]][1]
                          and (r["pj"] - r.get("calif", 0)) / 0.43 >= r["pj"] / 2], P, minimo=10)
    mip = []
    for r in R:
        a = filas.get((s - 1, r["clave"]))
        if r["pj"] >= MIN_PJ and a and a["pj"] >= MIN_PJ and r["ovr"] > a["ovr"]:
            mip.append(dict(r, sube=r["ovr"] - a["ovr"]))
    x["MIP"] = sorted(mip, key=lambda r: (-r["sube"], -r["puntaje"], r["nombre"]))[:LARGO]
    salida[str(s)] = {}
    for k, rs in x.items():
        lista = []
        for r in rs:
            pid = pid_de(r)
            if pid is None:
                faltan.append(f"{s} {k}: {r['nombre']} ({r['club']})")
                continue
            lista.append({"pid": pid, "nombre": r["nombre"], "club": r["club"]})
        salida[str(s)][k] = lista

json.dump({"_nota": "Votaciones de 1990-1997 (19/12/2026): el orden de cada premio con el puntaje de la propuesta (premios-1990-1997.py); lo escribe premios-lugares-1990-1997.py y lo lee premios-lugares.ts, como lugares-revision2.json para 1931-1989.",
           "temporadas": salida}, open(SALIDA, "w"), ensure_ascii=False, indent=1)
print(f"{SALIDA}: {sum(len(v) for t in salida.values() for v in t.values())} nombres en {sum(len(t) for t in salida.values())} premios; sin jugador en el archivo: {len(faltan)}")
for f in faltan:
    print("  -", f)
