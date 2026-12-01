# Escala del motor para la conversión de goles a puntos (fase 3; desde el
# 01/12/2026). Analiza una liga simulada y exportada por el usuario (no se
# importa: solo se mira). Uso:
#
#   python3 -I tools/argentina/conversion/analizar-simulacion.py LIGA.json > INFORME.md
#
# Mide, en temporada regular:
# 1. si los puntos por partido de los equipos se mantienen con los años;
# 2. por puesto: puntos, asistencias, rebotes, robos, tapas y minutos por
#    partido (PPG, APG, RPG, SPG, BPG, MPG) de las temporadas con 10 partidos
#    o más;
# 3. los récords de una temporada;
# 4. los totales de carrera (solo lo jugado en la simulación) y su forma
#    contra la tabla de goleadores históricos
#    (data/argentina/conversion/goleadores-historicos.json).
import json
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
L = json.load(open(sys.argv[1]))
ga = L["gameAttributes"]
ga = {x["key"]: x["value"] for x in ga} if isinstance(ga, list) else ga
PUESTOS = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
NOMBRE = {"C": "Arquero", "FC": "Central #2", "PF": "Central #6", "GF": "Lateral", "G": "Pivote",
          "SG": "Mediocentro", "PG": "Mediapunta", "SF": "Extremo", "F": "Delantero"}


def q(xs, p):
    xs = sorted(xs)
    return xs[min(int(len(xs) * p), len(xs) - 1)]


def f1(x):
    return f"{x:.1f}".replace(".", ",")


print(f"# Escala del motor: {L.get('meta', {}).get('name', 'liga')} (temporada {ga['season']})\n")

# 1. Puntos por partido de los equipos, por temporada
juegos = [g for g in L.get("games", []) if not g.get("playoffs")]
por_t = defaultdict(list)
for g in juegos:
    for t in g["teams"]:
        por_t[g["season"]].append(t["pts"])
print("## 1. Puntos por partido de cada equipo, por temporada\n")
if por_t:
    print("| Temporada | Partidos | Media | Desvío | Empates |\n|---|---|---|---|---|")
    for s in sorted(por_t):
        gs = [g for g in juegos if g["season"] == s]
        emp = sum(g["teams"][0]["pts"] == g["teams"][1]["pts"] for g in gs)
        print(f"| {s} | {len(gs)} | {f1(st.mean(por_t[s]))} | {f1(st.pstdev(por_t[s]))} | {f1(100 * emp / len(gs))} % |")
else:
    print("Sin box scores.")
print()

# Filas de temporada de los jugadores (temporada regular, por club)
filas = []
for p in L["players"]:
    pos_de = {r["season"]: r["pos"] for r in p.get("ratings", [])}
    tot = defaultdict(lambda: defaultdict(float))
    for s in p.get("stats", []):
        if s.get("playoffs"):
            continue
        for k in ("gp", "gs", "min", "pts", "ast", "orb", "drb", "stl", "blk"):
            tot[s["season"]][k] += s.get(k, 0) or 0
    for season, x in tot.items():
        if x["gp"]:
            filas.append(dict(pid=p["pid"], nombre=f"{p['firstName']} {p['lastName']}", season=season,
                              pos=pos_de.get(season, p["ratings"][-1]["pos"]), **x))

print("## 2. Por puesto, por partido (temporadas con 10 partidos o más)\n")
print("| Puesto | Temporadas | PPG | APG | RPG | SPG | BPG | MPG | PPG del 10 % mejor | PPG máximo |\n|---|---|---|---|---|---|---|---|---|---|")
for pos in PUESTOS:
    xs = [f for f in filas if f["pos"] == pos and f["gp"] >= 10]
    if not xs:
        continue
    pg = lambda k: st.mean(f[k] / f["gp"] for f in xs)
    ppg = [f["pts"] / f["gp"] for f in xs]
    print(f"| {NOMBRE[pos]} | {len(xs)} | {f1(pg('pts'))} | {f1(pg('ast'))} | "
          f"{f1(st.mean((f['orb'] + f['drb']) / f['gp'] for f in xs))} | {f1(pg('stl'))} | {f1(pg('blk'))} | "
          f"{f1(pg('min'))} | {f1(q(ppg, 0.9))} | {f1(max(ppg))} |")
print()

print("## 3. Récords de una temporada (20 partidos o más)\n")
largas = [f for f in filas if f["gp"] >= 20]
for clave, nombre in (("pts", "Puntos"), ("ast", "Asistencias"), ("stl", "Robos"), ("blk", "Tapas")):
    top = sorted(largas, key=lambda f: -f[clave] / f["gp"])[:5]
    print(f"- **{nombre} por partido:** " + "; ".join(
        f"{f['nombre']} ({NOMBRE[f['pos']]}, {f['season']}) {f1(f[clave] / f['gp'])}" for f in top))
top = sorted(filas, key=lambda f: -f["pts"])[:5]
print("- **Puntos en una temporada:** " + "; ".join(f"{f['nombre']} ({f['season']}) {int(f['pts'])} en {int(f['gp'])}" for f in top))
print()

print("## 4. Totales de carrera (lo jugado en la simulación)\n")
car = defaultdict(lambda: defaultdict(float))
info = {}
for f in filas:
    c = car[f["pid"]]
    for k in ("gp", "pts", "ast", "min"):
        c[k] += f[k]
    c["temporadas"] += 1
    c["desde"] = min(c.get("desde") or 9999, f["season"])
    info[f["pid"]] = (f["nombre"], f["pos"])
top = sorted(car.items(), key=lambda x: -x[1]["pts"])[:25]
print("| # | Jugador | Puesto | Temporadas | PJ | Puntos | PPG | Relación con el 1.º |\n|---|---|---|---|---|---|---|---|")
for i, (pid, c) in enumerate(top, 1):
    n, pos = info[pid]
    print(f"| {i} | {n} | {NOMBRE[pos]} | {int(c['temporadas'])} (desde {int(c['desde'])}) | {int(c['gp'])} | {int(c['pts'])} | "
          f"{f1(c['pts'] / c['gp'])} | {f1(100 * c['pts'] / top[0][1]['pts'])} % |")
print()
gol = json.load(open(RAIZ / "data/argentina/conversion/goleadores-historicos.json"))["goleadores"]
g1 = gol[0]["goles"]
print("Forma de la tabla de goleadores históricos (cada uno contra Labruna): " + ", ".join(
    f"{g['puesto']}.º {f1(100 * g['goles'] / g1)} %" for g in gol))
