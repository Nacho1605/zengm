# Análisis del OVR de los históricos (desde el 11/12/2026; el usuario: "me
# gustaría que les quitaras las jerarquías a todos los jugadores retirados y
# volvieras a hacer un análisis extensivo en profundidad de los OVR que merece
# cada uno de ellos"). Reemplaza a la jerarquía como "lo que los números no
# ven". Escribe data/argentina/historicos/analisis-ovr.json, que
# historicos-tanda.py suma a cada temporada antes del suavizado (después hay
# que rehacer las tandas). Uso:
#
#   python3 tools/argentina/analisis-ovr.py [INFORME.md]
#
# Tres partes (medidas en los OVR de 2026 que puso el usuario, D.json de la
# v3.3.4; la valla del club casi no los mueve, arqueros 0 puntos por desvío y
# defensores 0,5, y no se suma: ya la cubren los puntos del club):
# 1. Los pases de gol de 1931-1966 (historicos/pases-de-gol-1932-1966.json):
#    cada asistencia cada 90' por encima del promedio de su línea ese año vale
#    9,08 puntos en los atacantes (PG, SF, F) y 4,91 en los medios y laterales
#    (G, SG, GF), lo que vale en 2026; centrales y arqueros, nada. Ver PASE.
# 2. La lista mundial (premios/fuente/lista-mundial-1920-1994.json, la de Tom
#    Stevens que mandó el usuario el 06/12): los 23 mejores del mundo de cada
#    año. Es lo único de los datos del usuario que mide lo que los anuarios no
#    ven (en 2026, la misma diferencia la da la fama: Paredes +10,4, Montiel
#    +9,9 y Nicolás Barros Schelotto +10,5 encima de sus números).
#    Cada lista cubre media temporada nuestra hasta 1985 (la lista N, la
#    segunda mitad de la N-1 y la primera de la N) y una entera desde 1986.
#    Evidencia de la temporada: E = suma de (media 0,5 o entera 1) × (1 +
#    podio: 1.º 1, 2.º 0,75, 3.º 0,5). OVR que pide: 77 + 5 × E, menos 0,25
#    por cada uno de clubes argentinos en las listas de esa temporada (con 10
#    partidos o más) por encima de 4 (en 1939-1946 había entre 9 y 15: estar
#    en la lista era estar entre los 15 mejores de la liga, no entre los 3). Solo
#    sube, nunca baja: un jugador se mueve entero ("constante", como la
#    jerarquía: la mediana de lo que le falta en sus temporadas de la lista,
#    sin pasar su mejor temporada de lo que pide la lista) y, en las
#    temporadas de la lista que todavía quedan cortas, lo que falta (después
#    del suavizado de la tanda), sin que el mejor año pase lo que pide la
#    lista. Con una sola lista, el 65 %; con dos, el 80 %; con tres, el 95 %
#    (desde 1986 cada lista cubre una temporada entera y cuenta como dos),
#    siempre por 0,75 (los números conservan un cuarto). Cuentan todas sus
#    temporadas de la lista, aunque haya jugado pocos partidos (Borghi 1985:
#    la lista mide lo que era, no los partidos), pesadas por sus partidos.
#    Sin freno de los premios (como las leyendas): los de la lista.
# 3. La revisión de Claude jugador por jugador
#    (historicos/analisis-ovr-revision.json): puntos en todas sus temporadas
#    ("ajuste"), con el porqué; desde el 19/12/2026 también en temporadas
#    sueltas ("temporadas": {"1994": 5}) y "sinFreno" para un reconocimiento
#    de afuera (como la lista mundial). Ojo: el 19/12/2026 la herramienta
#    entera movía a otros 47 (nombres y décimos de la lista mundial, por las
#    tandas de después del 11/12): se sumaron solo las tres revisiones nuevas
#    a historicos/analisis-ovr.json (lo demás, como el 11/12). Desde el
#    19/12/2026 (3), "objetivo": {"1997": 72}, el OVR de la tanda al que
#    tiene que llegar esa temporada (la herramienta busca los puntos; solo
#    suben): los reconocimientos de afuera que mandó el usuario
#    (premios/fuente/reconocimientos-2026-12-19.txt); otra vez se sumaron
#    solo esas entradas.
# Lo que el usuario anote desde ahora como jerarquía (página de retirados) se
# suma encima, un punto = un punto.
import ast
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
H = DATOS / "historicos"

# El suavizado de las tandas, el mismo código (historicos-tanda.py)
_src = (RAIZ / "tools/argentina/historicos-tanda.py").read_text()
_mod = ast.parse(_src)
_g = {"np": np}
for _n in _mod.body:
    if isinstance(_n, ast.FunctionDef) and _n.name == "suavizar":
        exec(compile(ast.Module(body=[_n], type_ignores=[]), "historicos-tanda.py", "exec"), _g)
suavizar = _g["suavizar"]


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().upper()
    return re.sub(r"[^A-Z ]", " ", s).split()


BASE, POR_E, POR_DEMAS, LIBRES = 77.0, 5.0, 0.25, 4
PESO = 0.75  # cuánto de lo que pide la lista: los números conservan un cuarto
# Pases de gol (1931-1966): puntos de OVR por cada asistencia cada 90' de más
# que el promedio de su línea ese año, medidos en los OVR de 2026 del usuario
# (D.json de la v3.3.4: atacantes 9,08; medios y laterales 4,91; centrales y
# arqueros, nada). Los pases del anuario, por su cobertura de ese año y en la
# escala de goles de 2026; con pocos minutos se acercan al promedio
# (minutos / (minutos + 900))
PASE = {"PG": 9.08, "SF": 9.08, "F": 9.08, "G": 4.91, "SG": 4.91, "GF": 4.91}
ENCOGE = 900
PODIO = {1: 1.0, 2: 0.75, 3: 0.5}
MIN_PJ = 10  # para contar cuántos de clubes argentinos tiene cada temporada en sus listas


def confianza(n):
    return min(1.0, 0.5 + 0.15 * n)


jugadores = []
for N in range(1, 7):  # con la tanda 6 (El Gráfico) desde el 19/12/2026
    for x in json.loads((H / f"tanda-{N}.json").read_text())["jugadores"]:
        hom = x.get("homonimo")
        key = f'{x["anuario"]}#{hom}' if hom and hom > 1 else x["anuario"]
        clubes = defaultdict(set)
        for c in x["carrera"]:
            clubes[c["temporada"]].add(c["club"])
        ts = sorted(x["temporadas"], key=lambda t: t["temporada"])
        jugadores.append({"key": key, "x": x, "ts": ts, "clubes": clubes, "nombre": f'{x["nombre"]} {x["apellido"]}'.strip()})

# Lista mundial: cada nombre de un club argentino, con su jugador de las tandas
MUN = json.loads((DATOS / "premios/fuente/lista-mundial-1920-1994.json").read_text())["anios"]
CL = {"River Plate": "RIV", "Boca Juniors": "BOC", "Independiente": "IND", "Racing Club": "RAC", "San Lorenzo": "SLO", "Huracán": "HUR",
      "Estudiantes de La Plata": "EST", "Newell's Old Boys": "NOB", "Argentinos Juniors": "ARG", "Vélez Sarsfield": "VEL", "Rosario Central": "ROS"}
por_ap = defaultdict(list)
for j in jugadores:
    ap = norm(j["x"]["anuario"].partition(",")[0])
    por_ap[" ".join(ap)].append(j)
    if ap:
        por_ap[ap[0]].append(j)
listas = defaultdict(list)  # key -> [(lista, [temporadas], podio)]
sin_encontrar = []
for k, v in MUN.items():
    N = int(k)
    if not 1931 <= N <= 1990:
        continue
    for x in v["jugadores"]:
        if x["liga"] != "ARG":
            continue
        ap, pn = norm(x["apellido"]), norm(x["nombre"])
        if ap[:1] == ["DOMINGOS"]:
            ap, pn = ["DA", "GUIA"], ["DOMINGOS"]
        if ap[:2] == ["ARICO", "SUAREZ"]:
            ap = ["SUAREZ"]
        if ap == ["CORBATTA"]:
            pn = ["ORESTE"]
        segs = [N - 1, N] if N <= 1985 else [N]
        club = CL.get(x["club"])
        cand = por_ap.get(" ".join(ap), []) or por_ap.get(ap[0], [])
        c = {id(j): j for j in cand if (not pn or pn[0] in norm(j["x"]["anuario"].partition(",")[2]) or pn[0] in norm(j["nombre"]))
             and any(club in j["clubes"].get(s, ()) for s in segs)}
        if len(c) != 1:
            sin_encontrar.append(f"{N} {x['apellido']}, {x['nombre']} ({x['club']})")
            continue
        j = next(iter(c.values()))
        podio = next((i + 1 for i, pp in enumerate(v.get("podio", [])) if ap[0] in norm(pp) and (not pn or pn[0] in norm(pp))), None)
        listas[j["key"]].append((N, [s for s in segs if s in j["clubes"]], podio))

# Cuántos de clubes argentinos tiene cada temporada en sus listas (10 partidos o más)
pj_de = {(j["key"], t["temporada"]): t["pj"] for j in jugadores for t in j["ts"]}
en_temporada = defaultdict(set)
for key, ls in listas.items():
    for N, segs, _ in ls:
        for s in segs:
            if pj_de.get((key, s), 0) >= MIN_PJ:
                en_temporada[s].add(key)

# Pases de gol por temporada (1931-1966): goles por partido de cada año, cobertura y puesto
t26 = json.loads((DATOS / "tablas-2026.json").read_text())["anual"]
GPM26 = sum(r["gf"] for r in t26) / (sum(r["j"] for r in t26) / 2)
GPM = {}
for f in (DATOS / "partidos-historicos").glob("*.json"):
    d = json.loads(f.read_text())
    gs = [sum(x["goles"]) for x in d["partidos"] if x["tipo"] == "Liga" and x.get("campeonato") is not False and None not in x["goles"]]
    if gs:
        GPM[d["temporada"]] = sum(gs) / len(gs)
PASES = json.loads((H / "pases-de-gol-1932-1966.json").read_text())
COB = {int(k): v for k, v in PASES["cobertura"].items()}
pases_de = Counter()
for k, v in PASES["pases"].items():
    an, s_, _ = k.split("|")
    pases_de[(an, int(s_))] += v
PUESTOS = json.loads((H / "puestos-por-temporada.json").read_text())["jugadores"]


def puesto(j, s):
    pp = PUESTOS.get(f'{j["x"]["anuario"]}|{j["x"].get("nacimiento")}', {})
    return (pp.get("temporadas", {}).get(str(s)) or {}).get("pos") or pp.get("carrera") or j["x"]["pos"]


# Asistencias cada 90' en la escala de 2026, y el promedio de cada línea en cada año
tasa = {}
suma = defaultdict(lambda: [0.0, 0.0])
for j in jugadores:
    for t in j["ts"]:
        s = t["temporada"]
        if s > 1966 or s not in COB or not t["pj"]:
            continue
        pos = puesto(j, s)
        if pos not in PASE:
            continue
        n = pases_de.get((j["x"]["anuario"], s), 0)
        r = n / t["pj"] / (COB[s] / 100) * GPM26 / GPM.get(s, GPM26)
        tasa[(j["key"], s)] = (r, pos, t["pj"])
        if t["pj"] >= MIN_PJ:
            grupo = "MED" if PASE[pos] < 9 else "ATA"
            suma[(s, grupo)][0] += r * t["pj"]
            suma[(s, grupo)][1] += t["pj"]
PROM = {k: a / b for k, (a, b) in suma.items() if b}

REVISION = json.loads((H / "analisis-ovr-revision.json").read_text())["jugadores"] if (H / "analisis-ovr-revision.json").exists() else {}
salida = {}
informe = []
for j in jugadores:
    key, ts = j["key"], j["ts"]
    rev = REVISION.get(key, {})
    anios = [t["temporada"] for t in ts]
    pj = [t["pj"] for t in ts]
    pases = np.zeros(len(ts))
    for i, s in enumerate(anios):
        if (key, s) in tasa:
            r, pos, n = tasa[(key, s)]
            grupo = "MED" if PASE[pos] < 9 else "ATA"
            m = n * 90
            pases[i] = PASE[pos] * (r - PROM.get((s, grupo), r)) * m / (m + ENCOGE)
    if key not in listas and not rev and not np.any(np.abs(pases) >= 0.05):
        continue
    base = np.array([t["base"] for t in ts], float)
    L = ts[0].get("carrera", 0.0)

    def ovr(extra):
        return np.array(suavizar([(s, b + e, p) for s, b, e, p in zip(anios, base, extra, pj)])) + L

    numeros = ovr(np.zeros(len(ts)))
    sin = ovr(pases)
    constante, por_temp, detalle = 0.0, np.zeros(len(ts)), []
    if key in listas:
        E = Counter()
        for N, segs, podio in listas[key]:
            for s in segs:
                E[s] += (0.5 if N <= 1985 else 1.0) * (1 + PODIO.get(podio, 0))
        pide = {s: BASE + POR_E * e - POR_DEMAS * max(0, len(en_temporada[s]) - LIBRES) for s, e in E.items()}
        idx = {s: i for i, s in enumerate(anios)}
        validas = [s for s in pide if pj[idx[s]] >= 1]
        c = confianza(sum(1 if N <= 1985 else 2 for N, _, _ in listas[key])) * PESO
        if validas:
            falta = sorted((pide[s] - sin[idx[s]], E[s] * max(min(pj[idx[s]] / 30, 1), 0.01)) for s in validas)
            tot, acc, med = sum(w for _, w in falta), 0.0, falta[-1][0]
            for f, w in falta:
                acc += w
                if acc >= tot / 2:
                    med = f
                    break
            techo = max(pide[s] for s in validas) + 1 - max(sin)
            constante = max(0.0, min(c * med, techo))
            # Lo que todavía falta en las temporadas de la lista, después del suavizado
            for _ in range(6):
                actual = ovr(pases + constante + por_temp)
                cambio = False
                for s in validas:
                    i = idx[s]
                    gap = c * (pide[s] - sin[i]) - (actual[i] - sin[i])
                    if gap > 0.05 and por_temp[i] < 15:
                        por_temp[i] = min(15.0, por_temp[i] + gap)
                        cambio = True
                if not cambio:
                    break
            # Lo de cada temporada no sube el mejor año (por el suavizado, a
            # las vecinas) más allá de lo que pide la lista
            tope = max(max(sin) + constante, max(sin[idx[s]] + c * (pide[s] - sin[idx[s]]) for s in validas) + 1)
            if por_temp.any() and max(ovr(pases + constante + por_temp)) > tope:
                lo, hi = 0.0, 1.0
                for _ in range(20):
                    mid = (lo + hi) / 2
                    lo, hi = (mid, hi) if max(ovr(pases + constante + mid * por_temp)) <= tope else (lo, mid)
                por_temp = lo * por_temp
        detalle = [f"{N}" + (f" ({p}.º)" if p else "") for N, _, p in sorted(listas[key])]
    r = float(rev.get("ajuste", 0))
    # Puntos de la revisión en temporadas sueltas (desde el 19/12/2026: un
    # reconocimiento de un año, como el 3.º de Sudamérica de Gustavo López en
    # 1994), encima de lo de la lista mundial
    rev_t = np.array([float(rev.get("temporadas", {}).get(str(s), 0)) for s in anios])
    # Metas de OVR por temporada (desde el 19/12/2026 (3): los reconocimientos
    # de afuera que mandó el usuario, Equipo Ideal de América, votaciones al
    # mejor de Sudamérica, Olimpia y Konex): los puntos que hacen falta para
    # que la temporada llegue a la meta después del suavizado; solo suben
    obj = {int(s): float(v) for s, v in rev.get("objetivo", {}).items()}
    if obj:
        idx = {s: i for i, s in enumerate(anios)}
        malos = [s for s in obj if s not in idx]
        if malos:
            raise SystemExit(f"{key}: metas en temporadas que no jugó: {malos}")
        # (el suavizado sigue la tendencia de la carrera: subir un año también
        # sube el de al lado; por eso los puntos de una meta pueden volver a
        # bajar, sin pasar de 0, si la temporada ya se pasa)
        for _ in range(400):
            actual = ovr(pases + constante + r + por_temp + rev_t)
            cambio = False
            for s, meta in obj.items():
                i = idx[s]
                gap = meta - actual[i]
                if (gap > 0.05 and rev_t[i] < 40) or (gap < -0.3 and rev_t[i] > 0):
                    rev_t[i] = min(40.0, max(0.0, rev_t[i] + 0.7 * gap))
                    cambio = True
            if not cambio:
                break
    por_temp = por_temp + rev_t
    final = ovr(pases + constante + r + por_temp)
    entrada = {"nombre": j["nombre"], "nacimiento": j["x"].get("nacimiento")}
    if np.any(np.abs(pases) >= 0.05):
        entrada["pases"] = {str(s): round(float(v), 1) for s, v in zip(anios, pases) if abs(v) >= 0.05}
    if key in listas:
        entrada["listas"] = detalle
        entrada["constante"] = round(constante, 1)
        entrada["temporadas"] = {str(s): round(float(v), 1) for s, v in zip(anios, por_temp) if abs(v) >= 0.05}
        entrada["sinFreno"] = True
    if rev_t.any() and key not in listas:
        entrada["temporadas"] = {str(s): round(float(v), 1) for s, v in zip(anios, por_temp) if abs(v) >= 0.05}
    # Un reconocimiento de afuera (como la lista mundial) no tiene frenos de
    # los premios: "sinFreno" en la revisión (desde el 19/12/2026)
    if rev.get("sinFreno"):
        entrada["sinFreno"] = True
    if r or rev_t.any():
        entrada["revision"] = r
        entrada["por"] = rev.get("por", "")
    salida[key] = entrada
    informe.append((float(max(final)), j["nombre"], j["x"].get("nacimiento"), float(max(numeros)), float(max(sin)), constante, float(por_temp.max()), r, detalle))

faltan = sorted(set(REVISION) - set(salida))
if faltan:
    raise SystemExit(f"La revisión nombra jugadores que no están en las tandas: {faltan}")
(H / "analisis-ovr.json").write_text(json.dumps({
    "_nota": "Análisis del OVR de los históricos (desde el 11/12/2026, en lugar de las jerarquías; lo escribe tools/argentina/analisis-ovr.py y lo suma historicos-tanda.py a cada temporada, antes del suavizado). 'pases': lo que valen sus pases de gol de esa temporada (1931-1966) con la medida de los OVR de 2026; 'constante': lo que pide la lista mundial (los 23 mejores del mundo de cada año), igual en todas sus temporadas; 'temporadas': lo que todavía faltaba en sus años de la lista; 'revision': la revisión de Claude jugador por jugador (historicos/analisis-ovr-revision.json, con el porqué); 'sinFreno': los de la lista mundial no tienen frenos de los premios (como las leyendas). Lo que el usuario anote como jerarquía se suma encima.",
    "jugadores": salida,
}, ensure_ascii=False, indent=1) + "\n")
informe.sort(reverse=True)
print(f"{len(salida)} jugadores con análisis ({sum(1 for v in salida.values() if 'pases' in v)} con pases de gol, {sum(1 for v in salida.values() if 'listas' in v)} de la lista mundial, {len(REVISION)} con revisión); sin encontrar en la lista: {sin_encontrar}")
for o, n, nac, s0, s1, k, x, r, d in informe:
    if d or r or abs(s1 - s0) >= 2 or o >= 76:
        print(f"{n} ({nac}): pico {s0:.0f} → con pases {s1:.0f} → {o:.0f} (lista: constante {k:+.1f}, temporadas hasta {x:+.1f}; revisión {r:+g}) {', '.join(d)}")
