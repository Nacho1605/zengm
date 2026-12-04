# Una tanda de jugadores históricos para cargar en el archivo (fase 3; la
# primera, pedida por el usuario el 02/12/2026: "Acepto" arrancar con los 14
# grandes de la propuesta). Solo lee las planillas; escribe la tanda, que
# carga tools/argentina/historicos.ts. Uso:
#
#   python3 tools/argentina/revision-datos.py ARCHIVO.json D.json
#   python3 tools/argentina/historicos-tanda.py D.json JUGADORES_1932_1966.xlsx ANUARIOS_1967_1989.xlsx SALIDA.json \
#       [--formaciones GOLES_FORMACIONES_1967_1989.xlsx] [--metodo-02-12] [--tanda 2]
#
# --tanda 2: las leyendas de la base retiradas hasta 1990 (sin la opción, la
# tanda 1: los 14 grandes).
#
# Desde el 04/12/2026 (pedido del usuario, sin aplicar todavía a la tanda 1):
# - con --formaciones, los de campo de 1967-1989 se comparan con los de su
#   línea ese año, con el puesto de la parte 3 (como los cuadros de
#   historicos-ovr-temporada.py), en lugar de contra los de 1966;
# - sin "montaña rusa" (el usuario: "no me molesta la fluctuación de OVR,
#   pero evitemos el efecto rollercoaster"; Zárate 60, 79 y 56 en tres
#   años): la serie se suaviza con un ajuste por mínimos cuadrados que pesa
#   cada temporada por sus partidos (al cuadrado, sobre 30), castiga poco los
#   saltos (0,1, dividido por los años entre una temporada y otra) y más el
#   zigzag, subir y bajar (o bajar y subir) seguido (0,3); y ningún salto
#   pasa de 8 puntos por año (8 + 3 por año de hueco, hasta 20). Las
#   temporadas con pocos partidos siguen a sus vecinas; los picos de las
#   temporadas completas bajan poco y los años buenos de a varios (dos picos,
#   como Bochini) quedan. En los 9.137 jugadores de 1932-1989, las subidas y
#   bajadas seguidas de más de 6 puntos pasan de 4.528 a 10. Reemplaza el
#   suavizado de las de menos de 15 partidos;
# - la carrera pesa (el usuario: "si un jugador puede mantenerse por años en
#   la liga, debe ser mejor que aquel que solo se mantiene 10 partidos"):
#   1,5 puntos por cada vez que se duplican los partidos de la carrera (en las
#   planillas) sobre 150, de -4 a +2. Sin descuento si la carrera toca un
#   borde de las planillas (jugó en 1932 o en 1989: puede seguir afuera de
#   ellas).
# --metodo-02-12 arma como la tanda 1 (02/12): sin nada de esto.
#
# De cada jugador:
# - carrera: una fila por temporada y club, de las planillas de los anuarios
#   (1932-1966 todos los torneos; 1967-1989 solo los campeonatos, como las
#   tablas, con las filas que la planilla junta con otro torneo, como
#   "Campeonato Metropolitano + Petit Torneo"): partidos, titular, entró y
#   goles;
# - OVR de cada temporada: el de historicos-ovr-temporada.py (contra los de su
#   línea ese año, a la escala de hoy, más la jerarquía de
#   historicos/jerarquia.json). Las temporadas con menos de 15 partidos se
#   suavizan: pesan sus partidos sobre 15, y el resto lo pone el promedio de
#   sus temporadas completas más cercanas (antes y después). Los jugadores de
#   campo en 1967-1989 (sin puestos hasta la parte 3): contra los de su línea
#   de 1966;
# - puesto: el lugar en las formaciones de 1932-1966 (arqueros, los marcados
#   en la planilla);
# - nacimiento: el de leyendas.json o, si no, debut a los 20 (estimado);
# - altura (aceptado por el usuario el 02/12): la de hoy de su puesto (los
#   planteles 2026), menos 5 cm si debutó hasta 1966 y 3 cm si después, más
#   una diferencia fija de cada uno de -3 a +3 cm (de su nombre); las leyendas
#   que ya están en el archivo conservan la suya;
# - draft: el club de su debut en Primera y el año de antes (desde el 04/12/2026;
#   antes, el año del debut); los extranjeros (país en la
#   tabla de goleadores históricos del usuario), sin draft.
import hashlib
import json
import os
import runpy
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
D_JSON, PLANILLA_A, PLANILLA_B, SALIDA = sys.argv[1:5]
_ARGS = sys.argv[5:]
FORMACIONES = _ARGS[_ARGS.index("--formaciones") + 1] if "--formaciones" in _ARGS else None
METODO_0212 = "--metodo-02-12" in _ARGS
if METODO_0212 and FORMACIONES:
    raise SystemExit("--metodo-02-12 va sin --formaciones")
NUMERO = int(_ARGS[_ARGS.index("--tanda") + 1]) if "--tanda" in _ARGS else 1

# Los de la tanda: nombre del anuario, nombre y apellido en el juego (los de la
# tabla de goleadores históricos del usuario cuando están; los demás, como los
# nombró el usuario)
TANDA = [
    ("ERICO, Arsenio Pastor", "Arsenio", "Erico"),
    ("MORENO, José Manuel", "José Manuel", "Moreno"),
    ("LABRUNA, Angel Amadeo", "Ángel", "Labruna"),
    ("PEDERNERA, Adolfo Alfredo", "Adolfo", "Pedernera"),
    ("PONTONI, René Alejandro", "René", "Pontoni"),
    ("MARTINO, Fioramonte Rinaldo", "Rinaldo", "Martino"),
    ("DI STEFANO, Alfredo Stéfano", "Alfredo", "Di Stéfano"),
    ("SANFILIPPO, José Francisco", "José", "Sanfilippo"),
    ("ZARATE, Roberto Héctor", "Roberto", "Zárate"),
    ("SALOMON, José", "José", "Salomón"),
    ("SOSA, Carlos Adolfo", "Carlos", "Sosa"),
    ("PESCIA, Natalio Agustín", "Natalio", "Pescia"),
    ("CARRIZO, Amadeo Raúl", "Amadeo", "Carrizo"),
    ("FILLOL, Ubaldo Matildo", "Ubaldo", "Fillol"),
]
# Tanda 2 (04/12/2026, el usuario: "Sí, carga solo a los que se retiraron
# hasta 1990"): las leyendas de la base retiradas hasta 1990 (Fillol ya está
# en la tanda 1), con el nombre del juego (leyendas.json). Bochini (1991),
# Maradona, Kempes, Francescoli y los demás que siguieron después de 1990
# esperan: su carrera de los anuarios termina en 1989 y en el archivo
# quedarían sin sus últimos años.
TANDA_2 = [
    ("PASTORIZA, José Omar", "José", "Pastoriza"),
    ("PERFUMO, Roberto Alfredo", "Roberto", "Perfumo"),
    ("VERON, Juan Ramón", "Juan Ramón", "Verón"),
    ("YAZALDE, Héctor Casimiro", "Héctor", "Yazalde"),
    ("BRINDISI, Miguel Angel", "Miguel Ángel", "Brindisi"),
    ("SCOTTA, Néstor Leonel", "Néstor", "Scotta"),
    ("ALONSO, Norberto Osvaldo", "Norberto", "Alonso"),
    ("GATTI, Hugo Orlando", "Hugo Orlando", "Gatti"),
    ("SCOTTA, Héctor Horacio", "Héctor", "Scotta"),
    ("PASSARELLA, Daniel Alberto", "Daniel Alberto", "Passarella"),
]
if NUMERO == 2:
    TANDA = TANDA_2
elif NUMERO != 1:
    raise SystemExit(f"No hay tanda {NUMERO}")
PAISES = {"ARG": "Argentina", "PAR": "Paraguay", "URU": "Uruguay", "CHI": "Chile", "BRA": "Brasil", "PER": "Perú"}

argv = sys.argv
sys.argv = [argv[0], D_JSON, PLANILLA_A, os.devnull, "--anuarios", PLANILLA_B] + (["--formaciones", FORMACIONES] if FORMACIONES else [])
g = runpy.run_path(str(RAIZ / "tools/argentina/historicos-ovr-temporada.py"))
sys.argv = argv
detalle, arq, JUG, JA, CAMP = g["detalle"], g["arq"], g["JUG"], g["JA"], g["CAMP"]
temporada, valores, REF, GRUPO, G, PUESTO = g["temporada"], g["valores"], g["REF"], g["GRUPO"], g["G"], g["PUESTO"]
modelo, gpm, gpm26, ppg, camp, CLUBES = g["modelo"], g["gpm"], g["gpm26"], g["ppg"], g["camp"], g["CLUBES"]
lugares, leyendas, debut, JER, REGULAR = g["lugares"], g["leyendas"], g["debut"], g["JER"], g["REGULAR"]
det67 = g.get("det67", {})


def suavizar(serie, lam=0.1, zigzag=0.3, salto=8, plena=30):
    """Serie [(temporada, valor, partidos)] → valores sin "montaña rusa".

    Mínimos cuadrados: cada temporada pesa (partidos/30)² (tope 1, piso
    0,05²); cada salto entre temporadas cuesta lam/años de distancia y cada
    zigzag (subir y bajar seguido), zigzag/años. Después, ningún salto pasa
    de `salto` puntos por año (+3 por año de hueco, hasta 20): se acercan las
    dos puntas, más la de menos partidos."""
    n = len(serie)
    if n < 2:
        return [float(v) for _, v, _ in serie]
    ss = np.array([x[0] for x in serie])
    v = np.array([x[1] for x in serie], float)
    w = np.clip(np.array([x[2] for x in serie], float) / plena, 0.05, 1.0) ** 2
    A = np.diag(w)
    for i in range(n - 1):
        c = lam / (ss[i + 1] - ss[i])
        A[i, i] += c
        A[i + 1, i + 1] += c
        A[i, i + 1] -= c
        A[i + 1, i] -= c
    for i in range(1, n - 1):
        r = np.zeros(n)
        r[i - 1], r[i], r[i + 1] = 1, -2, 1
        A += zigzag / max(ss[i] - ss[i - 1], ss[i + 1] - ss[i]) * np.outer(r, r)
    x = np.linalg.solve(A, w * v)
    for _ in range(1000):
        listo = True
        for i in range(n - 1):
            tope = min(salto + 3 * (ss[i + 1] - ss[i] - 1), 20)
            d = x[i + 1] - x[i]
            if abs(d) > tope + 1e-9:
                listo = False
                e = (abs(d) - tope) * np.sign(d)
                x[i] += e * w[i + 1] / (w[i] + w[i + 1])
                x[i + 1] -= e * w[i] / (w[i] + w[i + 1])
        if listo:
            break
    return [float(y) for y in x]


def por_carrera(pj_total, primera, ultima):
    """Lo que suma la carrera: 1,5 por cada vez que se duplican sus partidos
    sobre 150, de -4 a +2; sin descuento si toca un borde de las planillas."""
    L = 1.5 * np.log2(max(pj_total, 1) / 150)
    if primera <= 1932 or ultima >= 1989:
        L = max(L, 0.0)
    return float(min(max(L, -4.0), 2.0))
LEY = json.load(open(DATOS / "leyendas.json"))["jugadores"]
GOLEADORES = {gl["jugador"]: gl for gl in json.load(open(DATOS / "conversion/goleadores-historicos.json"))["goleadores"]}

# Altura de hoy por puesto (planteles 2026; el puesto de Transfermarkt, con
# la equivalencia de ratings-futbol.ts)
TM = {"Portero": "C", "Defensa central": "FC", "Lateral derecho": "GF", "Lateral izquierdo": "GF", "Pivote": "G",
      "Mediocentro": "SG", "Interior derecho": "SG", "Interior izquierdo": "SG", "Mediocentro ofensivo": "PG",
      "Mediapunta": "PG", "Extremo derecho": "SF", "Extremo izquierdo": "SF", "Delantero centro": "F"}
alturas = defaultdict(list)
for f in (DATOS / "planteles").glob("*.json"):
    for j in json.load(open(f))["jugadores"]:
        if j.get("altura") and j.get("pos") and not j.get("prospecto"):
            alturas[TM[j["pos"]]].append(j["altura"] * 100)
alturas["PF"] = alturas["FC"]
ALTURA = {p: float(np.mean(v)) for p, v in alturas.items()}


def diferencia(nombre):
    # -3 a +3 cm, siempre la misma para el mismo nombre
    return int(hashlib.sha256(nombre.encode()).hexdigest(), 16) % 7 - 3


# 1966 por línea: para los de campo en 1967-1989 (sin puestos)
ref1966 = {}
for (s, gr), xs in valores.items():
    if s == 1966:
        reg = [v for v, _, pj in xs if pj >= REGULAR]
        ref1966[gr] = (float(np.mean(reg)), float(np.std(reg)))

tanda = []
for anuario, nombre, apellido in TANDA:
    es_arquero = any(r[3] == anuario and r[5] == "Arquero" for r in JA)
    # Carrera: temporada y club
    carrera = defaultdict(lambda: {"pj": 0, "titular": 0, "entro": 0, "goles": 0})
    for r in JUG:
        if r[3] == anuario:
            c = carrera[(r[0], r[2])]
            c["pj"] += r[6] or 0
            c["titular"] += r[7] or 0
            c["entro"] += r[8] or 0
            c["goles"] += r[9] or 0
    for r in JA:
        if r[3] == anuario and g["campeonato"](r[1]):
            c = carrera[(temporada(r[0], g["campeonato"](r[1])), r[2])]
            c["pj"] += r[6] or 0
            c["titular"] += r[7] or 0
            c["entro"] += r[8] or 0
            c["goles"] += r[9] or 0
    filas = []
    for (s, club), c in sorted(carrera.items()):
        if c["pj"] == 0:
            continue
        if club not in CLUBES:
            raise SystemExit(f"{anuario}: club sin abreviatura: {club}")
        filas.append({"temporada": s, "club": CLUBES[club], "clubAnuario": club, **c})
    if not filas:
        raise SystemExit(f"{anuario}: sin carrera en las planillas")

    # Puesto
    if es_arquero:
        pos = "C"
    elif anuario in lugares:
        pos = PUESTO[lugares[anuario].most_common(1)[0][0]]
    else:
        # Solo 1967-1989: el puesto que más ocupó en la parte 3, por partidos
        cuenta = Counter()
        for (s, n), d in det67.items():
            if n == anuario and d.get("pos"):
                cuenta[d["pos"]] += d["pj"]
        if not cuenta:
            raise SystemExit(f"{anuario}: sin puesto (falta --formaciones o nunca fue titular)")
        pos = cuenta.most_common(1)[0][0]
    ley = next((e for e in LEY if e.get("nombreAnuario") == anuario), None)
    # Las leyendas de la base conservan su puesto (el del archivo del usuario;
    # desde la tanda 2): el de las planillas puede ser el de los "halves" de
    # 1932-1966 o el lugar de la formación, no el que jugaba
    pos_anuarios = pos
    if ley:
        pos = ley["pos"]
    gr = GRUPO[G[pos]]
    deb = min(f["temporada"] for f in filas)
    nac = ley["nacimiento"] if ley else deb - 20

    # OVR por temporada
    temporadas = {}
    for s in sorted({f["temporada"] for f in filas}):
        pj = sum(f["pj"] for f in filas if f["temporada"] == s)
        tit = sum(f["titular"] for f in filas if f["temporada"] == s)
        entro = sum(f["entro"] for f in filas if f["temporada"] == s)
        goles = sum(f["goles"] for f in filas if f["temporada"] == s)
        jer = JER.get(anuario, {}).get("jerarquia", 0)
        como = "contra los de su línea ese año"
        if (s, anuario) in detalle and "base" in detalle[(s, anuario)]:
            base = detalle[(s, anuario)]["base"]
        elif es_arquero and (s, anuario) in arq:
            base = arq[(s, anuario)]["base"]
        elif (s, anuario) in det67 and "base" in det67[(s, anuario)]:
            base = det67[(s, anuario)]["base"]
            como = "contra los de su línea ese año (puesto de la parte 3)"
        else:
            # De campo en 1967-1989: su valor contra los de su línea de 1966
            club = max((f for f in filas if f["temporada"] == s), key=lambda f: f["pj"])["clubAnuario"]
            t34 = min(tit, 34)
            e34 = min(entro, max(34 - t34, 0))
            gol = goles * (t34 + e34) / max(pj, 1) * gpm26 / gpm.get(s, gpm26)
            c = camp.get(s, {})
            copa = 0.8 if c.get("campeon") == CLUBES.get(club) else 0.2 if CLUBES.get(club) in c.get("subcampeon", []) else 0.0
            v = modelo(dict(g=G[pos], edad=s - nac, pj=t34 + e34, min=t34 * 90 + e34 * 25, entro=e34, goles=gol, medio=False, ppg=ppg.get((s, club), 1.38), copa=copa))
            mu, sd = ref1966[gr]
            base = REF[gr][0] + (v - mu) / sd * REF[gr][1]
            como = "contra los de su línea de 1966 (sin puestos en 1967-1989)"
        t34 = min(tit, 34)
        e34 = min(entro, max(34 - t34, 0))
        temporadas[s] = {
            "temporada": s,
            "pj": pj,
            "base": round(base, 1),
            "jerarquia": jer,
            "calculado": round(base + jer, 1),
            "como": como,
            # Para la forma de los ratings: minutos y goles en la escala de 2026
            "min": t34 * 90 + e34 * 25,
            "golesForma": round(goles * (t34 + e34) / max(pj, 1) * gpm26 / gpm.get(s, gpm26)),
        }
    if not METODO_0212:
        orden = sorted(temporadas)
        suave = suavizar([(s, temporadas[s]["calculado"], temporadas[s]["pj"]) for s in orden])
        L = por_carrera(sum(f["pj"] for f in filas), min(orden), max(orden))
        for s, y in zip(orden, suave):
            t = temporadas[s]
            t["suavizado"] = round(y, 1)
            t["carrera"] = round(L, 1)
            t["ovr"] = max(round(y + L), 25)
    # Hasta la tanda 1 (02/12): suavizado de las temporadas con menos de 15
    # partidos, sin la carrera
    completas = [s for s, t in temporadas.items() if t["pj"] >= REGULAR]
    for s, t in temporadas.items():
        if not METODO_0212:
            continue
        if t["pj"] >= REGULAR or not completas:
            t["ovr"] = round(t["calculado"])
            continue
        antes = [x for x in completas if x < s]
        despues = [x for x in completas if x > s]
        vecinas = ([temporadas[max(antes)]["calculado"]] if antes else []) + ([temporadas[min(despues)]["calculado"]] if despues else [])
        w = t["pj"] / REGULAR
        t["ovr"] = round(w * t["calculado"] + (1 - w) * float(np.mean(vecinas)))
        t["suavizada"] = True
    for t in temporadas.values():
        t["ovr"] = max(t["ovr"], 25)

    gol = GOLEADORES.get(f"{nombre} {apellido}")
    pais = PAISES[gol["pais"]] if gol else "Argentina"
    entrada = {
        "anuario": anuario,
        "nombre": nombre,
        "apellido": apellido,
        "pais": pais,
        "pos": pos,
        "nacimiento": nac,
        "temporadas": [temporadas[s] for s in sorted(temporadas)],
        "carrera": filas,
        "retiro": max(temporadas),
    }
    if pos_anuarios != pos:
        entrada["posAnuarios"] = pos_anuarios
    if ley:
        entrada["pid"] = ley["pid"]
        # El retiro del archivo, salvo que haya jugado después en las planillas
        # (temporadas partidas: el año en que terminan; Gatti, 1 partido en
        # 1988/89, retiro 1988 en la base → 1989)
        entrada["retiro"] = max(ley["retiro"], max(temporadas))
        if entrada["retiro"] != ley["retiro"]:
            entrada["retiroBase"] = ley["retiro"]
    else:
        entrada["nacimientoEstimado"] = True
        entrada["altura"] = round(ALTURA[pos] - (5 if deb <= 1966 else 3) + diferencia(anuario))
        entrada["alturaEstimada"] = True
        primera = min(filas, key=lambda f: (f["temporada"], -f["pj"]))
        # Draft: el año de antes del debut, como la regla del archivo (debut en
        # 2026 → draft 2025); el usuario corrigió así los 14 de la tanda 1 en el
        # juego (04/12/2026, historicos/desde-juego.json). Hasta la tanda 1, el
        # año del debut.
        entrada["draft"] = {"club": None if pais != "Argentina" else primera["club"], "anio": deb - 1}
    tanda.append(entrada)
    serie = ", ".join(f"{t['temporada']} {t['ovr']}{'*' if t.get('suavizada') else ''}" for t in entrada["temporadas"])
    print(f"{nombre} {apellido} ({pos}, {nac}{'?' if not ley else ''}, {entrada.get('altura', 'altura del archivo')} cm): {serie}")

NOTA_TANDA = {
    2: " Segunda tanda (04/12/2026, el usuario: 'Sí, carga solo a los que se retiraron hasta 1990'): las leyendas de la base retiradas hasta 1990, con su puesto del archivo ('posAnuarios': el de las planillas, si es otro).",
}
json.dump(
    {
        "_nota": "Tanda de jugadores históricos (fase 3), la arma tools/argentina/historicos-tanda.py con las planillas de los anuarios del usuario y la carga tools/argentina/historicos.ts. Primera tanda (02/12/2026): los 14 grandes de la propuesta de OVR por temporada (fase3/historicos-ovr-propuesta-2026-12-02.md). 'ovr' de cada temporada: base contra los de su línea ese año + jerarquía; '*suavizada': menos de 15 partidos. Altura y nacimiento estimados donde dice (aceptado por el usuario: las alturas no se consiguen)."
        if METODO_0212
        else "Tanda de jugadores históricos (fase 3), la arma tools/argentina/historicos-tanda.py con las planillas de los anuarios del usuario y la carga tools/argentina/historicos.ts. 'ovr' de cada temporada (método del 04/12/2026): 'calculado' (base contra los de su línea ese año + jerarquía), 'suavizado' (sin montaña rusa: pesa cada temporada por sus partidos) y 'carrera' (lo que suman o restan los partidos de toda la carrera). Altura y nacimiento estimados donde dice (aceptado por el usuario: las alturas no se consiguen)."
        + NOTA_TANDA.get(NUMERO, ""),
        "jugadores": tanda,
    },
    open(SALIDA, "w"),
    ensure_ascii=False,
    indent="\t",
)
print(f"{len(tanda)} jugadores en {SALIDA}")
