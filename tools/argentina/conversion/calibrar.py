# Escala de conversión de goles a puntos del motor (fase 3; desde la v2.35).
# Uso:
#
#   python3 -I tools/argentina/conversion/calibrar.py RESUMEN1.json [RESUMEN2.json ...]
#
# Los resúmenes salen de resumen-simulacion.py (ligas simuladas por el usuario
# con la versión vigente). Escribe data/argentina/conversion/escala.json, que
# lee escala.ts al armar el archivo. Criterios (decididos por Claude con la
# libertad creativa que dio el usuario el 02/12; propuesta en
# data/argentina/conversion/propuesta-2026-12-01.md, opción C):
#
# Partidos (cara a cara y finales): una franja por resultado.
# - El total de goles da una franja del total de puntos del motor y la
#   diferencia de goles, una franja de la diferencia de puntos: las mismas
#   proporciones de partidos que en el fútbol de 1932-1966 (una sola tabla
#   para todos los años: la época se ve).
# - Adentro de la franja, un sorteo con semilla fija entre los partidos reales
#   del motor. El empate queda empate.
#
# Jugadores (carreras de los retirados; más adelante, las leyendas):
# - Partidos en la escala del motor: una temporada de 34 partidos de fútbol
#   son las 43 del motor (×43/34), con 43 como máximo.
# - Puntos: cada gol vale K puntos, y cada partido del motor suma una base
#   según el puesto. K sale de la tabla de goleadores: Labruna (295 goles en
#   515 partidos) queda un 10 % arriba del techo de una carrera entera del
#   motor, así que es casi imposible de superar y cada goleador queda en
#   proporción a sus goles. La base hace que el jugador típico de cada puesto
#   (la mediana de 2026) tenga los puntos por partido del típico del motor;
#   nunca negativa.
# - Asistencias: como en el motor, por puesto (la mediana y el 5 % mejor de
#   2026 caen en la mediana y el 5 % mejor del motor): base por partido del
#   motor más un valor por asistencia, y nunca menos que el 10 % más flojo
#   del motor en ese puesto.
# - Minutos: un titular de 90' tiene los minutos de un titular del motor.
import glob
import json
import statistics as st
import sys
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
DATOS = RAIZ / "data/argentina"
PUESTOS = ["C", "FC", "PF", "GF", "G", "SG", "PG", "SF", "F"]
# informe-ligas-2026-12-02.md: Leonel Flores (liga 2040), proyectado a los 36
# años (15.727); desde la v3.2, un 2 % más (pedido del usuario del 02/12:
# "aumentar el tope de 15700 en un 2% para todos los jugadores")
TECHO_CARRERA = 15727 * 1.02
# Desde la v3.3.3, cada gol vale un 7 % menos y la base por puesto queda como
# estaba (pedido del usuario del 03/12: "solicito que se rebajen los totales en
# un 7%... quedan promedios bastante irreales como Arsenio Erico, 67 puntos por
# partido en 1938"): bajan un 7 % los puntos de los goles; los que casi no
# hacen goles (defensores, arqueros) quedan igual. Desde la v3.5.5, otro 3 %
# menos (pedido del usuario del 06/12: "Se bajará un 3% el valor de los
# goles"): 0,93 × 0,97; la base por puesto, igual
REBAJA_GOLES = 0.93 * 0.97
ARRIBA_DEL_TECHO = 1.10
PJ_TEMPORADA_FUTBOL = 34
PJ_TEMPORADA_MOTOR = 43


def q(xs, p):
    xs = sorted(xs)
    i = p * (len(xs) - 1)
    a = int(i)
    b = min(a + 1, len(xs) - 1)
    return xs[a] + (xs[b] - xs[a]) * (i - a)



# Sin las ligas simuladas (no están en el repositorio): con --desde-escala se
# recalculan solo los puntos por gol y la base por puesto, con los datos del
# motor que ya guarda escala.json ("motorPorPuesto"); lo demás queda igual.
# (Sin la rebaja da exacto lo de escala.json de la v3.2: 59,816.)
def puntos_por_gol(motor, futbol26, lab, f):
    objetivo = TECHO_CARRERA * ARRIBA_DEL_TECHO
    # K y la base del delantero se calculan juntos (la base depende de K); se
    # itera hasta que no cambian
    K = objetivo / lab["goles"]
    for _ in range(50):
        base = {g: max(0.0, motor[g]["ppgMediana"] - K / f * futbol26[g]["golesPorPJ"]["mediana"]) for g in motor}
        K = (objetivo - base["F"] * lab["partidos"] * f) / lab["goles"]
    return K * REBAJA_GOLES, base


if sys.argv[1:] == ["--desde-escala"]:
    escala = json.load(open(DATOS / "conversion/escala.json"))
    f = PJ_TEMPORADA_MOTOR / PJ_TEMPORADA_FUTBOL
    lab = json.load(open(DATOS / "conversion/goleadores-historicos.json"))["goleadores"][0]
    assert lab["jugador"] == "Ángel Labruna"
    futbol26 = json.load(open(DATOS / "conversion/futbol-2026.json"))["puestos"]
    K, base = puntos_por_gol(escala["motorPorPuesto"], futbol26, lab, f)
    # La base guardada sale de los datos sin redondear: se conserva si el
    # recálculo da lo mismo (difiere en el tercer decimal por el redondeo)
    guardada = escala["jugadores"]["basePorPartido"]
    if any(abs(guardada[g] - v) > 0.002 for g, v in base.items()):
        guardada = {g: round(v, 3) for g, v in base.items()}
    escala["fuentes"]["techoCarrera"] = round(TECHO_CARRERA, 1)
    escala["jugadores"]["puntosPorGol"] = round(K, 3)
    escala["jugadores"]["rebajaGoles"] = REBAJA_GOLES
    escala["jugadores"]["basePorPartido"] = guardada
    json.dump(escala, open(DATOS / "conversion/escala.json", "w"), ensure_ascii=False, indent="\t")
    open(DATOS / "conversion/escala.json", "a").write("\n")
    print(f"Puntos por gol {K:.3f}; base {escala['jugadores']['basePorPartido']}")
    sys.exit(0)

ligas = [json.load(open(r)) for r in sys.argv[1:]]
juegos = [p for L in ligas for p in L["partidos"] if not p[3]]
filas = []
for L in ligas:
    C = L["columnasJugadores"]
    filas += [dict(zip(C, x)) for x in L["jugadores"]]

# Partidos
# Los partidos de 1932-1966, con los que se calibró en la v2.35 (desde la
# v3.1 hay también 1967-1989 en la carpeta: no entran, así la conversión de
# los partidos no cambia)
futbol = [p["goles"] for f in sorted(glob.glob(str(DATOS / "partidos-historicos/*.json")))
          if json.load(open(f))["temporada"] <= 1966
          for p in json.load(open(f))["partidos"] if p["tipo"] == "Liga" and p["estado"] == "Jugado" and None not in p["goles"]]
tot_f = Counter(a + b for a, b in futbol)
mar_f = Counter(abs(a - b) for a, b in futbol if a != b)
tot_m = [p[1] + p[2] for p in juegos]
mar_m = [abs(p[1] - p[2]) for p in juegos if p[1] != p[2]]
cuantiles = lambda xs: [round(q(xs, i / 200), 2) for i in range(201)]

# Jugadores: el motor por puesto (temporadas de 10 partidos o más)
motor = {}
for g in PUESTOS:
    xs = [f for f in filas if f["puesto"] == g and f["pj"] >= 10]
    tit = [f for f in xs if f["pt"] >= 0.9 * f["pj"] and f["pj"] >= 30]
    motor[g] = {
        "ppgMediana": q([f["pts"] / f["pj"] for f in xs], 0.5),
        "apgMediana": q([f["ast"] / f["pj"] for f in xs], 0.5),
        "apg95": q([f["ast"] / f["pj"] for f in xs], 0.95),
        "apg10": q([f["ast"] / f["pj"] for f in xs], 0.10),
        "mpgTitular": st.mean(f["min"] / f["pj"] for f in tit),
    }
# El fútbol de 2026 por puesto (los planteles: 10 partidos y 600' o más)
futbol26 = json.load(open(DATOS / "conversion/futbol-2026.json"))["puestos"]

f = PJ_TEMPORADA_MOTOR / PJ_TEMPORADA_FUTBOL
lab = json.load(open(DATOS / "conversion/goleadores-historicos.json"))["goleadores"][0]
assert lab["jugador"] == "Ángel Labruna"
K, base = puntos_por_gol(motor, futbol26, lab, f)
asist = {}
for g in motor:
    a50, a95 = futbol26[g]["asistPorPJ"]["mediana"], futbol26[g]["asistPorPJ"]["p95"]
    pend = (motor[g]["apg95"] - motor[g]["apgMediana"]) / (a95 - a50) if a95 > a50 else 0.0
    # Por partido del motor: base + pendiente × (asistencias por partido de
    # fútbol); en el total, cada asistencia vale pendiente × factor
    # La base puede ser negativa (el extremo típico de 2026 cae justo en la
    # mediana del motor); escala.ts no deja una temporada por debajo de cero
    asist[g] = {"pendiente": round(pend, 3), "porAsistencia": round(pend * f, 3), "base": round(motor[g]["apgMediana"] - pend * a50, 3),
                "pisoPorPartido": round(motor[g]["apg10"], 3)}

escala = {
    "_nota": "Escala de conversión de goles a puntos del motor (v2.35). La escribe tools/argentina/conversion/calibrar.py con las ligas simuladas por el usuario (informe-ligas-2026-12-02.md) y la lee tools/argentina/conversion/escala.ts. Criterios en calibrar.py.",
    "fuentes": {
        "motor": f"{len(ligas)} ligas simuladas por el usuario (v2.34.12): {len(juegos)} partidos de temporada regular y {len(filas)} temporadas de jugador",
        "futbolPartidos": f"{len(futbol)} partidos de liga jugados de 1932-1966 (partidos-historicos)",
        "futbol2026": "planteles 2026 (conversion/futbol-2026.json)",
        "techoCarrera": round(TECHO_CARRERA, 1),
    },
    "partidos": {
        "futbolTotales": [tot_f.get(t, 0) for t in range(max(tot_f) + 1)],
        "futbolDiferencias": [mar_f.get(d, 0) for d in range(max(mar_f) + 1)],
        "motorTotales": cuantiles(tot_m),
        "motorDiferencias": cuantiles(mar_m),
    },
    "jugadores": {
        "factorPartidos": round(f, 4),
        "maxPartidosTemporada": PJ_TEMPORADA_MOTOR,
        "puntosPorGol": round(K, 3),
        "rebajaGoles": REBAJA_GOLES,
        # Los goles del ascenso valen menos: la tabla de goleadores que fija K
        # cuenta solo los de Primera ("estamos sobrevalorando a los de ligas
        # chicas", el usuario, 30/11)
        "golesPorDivision": {"1.ª": 1.0, "2.ª": 0.5, "3.ª": 0.25},
        "basePorPartido": {g: round(v, 3) for g, v in base.items()},
        "asistencias": asist,
        "minutosTitular": {g: round(motor[g]["mpgTitular"], 2) for g in motor},
        "minutosPorPJFutbol": {g: futbol26[g]["minPorPJ"] for g in motor},
    },
    "motorPorPuesto": {g: {k: round(v, 3) for k, v in m.items()} for g, m in motor.items()},
}
json.dump(escala, open(DATOS / "conversion/escala.json", "w"), ensure_ascii=False, indent="\t")
open(DATOS / "conversion/escala.json", "a").write("\n")
print(f"Puntos por gol {K:.2f}; factor de partidos {f:.4f}; base {escala['jugadores']['basePorPartido']}")
print(f"Asistencias {asist}")
