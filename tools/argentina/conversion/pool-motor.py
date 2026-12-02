# Base del motor para la carrera completa de los retirados (fase 3; desde la
# v3.0). Uso:
#
#   python3 -I tools/argentina/conversion/pool-motor.py COLUMNAS.json
#
# COLUMNAS.json sale de tools/argentina/fase3/columnas-motor.py (las ligas
# simuladas por el usuario; las ligas no se guardan en el repositorio). Escribe:
# - data/argentina/conversion/motor-temporadas.json.gz: las temporadas de
#   jugador del motor (10 partidos o más, un club), con puesto, edad, OVR,
#   ratings y todas las columnas que guarda el juego, sin los récords de un
#   partido (el usuario, 02/12: sin Game Highs). La lee carrera.ts.
# - data/argentina/conversion/carrera.json: las asistencias por partido del
#   fútbol de 2026 por puesto (planteles: 10 partidos y 600' o más), para
#   pasarlas al motor por ranking.
import gzip
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
DATOS = RAIZ / "data/argentina"
sys.path.insert(0, str(RAIZ / "tools/argentina"))

D = json.load(open(sys.argv[1]))
C = D["columnas"]
RAT = ["hgt", "stre", "spd", "jmp", "endu", "ins", "dnk", "ft", "fg", "tp", "oiq", "diq", "drb", "pss", "reb"]
CUENTAS = ["gp", "gs", "min", "fg", "fga", "fgAtRim", "fgaAtRim", "fgLowPost", "fgaLowPost", "fgMidRange", "fgaMidRange",
           "tp", "tpa", "ft", "fta", "pm", "orb", "drb", "ast", "tov", "stl", "blk", "ba", "pf", "pts", "dd", "td", "qd", "fxf"]
AVANZADAS = ["per", "ewa", "astp", "blkp", "drbp", "orbp", "stlp", "trbp", "usgp", "drtg", "ortg", "pm100", "onOff100",
             "dws", "ows", "obpm", "dbpm", "vorp"]
cols = ["pos", "edad", "ovr"] + ["r_" + k for k in RAT] + CUENTAS + AVANZADAS
falta = [c for c in cols if c not in C]
assert not falta, falta
idx = {c: C.index(c) for c in cols}
filas = []
for f in D["filas"]:
    fila = []
    for c in cols:
        v = f[idx[c]]
        fila.append(round(v, 3) if isinstance(v, float) else v)
    filas.append(fila)
ligas = sorted({f[C.index("liga")] for f in D["filas"]})
salida = {
    "_nota": "Temporadas de jugador del motor (temporada regular desde 2026, 10 partidos o más, un club) de las ligas simuladas por el usuario con la v2.34.12. La escribe tools/argentina/conversion/pool-motor.py y la lee carrera.ts (carrera completa de los retirados, desde la v3.0). Los ratings van con prefijo r_.",
    "ligas": ligas,
    "columnas": cols,
    "filas": filas,
}
with gzip.GzipFile(DATOS / "conversion/motor-temporadas.json.gz", "wb", mtime=0) as g:
    g.write(json.dumps(salida, separators=(",", ":")).encode())

# Asistencias por partido del fútbol de 2026, por puesto
POS = {"Portero": "C", "Lateral izquierdo": "GF", "Lateral derecho": "GF", "Pivote": "G", "Mediocentro": "SG",
       "Interior derecho": "SG", "Interior izquierdo": "SG", "Mediocentro ofensivo": "PG", "Mediapunta": "PG",
       "Extremo izquierdo": "SF", "Extremo derecho": "SF", "Delantero centro": "F", "Segundo delantero": "F"}
por = {}
for f in sorted((DATOS / "planteles").glob("*.json")):
    for j in json.load(open(f))["jugadores"]:
        if j.get("asist") is None or (j.get("pj") or 0) < 10 or (j.get("min") or 0) < 600:
            continue
        p = j["pos"]
        g = ("FC" if j.get("pie") == "Derecho" else "PF") if p in ("Defensa central", "Líbero") else POS.get(p)
        if g is None:
            raise SystemExit(f"Puesto sin código: {p}")
        por.setdefault(g, []).append(round(j["asist"] / j["pj"], 4))
carrera = {
    "_nota": "Datos para la carrera completa de los retirados (desde la v3.0; tools/argentina/conversion/carrera.ts). asistenciasFutbol: asistencias por partido de los jugadores de los planteles de 2026 con 10 partidos y 600' o más, por puesto, ordenadas; se pasan al motor por ranking (la misma proporción de jugadores por debajo), así la mejor temporada del fútbol queda cerca del récord del motor y no lo pasa.",
    "asistenciasFutbol": {g: sorted(v) for g, v in sorted(por.items())},
}
json.dump(carrera, open(DATOS / "conversion/carrera.json", "w"), ensure_ascii=False, indent="\t")
open(DATOS / "conversion/carrera.json", "a").write("\n")
print(f"{len(filas)} temporadas del motor ({', '.join(ligas)}); asistencias del fútbol: " + ", ".join(f"{g} {len(v)}" for g, v in sorted(por.items())))
