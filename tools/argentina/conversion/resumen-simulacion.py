# Resumen chico de una liga simulada por el usuario, para la conversión de
# goles a puntos (fase 3; desde el 02/12/2026). Solo lee la liga. Uso:
#
#   python3 -I tools/argentina/conversion/resumen-simulacion.py LIGA.json RESUMEN.json
#
# Guarda, de la temporada regular desde 2026:
# - por equipo y temporada: partidos, puntos a favor y en contra;
# - los partidos con box score: temporada y los puntos de cada equipo;
# - por jugador y temporada: puesto, edad, OVR, partidos, titularidades,
#   minutos, puntos, asistencias, rebotes, robos y tapas, y si es de los que ya
#   estaban en 2026 ("real") o del draft generado.
# Lo lee informe-simulaciones.py.
import json
import sys
from collections import defaultdict

L = json.load(open(sys.argv[1]))
ga = L["gameAttributes"]
ga = {x["key"]: x["value"] for x in ga} if isinstance(ga, list) else ga

equipos = []
for t in L["teams"]:
    for s in t.get("stats", []):
        if s.get("playoffs") or s["season"] < 2026 or not s.get("gp"):
            continue
        equipos.append([s["season"], t["abbrev"], s["gp"], s["pts"], s["oppPts"]])

partidos = [
    [g["season"], g["teams"][0]["pts"], g["teams"][1]["pts"], 1 if g.get("playoffs") else 0]
    for g in L.get("games", [])
]

jugadores = []
for p in L["players"]:
    real = any(r["season"] == 2026 for r in p.get("ratings", [])) and p["draft"]["year"] <= 2025
    rat = {r["season"]: r for r in p.get("ratings", [])}
    tot = defaultdict(lambda: defaultdict(float))
    for s in p.get("stats", []):
        if s.get("playoffs") or s["season"] < 2026 or s.get("tid", -1) < 0:
            continue
        for k in ("gp", "gs", "min", "pts", "ast", "orb", "drb", "stl", "blk"):
            tot[s["season"]][k] += s.get(k, 0) or 0
    for season, x in sorted(tot.items()):
        if not x["gp"]:
            continue
        r = rat.get(season) or p["ratings"][-1]
        jugadores.append([
            p["pid"], f"{p['firstName']} {p['lastName']}".strip(), season, r["pos"], season - p["born"]["year"], r["ovr"],
            int(x["gp"]), int(x["gs"]), round(x["min"], 1), int(x["pts"]), int(x["ast"]), int(x["orb"] + x["drb"]),
            int(x["stl"]), int(x["blk"]), 1 if real else 0, p["draft"]["year"], p.get("retiredYear"),
        ])

out = {
    "temporada": ga["season"],
    "numGames": ga.get("numGames"),
    "equipos": equipos,
    "partidos": partidos,
    "columnasJugadores": ["pid", "nombre", "temporada", "puesto", "edad", "ovr", "pj", "pt", "min", "pts", "ast", "reb", "rob", "tap", "real", "draft", "retiro"],
    "jugadores": jugadores,
}
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False)
print(f"{sys.argv[1]}: {len(equipos)} filas de equipo, {len(partidos)} partidos, {len(jugadores)} filas de jugador")
