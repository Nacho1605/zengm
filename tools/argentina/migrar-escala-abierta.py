# Pasa los OVR de los planteles y de la lista de libres a la escala abierta
# (v2.34.0; aceptada por el usuario el 01/12/2026). Se corrió una sola vez;
# queda para dejar constancia de cómo se hizo. Uso:
#
#   python3 tools/argentina/revision-datos.py ARCHIVO_v2.33.0.json D.json
#   python3 tools/argentina/migrar-escala-abierta.py D.json
#
# - La curva: la de tools/argentina/escala-abierta.ts (de 50 a 80, ×7/6
#   anclada en 82; de 20 a 50, −3).
# - Los valores que fijó el usuario encima de la curva: Paredes 81, Di María
#   79, Montiel 76, Arce 71, Retegui 75 y Varela 73. Los cinco de 71 (Campaz,
#   Zelarayán, Merentiel, Beltrán, Villa) quedan en 71, con Arce.
# - Los que caen en x,5 (65, 59 y 53 → 64,5, 57,5 y 50,5): la mitad que el
#   modelo general ve mejor dentro del escalón va arriba; los que fijó el
#   usuario, arriba siempre (el modelo no ve lo que pesó él).
# - No cambian: los prospectos (juveniles de reserva) ni los retirados.
# - Planteles: solo cambia la línea del "ovr" de cada jugador (y se agrega
#   "ovrSueldo" donde el OVR de antes no se recupera deshaciendo la curva: los
#   sueldos iniciales se calculan con el OVR de antes).

import json
import math
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
norm = lambda s: unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower().strip()


def curva(viejo, mitad="abajo"):
    if viejo < 50:
        return viejo - 3
    n = 6 * 47 + 7 * (viejo - 50)
    entero, resto = divmod(n, 6)
    if resto * 2 == 6:
        return entero + 1 if mitad == "arriba" else entero
    return entero + 1 if resto * 2 > 6 else entero


def inversa(nuevo):
    return math.floor(50 + (nuevo - 47) * 6 / 7 + 0.5) if nuevo >= 47 else nuevo + 3


USUARIO = {
    ("BOC", "leandro paredes"): 81,
    ("ROS", "angel di maria"): 79,
    ("RIV", "gonzalo montiel"): 76,
    ("INR", "alex arce"): 71,
    ("libre", "mateo retegui"): 75,
    ("libre", "alan varela"): 73,
}
PARTIDOS = {65, 59, 53}

# Modelo general (el de las revisiones, con valor de mercado) para ordenar a
# los de cada escalón partido
D = json.load(open(sys.argv[1]))


def feats(x):
    k = 2 if x["medio"] else 1
    m = x["min"] * k
    ms = min(m / 3600, 1.3)
    st = max(x["pj"] - x["entro"], 0) * k / 40
    ga90 = (x["goles"] + x["asist"]) / max(x["min"], 270) * 90
    sofa = (x["sofa"] - 6.9) if x["sofa"] else 0
    e = x["edad"] - 27
    g = x["g"]
    f = [1, math.log10(max(x["valor"], 10000)), ms, ms**0.5, st, sofa, 1 if x["sofa"] else 0, x["ppg"], x["copa"], e, e * e / 10, 1 if x["capitan"] else 0, 1 if x["edad"] <= 20 else 0]
    if g != "ARQ":
        f += [1 if g == kk else 0 for kk in ("LAT", "MED", "OFE", "DEL")]
        f += [ga90 if g in ("OFE", "DEL") else 0, ga90 if g == "MED" else 0, ga90 if g in ("CEN", "LAT") else 0]
    return f


for grupo in ("ARQ", "CAMPO"):
    xs = [d for d in D if (d["g"] == "ARQ") == (grupo == "ARQ")]
    A = np.array([feats(d) for d in xs], float)
    y = np.array([d["ovr"] for d in xs], float)
    lam = np.eye(A.shape[1])
    lam[0, 0] = 0
    b = np.linalg.solve(A.T @ A + lam, A.T @ y)
    for d, e in zip(xs, A @ b):
        d["esp"] = float(e)
porClave = {(d["eq"], norm(d["nombre"])): d for d in D}

# Los libres de la lista (revisados) también entran en el reparto, con su
# valor dentro del escalón (no tienen modelo: en el medio)
L = json.load(open(DATOS / "libres-2026.json"))
candidatos = {v: [] for v in PARTIDOS}
for d in D:
    if d["ovr"] in PARTIDOS:
        candidatos[d["ovr"]].append(((d["esp"] - d["ovr"]), d.get("fijo", False), (d["eq"], norm(d["nombre"]))))
for e in L["jugadores"]:
    if not e.get("fuera") and not e.get("retirado") and e["ovr"] in PARTIDOS:
        candidatos[e["ovr"]].append((0.0, False, ("libre", norm(f'{e["nombre"]} {e["apellido"]}'.strip()))))
arriba = set()
for v, cs in candidatos.items():
    cs.sort(key=lambda c: -c[0])
    mitad = (len(cs) + 1) // 2
    for i, (res, fijo, clave) in enumerate(cs):
        if i < mitad or fijo:
            arriba.add(clave)
    n_arriba = sum(1 for c in cs if c[2] in arriba)
    print(f"Escalón {v}: {len(cs)} jugadores, {n_arriba} van a {curva(v, 'arriba')} y {len(cs) - n_arriba} a {curva(v)}")


def nuevo(clave, viejo):
    if clave in USUARIO:
        return USUARIO[clave]
    return curva(viejo, "arriba" if clave in arriba else "abajo")


# Planteles: solo la línea del "ovr"
cambios = 0
sueldos = []
for f in sorted((DATOS / "planteles").glob("*.json")):
    texto = f.read_text()
    plantel = json.loads(texto)
    eq = plantel["equipo"]
    js = plantel["jugadores"]
    ocurrencias = list(re.finditer(r'^(\s*)"ovr": (\d+)(,?)$', texto, flags=re.M))
    assert len(ocurrencias) == len(js), (f.name, len(ocurrencias), len(js))
    partes = []
    ultimo = 0
    for j, m in zip(js, ocurrencias):
        viejo = int(m.group(2))
        assert viejo == j["ovr"], (f.name, j["apellido"])
        if j.get("prospecto"):
            continue  # los juveniles de reserva no pasan por la curva
        clave = (eq, norm(f'{j["nombre"]} {j["apellido"]}'.strip()))
        n = nuevo(clave, viejo)
        linea = f'{m.group(1)}"ovr": {n}{m.group(3)}'
        if inversa(n) != viejo:
            assert m.group(3) == ",", (f.name, j["apellido"])
            linea += f'\n{m.group(1)}"ovrSueldo": {viejo},'
            sueldos.append(f'{j["nombre"]} {j["apellido"]} ({eq}): {viejo} → {n}')
        partes.append(texto[ultimo : m.start()])
        partes.append(linea)
        ultimo = m.end()
        cambios += n != viejo
    partes.append(texto[ultimo:])
    f.write_text("".join(partes))
print(f"Planteles: {cambios} OVR cambiados; con 'ovrSueldo': {'; '.join(sueldos)}")

# Lista de libres
cambiosL = 0
for e in L["jugadores"]:
    if e.get("fuera") or e.get("retirado"):
        continue  # los retirados no pasan por la curva
    clave = ("libre", norm(f'{e["nombre"]} {e["apellido"]}'.strip()))
    n = nuevo(clave, e["ovr"])
    e["ovrEscalaAnterior"] = e["ovr"]
    cambiosL += n != e["ovr"]
    e["ovr"] = n
L["_nota"] += " Desde la v2.34.0, en la escala abierta ('ovrEscalaAnterior': el OVR de antes; los retirados no cambian)."
(DATOS / "libres-2026.json").write_text(json.dumps(L, ensure_ascii=False, indent="\t") + "\n")
print(f"Libres de la lista: {cambiosL} OVR cambiados")
