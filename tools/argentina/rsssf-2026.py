"""2026 de la página de RSSSF que mandó el usuario (24/12/2026).

El usuario: "Sí, River campeón y subcampeón Belgrano, con todos los partidos
cargados. Armá la 3.10.1" (la página: https://www.rsssf.org/tablesa/arg2026.html,
copia tal cual en tablas-historicas/fuente/rsssf/arg2026.html).

Uso:
    python3 -I tools/argentina/rsssf-2026.py [--escribir]

Lee la copia de la página y escribe, como los de 2025 (rsssf-planilla.py):
- partidos-historicos/2026.json: los 480 de las fases de zonas del Apertura y
  el Clausura ("Liga"), sus eliminatorias (octavos, cuartos, semifinales y
  final) y el Trofeo de Campeones (River 4-0 Belgrano, "Final"; la final de
  la llave de 2026, en finales-historicas.json). La Copa Argentina no (no
  define el título; los años anteriores tampoco la tienen).
- tablas-historicas/2026.json: la fase de zonas de cada torneo, general,
  local y visitante, de los partidos.

Controles (frena si algo no da): cada tabla de zona contra la de la página
("Table Group A/B" de cada torneo), la anual contra la "Tabla Anual" de la
página y contra tablas-2026.json (las capturas del usuario), y 16 partidos por
club en cada torneo.
"""

import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2] / "data" / "argentina"
PAGINA = RAIZ / "tablas-historicas" / "fuente" / "rsssf" / "arg2026.html"

CLUB = {
    "AA Argentinos Juniors": "ARG",
    "CA Barracas Central": "BAR",
    "CA Banfield": "BAN",
    "CA Belgrano": "BEL",
    "CA Boca Juniors": "BOC",
    "CA Central Córdoba": "CCO",
    "CSD Defensa y Justicia": "DYJ",
    "Club Estudiantes de La Plata": "EST",
    "AA Estudiantes": "ERC",
    "CA Gimnasia y Esgrima": "GEM",
    "Club de Gimnasia y Esgrima LP": "GIM",
    "CA Huracán": "HUR",
    "CA Independiente": "IND",
    "CS Independiente Rivadavia": "INR",
    "Instituto ACC": "INS",
    "CA Lanús": "LAN",
    "CA Newell's Old Boys": "NOB",
    "CA Platense": "PLA",
    "Racing Club": "RAC",
    "Deportivo Riestra AFBC": "RIE",
    "CA River Plate": "RIV",
    "CA Rosario Central": "ROS",
    "CA San Lorenzo de Almagro": "SLO",
    "CA Sarmiento": "SAR",
    "CA Talleres": "TAL",
    "CA Tigre": "TIG",
    "Club Atlético Tucumán": "ATU",
    "CA Unión": "UNI",
    "CA Vélez Sarsfield": "VEL",
    "CA Aldosivi": "ALD",
}
MESES = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
FASE = {
    "Round of 16": ("Octavos de final", "Eliminatoria"),
    "Quarter finals": ("Cuartos de final", "Eliminatoria"),
    "Semi finals": ("Semifinal", "Eliminatoria"),
    "Final": ("Final", "Final"),
}
PARTIDO = re.compile(r"^(\S.*?)\s+(?:\[(\d+)\]\s*)?(\d+)-\s*(\d+)\s+(?:\[(\d+)\]\s*)?(\S.*?)\s{2,}(.*)$")
FILA = re.compile(r"^\s*(\d+)\.(.+?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)")


def main():
    escribir = "--escribir" in sys.argv
    texto = PAGINA.read_bytes().decode("latin-1")
    lineas = [re.sub(r"<[^>]+>", "", l) for l in texto.splitlines()]
    import html

    lineas = [html.unescape(l).rstrip() for l in lineas]
    # Nombres de los clubes como en 2025 (partidos-historicos/2025.json)
    nombres = {}
    for x in json.loads((RAIZ / "partidos-historicos" / "2025.json").read_text())["partidos"]:
        nombres[x["local"]] = x["clubLocal"]
    nombres.update({"ERC": "Estudiantes (Río Cuarto)", "GEM": "Gimnasia y Esg. (Mendoza)"})

    # Secciones: cada torneo, desde su encabezado (la línea con solo su
    # nombre: en el índice va con el nombre en inglés) hasta el siguiente
    def inicio(t):
        idx = [i for i, l in enumerate(lineas) if l.strip() == t]
        assert len(idx) == 1, (t, idx)
        return idx[0]

    ap = inicio("Torneo Apertura de la LPF de AFA 2026")
    cl = inicio("Torneo Clausura de la LPF de AFA 2026")
    fin_cl = next(i for i, l in enumerate(lineas) if i > cl and l.startswith("Primer Descenso"))
    tro = next(i for i, l in enumerate(lineas) if i > fin_cl and l.startswith("LPF Champions trophy"))
    fin_tro = next(i for i, l in enumerate(lineas) if i > tro and l.startswith("AFA national cup"))

    partidos = []
    tablas_pagina = {}

    def leer(nombre, a, b, fase=None, tipo=None):
        fecha, dia = None, None
        grupo = None
        for i in range(a, b):
            l = lineas[i]
            s = l.strip()
            m = re.match(r"^Round (\d+):", s)
            if m:
                fase, tipo, fecha = "Única", "Liga", int(m[1])
                continue
            for k, (f, t) in FASE.items():
                if s.startswith(k + " ") or s.startswith(k + ":") or s == k:
                    fase, tipo, fecha = f, t, None
                    break
            m = re.match(r"^\[(\w{3}) (\d+), \w{3}\]$", s)
            if m:
                dia = f"{int(m[2]):02d}/{MESES[m[1]]:02d}/2026"
                continue
            m = re.match(r"^Table Group ([AB])$", s)
            if m:
                grupo = m[1]
                tablas_pagina[(nombre, grupo)] = []
                continue
            if grupo:
                m = FILA.match(l)
                if m:
                    tablas_pagina[(nombre, grupo)].append((CLUB[m[2].strip()], *map(int, m.groups()[2:])))
                    continue
                if s == "":
                    if tablas_pagina[(nombre, grupo)]:
                        grupo = None
                    continue
            m = PARTIDO.match(l)
            if m and fase and not FILA.match(l):
                lo, pl, gl, gv, pv, vi, notas = m.groups()
                lo, vi = lo.strip(), vi.strip()
                if lo not in CLUB or vi not in CLUB:
                    raise SystemExit(f"Club desconocido, línea {i + 1}: {l}")
                x = {
                    "temporada": 2026,
                    "torneo": nombre,
                    "anuario": "2026",
                    "fase": fase,
                    "fecha": fecha if fecha is not None else len([p for p in partidos if p["torneo"] == nombre and p["fase"] == fase]) + 1,
                    "dia": dia,
                    "clubLocal": nombres[CLUB[lo]],
                    "clubVisitante": nombres[CLUB[vi]],
                    "local": CLUB[lo],
                    "visitante": CLUB[vi],
                    "goles": [int(gl), int(gv)],
                    "tipo": tipo,
                    "estado": "Jugado",
                }
                if pl is not None:
                    x["penales"] = f"{pl}-{pv}"
                    x["observaciones"] = "Definido por penales"
                x["notasRsssf"] = notas.strip()
                x["rsssf"] = f"arg2026, línea {i + 1}"
                partidos.append(x)

    leer("Apertura 2026", ap, cl)
    leer("Clausura 2026", cl, fin_cl)
    # El Trofeo de Campeones no tiene encabezado de fase: es la final
    leer("Trofeo de Campeones 2026", tro, fin_tro, "Final", "Final")
    from collections import Counter

    cuenta = Counter((x["torneo"], x["fase"]) for x in partidos)
    print("Partidos:", dict(cuenta))
    assert cuenta[("Apertura 2026", "Única")] == 240 and cuenta[("Clausura 2026", "Única")] == 240, cuenta
    assert cuenta[("Trofeo de Campeones 2026", "Final")] == 1

    # Tablas de cada torneo (fase de zonas)
    def vacia():
        return {"pj": 0, "g": 0, "e": 0, "p": 0, "gf": 0, "gc": 0, "pts": 0}

    def sumar(t, gf, gc):
        t["pj"] += 1
        t["gf"] += gf
        t["gc"] += gc
        r = "g" if gf > gc else "e" if gf == gc else "p"
        t[r] += 1
        t["pts"] += 3 if r == "g" else 1 if r == "e" else 0

    torneos = []
    anual = {}
    zona_de = {}
    for (nombre, grupo), filas in tablas_pagina.items():
        for f in filas:
            zona_de[(nombre, f[0])] = grupo
    for nombre in ("Apertura 2026", "Clausura 2026"):
        club = {}
        for x in partidos:
            if x["torneo"] != nombre or x["tipo"] != "Liga":
                continue
            for ab, yo, gf, gc in ((x["local"], "local", *x["goles"]), (x["visitante"], "visitante", x["goles"][1], x["goles"][0])):
                c = club.setdefault(ab, {"general": vacia(), "local": vacia(), "visitante": vacia()})
                sumar(c["general"], gf, gc)
                sumar(c[yo], gf, gc)
                a = anual.setdefault(ab, vacia())
                sumar(a, gf, gc)
        assert len(club) == 30 and all(c["general"]["pj"] == 16 for c in club.values()), nombre
        # Control contra cada zona de la página
        for grupo in "AB":
            for ab, pj, g, e, p, gf, gc, pts in tablas_pagina[(nombre, grupo)]:
                G = club[ab]["general"]
                assert (G["pj"], G["g"], G["e"], G["p"], G["gf"], G["gc"], G["pts"]) == (pj, g, e, p, gf, gc, pts), (nombre, grupo, ab, G)
        orden = sorted(club, key=lambda ab: (zona_de[(nombre, ab)], [f[0] for f in tablas_pagina[(nombre, zona_de[(nombre, ab)])]].index(ab)))
        filas = []
        for ab in orden:
            pos = [f[0] for f in tablas_pagina[(nombre, zona_de[(nombre, ab)])]].index(ab) + 1
            filas.append({"pos": pos, "club": nombres[ab], "abbrev": ab, "zona": zona_de[(nombre, ab)], **club[ab]})
        torneos.append({"nombre": nombre, "filas": filas})
    # La anual, contra la página y contra tablas-2026.json (capturas del usuario)
    i = next(k for k, l in enumerate(lineas) if l.startswith("Tabla Anual de Posiciones 2026"))
    pagina_anual = []
    for l in lineas[i : i + 45]:
        m = FILA.match(l)
        if m:
            pagina_anual.append((CLUB[m[2].strip()], *map(int, m.groups()[2:])))
    assert len(pagina_anual) == 30
    capturas = {r["equipo"]: r for r in json.loads((RAIZ / "tablas-2026.json").read_text())["anual"]}
    for ab, pj, g, e, p, gf, gc, pts in pagina_anual:
        a = anual[ab]
        assert (a["pj"], a["g"], a["e"], a["p"], a["gf"], a["gc"], a["pts"]) == (pj, g, e, p, gf, gc, pts), (ab, a)
        c = capturas[ab]
        assert (c["j"], c["g"], c["e"], c["p"], c["gf"], c["gc"], c["pts"]) == (pj, g, e, p, gf, gc, pts), (ab, c)
    print("Tablas: 4 zonas iguales a las de la página; la anual igual a la de la página y a la de tus capturas (30 de 30)")

    tabla = {
        "temporada": 2026,
        "puntosPorVictoria": 3,
        "fuente": "Página de RSSSF que mandó el usuario (24/12/2026, https://www.rsssf.org/tablesa/arg2026.html; copia en tablas-historicas/fuente/rsssf/arg2026.html): la tabla sale de los partidos (partidos-historicos/2026.json), con tools/argentina/rsssf-2026.py; controlada contra las tablas de zona y la anual de la página y contra tablas-2026.json (capturas del usuario)",
        "campeonesDeTorneo": ["BEL", "RIV"],
        "torneos": torneos,
    }
    salida_p = {
        "temporada": 2026,
        "fuente": "Página de RSSSF que mandó el usuario (24/12/2026, copia en tablas-historicas/fuente/rsssf/arg2026.html), con tools/argentina/rsssf-2026.py",
        "partidos": partidos,
    }
    if escribir:
        (RAIZ / "tablas-historicas" / "2026.json").write_text(json.dumps(tabla, ensure_ascii=False, indent="\t") + "\n")
        (RAIZ / "partidos-historicos" / "2026.json").write_text(json.dumps(salida_p, ensure_ascii=False, indent="\t") + "\n")
        print("Escritos tablas-historicas/2026.json y partidos-historicos/2026.json")


main()
