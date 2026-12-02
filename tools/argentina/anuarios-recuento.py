# Recuento de puntos de los años con dos campeonatos (1967-1985), para que el
# usuario elija el campeón de cada temporada (el juego admite uno). Solo lee
# la planilla del proyecto "Anuarios". Uso:
#
#   python3 -I tools/argentina/anuarios-recuento.py PLANILLA.xlsx SALIDA.md
#
# Cuenta, por año calendario (el año de los partidos), todos los partidos de
# los campeonatos de Primera (Metropolitano, Nacional y el "Campeonato de
# Primera División" de 1983 y 1984): fase de liga, eliminatorias, finales y
# desempates. 2 puntos por victoria y 1 por empate, con el resultado oficial
# (los dados por ganados), menos los puntos que las tablas descuentan. No
# cuenta los torneos que el anuario dice que no son campeonatos de Primera
# (Reclasificatorio, Promocional, Petit Torneo, clasificatorios, liguillas).
import re
import sys
from collections import Counter, defaultdict

import openpyxl

wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
hoja = lambda n: [r for r in list(wb[n].iter_rows(values_only=True))[1:] if r and r[0] is not None and r[1] is not None]
CAMPEONATOS = ("Campeonato Metropolitano", "Campeonato Nacional", "Campeonato de Primera División")
TORNEOS = {(r[0], r[1]): r for r in hoja("Torneos")}


def cuenta(p):
    local, visita, gl, gv, oficial = p[4], p[5], p[6], p[7], p[10]
    if oficial:
        o = str(oficial)
        if o.startswith("Perdido por ambos"):
            return [(local, "p"), (visita, "p")]
        m = re.fullmatch(r"(.+) (\d+)-(\d+) (.+)", o)
        if m and m.group(1) == local:
            gl, gv = int(m.group(2)), int(m.group(3))
        elif o.startswith("Ganado por "):
            gana = o[len("Ganado por "):]
            return [(local, "g" if gana == local else "p"), (visita, "g" if gana == visita else "p")]
    if gl is None or gv is None:
        return []
    r = "g" if gl > gv else "e" if gl == gv else "p"
    return [(local, r), (visita, {"g": "p", "e": "e", "p": "g"}[r])]


# Año calendario de cada torneo: el de la mayoría de sus partidos
anios = defaultdict(Counter)
partidos = [p for p in hoja("Partidos") if p[1] in CAMPEONATOS]
for p in partidos:
    m = re.search(r"(\d{4})$", str(p[3] or ""))
    if m:
        anios[(p[0], p[1])][int(m.group(1))] += 1
anio_de = {k: c.most_common(1)[0][0] for k, c in anios.items()}
# Las temporadas partidas del campeonato de Primera van al año en que
# terminan (regla del archivo: 1985/86 → 1986); el Nacional de ese anuario
# se jugó en 1985
for (anio, torneo) in anio_de:
    m = re.fullmatch(r"(\d{4})/(\d{2})", str(anio))
    if m and torneo == "Campeonato de Primera División":
        anio_de[(anio, torneo)] = int(m.group(1)[:2] + m.group(2))

tabla = defaultdict(lambda: defaultdict(lambda: Counter()))
for p in partidos:
    a = anio_de[(p[0], p[1])]
    if a > 1985:
        continue
    for club, r in cuenta(p):
        x = tabla[a][club]
        x["pj"] += 1
        x[r] += 1
# Descuentos de las tablas (PTS menor que 2 × G + E, con nota del anuario)
descuentos = []
for r in hoja("Todas"):
    if r[1] in CAMPEONATOS and r[10] is not None and (r[0], r[1]) in anio_de:
        d = 2 * r[5] + r[6] - r[10]
        a = anio_de[(r[0], r[1])]
        # Todos los puntos de menos de las tablas, como en anuarios-cargar.py
        # (desde la v3.1; antes solo los que el anuario explicaba)
        if d > 0 and a <= 1985:
            tabla[a][r[3]]["descuento"] += d
            descuentos.append(f"{a} {r[1]}: {r[3]} −{d}")

campeones = defaultdict(list)
for (anio, torneo), r in TORNEOS.items():
    if torneo in CAMPEONATOS and (anio, torneo) in anio_de and anio_de[(anio, torneo)] <= 1985:
        campeones[anio_de[(anio, torneo)]].append((torneo.replace("Campeonato ", ""), r[5]))

lineas = [
    "# Recuento de puntos 1967-1985 (para elegir el campeón de cada temporada)",
    "",
    "Lo arma `tools/argentina/anuarios-recuento.py` con la planilla del proyecto",
    "de los anuarios (parte 2). Por año calendario, todos los partidos de los",
    "campeonatos de Primera: fase de liga, eliminatorias, finales y desempates.",
    "",
    "- 2 puntos por victoria y 1 por empate.",
    "- Con el resultado oficial (los partidos dados por ganados).",
    "- Menos los puntos que descuentan las tablas (todos, también los que el\n  anuario no explica).",
    "- Sin los torneos que el anuario dice que no son campeonatos de Primera:",
    "  Reclasificatorio, Promocional, Petit Torneo, clasificatorios y liguillas.",
    "",
    "**% = puntos sobre los posibles** (2 por partido): sirve para comparar a",
    "los que jugaron distinta cantidad de partidos.",
    "",
]
resumen = []
for a in sorted(tabla):
    filas = []
    for club, x in tabla[a].items():
        pts = 2 * x["g"] + x["e"] - x["descuento"]
        filas.append((pts, club, x, pts / (2 * x["pj"])))
    filas.sort(key=lambda f: (-f[0], -f[3]))
    mejor_pct = max(filas, key=lambda f: (f[3], f[0]))
    puntos = {club: pts for pts, club, _, _ in filas}
    lineas.append(f"## {a}")
    lineas.append("")
    lineas.append("Campeones del año: " + "; ".join(f"{t}: {c} ({puntos.get(c, 0)} puntos en el año)" for t, c in campeones[a]) + ".")
    cs = sorted({c for _, c in campeones[a]}, key=lambda c: -puntos.get(c, 0))
    resumen.append((a, cs, filas[0][1]))
    if mejor_pct[1] != filas[0][1]:
        lineas.append(f"Mejor porcentaje: {mejor_pct[1]} ({mejor_pct[3] * 100:.1f} %).")
    lineas.append("")
    lineas.append("| Pos | Club | PJ | G | E | P | Puntos | % |")
    lineas.append("|---|---|---|---|---|---|---|---|")
    for i, (pts, club, x, pct) in enumerate(filas[:5], 1):
        d = f" (−{x['descuento']})" if x["descuento"] else ""
        lineas.append(f"| {i} | {club} | {x['pj']} | {x['g']} | {x['e']} | {x['p']} | {pts}{d} | {pct * 100:.1f} % |")
    lineas.append("")
lineas.append("## Resumen")
lineas.append("")
lineas.append("| Año | Campeón con más puntos en el año | El otro campeón | Más puntos en el año |")
lineas.append("|---|---|---|---|")
for a, cs, top in resumen:
    lineas.append(f"| {a} | {cs[0]} | {cs[1] if len(cs) > 1 else '(ganó los dos)' if len(campeones[a]) > 1 else '(un solo campeonato)'} | {top}{'' if top in cs else ' (no salió campeón)'} |")
lineas.append("")
lineas.append("Descuentos aplicados: " + ("; ".join(descuentos) if descuentos else "ninguno") + ".")
open(sys.argv[2], "w").write("\n".join(lineas) + "\n")
print(f"{len(tabla)} años; descuentos: {len(descuentos)}")
