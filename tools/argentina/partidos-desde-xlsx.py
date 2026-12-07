# Partidos históricos desde la planilla del proyecto "Anuarios" del usuario
# (desde la v2.34.12: data/argentina/tablas-historicas/fuente/, 1932-1966).
# Uso:
#
#   python3 tools/argentina/partidos-desde-xlsx.py data/argentina/tablas-historicas/fuente/ARCHIVO.xlsx
#
# Lee la hoja "Partidos" (una fila por partido: Año, Torneo, Fecha, Día, Local,
# Visitante, Goles, Tipo, Estado, Resultado oficial, Cancha, Página,
# Observaciones) y escribe un archivo por temporada en
# data/argentina/partidos-historicos/AÑO.json (lo lee cara-a-cara.ts).
#
# Cómo cuenta cada partido (como las tablas del anuario):
# - "Jugado": por los goles.
# - "Suspendido": por el resultado oficial si lo hay ("Ganado por X"), si no,
#   por los goles; los goles son los de la cancha.
# - "No jugado (puntos asignados)": gana el que recibió los puntos, sin goles.
# - "Anulado": no cuenta.
#
# Control: para cada torneo de liga, los partidos de cada club tienen que dar
# su fila de la tabla ya cargada (tablas-historicas/AÑO.json): jugados,
# ganados, empatados, perdidos, goles a favor y en contra, en general, de
# local y de visitante. Las diferencias conocidas (EXCEPCIONES) se aceptan
# solo si son exactamente esas y la tabla general cierra.

import json
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
CLUBES = json.load(open(DATOS / "clubes-anuarios.json"))["clubes"]
SALIDA = DATOS / "partidos-historicos"
CLAVES = ["pj", "g", "e", "p", "gf", "gc"]

# El anuario de 1936 reparte de local y visitante el Independiente-Racing de
# la Copa de Honor (1-1 suspendido, dado por ganado a Independiente) distinto
# que los partidos; la tabla general cierra. Lo encontró el proyecto del
# usuario y lo confirma este control.
EXCEPCIONES = {
    (1936, "Copa de Honor"): {
        ("IND", "local"), ("IND", "visitante"), ("RAC", "local"), ("RAC", "visitante"),
    },
}

wb = openpyxl.load_workbook(sys.argv[1], data_only=True, read_only=True)
filas = [r for r in list(wb["Partidos"].iter_rows(values_only=True))[1:] if r and r[0] is not None]


def abbrev(nombre):
    if nombre not in CLUBES:
        raise SystemExit(f"Club sin abreviatura: {nombre}")
    return CLUBES[nombre]


def resultado(p):
    """(goles local, goles visitante, ganador: 'L', 'V' o 'E') como lo cuenta la tabla; None si no cuenta."""
    if p["estado"] == "Anulado":
        return None
    gl, gv = p["goles"]
    if p.get("ganador"):
        lado = "L" if p["ganador"] == p["local"] else "V"
        return (gl or 0, gv or 0, lado)
    if gl is None or gv is None:
        raise SystemExit(f"{p['temporada']} {p['clubLocal']}-{p['clubVisitante']}: sin goles ni resultado oficial")
    return (gl, gv, "L" if gl > gv else "V" if gv > gl else "E")


por_anio = OrderedDict()
for r in filas:
    anio, torneo, fecha, dia, local, visita, gl, gv, tipo, estado, oficial, cancha, pagina, obs = r[:14]
    p = OrderedDict(
        temporada=anio,
        torneo=torneo,
        fecha=fecha,
        dia=dia,
        clubLocal=local,
        clubVisitante=visita,
        local=abbrev(local),
        visitante=abbrev(visita),
        goles=[gl, gv],
        tipo=tipo,
        estado=estado,
    )
    if oficial:
        # (el anuario de 1931 también trae "Ganado por Estudiantes (LP)", sin
        # "puntos asignados": el club puede llevar paréntesis)
        m = re.match(r"Ganado por (.+?)(?: \(puntos asignados.*\))?$", oficial)
        if not m:
            raise SystemExit(f"{anio} {local}-{visita}: resultado oficial que no entiendo: {oficial}")
        g = abbrev(m.group(1))
        if g not in (p["local"], p["visitante"]):
            raise SystemExit(f"{anio} {local}-{visita}: el ganador oficial no jugó el partido")
        p["ganador"] = g
        p["oficial"] = oficial
    if estado == "No jugado (puntos asignados)" and not oficial:
        raise SystemExit(f"{anio} {local}-{visita}: no jugado sin ganador")
    for k, v in (("cancha", cancha), ("pagina", pagina), ("observaciones", obs)):
        if v not in (None, ""):
            p[k] = v
    por_anio.setdefault(anio, []).append(p)

# Control contra las tablas
problemas = []
aceptadas = []
for anio, ps in por_anio.items():
    tabla = json.load(open(DATOS / f"tablas-historicas/{anio}.json"))
    torneos = tabla.get("torneos") or [dict(tabla, nombre=tabla["nombreTorneo"])]
    for tor in torneos:
        nombre = tor["nombre"]
        cuenta = defaultdict(lambda: {"general": [0] * 6, "local": [0] * 6, "visitante": [0] * 6})
        n = 0
        for p in ps:
            if p["torneo"] != nombre or p["tipo"] != "Liga":
                continue
            res = resultado(p)
            if res is None:
                continue
            n += 1
            gl, gv, gan = res
            for club, parte, gf, gc, gano, perdio in (
                (p["local"], "local", gl, gv, gan == "L", gan == "V"),
                (p["visitante"], "visitante", gv, gl, gan == "V", gan == "L"),
            ):
                for x in (cuenta[club][parte], cuenta[club]["general"]):
                    x[0] += 1
                    x[1] += gano
                    x[2] += not gano and not perdio
                    x[3] += perdio
                    x[4] += gf
                    x[5] += gc
        filas_t = {f["abbrev"]: f for f in tor["filas"]}
        if set(filas_t) != set(cuenta):
            problemas.append(f"{anio} {nombre}: clubes distintos ({sorted(set(filas_t) ^ set(cuenta))})")
            continue
        difs = set()
        for club, f in filas_t.items():
            for parte in ("general", "local", "visitante"):
                tab = [f[parte][k] for k in CLAVES]
                if cuenta[club][parte] != tab:
                    difs.add((club, parte))
        esperadas = EXCEPCIONES.get((anio, nombre), set())
        if difs != esperadas or any(parte == "general" for _, parte in difs):
            problemas.append(f"{anio} {nombre}: no cierra {sorted(difs)}")
        elif difs:
            aceptadas.append(f"{anio} {nombre}: {sorted(difs)} (conocida)")
        tor["_partidos"] = n
if problemas:
    raise SystemExit("\n".join(problemas))

SALIDA.mkdir(exist_ok=True)
FUENTE = "Planilla del proyecto 'Anuarios' del usuario (01/12/2026): todos los partidos de Primera División 1932-1966 de los anuarios 'Fútbol Argentino: Crónicas y Estadísticas' (hoja 'Partidos'; criterios en su hoja 'Notas'). Controlados contra las tablas ya cargadas con partidos-desde-xlsx.py."
if "Tabla" in wb.sheetnames:
    FUENTE = "Anuario 1931 del proyecto 'Anuarios' del usuario (07/12/2026, tablas-historicas/fuente/anuario_1931.xlsx): todos los partidos de la primera temporada de la liga (hoja 'Partidos'). Controlados contra la tabla ya cargada con partidos-desde-xlsx.py."
resumen = []
for anio, ps in por_anio.items():
    # Un partido por línea (los archivos quedan chicos y se leen como tabla)
    ruta = SALIDA / f"{anio}.json"
    lineas = ",\n".join("\t\t" + json.dumps(p, ensure_ascii=False) for p in ps)
    open(ruta, "w").write(
        "{\n" + f'\t"temporada": {anio},\n\t"fuente": {json.dumps(FUENTE, ensure_ascii=False)},\n\t"partidos": [\n' + lineas + "\n\t]\n}\n"
    )
    otros = [p for p in ps if p["tipo"] != "Liga"]
    resumen.append(f"{anio} ({len(ps)}{', ' + str(len(otros)) + ' fuera de la tabla' if otros else ''})")
print(f"Partidos: {sum(len(ps) for ps in por_anio.values())} en {len(por_anio)} temporadas: " + ", ".join(resumen))
print("Control contra las tablas: todos los torneos cierran" + (f"; diferencias conocidas: {'; '.join(aceptadas)}" if aceptadas else ""))
