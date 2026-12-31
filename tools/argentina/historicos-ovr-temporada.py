# Propuesta: OVR de los históricos temporada por temporada, "acorde a su año"
# (fase 3; pedido del usuario del 02/12/2026). Solo lee; escribe un informe
# con cuadros. Uso:
#
#   python3 tools/argentina/revision-datos.py ARCHIVO.json D.json
#   python3 tools/argentina/historicos-ovr-temporada.py D.json JUGADORES_1932_1966.xlsx SALIDA.md \
#       [--anuarios ANUARIOS_1967_1989.xlsx] [--temporadas 1937,1938,1945] [--jugadores "APELLIDO, Nombre;..."]
#       [--formaciones GOLES_FORMACIONES_1967_1989.xlsx] [--1931 ANUARIO_1931.xlsx] [--1990 ANUARIOS_EL_GRAFICO_1989_1997.xlsx]
#
# Con --anuarios y --formaciones (desde el 04/12/2026), también los de campo
# de 1967-1989, con el puesto de cada temporada por el Orden de las
# formaciones (parte 3 de los anuarios) y sin la edad (ver más abajo).
#
# El usuario (02/12): los grandes deben pasar el 81 ("no es serio que grandes
# del fútbol mundial, como Maradona, Moreno o Erico, queden por debajo de
# Mateo Retegui"), pero "el análisis de OVR debe ser por temporada y acorde a
# su año": los 20 goles en 30 partidos de Erico en 1945 son muy buenos, pero
# ese año descollaban Pontoni, Moreno, Labruna, Pedernera, Martino, Salomón,
# Sosa o Pescia.
#
# Método (propuesta, fase3/historicos-ovr-propuesta-2026-12-02.md):
# 1. Valor de la temporada: el modelo de historicos-progresion.py (minutos,
#    titularidades, goles por 90' en la escala de 2026, fuerza del club,
#    campeón, edad, puesto), ajustado sobre los 870 de 2026.
# 2. Acorde a su año: en cada temporada, cada jugador se compara con los de su
#    línea que jugaron 15 partidos o más ese año: arqueros, defensores (los
#    dos backs), medios (los tres medios) y atacantes (insiders, punteros y
#    centrodelantero, juntos: todos viven del gol). Cuántos desvíos está por
#    encima o por debajo del promedio de su línea ese año (z).
# 3. A la escala de hoy: el mismo z en los de 2026 de esa línea con 15
#    partidos o más (promedio + z × desvío de sus OVR). Sin tope: el que se
#    despegó como nadie de su año pasa el 81 solo.
# 4. Jerarquía: lo que los números no ven, en puntos que se suman a cada
#    temporada (data/argentina/historicos/jerarquia.json; propuesta de Claude,
#    a corregir por el usuario). Como en 2026: Paredes y Montiel tienen unos
#    10 puntos más que sus números.
# 1932-1966 solamente: en 1967-1989 falta el puesto de la mayoría (parte 3);
# con --anuarios, un cuadro aparte de los goleadores (para Maradona).
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import openpyxl
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anuario_unir import filas as unir_filas  # noqa: E402 (los 11 brasileños, 10/12/2026)

# Los que se juntan (historicos/unir.json, desde el 10/12/2026): la vara de
# cada año sale de la planilla tal cual, como con CORRECCIONES_JA: juntar a dos
# no mueve a nadie más. Una pasada sin juntar da las listas de cada año (VARA)
if globals().get("_SIN_UNIR"):
    unir_filas = lambda it: it  # noqa: E731
    VARA = None
else:
    import runpy

    _sin_unir = runpy.run_path(__file__, init_globals={"_SIN_UNIR": True})
    VARA = {k: _sin_unir.get(k) for k in ("valores", "por_anio", "val67")}

# Homónimos que jugaron a la vez en dos clubes (desde el 10/12/2026; el usuario:
# "Separa a los 12 casos entre 1933 y 1956"; el corte, en SEPARAR de
# historicos-tanda.py): las filas de los clubes del segundo se leen con otro
# nombre ("ANUARIO#N", N = su número de homónimo en la tanda), así cada uno
# tiene su temporada (partidos, goles y lugar en las formaciones) y no la suma
# de los dos. Como con unir.json, la vara de cada año sale de la planilla tal
# cual (la pasada _SIN_UNIR no separa): no se mueve nadie más
SEPARAR_CALCULO = {
    "PEREZ, José": ({"Lanús", "Talleres (R.E.)-Lanús"}, 3),
    "GARCIA, José": ({"Lanús", "Tigre"}, 2),
    "GONZALEZ, José María": ({"Platense"}, 2),
    "OTERO, Héctor Raúl": ({"Chacarita Juniors", "Argentinos Juniors"}, 2),
    "GARCIA, Enrique": ({"Tigre"}, 2),
    # (desde la lista de los MID, 10/12/2026: también en 1967-1989, en la
    # hoja Jugadores de la parte 2 y en las formaciones de la parte 3)
    "LOPEZ, Juan José": ({"Banfield", "San Lorenzo (MdP)"}, 2),
    # (desde la lista de retirados del 16/12/2026, notas del usuario: Vidal y
    # Domínguez jugaron a la vez que su homónimo; García no, pero así cada uno
    # tiene su carrera y su suavizado, sin los años del otro)
    "VIDAL, Carlos Alberto": ({"Rosario Central", "Atlético Tucumán", "Gimnasia y Esg. (LP)", "Instituto (Córdoba)", "Argentinos Juniors"}, 2),
    # 24/12/2026: el Luis Villa de LAN, TRE y RAC 1931-1938, aparte del de EST
    "VILLA, Luis": ({"Lanús", "Talleres (R.E.)-Lanús", "Racing Club"}, 2),
    "DOMINGUEZ, Rodolfo": ({"Atlanta", "San Martín (Mendoza)", "Central Norte (Salta)"}, 2),
    "GARCIA, Carlos Alberto": ({"Gimnasia y Esg. (Jujuy)", "Altos Hornos Zapla", "Central Norte (Salta)", "Gimnasia y Tiro (Salta)"}, 2),
}
# Homónimos que el hueco de 10 años no separa (desde el 10/12/2026): desde ese
# año, las filas del nombre son del segundo ("ANUARIO#N"; el corte, en CORTES
# de historicos-tanda.py). Vicente de la Mata II: la planilla de 1932-1966 lo
# escribe "DE LA MATA, Vicente (h)" (unir.json lo junta con el de 1967-1970) y
# el padre jugó hasta 1952; así su debut (la edad) y su lugar en las
# formaciones son los suyos, no los del padre
SEPARAR_CALCULO_DESDE = {
    "DE LA MATA, Vicente": (1961, 2),
}
ORIGINAL = {f"{n}#{k}": n for n, (_, k) in {**SEPARAR_CALCULO, **SEPARAR_CALCULO_DESDE}.items()}


def separar_calc(r, i_club, i_nombre):
    if globals().get("_SIN_UNIR") or not r:
        return r
    if r[i_nombre] in SEPARAR_CALCULO_DESDE:
        desde, k = SEPARAR_CALCULO_DESDE[r[i_nombre]]
        if isinstance(r[0], int) and r[0] >= desde:
            return tuple(f"{x}#{k}" if i == i_nombre else x for i, x in enumerate(r))
        return r
    if r[i_nombre] not in SEPARAR_CALCULO:
        return r
    clubes, k = SEPARAR_CALCULO[r[i_nombre]]
    if r[i_club] not in clubes:
        return r
    return tuple(f"{x}#{k}" if i == i_nombre else x for i, x in enumerate(r))

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
D = json.load(open(sys.argv[1]))
SALIDA = sys.argv[3]
ARGS = sys.argv[4:]
opcion = lambda k: ARGS[ARGS.index(k) + 1] if k in ARGS else None
TEMPORADAS = [int(x) for x in opcion("--temporadas").split(",")] if opcion("--temporadas") else []
JUGADORES = opcion("--jugadores").split(";") if opcion("--jugadores") else []
G = {"C": "ARQ", "FC": "CEN", "PF": "CEN", "GF": "LAT", "G": "MED", "SG": "MED", "PG": "OFE", "SF": "OFE", "F": "DEL"}
LINEA = {"ARQ": "arqueros", "DEF": "defensores", "MED": "medios", "ATA": "atacantes"}
GRUPO = {"ARQ": "ARQ", "CEN": "DEF", "LAT": "MED", "MED": "MED", "OFE": "ATA", "DEL": "ATA"}
PUESTO = {1: "C", 2: "FC", 3: "PF", 4: "GF", 5: "G", 6: "GF", 7: "SF", 8: "PG", 9: "F", 10: "PG", 11: "SF"}
REGULAR = 15


def feats(x):
    m = x["min"] * (2 if x["medio"] else 1)
    ms = min(m / 3600, 1.3)
    st = max(x["pj"] - x["entro"], 0) * (2 if x["medio"] else 1) / 40
    g90 = x["goles"] / max(x["min"], 270) * 90
    e = x["edad"] - 27
    g = x["g"]
    f = [1, ms, ms**0.5, st, x["ppg"], x["copa"], e, e * e / 10, 1 if x["edad"] <= 20 else 0]
    if g != "ARQ":
        f += [1 if g == kk else 0 for kk in ("LAT", "MED", "OFE", "DEL")]
        f += [g90 if g in ("OFE", "DEL") else 0, g90 if g == "MED" else 0, g90 if g in ("CEN", "LAT") else 0]
    return f


B = {}
for grupo in ("ARQ", "CAMPO"):
    xs = [d for d in D if (d["g"] == "ARQ") == (grupo == "ARQ")]
    A = np.array([feats(d) for d in xs], float)
    y = np.array([d["ovr"] for d in xs], float)
    lam = np.eye(A.shape[1])
    lam[0, 0] = 0
    B[grupo] = np.linalg.solve(A.T @ A + lam, A.T @ y)
modelo = lambda x: float(np.array(feats(x)) @ B["ARQ" if x["g"] == "ARQ" else "CAMPO"])
# 2026 por línea (15 partidos o más): promedio y desvío de los OVR
REF = {}
for gr in LINEA:
    o = np.array([d["ovr"] for d in D if GRUPO[d["g"]] == gr and d["pj"] >= REGULAR], float)
    REF[gr] = (o.mean(), o.std(), o.max(), len(o))
# Cuánto les da 2026 a los de arriba por encima de sus números (la jerarquía de hoy)
HOY = []
for d in sorted(D, key=lambda d: -d["ovr"])[:8]:
    gr = GRUPO[d["g"]]
    xs = [x for x in D if GRUPO[x["g"]] == gr and x["pj"] >= REGULAR]
    v = np.array([modelo(x) for x in xs])
    z = (modelo(d) - v.mean()) / v.std()
    HOY.append((d["nombre"], d["ovr"], LINEA[gr], z, REF[gr][0] + z * REF[gr][1]))

t26 = json.load(open(DATOS / "tablas-2026.json"))["anual"]
gpm26 = sum(r["gf"] for r in t26) / (sum(r["j"] for r in t26) / 2)
gpm, ppg = {}, {}
for f in (DATOS / "partidos-historicos").glob("*.json"):
    d = json.load(open(f))
    gs = [sum(p["goles"]) for p in d["partidos"] if p["tipo"] == "Liga" and p.get("campeonato") is not False and None not in p["goles"]]
    if gs:
        gpm[d["temporada"]] = sum(gs) / len(gs)
for f in (DATOS / "tablas-historicas").glob("[0-9]*.json"):
    t = json.load(open(f))
    acc = defaultdict(lambda: [0, 0, 0])
    for tor in t.get("torneos", [t]):
        for r in tor["filas"]:
            a = acc[r["club"]]
            a[0] += r["general"]["g"]
            a[1] += r["general"]["e"]
            a[2] += r["general"]["pj"]
    for club, (g, e, pj) in acc.items():
        ppg[(t["temporada"], club)] = (3 * g + e) / pj
CLUBES = json.load(open(DATOS / "clubes-anuarios.json"))["clubes"]
camp = {x["temporada"]: x for x in json.load(open(DATOS / "campeones.json"))["temporadas"]}
leyendas = {e["nombreAnuario"]: e for e in json.load(open(DATOS / "leyendas.json"))["jugadores"] if e.get("nombreAnuario")}
LEY_PID = json.load(open(DATOS / "leyendas.json"))["jugadores"]
JER = json.load(open(DATOS / "historicos/jerarquia.json"))["jugadores"]

wb = openpyxl.load_workbook(sys.argv[2], read_only=True, data_only=True)
JUG = [separar_calc(r, 2, 3) for r in list(unir_filas(wb["Jugadores"].iter_rows(values_only=True)))[1:] if r and r[0] is not None]
lugares = defaultdict(Counter)
lugares31 = {}  # --1931: el lugar en las formaciones de 1931
orden = defaultdict(list)
for r in list(unir_filas(wb["Formaciones"].iter_rows(values_only=True)))[1:]:
    r = separar_calc(r, 5, 6)
    if r and r[0] is not None and r[7] == "Titular":
        orden[(r[0], r[1], r[2], r[3], r[4], r[5])].append(r[6])
for v in orden.values():
    if len(v) == 11:
        for i, j in enumerate(v):
            lugares[j][i + 1] += 1
debut = {}
for r in JUG:
    debut[r[3]] = min(debut.get(r[3], 9999), r[0])
# --1931 (07/12/2026): el anuario de 1931, la primera temporada de la liga
# (el usuario: "Este es, oficialmente, el COMIENZO de la historia de la liga"),
# con las mismas hojas que la planilla de 1932-1966. Sus filas se suman a las
# de los jugadores; los que ya estaban conservan su puesto de carrera (el
# lugar en las formaciones de 1932-1966) y su debut para el nacimiento
# estimado (así no cambian sus claves ni sus otras temporadas); los que solo
# jugaron en 1931 toman los de 1931.
if opcion("--1931"):
    w31 = openpyxl.load_workbook(opcion("--1931"), read_only=True, data_only=True)
    J31 = [separar_calc(r, 2, 3) for r in list(unir_filas(w31["Jugadores"].iter_rows(values_only=True)))[1:] if r and r[0] is not None]
    if {r[0] for r in J31} != {1931}:
        raise SystemExit("--1931: la hoja Jugadores trae otros años")
    JUG += J31
    orden31 = defaultdict(list)
    for r in list(unir_filas(w31["Formaciones"].iter_rows(values_only=True)))[1:]:
        r = separar_calc(r, 5, 6)
        if r and r[0] is not None and r[7] == "Titular":
            orden31[(r[0], r[1], r[2], r[3], r[4], r[5])].append((r[13], r[6]))
    for v in orden31.values():
        if len(v) == 11:
            for i, (_, j) in enumerate(sorted(v)):
                lugares31.setdefault(j, Counter())[i + 1] += 1
    for j, c in lugares31.items():
        if j not in lugares:
            lugares[j] = c
    for r in J31:
        debut.setdefault(r[3], 1931)

# Temporadas de cada jugador
tem = defaultdict(lambda: {"pj": 0, "tit": 0, "entro": 0, "goles": 0, "clubes": Counter()})
for r in JUG:
    t = tem[(r[0], r[3])]
    t["pj"] += r[6] or 0
    t["tit"] += r[7] or 0
    t["entro"] += r[8] or 0
    t["goles"] += r[9] or 0
    t["clubes"][r[2]] += r[6] or 0
valores = defaultdict(list)  # (temporada, línea) -> [(valor, nombre, pj)]
detalle = {}
for (s, nombre), t in tem.items():
    # 1931 y después de un hueco de 10 años o más: otro jugador con el mismo
    # nombre (la tanda 5), con su lugar y su debut de 1931
    otro31 = s == 1931 and debut[nombre] - 1931 >= 10
    lug = lugares31.get(nombre) if otro31 else lugares.get(nombre)
    if not lug:
        continue
    pos = PUESTO[lug.most_common(1)[0][0]]
    g = G[pos]
    ley = leyendas.get(nombre)
    nac = ley["nacimiento"] if ley else (1931 if otro31 else debut[nombre]) - 20
    club = t["clubes"].most_common(1)[0][0]
    tit = min(t["tit"], 34)
    entro = min(t["entro"], max(34 - tit, 0))
    factor = (tit + entro) / max(t["pj"], 1)
    goles = t["goles"] * factor * gpm26 / gpm.get(s, gpm26)
    c = camp.get(s, {})
    copa = 0.8 if c.get("campeon") == CLUBES.get(club) else 0.2 if CLUBES.get(club) in c.get("subcampeon", []) else 0.0
    x = dict(g=g, edad=s - nac, pj=tit + entro, min=tit * 90 + entro * 25, entro=entro, goles=goles, medio=False, ppg=ppg.get((s, club), 1.38), copa=copa)
    v = modelo(x)
    gr = GRUPO[g]
    valores[(s, gr)].append((v, nombre, t["pj"]))
    detalle[(s, nombre)] = dict(pos=pos, gr=gr, club=club, pj=t["pj"], goles=t["goles"], v=v, campeon=copa == 0.8)

for (s, gr), xs in valores.items():
    reg = sorted((v for v, _, pj in (VARA["valores"].get((s, gr), xs) if VARA else xs) if pj >= REGULAR), reverse=True)
    if len(reg) < 3:
        continue
    mu, sd = np.mean(reg), np.std(reg) or 1
    m26, s26, _, _ = REF[gr]
    for v, nombre, pj in xs:
        d = detalle[(s, nombre)]
        d["z"] = (v - mu) / sd
        d["base"] = m26 + d["z"] * s26
        d["lugar"] = sum(1 for x in reg if x > v) + 1 if pj >= REGULAR else None
        d["de"] = len(reg)
        d["jer"] = JER.get(nombre, {}).get("jerarquia", 0)
        d["prop"] = d["base"] + d["jer"]

nombre_corto = lambda n: " ".join(reversed(n.split(", "))).title() if ", " in n else n.title()
L = []
L.append("# OVR de los históricos por temporada: cuadros de la propuesta")
L.append("")
L.append("Lo arma `tools/argentina/historicos-ovr-temporada.py` con la planilla de")
L.append("jugadores 1932-1966 del proyecto Anuarios y los 870 de 2026 (v3.2.1). La")
L.append("explicación está en `historicos-ovr-propuesta-2026-12-02.md`.")
L.append("")
L.append("- **Base:** la temporada contra los de su línea ese año (15 partidos o")
L.append("  más), llevada a la escala de hoy.")
L.append("- **Jer.:** jerarquía, lo que los números no ven (`historicos/jerarquia.json`,")
L.append("  propuesta de Claude).")
L.append("- **Propuesta:** base + jerarquía.")
L.append("- **Lugar:** puesto entre los de su línea que jugaron 15 partidos o más ese año.")
L.append("")
L.append("## La escala de hoy (2026, 15 partidos o más)")
L.append("")
L.append("| Línea | Jugadores | Promedio | Desvío | El mejor |")
L.append("|---|---|---|---|---|")
for gr, (m, sd, mx, n) in REF.items():
    L.append(f"| {LINEA[gr]} | {n} | {m:.1f} | {sd:.1f} | {mx:.0f} |")
L.append("")
L.append("Los ocho de mayor OVR de 2026, con lo que les daría el mismo cálculo (lo")
L.append("que les sobra es su jerarquía):")
L.append("")
L.append("| Jugador | OVR | Línea | Por sus números | Jerarquía |")
L.append("|---|---|---|---|---|")
for n, o, li, z, b in HOY:
    L.append(f"| {n} | {o} | {li} | {b:.0f} | {o - b:+.0f} |")
L.append("")


def fila(d, n, con_anio=None):
    lugar = f"{d['lugar']}.º de {d['de']}" if d.get("lugar") else "—"
    c = " (campeón)" if d["campeon"] else ""
    ini = f"| {con_anio} " if con_anio else f"| {nombre_corto(n)} | {LINEA[d['gr']]} "
    return f"{ini}| {d['club']}{c} | {d['pj']} | {d['goles']} | {lugar} | {d['base']:.0f} | {d['jer']:+d} | **{round(d['prop'])}** |"


for s in TEMPORADAS:
    xs = sorted(((d["prop"], n) for (ss, n), d in detalle.items() if ss == s and "prop" in d and d["pj"] >= 10), reverse=True)
    marcados = [n for n in JUGADORES if (s, n) in detalle and "prop" in detalle[(s, n)] and detalle[(s, n)]["pj"] >= 5]
    L.append(f"## {s}: los 12 mejores del año (y los nombrados)")
    L.append("")
    L.append(f"Goles por partido del campeonato: {gpm.get(s, 0):.2f} (2026: {gpm26:.2f}).")
    L.append("")
    L.append("| Jugador | Línea | Club | PJ | Goles | Lugar | Base | Jer. | Propuesta |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    vistos = set()
    for _, n in xs[:12]:
        L.append(fila(detalle[(s, n)], n))
        vistos.add(n)
    for n in marcados:
        if n not in vistos:
            L.append(fila(detalle[(s, n)], n))
    # Los que jugaron antes y después de ese año, pero no ese año
    ausentes = [n for n in JUGADORES if (s, n) not in detalle and any(ss < s for ss, nn in detalle if nn == n) and any(ss > s for ss, nn in detalle if nn == n)]
    if ausentes:
        L.append("")
        L.append("No juegan ese año en la planilla: " + ", ".join(nombre_corto(n) for n in ausentes) + ".")
    L.append("")

L.append("## Los que más se despegaron de su año (25 temporadas, 15 partidos o más)")
L.append("")
L.append("| Año | Jugador | Línea | Club | PJ | Goles | Desvíos sobre su línea | Base |")
L.append("|---|---|---|---|---|---|---|---|")
top = sorted(((d["z"], s, n) for (s, n), d in detalle.items() if "z" in d and d["pj"] >= REGULAR), reverse=True)[:25]
for z, s, n in top:
    d = detalle[(s, n)]
    L.append(f"| {s} | {nombre_corto(n)} | {LINEA[d['gr']]} | {d['club']}{' (campeón)' if d['campeon'] else ''} | {d['pj']} | {d['goles']} | {z:+.2f} | {d['base']:.0f} |")
L.append("")

for n in JUGADORES:
    serie = sorted((s, d) for (s, nn), d in detalle.items() if nn == n and "prop" in d and d["pj"] >= 5)
    if not serie:
        L.append(f"## {nombre_corto(n)}: sin datos en la planilla 1932-1966")
        L.append("")
        continue
    arriba = sum(1 for _, d in serie if d.get("lugar") and d["lugar"] <= 3)
    titulos = sum(1 for _, d in serie if d["campeon"] and d["pj"] >= REGULAR)
    goles = sum(d["goles"] for _, d in serie)
    j = JER.get(n, {})
    L.append(f"## {nombre_corto(n)} ({LINEA[serie[0][1]['gr']]})")
    L.append("")
    L.append(f"- Temporadas entre los 3 mejores de su línea: {arriba}; campeón como titular (15 partidos o más): {titulos}; goles 1932-1966: {goles}.")
    L.append(f"- Jerarquía propuesta: {j.get('jerarquia', 0):+d}" + (f" ({j['por']})." if j.get("por") else "."))
    L.append("")
    L.append("| Año | Club | PJ | Goles | Lugar | Base | Jer. | Propuesta |")
    L.append("|---|---|---|---|---|---|---|---|")
    for s, d in serie:
        L.append(fila(d, n, s))
    L.append(f"| **Mejor** | | | | | | | **{round(max(d['prop'] for _, d in serie))}** |")
    L.append("")

# 1967-1989: sin puestos (parte 3); los goleadores del año, para Maradona
if opcion("--anuarios"):
    wa = openpyxl.load_workbook(opcion("--anuarios"), read_only=True, data_only=True)
    JA = [separar_calc(r, 2, 3) for r in list(unir_filas(wa["Jugadores"].iter_rows(values_only=True)))[1:] if r and r[0] is not None]
    # Errores de los anuarios que la planilla copió tal cual (desde el
    # 08/12/2026, los que confirma el usuario): (año, torneo, club, jugador)
    # → columnas corregidas (9 = Goles). 1984 Vélez, el usuario: "el anuario
    # se equivocó: puso a Jorge Luis Fernández (3 partidos, 0 goles) en lugar
    # de a Eduardo Daniel Hernández (24 partidos, 8 goles)" (el control de la
    # planilla ya lo marcaba: el cuadro de goleadores y la hoja Goles se los
    # dan a Hernández)
    CORRECCIONES_JA = {
        (1984, "Campeonato de Primera División", "Vélez Sarsfield", "FERNANDEZ, Jorge Luis"): {9: 0},
        (1984, "Campeonato de Primera División", "Vélez Sarsfield", "HERNANDEZ, Eduardo Daniel"): {9: 8},
    }
    # (la vara de cada año, con la planilla tal cual: la corrección cambia solo
    # al corregido, no a los demás de su línea)
    JA_PLANILLA = list(JA)
    usadas = set()
    for k, r in enumerate(JA):
        c = CORRECCIONES_JA.get((r[0], r[1], r[2], r[3]))
        if c:
            JA[k] = tuple(c.get(j, x) for j, x in enumerate(r))
            usadas.add((r[0], r[1], r[2], r[3]))
    if usadas != set(CORRECCIONES_JA):
        sys.exit(f"Correcciones de la planilla sin su fila: {set(CORRECCIONES_JA) - usadas}")
    CAMP = ("Campeonato Metropolitano", "Campeonato Nacional", "Campeonato de Primera División")
    anio = lambda a: int(a) if isinstance(a, int) else int(str(a)[:2] + str(a)[-2:])
    # Los campeonatos, también cuando la planilla los junta con otro torneo en
    # una fila ("Campeonato Metropolitano + Petit Torneo", 1969 y 1970)
    campeonato = lambda t: next((x.strip() for x in str(t).split(" + ") if x.strip() in CAMP), None)
    goles_a = defaultdict(Counter)
    pj_a = defaultdict(Counter)
    for r in JA:
        if campeonato(r[1]):
            goles_a[anio(r[0])][r[3]] += r[9] or 0
            pj_a[anio(r[0])][r[3]] += r[6] or 0
    n = "MARADONA, Diego Armando"
    L.append("## Diego Maradona (1976-1981, planilla 1967-1989)")
    L.append("")
    L.append("Sin puestos en 1967-1989 (llegan con la parte 3), no hay base: solo")
    L.append("sus goles contra los goleadores de cada año (campeonatos sumados).")
    L.append("")
    L.append("| Año | PJ | Goles | Goles por partido | Lugar entre los goleadores | El que le sigue (o lo supera) |")
    L.append("|---|---|---|---|---|---|")
    for a in sorted(x for x in goles_a if pj_a[x].get(n)):
        tabla = goles_a[a].most_common()
        lugar = [x for x, _ in tabla].index(n) + 1
        otro = tabla[1] if lugar == 1 else tabla[0]
        L.append(f"| {a} | {pj_a[a][n]} | {goles_a[a][n]} | {goles_a[a][n] / pj_a[a][n]:.2f} | {lugar}.º | {nombre_corto(otro[0])}, {otro[1]} en {pj_a[a][otro[0]]} |")
    L.append("")

    # Arqueros 1967-1989: la planilla los marca ("Arquero" en Puesto), así que
    # se comparan con los de su año sin esperar la parte 3. La temporada de
    # cada torneo, como en anuarios-cargar.py: las partidas, al año en que
    # terminan, salvo el Nacional (el año de sus partidos)
    anios_p = defaultdict(Counter)
    for p in list(unir_filas(wa["Partidos"].iter_rows(values_only=True)))[1:]:
        m = re.fullmatch(r"\d{2}/\d{2}/(\d{4})", str(p[3] or "")) if p and p[0] else None
        if m:
            anios_p[(p[0], p[1])][int(m.group(1))] += 1

    def temporada(a, torneo):
        m = re.fullmatch(r"(\d{4})/(\d{2})", str(a))
        if not m:
            return int(a)
        if torneo == "Campeonato Nacional":
            return anios_p[(a, torneo)].most_common(1)[0][0]
        return int(m.group(1)[:2] + m.group(2))

    arqueros = {r[3] for r in JA if r[5] == "Arquero"}
    for r in JA:
        debut[r[3]] = min(debut.get(r[3], 9999), temporada(r[0], r[1]))
    ta = defaultdict(lambda: {"pj": 0, "tit": 0, "entro": 0, "clubes": Counter()})
    for r in JA:
        if campeonato(r[1]) and r[3] in arqueros:
            t = ta[(temporada(r[0], campeonato(r[1])), r[3])]
            t["pj"] += r[6] or 0
            t["tit"] += r[7] or 0
            t["entro"] += r[8] or 0
            t["clubes"][r[2]] += r[6] or 0
    por_anio = defaultdict(list)
    for (s, nombre), t in ta.items():
        ley = leyendas.get(nombre)
        nac = ley["nacimiento"] if ley else debut[nombre] - 20
        club = t["clubes"].most_common(1)[0][0]
        tit = min(t["tit"], 34)
        entro = min(t["entro"], max(34 - tit, 0))
        c = camp.get(s, {})
        copa = 0.8 if c.get("campeon") == CLUBES.get(club) else 0.2 if CLUBES.get(club) in c.get("subcampeon", []) else 0.0
        x = dict(g="ARQ", edad=s - nac, pj=tit + entro, min=tit * 90 + entro * 25, entro=entro, goles=0, medio=False, ppg=ppg.get((s, club), 1.38), copa=copa)
        por_anio[s].append((modelo(x), nombre, t["pj"], club, copa == 0.8))
    m26, s26, _, _ = REF["ARQ"]
    arq = {}
    for s, xs in por_anio.items():
        reg = sorted((v for v, _, pj, _, _ in (VARA["por_anio"].get(s, xs) if VARA else xs) if pj >= REGULAR), reverse=True)
        mu, sd = np.mean(reg), np.std(reg) or 1
        for v, nombre, pj, club, cam in xs:
            base = m26 + (v - mu) / sd * s26
            jer = JER.get(nombre, {}).get("jerarquia", 0)
            arq[(s, nombre)] = dict(pj=pj, club=club, campeon=cam, lugar=sum(1 for x in reg if x > v) + 1 if pj >= REGULAR else None, de=len(reg), base=base, jer=jer, prop=base + jer)
    L.append("## Arqueros 1967-1989 (la planilla los marca)")
    L.append("")
    L.append("Las 20 mejores temporadas (15 partidos o más), sin jerarquía:")
    L.append("")
    L.append("| Año | Arquero | Club | PJ | Lugar | Base |")
    L.append("|---|---|---|---|---|---|")
    for (s, nombre), d in sorted(((k, d) for k, d in arq.items() if d["pj"] >= REGULAR), key=lambda kd: -kd[1]["base"])[:20]:
        L.append(f"| {s} | {nombre_corto(nombre)} | {d['club']}{' (campeón)' if d['campeon'] else ''} | {d['pj']} | {d['lugar']}.º de {d['de']} | {d['base']:.0f} |")
    L.append("")
    for nombre in ("FILLOL, Ubaldo Matildo",):
        serie = sorted((s, d) for (s, nn), d in arq.items() if nn == nombre and d["pj"] >= 5)
        j = JER.get(nombre, {})
        L.append(f"### {nombre_corto(nombre)}")
        L.append("")
        L.append(f"Jerarquía: {j.get('jerarquia', 0):+d}" + (f" ({j['por']})." if j.get("por") else "."))
        L.append("")
        L.append("| Año | Club | PJ | Lugar | Base | Jer. | Propuesta |")
        L.append("|---|---|---|---|---|---|---|")
        for s, d in serie:
            lugar = f"{d['lugar']}.º de {d['de']}" if d["lugar"] else "—"
            L.append(f"| {s} | {d['club']}{' (campeón)' if d['campeon'] else ''} | {d['pj']} | {lugar} | {d['base']:.0f} | {d['jer']:+d} | **{round(d['prop'])}** |")
        L.append(f"| **Mejor** | | | | | | **{round(max(d['prop'] for _, d in serie))}** |")
        L.append("")

# 1967-1989, los de campo (desde el 04/12/2026, con la parte 3 de los
# anuarios, --formaciones): el puesto de cada temporada sale del Orden que más
# usó en las formaciones de los campeonatos ese año (numeración clásica;
# fase3/anuarios-1967-1989-parte3.md); si ese año no fue titular, el de toda
# su carrera. Las líneas: en 1967-1989 los laterales defienden (en 1932-1966
# los "halves" iban con los medios) y el enganche (8) va con los atacantes,
# como los insiders de antes. El resto, como 1932-1966, salvo la edad: acá
# no cuenta (todos con 27). El modelo de 2026 baja a los de 19 o 20 unos 5
# puntos porque copia el descuento por edad de los juveniles de hoy, que
# compensa lo que el juego los hace crecer; en una temporada ya jugada no
# corresponde (Maradona 1980, con 19 años y 43 goles, quedaba segundo).
det67 = {}
if opcion("--anuarios") and opcion("--formaciones"):
    ORDEN = {1: "C", 2: "GF", 3: "FC", 4: "PF", 5: "GF", 6: "SG", 7: "G", 8: "PG", 9: "SF", 10: "F", 11: "SF"}
    GRUPO67 = {"ARQ": "ARQ", "CEN": "DEF", "LAT": "DEF", "MED": "MED", "OFE": "ATA", "DEL": "ATA"}
    REF67 = {}
    for gr in LINEA:
        o = np.array([d["ovr"] for d in D if GRUPO67[d["g"]] == gr and d["pj"] >= REGULAR], float)
        REF67[gr] = (o.mean(), o.std(), o.max(), len(o))
    wf = openpyxl.load_workbook(opcion("--formaciones"), read_only=True, data_only=True)
    orden_t = defaultdict(Counter)
    orden_c = defaultdict(Counter)
    for r in unir_filas(wf["Formaciones"].iter_rows(min_row=2, values_only=True)):
        r = separar_calc(r, 5, 6)
        if not r or r[0] is None or r[7] != "Titular" or r[13] not in ORDEN:
            continue
        orden_c[r[6]][r[13]] += 1
        if campeonato(r[1]):
            orden_t[(temporada(r[0], campeonato(r[1])), r[6])][r[13]] += 1
    tf = defaultdict(lambda: {"pj": 0, "tit": 0, "entro": 0, "goles": 0, "golesPlanilla": 0, "clubes": Counter()})
    for r, rp in zip(JA, JA_PLANILLA):
        if campeonato(r[1]) and r[3] not in arqueros:
            t = tf[(temporada(r[0], campeonato(r[1])), r[3])]
            t["pj"] += r[6] or 0
            t["tit"] += r[7] or 0
            t["entro"] += r[8] or 0
            t["goles"] += r[9] or 0
            t["golesPlanilla"] += rp[9] or 0
            t["clubes"][r[2]] += r[6] or 0
    val67 = defaultdict(list)
    sin_puesto = Counter()
    for (s, nombre), t in tf.items():
        veces = orden_t.get((s, nombre)) or orden_c.get(nombre)
        if not veces:
            sin_puesto["nunca titular"] += 1
            continue
        o = veces.most_common(1)[0][0]
        if o == 1:
            sin_puesto["arquero en la formación, sin la marca de la parte 2"] += 1
            continue
        pos = ORDEN[o]
        g = G[pos]
        ley = leyendas.get(nombre)
        nac = ley["nacimiento"] if ley else debut[nombre] - 20
        club = t["clubes"].most_common(1)[0][0]
        tit = min(t["tit"], 34)
        entro = min(t["entro"], max(34 - tit, 0))
        factor = (tit + entro) / max(t["pj"], 1)
        goles = t["goles"] * factor * gpm26 / gpm.get(s, gpm26)
        c = camp.get(s, {})
        copa = 0.8 if c.get("campeon") == CLUBES.get(club) else 0.2 if CLUBES.get(club) in c.get("subcampeon", []) else 0.0
        x = dict(g=g, edad=27, pj=tit + entro, min=tit * 90 + entro * 25, entro=entro, goles=goles, medio=False, ppg=ppg.get((s, club), 1.38), copa=copa)
        v = modelo(x)
        vPlanilla = v if t["golesPlanilla"] == t["goles"] else modelo(dict(x, goles=t["golesPlanilla"] * factor * gpm26 / gpm.get(s, gpm26)))
        gr = GRUPO67[g]
        val67[(s, gr)].append((v, nombre, t["pj"], vPlanilla))
        det67[(s, nombre)] = dict(pos=pos, orden=o, gr=gr, club=club, pj=t["pj"], goles=t["goles"], v=v, campeon=copa == 0.8)
    for (s, gr), xs in val67.items():
        reg = sorted((vp for _, _, pj, vp in (VARA["val67"].get((s, gr), xs) if VARA else xs) if pj >= REGULAR), reverse=True)
        if len(reg) < 3:
            continue
        mu, sd = np.mean(reg), np.std(reg) or 1
        m26, s26, _, _ = REF67[gr]
        for v, nombre, pj, vp in xs:
            d = det67[(s, nombre)]
            d["z"] = (v - mu) / sd
            d["base"] = m26 + d["z"] * s26
            d["lugar"] = sum(1 for x in reg if x > v) + 1 if pj >= REGULAR else None
            d["de"] = len(reg)
            d["jer"] = JER.get(nombre, {}).get("jerarquia", 0)
            d["prop"] = d["base"] + d["jer"]

    PUESTO_TXT = {"GF": "lateral", "FC": "central", "PF": "central", "SG": "volante", "G": "volante central", "PG": "enganche", "SF": "puntero", "F": "centrodelantero"}
    L.append("## 1967-1989: los de campo (con la parte 3 de los anuarios)")
    L.append("")
    L.append("El puesto de cada temporada, el que más ocupó en las formaciones de los")
    L.append("campeonatos ese año (sin la jerarquía, salvo que se diga).")
    L.append(f"Temporadas de jugadores de campo: {len(det67)}; sin puesto: " + ", ".join(f"{n} ({k})" for k, n in sin_puesto.items()) + ".")
    L.append("")
    L.append("Las líneas de 1967-1989 en la escala de hoy (2026, 15 partidos o más):")
    L.append("")
    L.append("| Línea | Jugadores | Promedio | Desvío | El mejor |")
    L.append("|---|---|---|---|---|")
    for gr, (m, sd, mx, n) in REF67.items():
        if gr != "ARQ":
            L.append(f"| {LINEA[gr]} (laterales con los defensores) | {n} | {m:.1f} | {sd:.1f} | {mx:.0f} |" if gr == "DEF" else f"| {LINEA[gr]} | {n} | {m:.1f} | {sd:.1f} | {mx:.0f} |")
    L.append("")
    L.append("### El mejor de cada línea, año por año")
    L.append("")
    L.append("| Año | Defensor | Medio | Atacante |")
    L.append("|---|---|---|---|")
    for s in sorted({s for s, _ in det67}):
        celdas = []
        for gr in ("DEF", "MED", "ATA"):
            xs = [(d["base"], n, d) for (ss, n), d in det67.items() if ss == s and d["gr"] == gr and d.get("lugar") == 1]
            celdas.append(f"{nombre_corto(xs[0][1])} ({xs[0][2]['club']}, {PUESTO_TXT[xs[0][2]['pos']]}) {xs[0][0]:.0f}" if xs else "—")
        L.append(f"| {s} | " + " | ".join(celdas) + " |")
    L.append("")
    L.append("### Las 30 temporadas que más se despegaron de su año")
    L.append("")
    L.append("| Año | Jugador | Puesto | Club | PJ | Goles | Lugar | Desvíos | Base |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    for (s, n), d in sorted(((k, d) for k, d in det67.items() if "z" in d and d["pj"] >= REGULAR), key=lambda kd: -kd[1]["z"])[:30]:
        L.append(f"| {s} | {nombre_corto(n)} | {PUESTO_TXT[d['pos']]} | {d['club']}{' (campeón)' if d['campeon'] else ''} | {d['pj']} | {d['goles']} | {d['lugar']}.º de {d['de']} | {d['z']:+.2f} | {d['base']:.0f} |")
    L.append("")
    L.append("### Leyendas de la base que jugaron en 1967-1989")
    L.append("")
    L.append("Su OVR en tu liga de 2023 contra su mejor temporada por sus números")
    L.append("(15 partidos o más; si no tiene ninguna, la de más partidos), y la")
    L.append("serie de todas sus temporadas de 5 partidos o más.")
    L.append("")
    L.append("| Leyenda | Puesto | OVR 2023 | Mejor temporada | Lugar | Base | Jer. | Propuesta | Entre los 3 mejores de su línea |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    series = []
    PUESTO_TXT["C"] = "arquero"
    for n, e in sorted(leyendas.items(), key=lambda ne: -ne[1]["ovr"]):
        fuente = arq if n in arqueros else det67
        serie = sorted((s, dict(d, pos=d.get("pos", "C"), goles=d.get("goles", 0))) for (s, nn), d in fuente.items() if nn == n and "base" in d and d["pj"] >= 5)
        if not serie:
            continue
        regs = [x for x in serie if x[1]["pj"] >= REGULAR] or [max(serie, key=lambda x: x[1]["pj"])]
        s, d = max(regs, key=lambda x: x[1]["base"])
        arriba = sum(1 for _, x in serie if x.get("lugar") and x["lugar"] <= 3)
        puesto = Counter(x["pos"] for _, x in serie).most_common(1)[0][0]
        jer = JER.get(n, {}).get("jerarquia", 0)
        goles = "" if puesto == "C" else f", {d['goles']} goles"
        L.append(f"| {nombre_corto(n)} | {PUESTO_TXT[puesto]} | {e['ovr']} | {s} ({d['club']}{', campeón' if d['campeon'] else ''}; {d['pj']} PJ{goles}) | {f'{d['lugar']}.º de {d['de']}' if d.get('lugar') else '—'} | {d['base']:.0f} | {jer:+d} | **{round(d['base'] + jer)}** | {arriba} |")
        series.append(f"- **{nombre_corto(n)}** ({jer:+d}): " + " · ".join(f"{s} {d['base'] + jer:.0f}{'' if d['pj'] >= REGULAR else '*'}" for s, d in serie))
    L.append("")
    L.append("Series (base + jerarquía de cada temporada; * menos de 15 partidos, que al cargarlas se suavizan con sus vecinas):")
    L.append("")
    L.extend(series)
    L.append("")

# 1990-1997 (desde la v3.8.0): los anuarios de El Gráfico de 1989-90 a 1996-97
# (1991-92 desde el 19/12/2026, de las fichas de partido de la revista, con
# titulares y puntajes reales: anuario_eg.py; --1990, con --anuarios y
# --formaciones). El mismo cálculo que
# los de 1967-1989: cada temporada contra los de su línea ese año (15 partidos
# o más), a la escala de hoy, sin la edad (todos con 27). Lo que cambia:
# - titularidades estimadas (el anuario no las da; anuario_eg.py);
# - el puesto: El Gráfico da solo la línea (arquero, defensor, volante,
#   delantero). Vale el de su carrera en 1932-1989 si es de esa línea (el
#   lateral puede figurar de volante; el enganche, de volante o delantero); si
#   no, el que dan los rankings de El Gráfico ese año ("Mejores por puesto" de
#   1995-96 y 1996-97 y los grupos del ranking de 1989-90 y 1990-91); y si no,
#   uno por la línea: defensor central, volante mixto (enganche con un gol cada
#   4 partidos o más) y delantero (centrodelantero con un gol cada 3 partidos
#   o más; si no, puntero), con sus goles de las temporadas de El Gráfico.
#   Desde el 19/12/2026 (el usuario: "Noto una falta de delanteros centro,
#   malinterpretando en muchas ocasiones las formaciones"), primero el lugar en
#   las formaciones de 1991-92 (los grupos que separa el ";"), después los
#   rankings, la carrera (sin el puntero de 1986-1989) y la línea; los dos
#   delanteros de "Mejores por puesto" y el delantero sin otro dato,
#   centrodelanteros;
# - las temporadas van por el nombre de El Gráfico (historicos-tanda.py las
#   lleva al histórico que siguen, historicos/eg-enlaces.json);
# - el promedio de puntajes de El Gráfico (desde el 18/12/2026, después de la
#   v3.8.0; el usuario: "Usá el promedio de puntajes de El Gráfico para ayudar
#   a calcular el OVR – es una suerte de puntaje Sofascore primitivo, como el
#   que usamos para los actuales"): entra como el Sofascore en los OVR de 2026.
#   Su peso en cada línea es el que tiene el Sofascore al lado de los números
#   en los de 2026 con 15 partidos o más y Sofascore (regresión del OVR en las
#   dos medidas, cada una contra los de su línea: arqueros 0,27, defensores
#   0,36, medios 0,39, atacantes 0,30; se calcula acá con D.json). El promedio
#   se acerca al de su línea ese año según los partidos calificados (con
#   K_PROM partidos, mitad y mitad), se compara con los de su línea (z) y se
#   mezcla con el z de los números; la mezcla se vuelve a llevar a desvío 1
#   entre los de 15 partidos o más, así la escala de cada línea no cambia. Al
#   que no tiene promedio se le pone el que corresponde a sus números (z × la
#   correlación de las dos medidas ese año). 1996-97, sin promedios: solo los
#   números, como en la v3.8.0. PROMEDIO_EG=no calcula como la v3.8.0.
import os

K_PROM = 5
USAR_PROM = os.environ.get("PROMEDIO_EG", "si") != "no"
det90 = {}
pos90 = {}
if opcion("--1990"):
    if not det67:
        raise SystemExit("--1990 va con --anuarios y --formaciones")
    import anuario_eg

    N67 = {r[3] for r in JA}
    EG_FILAS, EG_PERSONAS, _ = anuario_eg.leer(opcion("--1990"), N67)
    ENLACES = json.load(open(DATOS / "historicos/eg-enlaces.json"))
    LINEA_POS = {"ARQ": {"C"}, "DEF": {"FC", "PF", "GF"}, "MED": {"G", "SG", "PG", "GF"}, "ATA": {"SF", "F", "PG"}}
    # El puesto de la carrera en 1932-1989, por el nombre con que el cálculo lee
    # al histórico ("ANUARIO#N" si es el segundo de un homónimo que jugó a la vez)
    carrera_pos = defaultdict(Counter)
    for (s_, n_), d_ in det67.items():
        # (desde el 19/12/2026, sin el puntero de 1986-1989: esos años la
        # planilla no separa las líneas y en la 4-4-2 el 9 y el 11 del orden no
        # son punteros)
        if d_.get("pos") and not (s_ >= 1986 and d_["pos"] == "SF"):
            carrera_pos[n_][d_["pos"]] += d_["pj"]
    for (s_, n_), d_ in arq.items():
        carrera_pos[n_]["C"] += d_["pj"]
    for (s_, n_), d_ in detalle.items():
        carrera_pos[n_][d_["pos"]] += d_["pj"]
    # Rankings de El Gráfico con el puesto
    RANK = {"Grupo 2": "GF", "Grupo 3": "FC", "Grupo 4": "SG", "Grupo 5": "G", "Grupo 6 (delanteros)": "F", "Lateral derecho": "GF", "Lateral izquierdo": "GF",
            "Central derecho": "FC", "Central izquierdo": "PF", "Volante central": "G", "Volante derecho": "SG", "Volante izquierdo": "SG",
            "Volante de enganche": "PG", "Delantero derecho": "F", "Delantero izquierdo": "F"}
    # (desde el 19/12/2026, los dos delanteros de "Mejores por puesto" son
    # centrodelanteros: es una 4-3-1-2; hasta entonces, punteros)
    weg = openpyxl.load_workbook(opcion("--1990"), read_only=True, data_only=True)
    rank_pos = {}
    for r in weg["Rankings"].iter_rows(min_row=2, values_only=True):
        if r and r[3] in RANK:
            rank_pos.setdefault((anuario_eg.temporada(r[0]), r[5]), RANK[r[3]])
    # (los nombres de los rankings, unificados como en las fichas)
    canon = {f: n for n, p_ in EG_PERSONAS.items() for f in p_["formas"]}
    rank_pos = {(s_, canon.get(n_, n_)): v for (s_, n_), v in rank_pos.items()}
    ppg90 = {}
    for s_ in {f["temporada"] for f in EG_FILAS}:
        t_ = json.load(open(DATOS / f"tablas-historicas/{s_}.json"))
        acc = defaultdict(lambda: [0, 0, 0])
        for tor in t_.get("torneos", [t_]):
            for r in tor["filas"]:
                a = acc[r["abbrev"]]
                a[0] += r["general"]["g"]
                a[1] += r["general"]["e"]
                a[2] += r["general"]["pj"]
        for ab, (g_, e_, pj_) in acc.items():
            ppg90[(s_, ab)] = (3 * g_ + e_) / pj_

    def calc_de(enl):
        n_ = enl["anuario"]
        k_ = f"{n_}#{enl['homonimo']}"
        return k_ if k_ in ORIGINAL else n_

    tem90 = defaultdict(lambda: {"pj": 0, "tit": 0, "entro": 0, "goles": 0, "clubes": Counter(), "lineas": Counter(), "promSuma": 0.0, "calif": 0})
    for f in EG_FILAS:
        t = tem90[(f["temporada"], f["jugador"])]
        if f.get("calif"):
            t["promSuma"] += f["prom"] * f["calif"]
            t["calif"] += f["calif"]
        t["pj"] += f["pj"]
        t["tit"] += f["titular"]
        t["entro"] += f["entro"]
        t["goles"] += f["goles"]
        t["clubes"][f["abrev"]] += f["pj"]
        t["lineas"][f["linea"]] += f["pj"] or 1
    # Las dos formas del mismo jugador en 1991-92 y 1997-98 (desde el
    # 26/12/2026, historicos/eg-mismo-jugador.json): él se mide con sus números
    # juntos, pero la vara de su año se arma con las dos formas por separado,
    # como con unir.json (así no se mueve nadie más)
    partes90 = {}
    for f in EG_FILAS:
        ps = anuario_eg.PARTES.get((f["temporada"], f["abrev"], f["jugador"]))
        if ps:
            d_ = partes90.setdefault((f["temporada"], f["jugador"]), {})
            for x in ps:
                y = d_.setdefault(x["forma"], {"pj": 0, "tit": 0, "entro": 0, "goles": 0, "clubes": Counter(), "promSuma": 0.0, "calif": 0})
                y["pj"] += x["pj"]
                y["tit"] += x["titular"]
                y["entro"] += x["entro"]
                y["goles"] += x["goles"]
                y["clubes"][f["abrev"]] += x["pj"]
                if x.get("calif"):
                    y["promSuma"] += x["prom"] * x["calif"]
                    y["calif"] += x["calif"]
    for f in EG_FILAS:
        k_ = (f["temporada"], f["jugador"])
        if k_ in partes90 and not anuario_eg.PARTES.get((f["temporada"], f["abrev"], f["jugador"])):
            d_ = partes90[k_]
            y = d_.get(f["jugador"]) or next(iter(d_.values()))
            y["pj"] += f["pj"]
            y["tit"] += f["titular"]
            y["entro"] += f["entro"]
            y["goles"] += f["goles"]
            y["clubes"][f["abrev"]] += f["pj"]
            if f.get("calif"):
                y["promSuma"] += f["prom"] * f["calif"]
                y["calif"] += f["calif"]
    # Puesto de 1991-92 por el lugar en la formación de la revista (desde el
    # 19/12/2026; el usuario: "Noto una falta de delanteros centro,
    # malinterpretando en muchas ocasiones las formaciones... Normalmente, en
    # los anuarios, estas están separadas por 'punto y coma' (;)"): eg-1992.py
    # lee cada formación por sus grupos; de titular cuenta 1 y entrando (el
    # lugar del que salió) 0,5. Se elige la función (central, lateral,
    # pivote, volante, enganche, puntero, centrodelantero) y, en los
    # centrales, el lado. "X" (interior o enganche de la 4-4-2): enganche si
    # lo es en los rankings o en su carrera, o con un gol cada 7 partidos o
    # más en 1990-1997; si no, volante.
    FUNCION = {"C": "C", "FC": "CEN", "PF": "CEN", "GF": "LAT", "G": "PIV", "SG": "VOL", "PG": "ENG", "SF": "EXT", "F": "DEL"}
    # (desde el 25/12/2026, también 1997-98: eg-1998-filas.py parte cada
    # formación en líneas con la línea del anuario de los que tienen ficha)
    # (desde el 31/12/2026, también 1998-99: eg-1999-filas.py)
    FORMACIONES_EG = (1992, 1998, 1999)
    # Los lugares de 1999 no cambian el puesto de la carrera de 1990-1998 (ni la
    # vara de esos años, ya revisada con el usuario): se guardan también aparte
    HASTA_REVISADO = 1998
    slots92 = defaultdict(Counter)
    slots92_rev = defaultdict(Counter)
    slots_s = defaultdict(Counter)
    for f in EG_FILAS:
        if f["temporada"] in FORMACIONES_EG:
            for k, v in f.get("puestos", {}).items():
                slots92[f["jugador"]][k] += v
                slots_s[(f["temporada"], f["jugador"])][k] += v
                if f["temporada"] <= HASTA_REVISADO:
                    slots92_rev[f["jugador"]][k] += v
            for k, v in f.get("puestosEntro", {}).items():
                slots92[f["jugador"]][k] += 0.5 * v
                slots_s[(f["temporada"], f["jugador"])][k] += 0.5 * v
                if f["temporada"] <= HASTA_REVISADO:
                    slots92_rev[f["jugador"]][k] += 0.5 * v

    # El puesto de la carrera sin las formas que se juntan (desde el
    # 28/12/2026, anuario_eg.ORIGEN): la forma que se junta da el puesto de su
    # temporada, pero no cambia el de las otras (ni la vara de esos años)
    slots92_sin = defaultdict(Counter, {k: Counter(v) for k, v in slots92_rev.items()})
    origen_de = defaultdict(list)
    for (anio_, n_), rows in anuario_eg.ORIGEN.items():
        origen_de[n_] += rows
        for r in rows:
            for k, v in r["puestos"].items():
                slots92_sin[n_][k] -= v
            for k, v in r["puestosEntro"].items():
                slots92_sin[n_][k] -= 0.5 * v
    for n_ in origen_de:
        slots92_sin[n_] = Counter({k: v for k, v in slots92_sin[n_].items() if v > 1e-9})

    def puesto92(n_, enganche, slots=None, eng_fuerte=False, linea_s=None, lateral=False):
        c = Counter(slots if slots is not None else slots92.get(n_, {}))
        # (31/12/2026) "W": las puntas del medio de cinco de una 3-5-2 de
        # 1998-99 (eg-1999-filas.py): el orden de la revista no dice quién es el
        # carrilero; lateral si El Gráfico lo da defensor y, si no, volante o
        # enganche como la "X" (Messera, enganche de Gimnasia, salía lateral)
        if "W" in c:
            c["GF" if lateral else "X"] += c.pop("W")
        if "X" in c:
            c["PG" if enganche else "SG"] += c.pop("X")
        # (25/12/2026) "Y": los dos de un ataque de tres de 1997-98 que no son
        # el 9 (eg-1998-filas.py): enganche si lo es en los rankings o en su
        # carrera; si no, extremo
        if "Y" in c:
            c["PG" if eng_fuerte else "SF"] += c.pop("Y")
        # (25/12/2026) 1997-98 no separa las líneas: el lugar vale si es de la
        # línea que le da El Gráfico (Guglielminpietro, delantero, salía
        # lateral)
        # (el arco no: el primero de la formación es el arquero, aunque la
        # línea venga de otro con su nombre, como Burella, de Lanús)
        if linea_s and max(c, key=c.get, default=None) != "C":
            c = Counter({k: v for k, v in c.items() if k in LINEA_POS[linea_s] and (k == "C") == (linea_s == "ARQ")})
        if sum(c.values()) < 1:
            return None
        fn = Counter()
        for k, v in c.items():
            fn[FUNCION[k]] += v
        f_ = max(fn, key=lambda k: (fn[k], k))
        return max((k for k in c if FUNCION[k] == f_), key=lambda k: (c[k], k == "FC"))

    # El puesto de cada uno (el de su carrera) y el de cada temporada
    for n_, p_ in EG_PERSONAS.items():
        lin_todo = Counter()
        pj_todo = goles_todo = 0
        for f in p_["filas"]:
            lin_todo[f["linea"]] += f["pj"] or 1
            pj_todo += f["pj"]
            goles_todo += f["goles"]
        enl = ENLACES["enlaces"].get(n_)
        previo = carrera_pos.get(calc_de(enl)) if enl else None
        # Las leyendas de la base que volvieron de la pausa (desde el
        # 19/12/2026; eg-enlaces.json, "leyendas"): su carrera es el puesto de
        # la base (Riquelme enganche, Verón pivote, Samuel central zurdo)
        if n_ in ENLACES.get("leyendas", {}):
            previo = Counter({next(e["pos"] for e in LEY_PID if e["pid"] == ENLACES["leyendas"][n_]["pid"]): 1})

        def por_linea(li, pj_, gol_):
            # (desde el 19/12/2026, el delantero sin otro dato es
            # centrodelantero: en las formaciones de 1991-92 lo son 9 de cada
            # 10; hasta entonces, puntero si hacía menos de un gol cada 3)
            if li == "ARQ":
                return "C"
            if li == "DEF":
                return "FC"
            if li == "MED":
                return "PG" if pj_ >= 5 and gol_ / pj_ >= 0.25 else "SG"
            return "F"

        def compatible(pos_, li):
            return pos_ is not None and pos_ in LINEA_POS[li] and (pos_ == "C") == (li == "ARQ")

        rks = Counter(rank_pos[(f["temporada"], n_)] for f in p_["filas"] if (f["temporada"], n_) in rank_pos)

        def puesto_carrera(lin, pj_t, goles_t, slots):
            linea = lin.most_common(1)[0][0]
            eng_fuerte = rks["PG"] > 0 or bool(previo) and previo.most_common(1)[0][0] == "PG"
            enganche = eng_fuerte or pj_t >= 5 and goles_t / pj_t >= 1 / 7
            p92 = puesto92(n_, enganche, slots, eng_fuerte=eng_fuerte, lateral=linea == "DEF")
            # Orden (desde el 19/12/2026): la formación de 1991-92, los
            # rankings de El Gráfico, la carrera de 1932-1989 y la línea.
            # Hasta entonces: la carrera, los rankings y la línea.
            base = None
            if compatible(p92, linea):
                base, como = p92, "formaciones 1991-92 y 1997-98"
            # (21/12/2026 (5), propuesta sin aceptar: PUESTO_CARRERA_ANTES=si
            # pone la carrera antes que los rankings de otras temporadas, por
            # Palma)
            for _ in range(2):
                if base is None and (_ == 0) == (os.environ.get("PUESTO_CARRERA_ANTES") != "si"):
                    rk = [(k, v) for k, v in rks.most_common() if compatible(k, linea)]
                    if rk:
                        base, como = rk[0][0], "ranking"
                elif base is None and previo:
                    de_linea = [(k, v) for k, v in previo.most_common() if compatible(k, linea)]
                    if de_linea:
                        base, como = de_linea[0][0], "carrera"
            if base is None:
                base, como = por_linea(linea, pj_t, goles_t), "linea"
            return base, como, p92, enganche, eng_fuerte

        # (31/12/2026) Hasta 1998, con lo de hasta 1998; 1999, con todo
        final = None
        f99 = [f for f in p_["filas"] if f["temporada"] > HASTA_REVISADO]
        if f99:
            final = puesto_carrera(lin_todo, pj_todo, goles_todo, None)
        if f99 and len(f99) < len(p_["filas"]):
            lin_todo = Counter()
            pj_todo = goles_todo = 0
            for f in p_["filas"]:
                if f["temporada"] <= HASTA_REVISADO:
                    lin_todo[f["linea"]] += f["pj"] or 1
                    pj_todo += f["pj"]
                    goles_todo += f["goles"]
            base, como, p92, enganche, eng_fuerte = puesto_carrera(lin_todo, pj_todo, goles_todo, slots92_rev.get(n_, {}))
        else:
            base, como, p92, enganche, eng_fuerte = puesto_carrera(lin_todo, pj_todo, goles_todo, None)
        # (desde el 28/12/2026) Las formas que se juntan (anuario_eg.ORIGEN)
        # no dan el puesto de la carrera, que es el de sus otras temporadas
        # (así la forma que se junta no cambia la vara de esos años: Garfagnoli,
        # volante en 1990-1995, salía lateral por las formaciones de 1997-98
        # de "GARFAGNOLI"), salvo que sin ellas quede estimado por la línea
        # (Mariano Ciglic, lateral de Ferro en 1997-98)
        if n_ in origen_de:
            lin_sin = Counter(lin_todo)
            pj_sin, goles_sin = pj_todo, goles_todo
            for r in origen_de[n_]:
                lin_sin[r["linea"]] -= r["pj"] or 1
                pj_sin -= r["pj"]
                goles_sin -= r["goles"]
            lin_sin = Counter({k: v for k, v in lin_sin.items() if v > 0})
            if lin_sin:
                sin = puesto_carrera(lin_sin, max(pj_sin, 0), max(goles_sin, 0), slots92_sin[n_])
                if sin[1] != "linea":
                    base, como, p92, enganche, eng_fuerte = sin
        pos90[n_] = {"carrera": base, "como": como, "temporadas": {}}
        for s_ in sorted({f["temporada"] for f in p_["filas"]}):
            t = tem90[(s_, n_)]
            li = t["lineas"].most_common(1)[0][0]
            rk = rank_pos.get((s_, n_))
            if s_ > HASTA_REVISADO:
                base, como, p92, enganche, eng_fuerte = final
            p_s = puesto92(n_, enganche, slots_s.get((s_, n_), {}), eng_fuerte, li if s_ >= 1998 else None, lateral=li == "DEF") if s_ in FORMACIONES_EG else None
            if p_s:
                pos_s = p_s
            elif rk and compatible(rk, li):
                pos_s = rk
            elif compatible(p92, li):
                pos_s = p92
            elif compatible(base, li):
                pos_s = base
            else:
                pos_s = por_linea(li, t["pj"], t["goles"])
            pos90[n_]["temporadas"][s_] = pos_s
    if os.environ.get("POS90_JSON"):
        json.dump(pos90, open(os.environ["POS90_JSON"], "w"), ensure_ascii=False)
    val90 = defaultdict(list)

    def valor90(s_, g_, t):
        club = t["clubes"].most_common(1)[0][0]
        tit = min(t["tit"], 34)
        entro = min(t["entro"], max(34 - tit, 0))
        factor = (tit + entro) / max(t["pj"], 1)
        goles = 0 if g_ == "ARQ" else t["goles"] * factor * gpm26 / gpm.get(s_, gpm26)
        c = camp.get(s_, {})
        copa = 0.8 if c.get("campeon") == club else 0.2 if club in c.get("subcampeon", []) else 0.0
        x = dict(g=g_, edad=27, pj=tit + entro, min=tit * 90 + entro * 25, entro=entro, goles=goles, medio=False, ppg=ppg90.get((s_, club), 1.38), copa=copa)
        return modelo(x), club, copa

    for (s_, n_), t in tem90.items():
        pos_s = pos90[n_]["temporadas"][s_]
        g_ = "ARQ" if pos_s == "C" else G[pos_s]
        v, club, copa = valor90(s_, g_, t)
        gr = "ARQ" if g_ == "ARQ" else GRUPO67[g_]
        val90[(s_, gr)].append((v, n_, t["pj"]))
        det90[(s_, n_)] = dict(pos=pos_s, gr=gr, club=club, pj=t["pj"], goles=t["goles"], v=v, campeon=copa == 0.8)
        if t["calif"] and USAR_PROM:
            det90[(s_, n_)].update(prom=t["promSuma"] / t["calif"], calif=t["calif"])
        if (s_, n_) in partes90:
            det90[(s_, n_)]["partes"] = []
            for y in partes90[(s_, n_)].values():
                q = dict(v=valor90(s_, g_, y)[0], pj=y["pj"])
                if y["calif"] and USAR_PROM:
                    q.update(prom=y["promSuma"] / y["calif"], calif=y["calif"])
                det90[(s_, n_)]["partes"].append(q)
    # Peso del promedio en cada línea: el del Sofascore en los OVR de 2026
    PESO_PROM = {}
    for gr in LINEA:
        xs = [d for d in D if GRUPO67[d["g"]] == gr and d["pj"] >= REGULAR and d.get("sofa")]
        zs = lambda a: (a - a.mean()) / a.std()  # noqa: E731
        v_ = np.array([modelo(d) for d in xs])
        so = np.array([d["sofa"] for d in xs], float)
        o_ = np.array([d["ovr"] for d in xs], float)
        co = np.linalg.lstsq(np.c_[np.ones(len(xs)), zs(v_), zs(so)], zs(o_), rcond=None)[0]
        PESO_PROM[gr] = float(co[2] / (co[1] + co[2]))
    rho90 = {}
    for (s_, gr), xs in val90.items():
        m26, s26, _, _ = REF67[gr]
        ds = [(det90[(s_, n_)], pj) for _, n_, pj in xs]
        # La vara: los de su línea ese año, con las dos formas del mismo
        # jugador por separado (partes90); a todos se les calcula igual
        ref = [(q, q["pj"]) for d, _ in ds for q in d.get("partes", [])] + [(d, pj) for d, pj in ds if "partes" not in d]
        todos = ds + [(q, q["pj"]) for d, _ in ds for q in d.get("partes", [])]
        reg = [d["v"] for d, pj in ref if pj >= REGULAR]
        mu, sd = np.mean(reg), np.std(reg) or 1
        for d, _ in todos:
            d["zNum"] = (d["v"] - mu) / sd
            d["z"] = d["zNum"]
        reg_p = [d for d, pj in ref if pj >= REGULAR and d.get("calif")]
        if len(reg_p) >= 5:
            mp = np.mean([d["prom"] for d in reg_p])
            for d, _ in todos:
                if d.get("calif"):
                    d["promAj"] = (d["calif"] * d["prom"] + K_PROM * mp) / (d["calif"] + K_PROM)
            a = np.array([d["promAj"] for d in reg_p])
            for d, _ in todos:
                if d.get("calif"):
                    d["zProm"] = (d["promAj"] - a.mean()) / (a.std() or 1)
            rho = float(np.corrcoef([d["zNum"] for d in reg_p], [d["zProm"] for d in reg_p])[0, 1])
            rho90[(s_, gr)] = rho
            w = PESO_PROM[gr]
            for d, _ in todos:
                d["mezcla"] = (1 - w) * d["zNum"] + w * d.get("zProm", rho * d["zNum"])
            c = np.array([d["mezcla"] for d, pj in ref if pj >= REGULAR])
            for d, _ in todos:
                d["z"] = (d["mezcla"] - c.mean()) / (c.std() or 1)
        reg_z = [d["z"] for d, pj in ref if pj >= REGULAR]
        for d, pj in ds:
            d["base"] = m26 + d["z"] * s26
            d["lugar"] = sum(1 for x in reg_z if x > d["z"]) + 1 if pj >= REGULAR else None
            d["de"] = len(reg_z)
    L.append("## 1990-1997: los anuarios de El Gráfico (1991-92, de las fichas de partido)")
    L.append("")
    L.append(f"Temporadas: {len(det90)}; puesto de la carrera: " + ", ".join(f"{k} {v}" for k, v in Counter(x['como'] for x in pos90.values()).items()) + ".")
    L.append("")
    if USAR_PROM:
        L.append("Promedio de El Gráfico: peso por línea (el del Sofascore en 2026) " + ", ".join(f"{LINEA[g]} {PESO_PROM[g]:.2f}" for g in LINEA) + f"; K_PROM = {K_PROM} partidos calificados; con promedio: {sum(1 for d in det90.values() if d.get('calif'))} de {len(det90)} temporadas.")
        L.append("")
        L.append("Correlación de los números con el promedio, por año y línea (15 partidos o más): " + "; ".join(f"{s_} {LINEA[g]} {r:.2f}" for (s_, g), r in sorted(rho90.items())) + ".")
        L.append("")
    L.append("| Año | Arquero | Defensor | Medio | Atacante |")
    L.append("|---|---|---|---|---|")
    for s_ in sorted({s for s, _ in det90}):
        celdas = []
        for gr in ("ARQ", "DEF", "MED", "ATA"):
            xs = [(d["base"], n_, d) for (ss, n_), d in det90.items() if ss == s_ and d["gr"] == gr and d.get("lugar") == 1]
            celdas.append(f"{nombre_corto(xs[0][1])} ({xs[0][2]['club']}) {xs[0][0]:.0f}" if xs else "—")
        L.append(f"| {s_} | " + " | ".join(celdas) + " |")
    L.append("")

open(SALIDA, "w").write("\n".join(L) + "\n")
print(f"{len(detalle)} temporadas de jugadores; informe en {SALIDA}")
