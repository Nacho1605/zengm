"""Control de la planilla de pases de gol 1932-1989 del usuario (06/12/2026).

Uso: python3 -I tools/argentina/asistencias-verificar.py PLANILLA.xlsx [SALIDA.json] [--1931 ANUARIO_1931.xlsx]

Con --1931 (07/12/2026), también los pases de gol del anuario de 1931 (hojas
"Asistencias" y "Asistencias detalle"; la cobertura, con la hoja "Goles").

Controla que las hojas cuadren entre sí (Detalle → Por temporada → Máximos;
Detalle → Cobertura), que asistente y goleador sean distintos y del club que
hizo el gol, y que cada asistente esté en las tandas de históricos con ese
club esa temporada (por el nombre del anuario). Escribe el resumen por
pantalla. Con SALIDA.json (desde la v3.5.6) escribe los pases de cada jugador
por temporada y club ("NOMBRE DEL ANUARIO|AÑO|CLUB DEL ANUARIO"), que usa
historicos.ts para las asistencias: data/argentina/historicos/pases-de-gol-1932-1966.json.
"""

import collections
import json
import pathlib
import sys

import openpyxl
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from anuario_unir import filas as unir_filas  # noqa: E402 (los 11 brasileños, 10/12/2026)

raiz = pathlib.Path(__file__).resolve().parents[2]
ARGS = sys.argv[1:]
A1931 = None
if "--1931" in ARGS:
    i = ARGS.index("--1931")
    A1931 = ARGS[i + 1]
    ARGS = ARGS[:i] + ARGS[i + 2 :]
sys.argv = [sys.argv[0]] + ARGS
wb = openpyxl.load_workbook(sys.argv[1], data_only=True, read_only=True)


def filas(hoja, libro=None, unir=True):
    # (unir=False: la planilla tal cual, para controlarla contra sí misma: la
    # hoja Máximos trae una fila por cada forma del nombre)
    it = (libro or wb)[hoja].iter_rows(values_only=True)
    if unir:
        it = unir_filas(it)
    cab = next(it)
    return [dict(zip(cab, f)) for f in it if any(v is not None for v in f)]


detalle = filas("Detalle")
porTemp = filas("Por temporada")
maximos = filas(wb.sheetnames[0], unir=False)
cobertura = filas("Cobertura")
porTempPlanilla = filas("Por temporada", unir=False)
if A1931:
    w31 = openpyxl.load_workbook(A1931, data_only=True, read_only=True)
    det31, pt31 = filas("Asistencias detalle", w31), filas("Asistencias", w31)
    goles31 = filas("Goles", w31)
    detalle += det31
    porTemp += pt31
    for k in sorted({(g["Año"], g["Torneo"]) for g in goles31}):
        cobertura.append({"Año": k[0], "Torneo": k[1], "Goles de jugada": sum(1 for g in goles31 if (g["Año"], g["Torneo"]) == k and g["Tipo"] == "jugada"), "Goles con pase de gol identificado": sum(1 for d in det31 if (d["Año"], d["Torneo"]) == k)})
    print(f"Anuario de 1931: {len(det31)} pases en el detalle, {len(pt31)} filas por jugador")
print(f"Hojas: {wb.sheetnames}")
print(f"Detalle {len(detalle)} pases; Por temporada {len(porTemp)} filas; Máximos {len(maximos)} jugadores; Cobertura {len(cobertura)} torneos")

problemas = 0


def mal(texto):
    global problemas
    problemas += 1
    if problemas <= 40:
        print("  ✗", texto)


# 1. Detalle → Por temporada (año, torneo, jugador, club)
cuenta = collections.Counter((d["Año"], d["Torneo"], d["Asistente"], d["Club"]) for d in detalle)
tabla = {(f["Año"], f["Torneo"], f["Jugador"], f["Club"]): f["Pases de gol"] for f in porTemp}
for k in set(cuenta) | set(tabla):
    if cuenta.get(k, 0) != tabla.get(k, 0):
        mal(f"Por temporada {k}: {tabla.get(k, 0)}, en el detalle {cuenta.get(k, 0)}")
print(f"1. Detalle contra Por temporada: {len(tabla)} filas")

# Puestos de la hoja Por temporada (con empates, como en una tabla)
porTorneo = collections.defaultdict(list)
for f in porTemp:
    porTorneo[(f["Año"], f["Torneo"])].append(f)
for k, fs in porTorneo.items():
    fs.sort(key=lambda f: -f["Pases de gol"])
    for i, f in enumerate(fs):
        esperado = 1 + sum(1 for g in fs if g["Pases de gol"] > f["Pases de gol"])
        if f["Pos"] != esperado:
            mal(f"Puesto {k} {f['Jugador']}: {f['Pos']}, por los pases {esperado}")

# 2. Por temporada → Máximos (total, temporadas, primera, última, clubes)
total = collections.Counter()
temporadas = collections.defaultdict(set)
clubes = collections.defaultdict(collections.Counter)
for f in porTempPlanilla:  # (la hoja Máximos no tiene el anuario de 1931)
    total[f["Jugador"]] += f["Pases de gol"]
    temporadas[f["Jugador"]].add(f["Año"])
    clubes[f["Jugador"]][f["Club"]] += f["Pases de gol"]
for m in maximos:
    n = m["Jugador"]
    if total[n] != m["Pases de gol"]:
        mal(f"Máximos {n}: {m['Pases de gol']}, por temporada {total[n]}")
    if len(temporadas[n]) != m["Temporadas con pases de gol"]:
        mal(f"Máximos {n}: {m['Temporadas con pases de gol']} temporadas, por temporada {len(temporadas[n])}")
    if str(min(temporadas[n])) != str(m["Primera"]) or str(max(temporadas[n])) != str(m["Última"]):
        mal(f"Máximos {n}: {m['Primera']}-{m['Última']}, por temporada {min(temporadas[n])}-{max(temporadas[n])}")
    texto = "; ".join(f"{c} {v}" for c, v in sorted(clubes[n].items(), key=lambda x: -x[1]))
    if sorted(texto.split("; ")) != sorted(str(m["Clubes (pases de gol)"]).split("; ")):
        mal(f"Máximos {n}: clubes '{m['Clubes (pases de gol)']}', por temporada '{texto}'")
faltan = set(total) - {m["Jugador"] for m in maximos}
print(f"2. Por temporada contra Máximos: {len(maximos)} jugadores; con pases y fuera de Máximos: {len(faltan)}")

# 3. Detalle → Cobertura
porTorneoDet = collections.Counter((d["Año"], d["Torneo"]) for d in detalle)
for c in cobertura:
    if not isinstance(c["Año"], int):
        continue
    k = (c["Año"], c["Torneo"])
    if porTorneoDet.get(k, 0) != c["Goles con pase de gol identificado"]:
        mal(f"Cobertura {k}: {c['Goles con pase de gol identificado']}, en el detalle {porTorneoDet.get(k, 0)}")
print(f"3. Detalle contra Cobertura: {len(cobertura)} torneos")

# 4. Asistente distinto del goleador; el club es el local o el visitante
for d in detalle:
    if d["Asistente"] == d["Goleador"]:
        mal(f"{d['Año']} fecha {d['Fecha']}: {d['Asistente']} se asiste a sí mismo")
    if d["Club"] not in (d["Local"], d["Visitante"]):
        mal(f"{d['Año']} fecha {d['Fecha']}: el club {d['Club']} no jugó ese partido")
print("4. Asistente distinto del goleador y club del partido: controlado")

# 5. Cada asistente en las tandas, con ese club esa temporada
tandas = {}
for f in sorted((raiz / "data/argentina/historicos").glob("tanda-*.json")):
    for j in json.loads(f.read_text())["jugadores"]:
        for r in j.get("carrera", []):
            tandas.setdefault((j.get("anuario"), r["temporada"], r.get("clubAnuario")), []).append(r)
sinJugador = [(f["Año"], f["Jugador"], f["Club"], f["Pases de gol"]) for f in porTemp if (f["Jugador"], f["Año"], f["Club"]) not in tandas]
print(f"5. Asistentes que están en las tandas con ese club esa temporada: {len(porTemp) - len(sinJugador)} de {len(porTemp)}")
for x in sinJugador[:20]:
    print("   sin cruzar:", x)
if len(sinJugador) > 20:
    print(f"   ... y {len(sinJugador) - 20} más ({sum(x[3] for x in sinJugador)} pases)")

# 6. Cobertura por año
print("6. Cobertura (goles de jugada con el pase identificado):")
porAnio = collections.defaultdict(lambda: [0, 0])
for c in cobertura:
    if not isinstance(c["Año"], int):
        print(f"   fila '{c['Año']}' ({c['Torneo']}): {c['Goles con pase de gol identificado']} de {c['Goles de jugada']}")
        continue
    porAnio[c["Año"]][0] += c["Goles de jugada"]
    porAnio[c["Año"]][1] += c["Goles con pase de gol identificado"]
linea = []
for a in sorted(porAnio):
    g, p = porAnio[a]
    linea.append(f"{a} {100 * p / g:.0f}%")
print("   " + ", ".join(linea))
print(f"Problemas: {problemas}")
if len(sys.argv) > 2:
    if problemas:
        raise SystemExit("No se escribe la salida: la planilla tiene problemas")
    pases = collections.Counter()
    for f in porTemp:
        pases[f"{f['Jugador']}|{f['Año']}|{f['Club']}"] += f["Pases de gol"]
    anios = sorted({f["Año"] for f in porTemp})
    salida = {
        "_nota": "Pases de gol de la planilla del usuario (maximos_asistentes_1932_1989.xlsx, 06/12/2026), por jugador (nombre del anuario), temporada y club (como en las tandas de históricos). Salen del texto con que el anuario describe cada gol; no son todos los que hubo (cobertura por año en 'cobertura', % de los goles de jugada). De 1967 a 1989 no hay. Desde el 07/12/2026, también 1931 (anuario de 1931 del usuario, hojas 'Asistencias' y 'Asistencias detalle'). Lo escribe tools/argentina/asistencias-verificar.py; lo usa historicos.ts (asistencias de 1932-1966, desde la v3.5.6).",
        "anios": [anios[0], anios[-1]],
        "cobertura": {str(a): round(100 * porAnio[a][1] / porAnio[a][0], 1) for a in sorted(porAnio) if porAnio[a][0] and porAnio[a][1]},
        "pases": dict(sorted(pases.items())),
    }
    pathlib.Path(sys.argv[2]).write_text(json.dumps(salida, ensure_ascii=False, indent="\t") + "\n")
    print(f"Escrito {sys.argv[2]}: {len(pases)} filas, {sum(pases.values())} pases, {anios[0]}-{anios[-1]}")
