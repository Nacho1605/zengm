# Informe de las ligas simuladas por el usuario para la conversión de goles a
# puntos (fase 3; desde el 02/12/2026). Uso:
#
#   python3 -I tools/argentina/conversion/informe-simulaciones.py RESUMEN1.json [RESUMEN2.json ...] > INFORME.md
#
# Los resúmenes salen de resumen-simulacion.py. Compara con el fútbol real:
# los partidos 1932-1966 (data/argentina/partidos-historicos/) y la tabla de
# goleadores históricos (data/argentina/conversion/goleadores-historicos.json).
import glob
import json
import statistics as st
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
DATOS = RAIZ / "data/argentina"
NOMBRE = {"C": "Arquero", "FC": "Central #2", "PF": "Central #6", "GF": "Lateral", "G": "Pivote",
          "SG": "Mediocentro", "PG": "Mediapunta", "SF": "Extremo", "F": "Delantero"}
PUESTOS = list(NOMBRE)


def f1(x):
    return f"{x:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")


def n0(x):
    return f"{x:,.0f}".replace(",", ".")


def q(xs, p):
    xs = sorted(xs)
    return xs[min(int(len(xs) * p), len(xs) - 1)]


ligas = []
for ruta in sys.argv[1:]:
    r = json.load(open(ruta))
    r["id"] = Path(ruta).stem.replace("resumen-", "")
    C = r["columnasJugadores"]
    r["filas"] = [dict(zip(C, x)) for x in r["jugadores"]]
    ligas.append(r)

print("# Ligas simuladas del usuario: escala del motor para la conversión\n")
print("| Liga | Temporadas jugadas | Partidos con box score | Filas de jugador |\n|---|---|---|---|")
for L in ligas:
    ts = sorted({e[0] for e in L["equipos"]})
    print(f"| {L['id']} | {len(ts)} ({ts[0]}-{ts[-1]}) | {len(L['partidos'])} | {len(L['filas'])} |")
print()

# 1. Equipos
print("## 1. Puntos por equipo y por partido, por temporada\n")
temporadas = sorted({e[0] for L in ligas for e in L["equipos"]})
print("| Temporada | " + " | ".join(L["id"] for L in ligas) + " |\n|---|" + "---|" * len(ligas))
for s in temporadas:
    celdas = []
    for L in ligas:
        es = [e for e in L["equipos"] if e[0] == s]
        celdas.append(f1(sum(e[3] for e in es) / sum(e[2] for e in es)) if es else "")
    print(f"| {s} | " + " | ".join(celdas) + " |")
print()

# 2. Partidos: franjas
nuevas = [L for L in ligas if not L["id"].startswith("v2")]
juegos = [p for L in nuevas for p in L["partidos"] if not p[3]]
futbol = [p["goles"] for f in sorted(glob.glob(str(DATOS / "partidos-historicos/*.json")))
          for p in json.load(open(f))["partidos"] if p["tipo"] == "Liga" and p["estado"] == "Jugado" and None not in p["goles"]]
print(f"## 2. Partidos: el motor ({len(juegos)} de temporada regular, ligas nuevas) contra el fútbol de 1932-1966 ({len(futbol)})\n")
pts = [x for p in juegos for x in p[1:3]]
emp = sum(p[1] == p[2] for p in juegos)
gl = sum(p[1] > p[2] for p in juegos)
print(f"- Motor: {f1(st.mean(pts))} puntos por equipo (desvío {f1(st.pstdev(pts))}); el local gana el {f1(100 * gl / len(juegos))} %, "
      f"empata el {f1(100 * emp / len(juegos))} %.")
fl = sum(a > b for a, b in futbol)
fe = sum(a == b for a, b in futbol)
print(f"- Fútbol: {f1(st.mean([x for p in futbol for x in p]))} goles por equipo; el local gana el {f1(100 * fl / len(futbol))} %, "
      f"empata el {f1(100 * fe / len(futbol))} %.\n")
emar = sorted(abs(p[1] - p[2]) for p in juegos if p[1] != p[2])
etot = sorted(p[1] + p[2] for p in juegos)
dec = [abs(a - b) for a, b in futbol if a != b]
c = Counter(min(x, 5) for x in dec)
print("| Diferencia de goles | Partidos del fútbol | Diferencia de puntos (franja del motor) |\n|---|---|---|")
acc = 0
for m in (1, 2, 3, 4, 5):
    lo = acc
    acc += c[m] / len(dec)
    print(f"| {m}{' o más' if m == 5 else ''} | {f1(100 * c[m] / len(dec))} % | {q(emar, lo)} a {q(emar, acc - 1e-9)} |")
print()
tot = [a + b for a, b in futbol]
ct = Counter(min(t, 8) for t in tot)
print("| Goles en el partido | Partidos del fútbol | Puntos en el partido (franja del motor) |\n|---|---|---|")
acc = 0
for t in range(9):
    lo = acc
    acc += ct[t] / len(tot)
    print(f"| {t}{' o más' if t == 8 else ''} | {f1(100 * ct[t] / len(tot))} % | {q(etot, lo)} a {q(etot, acc - 1e-9)} |")
print()
por_dec = defaultdict(list)
for f in sorted(glob.glob(str(DATOS / "partidos-historicos/*.json"))):
    d = json.load(open(f))
    for p in d["partidos"]:
        if p["tipo"] == "Liga" and p["estado"] == "Jugado" and None not in p["goles"]:
            por_dec[d["temporada"] // 10 * 10].append(sum(p["goles"]))
print("Por década (con una sola conversión para todos los años, la época se ve):\n")
print("| Década | Goles por partido | Puntos por partido con la franja del motor (mediana) |\n|---|---|---|")
for dcd, ts in sorted(por_dec.items()):
    med = q(ts, 0.5)
    acc = sum(ct[t] for t in range(min(med, 8))) / len(tot) + ct[min(med, 8)] / len(tot) / 2
    print(f"| {dcd} | {f1(st.mean(ts))} | {q(etot, acc)} |")
print()

# 3. Puestos
filas = [f for L in nuevas for f in L["filas"]]
print("## 3. Por puesto, por partido (temporadas de 10 partidos o más, ligas nuevas)\n")
print("| Puesto | Temporadas | PPG | APG | RPG | SPG | BPG | MPG | PPG: mediana / 90 % / 99 % / máximo |\n|---|---|---|---|---|---|---|---|---|")
for pos in PUESTOS:
    xs = [f for f in filas if f["puesto"] == pos and f["pj"] >= 10]
    if not xs:
        continue
    pg = lambda k: st.mean(f[k] / f["pj"] for f in xs)
    ppg = [f["pts"] / f["pj"] for f in xs]
    print(f"| {NOMBRE[pos]} | {len(xs)} | {f1(pg('pts'))} | {f1(pg('ast'))} | {f1(pg('reb'))} | {f1(pg('rob'))} | {f1(pg('tap'))} | "
          f"{f1(pg('min'))} | {f1(q(ppg, .5))} / {f1(q(ppg, .9))} / {f1(q(ppg, .99))} / {f1(max(ppg))} |")
print()

# 4. Récords de una temporada
print("## 4. Récords de una temporada (20 partidos o más, ligas nuevas)\n")
largas = [dict(f, liga=L["id"]) for L in nuevas for f in L["filas"] if f["pj"] >= 20]
for k, nombre in (("pts", "Puntos por partido"), ("ast", "Asistencias por partido"), ("reb", "Rebotes por partido"), ("rob", "Robos por partido"), ("tap", "Tapas por partido")):
    top = sorted(largas, key=lambda f: -f[k] / f["pj"])[:5]
    print(f"- **{nombre}:** " + "; ".join(f"{f['nombre']} ({NOMBRE[f['puesto']]}, {f['temporada']}, liga {f['liga']}) {f1(f[k] / f['pj'])}" for f in top))
top = sorted(largas, key=lambda f: -f["pts"])[:5]
print("- **Puntos en una temporada:** " + "; ".join(f"{f['nombre']} ({f['temporada']}, liga {f['liga']}) {n0(f['pts'])} en {f['pj']}" for f in top))
print()

# 5. Carreras
print("## 5. Carreras: lo jugado en cada simulación\n")
print("| Liga | Temporadas | 1.º | 10.º | 22.º | El 1.º |\n|---|---|---|---|---|---|")
carreras = {}
for L in ligas:
    car = defaultdict(lambda: {"pts": 0, "pj": 0, "ts": 0, "nombre": "", "puesto": "", "edad26": None, "real": 0, "retiro": None, "ultima": 0})
    for f in L["filas"]:
        c = car[f["pid"]]
        c["pts"] += f["pts"]
        c["pj"] += f["pj"]
        c["ts"] += 1
        c["nombre"], c["puesto"], c["real"], c["retiro"] = f["nombre"], f["puesto"], f["real"], f["retiro"]
        c["edad26"] = f["edad"] - (f["temporada"] - 2026)
        c["ultima"] = max(c["ultima"], f["temporada"])
    carreras[L["id"]] = car
    top = sorted(car.values(), key=lambda c: -c["pts"])
    ts = len({e[0] for e in L["equipos"]})
    t1 = top[0]
    print(f"| {L['id']} | {ts} | {n0(t1['pts'])} | {n0(top[9]['pts'])} | {n0(top[21]['pts'])} | {t1['nombre']} ({NOMBRE[t1['puesto']]}, {t1['edad26']} años en 2026, {t1['pj']} PJ, {f1(t1['pts'] / t1['pj'])} por partido{', retirado' if t1['retiro'] else ''}) |")
print()

# Curva de edad de los goleadores: puntos por partido a cada edad, relativo a
# su mejor temporada, entre los que alguna vez promediaron 12 o más
print("### Edad: cuánto mantiene un goleador (promedio por partido contra su mejor temporada)\n")
rel = defaultdict(list)
for L in nuevas:
    por = defaultdict(list)
    for f in L["filas"]:
        if f["pj"] >= 10:
            por[f["pid"]].append(f)
    for fs in por.values():
        mejor = max(f["pts"] / f["pj"] for f in fs)
        if mejor < 12:
            continue
        for f in fs:
            rel[f["edad"]].append((f["pts"] / f["pj"]) / mejor)
print("| Edad | " + " | ".join(str(e) for e in range(19, 39)) + " |\n|---|" + "---|" * 20)
print("| % de su mejor año | " + " | ".join(f1(100 * st.mean(rel[e])) if len(rel[e]) >= 5 else "" for e in range(19, 39)) + " |")
print("| Temporadas | " + " | ".join(str(len(rel[e])) for e in range(19, 39)) + " |")
print()

# Proyección: los 3 primeros de cada liga nueva, hasta los 36 años, con la curva
print("### Proyección de una carrera entera (los 3 mejores de cada liga nueva, hasta los 36 años)\n")
curva = {e: st.mean(v) for e, v in rel.items() if len(v) >= 5}
proy = []
for L in nuevas:
    ult = max(e[0] for e in L["equipos"])
    car = carreras[L["id"]]
    for pid, c in sorted(car.items(), key=lambda x: -x[1]["pts"])[:3]:
        fs = [f for f in L["filas"] if f["pid"] == pid]
        u = max(fs, key=lambda f: f["temporada"])
        edad = u["edad"]
        extra = 0
        if not c["retiro"] and u["temporada"] == ult:
            ppg_u = sum(f["pts"] for f in fs if f["temporada"] >= ult - 1) / max(sum(f["pj"] for f in fs if f["temporada"] >= ult - 1), 1)
            pj_t = st.mean(f["pj"] for f in fs if f["temporada"] >= ult - 2)
            base = curva.get(edad, 0.6)
            for e in range(edad + 1, 37):
                extra += ppg_u * curva.get(e, curva[max(curva)]) / base * pj_t
        proy.append((c["pts"] + extra, c, edad, L["id"]))
print("| Liga | Jugador | Edad en la última temporada | Hasta ahora | Proyectado a los 36 |\n|---|---|---|---|---|")
for total, c, edad, lid in sorted(proy, key=lambda x: -x[0]):
    print(f"| {lid} | {c['nombre']} | {edad} | {n0(c['pts'])} | {n0(total)} |")
techo = max(x[0] for x in proy)
print()

# 6. La tabla de goleadores en la escala del motor
gol = json.load(open(DATOS / "conversion/goleadores-historicos.json"))["goleadores"]
print(f"## 6. La tabla de goleadores en la escala del motor\n\nTecho estimado de una carrera entera en el motor: **{n0(techo)}** (la mejor proyección de arriba). "
      "Labruna, un 10 % arriba (casi imposible de superar); cada uno, en proporción a sus goles.\n")
k = techo * 1.1 / gol[0]["goles"]
r = 43 / 34
print(f"| Puesto | Jugador | Goles | PJ | Puntos | A: por partido (PJ tal cual) | C: por partido (PJ ×{f1(r)}) |\n|---|---|---|---|---|---|---|")
for g in gol:
    p = g["goles"] * k
    print(f"| {g['puesto']} | {g['jugador']} | {g['goles']} | {g['partidos']} | {n0(p)} | {f1(p / g['partidos'])} | {f1(p / (g['partidos'] * r))} |")
print(f"\nCon esa escala, un gol de carrera vale **{f1(k)}** puntos. Récord de una temporada del motor: "
      f"{f1(max(f['pts'] / f['pj'] for f in largas))} por partido.")
