"""Partidos de los campeonatos de 1967-1989 que las tablas no cuentan:
eliminatorias, finales y desempates (13/12/2026).

El usuario, con los partidos reales a prueba: "Mencionas que en 648
temporadas un jugador figura con más partidos que la tabla de su club: eso sí
es un error". Las tablas de 1967-1989 (anuarios-cargar.py) cuentan solo los
partidos de liga de cada campeonato; los partidos de cada jugador en las
tandas (la hoja Jugadores de la parte 2) cuentan todos, también las
eliminatorias del Nacional (1985: la tabla, 6 partidos por club; los
jugadores, hasta 14). Con las formaciones de la parte 3 se sabe quién jugó
cada uno de esos partidos (titular o suplente que entró) y quién hizo los
goles: historicos.ts (con PARTIDOS=reales) se los resta a la fila de la
temporada, así la temporada regular de cada jugador queda con los partidos de
la tabla de su club.

Uso:
  python3 -I tools/argentina/fuera-de-tabla.py PARTE2.xlsx PARTE3.xlsx SALIDA.json

Temporadas como anuarios-cargar.py: el año de los partidos; las partidas, el
año en que terminan (1985/86 → 1986), salvo el Nacional del anuario 1985/86,
que se jugó en 1985. Desde el 13/12/2026 (opción 1 de
fase3/temporada-1985-2026-12-13.md, elegida por el usuario), la ronda de
perdedores del Nacional 1985 es temporada regular en el juego (está en la
tabla de 1985): no sale de acá; la ronda de ganadores y las finales sí (son
los playoffs de 1985). Los nombres pasan por anuario_unir (unir.json), como en
las otras herramientas que leen las planillas.
"""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anuario_unir import filas as unir  # noqa: E402

CAMPEONATOS = ("Campeonato Metropolitano", "Campeonato Nacional", "Campeonato de Primera División")

parte2, parte3, salida = sys.argv[1:4]


def hoja(libro, nombre):
    ws = libro[nombre]
    it = ws.iter_rows(values_only=True)
    cab = next(it)
    return {k: i for i, k in enumerate(cab)}, it


wb2 = openpyxl.load_workbook(parte2, read_only=True)
I, it = hoja(wb2, "Partidos")
# (año, torneo, fecha, local, visitante) → los partidos con esa clave, en el
# orden de la planilla: (tipo, página, goles del partido). La misma clave puede
# tener dos partidos: el Nacional 1985, con doble eliminación (Newell's-
# Chacarita en la ronda de ganadores y en la de perdedores: los dos de fuera de
# la tabla, da igual cuál) y Unión-Racing (Córdoba) 1987/88, la fecha 38 y el
# desempate para evitar el descenso, en la misma página: ahí cuenta el orden
# (en las formaciones, el segundo partido empieza cuando un jugador del club
# vuelve a aparecer; en los goles, los primeros son los del primer partido)
partidos = defaultdict(list)
anios_partidos = defaultdict(Counter)
for r in it:
    if not r[I["Año"]]:
        continue
    torneo = r[I["Torneo"]]
    anio = str(r[I["Año"]])
    dia = r[I["Día"]]
    m = re.search(r"(\d{4})$", str(dia or ""))
    if m:
        anios_partidos[(anio, torneo)][int(m.group(1))] += 1
    if torneo not in CAMPEONATOS:
        continue
    clave = (anio, torneo, str(r[I["Fecha"]]), r[I["Local"]], r[I["Visitante"]])
    # (la ronda de perdedores del Nacional 1985, como los de liga: está en la tabla)
    tipo = r[I["Tipo"]]
    if anio == "1985/86" and torneo == "Campeonato Nacional" and str(r[I["Zona o fase"]]).startswith("Ronda de perdedores"):
        tipo = "Liga"
    partidos[clave].append((tipo, r[I["Página del anuario"]], (r[I["Goles local"]] or 0) + (r[I["Goles visitante"]] or 0)))

fuera = {k: v for k, v in partidos.items() if any(t != "Liga" for t, _, _ in v)}
por_orden = Counter()  # claves en que decidió el orden


def de_fuera(clave, pagina, indice):
    """¿El partido de esta fila (formación o gol) es de fuera de la tabla?
    indice: el número de partido con esa clave según el orden de la hoja"""
    if clave not in fuera:
        return False
    lista = partidos[clave]
    if all(t != "Liga" for t, _, _ in lista):
        return True
    en_pagina = [x for x in lista if x[1] == pagina]
    if en_pagina and len({t != "Liga" for t, _, _ in en_pagina}) == 1:
        return en_pagina[0][0] != "Liga"
    if indice >= len(lista):
        raise SystemExit(f"{clave}: más partidos en la parte 3 que en la parte 2")
    por_orden[clave] += 1
    return lista[indice][0] != "Liga"


def temporada(anio, torneo):
    m = re.fullmatch(r"(\d{4})/(\d{2})", anio)
    if not m:
        return int(anio)
    if torneo == "Campeonato Nacional":
        return anios_partidos[(anio, torneo)].most_common(1)[0][0]
    return int(m.group(1)[:2] + m.group(2))


wb3 = openpyxl.load_workbook(parte3, read_only=True)
cuenta = defaultdict(lambda: {"pj": 0, "titular": 0, "entro": 0, "goles": 0})
con_formacion = defaultdict(set)  # partido → clubes con formación
sin_nombre = Counter()  # filas sin jugador (el anuario no lo nombra)
I, it = hoja(wb3, "Formaciones")
bloque = {}  # clave → (número de partido, jugadores ya vistos en él)
for r in unir(it):
    if not r[I["Año"]]:
        continue
    clave = (str(r[I["Año"]]), r[I["Torneo"]], str(r[I["Fecha"]]), r[I["Local"]], r[I["Visitante"]])
    n, vistos = bloque.get(clave, (0, set()))
    if (r[I["Club"]], r[I["Jugador"]]) in vistos:
        n, vistos = n + 1, set()
    vistos.add((r[I["Club"]], r[I["Jugador"]]))
    bloque[clave] = (n, vistos)
    if not de_fuera(clave, r[I["Página"]], n):
        continue
    club = r[I["Club"]]
    con_formacion[clave].add(club)
    if not r[I["Jugador"]]:
        sin_nombre["formaciones"] += 1
        continue
    titular = r[I["Titular o suplente"]] == "Titular"
    if not titular and r[I["Entró"]] in (None, ""):
        continue  # suplente que no entró
    c = cuenta[(r[I["Jugador"]], temporada(clave[0], clave[1]), club)]
    c["pj"] += 1
    c["titular" if titular else "entro"] += 1

I, it = hoja(wb3, "Goles")
tipos = Counter()
goles_vistos = Counter()
for r in unir(it):
    if not r[I["Año"]]:
        continue
    clave = (str(r[I["Año"]]), r[I["Torneo"]], str(r[I["Fecha"]]), r[I["Local"]], r[I["Visitante"]])
    # el número de partido de este gol: los primeros goles, del primero
    n, hasta = 0, 0
    for _, _, g in partidos.get(clave, []):
        hasta += g
        if goles_vistos[clave] < hasta:
            break
        n += 1
    goles_vistos[clave] += 1
    if not de_fuera(clave, r[I["Página"]], n):
        continue
    tipo = str(r[I["Tipo"]] or "").lower()
    tipos[tipo] += 1
    if "contra" in tipo:
        continue  # gol en contra: no es del jugador
    if not r[I["Jugador"]]:
        sin_nombre["goles"] += 1
        continue
    c = cuenta[(r[I["Jugador"]], temporada(clave[0], clave[1]), r[I["Club"]])]
    c["goles"] += 1

sin_formacion = [k for k in fuera if len(con_formacion.get(k, ())) < 2]
print(f"Partidos de liga y de fuera de la tabla con la misma clave y página (decidió el orden): {len(por_orden)}{': ' + '; '.join(' | '.join(map(str, k)) for k in por_orden) if por_orden else ''}")
por_temporada = Counter()
for (jug, t, club), c in cuenta.items():
    por_temporada[t] += c["pj"]
partidos_por_temporada = Counter()
for k, lista in fuera.items():
    partidos_por_temporada[temporada(k[0], k[1])] += sum(1 for t, _, _ in lista if t != "Liga")
salida_json = {
    "_nota": (
        "Partidos de los campeonatos de 1967-1989 que las tablas no cuentan (eliminatorias, finales y desempates), "
        "por jugador, temporada y club del anuario: partidos (titular o suplente que entró), titular, entró y goles "
        "(sin los goles en contra). La escribe tools/argentina/fuera-de-tabla.py con las formaciones y los goles de la "
        "parte 3; la usa historicos.ts con PARTIDOS=reales para restarlos de la temporada (13/12/2026; el usuario: "
        "'en 648 temporadas un jugador figura con más partidos que la tabla de su club: eso sí es un error')."
    ),
    "partidos": {str(t): n for t, n in sorted(partidos_por_temporada.items())},
    "sinFormacion": [" | ".join(map(str, k)) for k in sin_formacion],
    "filas": {f"{jug}|{t}|{club}": c for (jug, t, club), c in sorted(cuenta.items(), key=lambda x: (x[0][1], x[0][2], x[0][0]))},
}
Path(salida).write_text(json.dumps(salida_json, ensure_ascii=False, indent="\t") + "\n")
print(f"Partidos fuera de la tabla: {sum(partidos_por_temporada.values())} ({', '.join(f'{t} {n}' for t, n in sorted(partidos_por_temporada.items()))})")
print(f"Sin la formación de los dos clubes: {len(sin_formacion)}{': ' + '; '.join(' | '.join(map(str, k)) for k in sin_formacion) if sin_formacion else ''}")
print(f"Filas de jugador: {len(cuenta)}; partidos de jugador: {sum(c['pj'] for c in cuenta.values())}; goles: {sum(c['goles'] for c in cuenta.values())} (tipos de gol: {dict(tipos)}); sin jugador: {dict(sin_nombre)}")
