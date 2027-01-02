# Una tanda de jugadores históricos para cargar en el archivo (fase 3; la
# primera, pedida por el usuario el 02/12/2026: "Acepto" arrancar con los 14
# grandes de la propuesta). Solo lee las planillas; escribe la tanda, que
# carga tools/argentina/historicos.ts. Uso:
#
#   python3 tools/argentina/revision-datos.py ARCHIVO.json D.json
#   python3 tools/argentina/historicos-tanda.py D.json JUGADORES_1932_1966.xlsx ANUARIOS_1967_1989.xlsx SALIDA.json \
#       [--formaciones GOLES_FORMACIONES_1967_1989.xlsx] [--metodo-02-12] [--tanda 2|3|4|5]
#       [--1931 ANUARIO_1931.xlsx] [--1990 ANUARIOS_EL_GRAFICO_1989_1997.xlsx] [--tanda 6]
#
# --1990 (desde la v3.8.0, 18/12/2026; el usuario: "¡Han aparecido nuevos
# anuarios!" y "Hacé el armado del nuevo archivo con los nuevos anuarios"): los
# anuarios de El Gráfico de 1989-90 a 1996-97 (1991-92 desde el 19/12/2026), con
# tools/argentina/anuario_eg.py. A los históricos que siguen en esos años
# (historicos/eg-enlaces.json, de anuarios-eg-enlaces.py) se les suman sus
# temporadas, con el OVR de historicos-ovr-temporada.py (contra los de su
# línea ese año, como 1967-1989) y el puesto de cada una ("posEG"); los
# nuevos van a la tanda 6 (--tanda 6), después de todos los demás: así ningún
# pid cambia. Con los anuarios hasta 1997, el borde de la carrera (sin
# descuento) es 1997, y también 1991 y 1993 (falta 1991-92); 1989 lo sigue
# siendo: el que no sigue en 1989-90 queda como estaba (muchos se fueron
# afuera, como Balbo a Italia: no es un dato nuevo sobre ellos).
#
# --1931 (07/12/2026; el usuario: "Este es, oficialmente, el COMIENZO de la
# historia de la liga: la primera temporada"): el anuario de 1931, con las
# mismas hojas que la planilla de 1932-1966. A los que siguieron jugando se
# les suma la temporada 1931 (conservan su nacimiento estimado y su puesto de
# carrera: el debut a los 20 cuenta desde 1932); los que solo jugaron en 1931
# (o en 1931 y, después de un hueco de 10 años, otro con el mismo nombre)
# van a la tanda 5 (--tanda 5), al final: así ningún pid cambia. Draft: nunca
# antes de 1931 (el usuario: "no tiene que haber ningún jugador real ni nada
# por el estilo que esté fuera del rango 1931–2026").
#
# --tanda 2: las leyendas de la base retiradas hasta 1990 (sin la opción, la
# tanda 1: los 14 grandes).
# --tanda 4 (07/12/2026): las leyendas de la base que siguieron después de 1990
# (Bochini, Maradona, Kempes...), con su carrera de los anuarios hasta 1989.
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
import math
import os
import re
import runpy
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anuario_unir import filas as unir_filas  # noqa: E402 (los 11 brasileños, 10/12/2026)

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
D_JSON, PLANILLA_A, PLANILLA_B, SALIDA = sys.argv[1:5]
_ARGS = sys.argv[5:]
FORMACIONES = _ARGS[_ARGS.index("--formaciones") + 1] if "--formaciones" in _ARGS else None
METODO_0212 = "--metodo-02-12" in _ARGS
if METODO_0212 and FORMACIONES:
    raise SystemExit("--metodo-02-12 va sin --formaciones")
NUMERO = int(_ARGS[_ARGS.index("--tanda") + 1]) if "--tanda" in _ARGS else 1
A1931 = _ARGS[_ARGS.index("--1931") + 1] if "--1931" in _ARGS else None
EG = _ARGS[_ARGS.index("--1990") + 1] if "--1990" in _ARGS else None
if NUMERO == 6 and not EG:
    raise SystemExit("--tanda 6 va con --1990")
PRIMERA = 1931  # la primera temporada de la liga
# Los bordes de las planillas (sin descuento por la carrera, por_carrera): el
# último año con anuarios (hasta el 19/12/2026 también los pegados a 1991-92,
# que faltaba: FALTA = {1992}; desde entonces está, de las fichas de partido)
ULTIMO = json.load(open(RAIZ / "data/argentina/historicos/ultima-temporada.json"))["ultima"] if EG else 1989
FALTA = set()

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
# Tanda 4 (07/12/2026; el usuario, con su lista de premios 1967-1989: "hay
# jugadores que no están cargados en el archivo (cárgalos)"): las leyendas de
# la base que siguieron jugando después de 1990, que esperaban desde la tanda 2.
# Su carrera de las planillas llega hasta 1989; conservan el retiro de la base
# (los años de después quedan sin filas, como los de afuera)
TANDA_4 = [
    ("BOCHINI, Ricardo Enrique", "Ricardo", "Bochini"),
    ("KEMPES, Mario Alberto", "Mario Alberto", "Kempes"),
    ("ALZAMENDI, Antonio", "Antonio", "Alzamendi"),
    ("MARADONA, Diego Armando", "Diego", "Maradona"),
    ("PAZ, Rubén Walter", "Rubén", "Paz"),
    ("SIMON, Juan Ernesto", "Juan", "Simón"),
    ("DA SILVA, Jorge Orosman", "Jorge", "Da Silva"),
    ("FRANCESCOLI, Enzo", "Enzo", "Francescoli"),
    ("RUGGERI, Oscar Alfredo", "Oscar", "Ruggeri"),
    ("BATISTA, Sergio Daniel", "Sergio", "Batista"),
    ("BURRUCHAGA, Jorge Luis", "Jorge", "Burruchaga"),
    ("ENRIQUE, Héctor Adolfo", "Héctor", "Enrique"),
    ("GOYCOCHEA, Sergio Javier", "Sergio", "Goycochea"),
    ("ENRIQUE, Carlos Alberto", "Carlos", "Enrique"),
    ("CHILAVERT, José Luis Félix", "José Luis Félix", "Chilavert"),
    ("ISLAS, Luis Alberto", "Luis", "Islas"),
    ("SOÑORA, Diego Luis", "Diego", "Soñora"),
    ("ACOSTA, Alberto Federico", "Alberto", "Acosta"),
    ("DA SILVA, Rubén Fernando", "Rubén", "Da Silva"),
    ("FABBRI, Néstor Ariel", "Néstor", "Fabbri"),
    ("MAC ALLISTER, Carlos Javier", "Carlos", "Mac Allister"),
    ("MEDINA BELLO, Ramón Ismael", "Ramón Ismael", "Medina Bello"),
    ("TROTTA, Roberto Luis", "Roberto", "Trotta"),
    ("REDONDO, Fernando Carlos", "Fernando", "Redondo"),
]
# Nombres mal escritos en la planilla (tanda 3; el usuario, 07/12/2026: "Pedro
# Alexi González es en realidad Pedro Alexis –con "s"–; está mal escrito"): el
# nombre de pila corregido. El de antes queda como "semilla" (el azar de sus
# ratings y sus números no cambia, como los nombres corregidos de los planteles)
# Desde la v3.5.18 (el usuario, 07/12/2026, en su lista de la página de
# retirados: "Cambiar el nombre a 'Norberto Méndez'", "sin 'Alejandro'", "sin
# 'Ángel'", "sin 'José'", "sin 'Dionisio'", "sin 'Joaquín'", "sin 'Antonio'"):
# el nombre de pila con el que se lo conoce.
NOMBRE_CORREGIDO = {
    "GONZALEZ, Pedro Alexi": "Pedro Alexis",
    "MENDEZ, Norberto Doroteo": "Norberto",
    "ALFARO MORENO, Carlos Alejandro": "Carlos",
    "ONEGA, Ermindo Angel": "Ermindo",
    "FISCHER, Rodolfo José": "Rodolfo",
    "MASCHIO, Humberto Dionisio": "Humberto",
    "MICHELI, Rodolfo Joaquín": "Rodolfo",
    "VARALLO, Francisco Antonio": "Francisco",
    # Lista de la página de retirados del 07/12 (la segunda): desde la v3.5.19,
    # con el apellido si cambia (tilde, grafía o el anuario lo cortó mal)
    "BELLO, Blas Fernando": {"nombre": "Fernando", "apellido": "Bello"},
    "MANTEGARI, Oscar Hernán": {"nombre": "Oscar", "apellido": "Mantegari"},
    "ALBERTI, Jorge Héctor": {"nombre": "Jorge", "apellido": "Alberti"},
    "BASSO, Oscar Alberto Américo": {"nombre": "Oscar", "apellido": "Basso"},
    "LECEA, Fermín Díaz de": {"nombre": "Fermín", "apellido": "Díaz de Lecea"},
    "LEGUIZAMON, Raúl Osvaldo": {"nombre": "Raúl", "apellido": "Leguizamón"},
    "RATTIN, Antonio Ubaldo": {"nombre": "Antonio", "apellido": "Rattín"},
    "YACONO, Norberto Antonio": {"nombre": "Norberto", "apellido": "Yácono"},
    "CUPER, Héctor Raúl": {"nombre": "Héctor", "apellido": "Cúper"},
    "DELLACHA, Pedro Rodolfo": {"nombre": "Pedro", "apellido": "Dellacha"},
    "RAMOS DELGADO, José Manuel": {"nombre": "José", "apellido": "Ramos Delgado"},
    "THEILER, Jorge Walter": {"nombre": "Jorge", "apellido": "Theiler"},
    "ORLANDO Pecanha de Carvalho": {"nombre": "Orlando", "apellido": "Peçanha"},
    "ETCHEGARAY, Marcelo Edmundo Oscar": {"nombre": "Marcelo", "apellido": "Echegaray"},
    "MELENDEZ, Julio Guillermo": {"nombre": "Julio", "apellido": "Meléndez"},
    "PAUTASSO, Jorge Remigio": {"nombre": "Jorge", "apellido": "Pautasso"},
    "DA GUIA, Domingos Antonio": {"nombre": "Domingos", "apellido": "Da Guia"},
    "MADURGA, Norberto Rubén": {"nombre": "Norberto", "apellido": "Madurga"},
    "MAZZONI, Carlos Alberto Santos": {"nombre": "Carlos", "apellido": "Mazzoni"},
    "MALBERNAT, Oscar Miguel": {"nombre": "Oscar", "apellido": "Malbernat"},
}
# Desde la v3.5.19 (el usuario, 07/12/2026: "A partir de ahora podremos editar
# directamente el nombre y apellido del jugador sin tener que anotarlo en
# notas"): los que corrige en la página de retirados, en historicos/nombres.json
# (los escribe retirados-lista.ts), por el nombre del anuario o, si es uno solo
# de los homónimos, "ANUARIO#N" (N: su "homonimo" en la tanda)
NOMBRES_USUARIO = json.load(open(RAIZ / "data/argentina/historicos/nombres.json"))["jugadores"]
for _k, _v in NOMBRES_USUARIO.items():
    if "#" not in _k:
        NOMBRE_CORREGIDO[_k] = {"nombre": _v["nombre"], "apellido": _v["apellido"]}
TANDA_1 = TANDA
if NUMERO == 2:
    TANDA = TANDA_2
elif NUMERO == 4:
    TANDA = TANDA_4
elif NUMERO in (3, 5) and not FORMACIONES:
    raise SystemExit("Las tandas 3 y 5 van con --formaciones")
elif NUMERO == 5 and not A1931:
    raise SystemExit("La tanda 5 va con --1931")
elif NUMERO == 6:
    if not FORMACIONES:
        raise SystemExit("La tanda 6 va con --formaciones (--1990 lo pide)")
    TANDA = []  # (la arma más abajo, con los nuevos de El Gráfico)
elif NUMERO not in (1, 3, 4, 5):
    raise SystemExit(f"No hay tanda {NUMERO}")
PAISES = {"ARG": "Argentina", "PAR": "Paraguay", "URU": "Uruguay", "CHI": "Chile", "BRA": "Brasil", "PER": "Perú", "ESP": "España", "COL": "Colombia", "BOL": "Bolivia", "ECU": "Ecuador", "ITA": "Italia", "VEN": "Venezuela"}

argv = sys.argv
sys.argv = [argv[0], D_JSON, PLANILLA_A, os.devnull, "--anuarios", PLANILLA_B] + (["--formaciones", FORMACIONES] if FORMACIONES else []) + (["--1931", A1931] if A1931 else []) + (["--1990", EG] if EG else [])
g = runpy.run_path(str(RAIZ / "tools/argentina/historicos-ovr-temporada.py"))
sys.argv = argv
detalle, arq, JUG, JA, CAMP = g["detalle"], g["arq"], g["JUG"], g["JA"], g["CAMP"]
temporada, valores, REF, GRUPO, G, PUESTO = g["temporada"], g["valores"], g["REF"], g["GRUPO"], g["G"], g["PUESTO"]
modelo, gpm, gpm26, ppg, camp, CLUBES = g["modelo"], g["gpm"], g["gpm26"], g["ppg"], g["camp"], g["CLUBES"]
lugares, leyendas, debut, JER, REGULAR = g["lugares"], g["leyendas"], g["debut"], g["JER"], g["REGULAR"]
# Análisis del OVR (desde el 11/12/2026, en lugar de las jerarquías; el usuario:
# "me gustaría que les quitaras las jerarquías a todos los jugadores retirados y
# volvieras a hacer un análisis extensivo en profundidad de los OVR que merece
# cada uno de ellos"): historicos/analisis-ovr.json, que escribe
# tools/argentina/analisis-ovr.py (pases de gol, lista mundial y la revisión
# de Claude). Se suma a cada temporada como la jerarquía, antes del suavizado
_ANALISIS_JSON = RAIZ / "data/argentina/historicos/analisis-ovr.json"
ANALISIS = json.load(open(_ANALISIS_JSON))["jugadores"] if _ANALISIS_JSON.exists() else {}


def analisis_de(clave, s):
    a = ANALISIS.get(clave)
    if not a:
        return 0.0
    return a.get("constante", 0) + a.get("revision", 0) + a.get("pases", {}).get(str(s), 0) + a.get("temporadas", {}).get(str(s), 0)
det67 = g.get("det67", {})
LUGARES31 = g.get("lugares31", {})
# El Gráfico 1989-90 a 1996-97 (--1990): cada temporada por el nombre de El
# Gráfico (det90), el puesto de cada uno (pos90) y quién es quién (enlaces)
det90, pos90, EG_PERSONAS = g.get("det90", {}), g.get("pos90", {}), g.get("EG_PERSONAS", {})
ENLACES_EG = g.get("ENLACES", {"enlaces": {}, "nuevos": {}})
EG_DE = defaultdict(list)  # (anuario, homonimo) del histórico -> nombres de El Gráfico
for _n, _x in ENLACES_EG["enlaces"].items():
    EG_DE[(_x["anuario"], _x["homonimo"])].append(_n)
EG_USADOS = set()


def temporadas_eg(nombres):
    """Filas de carrera y temporadas de El Gráfico de un jugador (uno o más
    nombres de El Gráfico: las grafías que la planilla no junta, como Lanari)."""
    carrera = defaultdict(lambda: {"pj": 0, "titular": 0, "entro": 0, "goles": 0, "clubAnuario": None})
    for n in nombres:
        for f in EG_PERSONAS[n]["filas"]:
            c = carrera[(f["temporada"], f["abrev"])]
            c["clubAnuario"] = f["club"]
            for k in ("pj", "titular", "entro", "goles"):
                c[k] += f[k]
    filas = [{"temporada": s, "club": ab, "clubAnuario": c["clubAnuario"], "pj": c["pj"], "titular": c["titular"], "entro": c["entro"], "goles": c["goles"], "elGrafico": True}
             for (s, ab), c in sorted(carrera.items()) if c["pj"] > 0]
    temps = {}
    for s in sorted({f["temporada"] for f in filas}):
        ds = [det90[(s, n)] for n in nombres if (s, n) in det90 and det90[(s, n)]["pj"] > 0]
        pj = sum(f["pj"] for f in filas if f["temporada"] == s)
        tit = sum(f["titular"] for f in filas if f["temporada"] == s)
        entro = sum(f["entro"] for f in filas if f["temporada"] == s)
        goles = sum(f["goles"] for f in filas if f["temporada"] == s)
        base = sum(d["base"] * d["pj"] for d in ds) / sum(d["pj"] for d in ds)
        t34 = min(tit, 34)
        e34 = min(entro, max(34 - t34, 0))
        temps[s] = {
            "temporada": s,
            "pj": pj,
            "base": round(base, 1),
            "como": "contra los de su línea ese año (El Gráfico; titularidades estimadas)",
            "min": t34 * 90 + e34 * 25,
            "golesForma": round(goles * (t34 + e34) / max(pj, 1) * gpm26 / gpm.get(s, gpm26)),
            "posEG": max(ds, key=lambda d: d["pj"])["pos"],
        }
    return filas, temps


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


# Jugaron poco en la liga ese año porque estuvieron con la Selección campeona
# (América 1957, y de ahí a Italia; Mundial 1978): conservan su OVR
POCOS_POR_LA_SELECCION = {("ANGELILLO, Antonio Valentin", 1957), ("SIVORI, Enrique Omar", 1957), ("VILLA, Ricardo Julio", 1978)}


def tope_pocos(temps, clave, minimo=10):
    """Una temporada de menos de `minimo` partidos no puede ser la mejor de la
    carrera (desde el 02/01/2027; el usuario: "Asegurate que los que no figuran
    en esta lista no estén desproporcionadamente sobrevalorados": Argüeso, 71
    por un partido en 1979 con 62 en su mejor año completo): baja hasta la mejor
    de las de `minimo` partidos o más. Quedan las que un reconocimiento de afuera
    o la Selección subió a propósito ("temporadas" del análisis: Valencia
    1978), los de POCOS_POR_LA_SELECCION y los que nunca llegaron a esa cantidad en un año."""
    llenas = [t["ovr"] for t in temps.values() if t["pj"] >= minimo]
    if not llenas:
        return
    a = ANALISIS.get(clave, {}).get("temporadas", {})
    for s, t in temps.items():
        if t["pj"] < minimo and t["ovr"] > max(llenas) and a.get(str(s), 0) <= 0 and (clave, s) not in POCOS_POR_LA_SELECCION:
            t["sinTopePocos"] = t["ovr"]
            t["ovr"] = max(llenas)


def por_carrera(pj_total, primera, ultima):
    """Lo que suma la carrera: 1,5 por cada vez que se duplican sus partidos
    sobre 150, de -4 a +2; sin descuento si toca un borde de las planillas."""
    L = 1.5 * np.log2(max(pj_total, 1) / 150)
    # (con El Gráfico, desde la v3.8.0: 1997, los años pegados al que falta y,
    # como antes, 1989: el que no sigue en 1989-90 pudo irse afuera)
    # (desde el 25/12/2026, con 1997-98: 1997 también sigue siendo borde, como
    # 1989: 1997-98 sale de otra fuente, las ediciones semanales; desde el
    # 31/12/2026, con 1998-99, también 1998; y así con cada temporada nueva)
    if primera <= 1932 or ultima >= ULTIMO or ultima in ((1989, *range(1997, ULTIMO)) if EG else (1989,)) or ultima + 1 in FALTA or primera - 1 in FALTA:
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


# Índices por jugador (desde la tanda 3: con 9.600 jugadores, recorrer las
# planillas una vez por jugador es muy lento). Mismas filas que antes: 1932-1966
# todos los torneos; 1967-1989 solo los campeonatos
CAMPEONATO = g["campeonato"]
FILAS_DE = defaultdict(list)  # nombre del anuario -> [(temporada, club, fila)]
# (los homónimos separados que jugaron a la vez, desde el 10/12/2026: sus filas
# vienen con "ANUARIO#N" de historicos-ovr-temporada.py; acá vuelven al nombre
# del anuario y SEPARAR las reparte por club)
ORIGINAL, SEPARAR_CALCULO, SEPARAR_CALCULO_DESDE = g["ORIGINAL"], g["SEPARAR_CALCULO"], g["SEPARAR_CALCULO_DESDE"]  # (más abajo, el bucle de SEPARAR usa "g" para otra cosa)
for r in JUG:
    FILAS_DE[ORIGINAL.get(r[3], r[3])].append((r[0], r[2], r))
for r in JA:
    c = CAMPEONATO(r[1])
    if c:
        # (también las de 1967-1989 pueden venir con "ANUARIO#N": Juan José
        # López, 10/12/2026)
        FILAS_DE[ORIGINAL.get(r[3], r[3])].append((temporada(r[0], c), r[2], r))
ARQ_JA = {r[3] for r in JA if r[5] == "Arquero"}
DET67_DE = defaultdict(dict)
for (s, n), d in det67.items():
    DET67_DE[n][s] = d
val67, por_anio, REF67, GRUPO67 = g.get("val67", {}), g.get("por_anio", {}), g.get("REF67", {}), g.get("GRUPO67", {})
# La vara de cada año, con la planilla sin juntar a nadie (historicos/unir.json,
# desde el 10/12/2026: juntar a dos no mueve a nadie más)
if g.get("VARA"):
    valores, por_anio, val67 = g["VARA"]["valores"], g["VARA"]["por_anio"] or {}, g["VARA"]["val67"] or {}
# 1966 por línea: sin --formaciones (--metodo-02-12), los de campo en
# 1967-1989 se comparan con los de 1966 (no había puestos)
ref1966 = {}
for (s, gr), xs in valores.items():
    if s == 1966:
        reg = [v for v, _, pj in xs if pj >= REGULAR]
        ref1966[gr] = (float(np.mean(reg)), float(np.std(reg)))
HUECO = 10  # años sin jugar a partir de los cuales es otro jugador (homónimo)
# Homónimos con un hueco más corto (desde el 10/12/2026): el año en que empieza
# el segundo. Vicente de la Mata (padre, hasta 1952) y Vicente de la Mata II
# (1961-1970; el usuario: "es la misma persona que Vicente de la Mata (1947)";
# la planilla de 1932-1966 lo escribe "(h)", unir.json lo junta). Su cálculo,
# aparte: SEPARAR_CALCULO_DESDE en historicos-ovr-temporada.py
CORTES = {"DE LA MATA, Vicente": 1961}


def anios_con_pj(n):
    return sorted({s for s, _, r in FILAS_DE[n] if (r[6] or 0) > 0})


# --1931: los que solo jugaron en 1931, o en 1931 y después de un hueco (otro
# jugador con el mismo nombre): la tanda 5. Las otras tandas no toman su 1931
SOLO31 = {n for n in FILAS_DE if (a := anios_con_pj(n)) and a[0] == PRIMERA and (len(a) == 1 or a[1] - PRIMERA >= HUECO)}
# Homónimos que el hueco no separa, por grupos de clubes (abreviaturas del
# archivo). El usuario, 06/12/2026: "Son cuatro Miguel Ángel Rodríguez
# distintos. Uno con carrera en RIV, BOC, FCO y PLA, otro con carrera solo en
# INS, otro con carrera solo en AJA, y el último en GEM, INR y CAE". CAR
# (Racing de Córdoba, 1978, que no nombró) va con el de Instituto: misma
# ciudad y el año anterior a su llegada.
# Desde la v3.5.10 (el usuario, 06/12/2026, sobre los ocho candidatos que le
# pasó Claude: "No hace falta aclarar dónde hacer el corte para los que 'son
# dos'. Es bastante intuitivo"), cada grupo puede ser un conjunto de clubes o
# un dict con "clubes" o "anios" (años de ese jugador) y, si hace falta, el
# "nombre" de pila con que va al archivo. Oscar Más y Juan José Negri son el
# mismo jugador (el usuario). Los cortes por año, en el hueco más largo de la
# carrera: Raúl Martínez (1942-1949), Antonio Ángel Martínez (1938-1944),
# Francisco Rodríguez (1933-1939) y Miguel Ángel López (1975-1984; el arquero
# de 1939-1945 ya estaba aparte por el hueco de 10 años)
AL_FINAL = []
SEPARAR = {
    "RODRIGUEZ, Miguel Angel": [{"RIV", "BOC", "FCO", "PLA"}, {"INS", "CAR"}, {"AJA"}, {"GEM", "INR", "CAE"}],
    "MARTINEZ, Raúl": [{"anios": set(range(1934, 1943))}, {"anios": set(range(1949, 1958))}],
    "MARTINEZ, Antonio Angel": [{"anios": set(range(1933, 1939))}, {"anios": set(range(1944, 1956))}],
    # "Jorge Domínguez RIV/ATL/FCO/BAN/RAC, Jorge Antonio Domínguez EBA y
    # Jorge Carlos Domínguez BOC"
    "DOMINGUEZ, Jorge": [{"RIV", "ATL", "FCO", "BAN", "RAC"}, {"clubes": {"EBA"}, "nombre": "Jorge Antonio"}, {"clubes": {"BOC"}, "nombre": "Jorge Carlos"}],
    # "QUI, CHA, FCO/GIM y EST/HUR/RAC" (el de Andes 1969 ya estaba aparte)
    "RODRIGUEZ, Roberto": [{"QUI"}, {"CHA"}, {"FCO", "GIM"}, {"EST", "HUR", "RAC"}],
    # (el de 1932-1933 jugó también en 1931, en Huracán, como en 1932)
    "RODRIGUEZ, Francisco": [{"anios": set(range(1931, 1934))}, {"anios": set(range(1939, 1953))}],
    # Desde la v3.5.19 (el usuario, 07/12/2026: "Los siete partidos de ese
    # Miguel Ángel López deben ser traspasados a otro jugador"): UNI 1970 y SMT
    # 1971, aparte del de 1964-1975 (un grupo puede llevar "clubes" y "anios")
    "LOPEZ, Miguel Angel": [{"clubes": {"EST", "FCO", "RIV", "IND"}, "anios": set(range(1964, 1976))}, {"anios": {1984}}, {"UNI", "SMT"}],
    # Desde la lista del usuario del 08/12/2026 (sin versión nueva todavía): "Hay
    # un homónimo de Comas que debutó en Gimnasia en 1978. Este Comas solo jugó
    # en COL, VEL y BOC, cualquier otro club, es su homónimo" y "Al parecer hay
    # un homónimo José Luis Rodríguez que jugó en 1982 para Atlético Santa Rosa
    # como defensor central" (el de Deportivo Español es el de la foto)
    "COMAS, Jorge Alberto": [{"COL", "VEL", "BOC"}, {"GIM"}],
    "RODRIGUEZ, José Luis": [{"CDE"}, {"ASR"}],
    # Desde el 10/12/2026 (el usuario: "Separa a los 12 casos entre 1933 y
    # 1956"): el mismo nombre en dos clubes a la vez, más partidos en el año
    # que los del torneo. El corte, por el puesto en las formaciones de la
    # planilla de puestos: José Pérez, el enganche de PLA, SLO y FCO y el
    # arquero de LAN y TRE ("el arquero Pérez", anuario de 1934); José García,
    # el lateral de RAC y el enganche de LAN (TIG 1946, 1 partido de enganche,
    # con él); José María González, el central de RAC y LAN y el arquero de
    # PLA; Héctor Raúl Otero, el central de BOC y VEL y el puntero de CHA y
    # ARG; Enrique García, el puntero de RAC y el arquero de TIG (1941, 7
    # partidos). El primero de cada uno conserva el pid y lo anotado
    "PEREZ, José": [{"PLA", "SLO", "FCO"}, {"LAN", "TRE"}],
    "GARCIA, José": [{"RAC"}, {"LAN", "TIG"}],
    "GONZALEZ, José María": [{"RAC", "LAN"}, {"PLA"}],
    "OTERO, Héctor Raúl": [{"BOC", "VEL"}, {"CHA", "ARG"}],
    "GARCIA, Enrique": [{"RAC"}, {"TIG"}],
    # Desde la lista de los MID del 10/12/2026 (el usuario: "Aparentemente
    # tiene un homónimo. Este J.J. López jugó en RIV, TAL, BOC y ARG"): el de
    # Banfield 1968-1970 y San Lorenzo (MdP) 1973 es otro. Jugaron a la vez en
    # 1970 (BAN y RIV) y 1973 (RIV y SLM): cálculo aparte con SEPARAR_CALCULO
    "LOPEZ, Juan José": [{"RIV", "TAL", "BOC", "ARG"}, {"BAN", "SLM"}],
    # Desde la lista de retirados del 16/12/2026 (notas del usuario): "Carlos
    # Alberto Vidal (1947): Tiene un homónimo con datos erróneos. Este jugador
    # solo jugó en FCO y CIP"; "Rodolfo Domínguez (1947): ... Este debuta en
    # 1971 en RAC y juega en FCO y SMT. El otro jugador jugó en ATL, CNO y
    # SMM"; "Carlos Alberto García (1953): ... Este, jugó en GIM; el otro, en
    # GYT, CNO, AHZ y GJU". El primero de cada uno es el de la nota: conserva
    # el pid y lo anotado
    "VIDAL, Carlos Alberto": [{"FCO", "CIP"}, {"ROS", "ATU", "GIM", "INS", "ARG"}],
    "DOMINGUEZ, Rodolfo": [{"RAC", "FCO", "SMT"}, {"ATL", "CNO", "SMM"}],
    "GARCIA, Carlos Alberto": [{"GIM"}, {"GYT", "CNO", "AHZ", "GJU"}],
    # Desde el 24/12/2026 (el usuario: "Homónimo mal recortado. El correcto es
    # 1940-1950" y "Luis Villa debe ser separado en dos jugadores"): el de
    # Estudiantes 1940-1950 (el de la nota y de los premios de 1944-1949)
    # conserva el pid y lo anotado; el de LAN, TRE y RAC 1931-1938, aparte
    "VILLA, Luis": [{"EST"}, {"LAN", "TRE", "RAC"}],
}
# Los que se separan después de la tanda 5 (v3.6.0) van al final de todas las
# tandas ("alFinal" en la tanda: historicos.ts los crea después de la tanda 5),
# así tampoco cambia el pid ni el pick de los de la tanda 5
SEPARAR_DESPUES_DE_1931 = {"COMAS, Jorge Alberto", "RODRIGUEZ, José Luis", "PEREZ, José", "GARCIA, José", "GONZALEZ, José María", "OTERO, Héctor Raúl", "GARCIA, Enrique", "LOPEZ, Juan José", "VIDAL, Carlos Alberto", "DOMINGUEZ, Rodolfo", "GARCIA, Carlos Alberto", "VILLA, Luis"}
# Y los que se separan después de la tanda 6 (desde el 24/12/2026: Luis
# Villa), después de todo ("alFinalTotal"), así no cambia el pid de nadie
SEPARAR_DESPUES_DE_EG = {"VILLA, Luis"}


# Piso suave de los históricos (v3.5.1): igual de 20 para arriba; abajo, se
# acerca a 10 sin llegar (19 → 19, 15 → 16, 10 → 14, 5 → 12, 0 → 11)
PISO, DESDE = 10, 20


def piso_suave(v):
    return v if v >= DESDE else PISO + (DESDE - PISO) * math.exp((v - DESDE) / (DESDE - PISO))


def referencia(s, gr):
    """Promedio y desvío de los regulares de una línea en un año (15 partidos o
    la mitad de lo que jugó el que más jugó, si fue un año corto como 1985).
    Si ese año no hay 3, el año más cercano de la misma época que sí."""
    for d in (0, 1, -1, 2, -2, 3, -3, 4, -4, 5, -5):
        t = s + d
        if (t <= 1966) != (s <= 1966):
            continue
        if t <= 1966:
            xs = valores.get((t, gr), [])
        elif gr == "ARQ":
            xs = [(v, n, pj) for v, n, pj, _, _ in por_anio.get(t, [])]
        else:
            # (con la planilla tal cual: una corrección no mueve la vara)
            xs = [(vp, n, pj) for _, n, pj, vp in val67.get((t, gr), [])]
        if not xs:
            continue
        umbral = min(REGULAR, 0.5 * max(pj for _, _, pj in xs))
        reg = [v for v, _, pj in xs if pj >= umbral]
        if len(reg) >= 3:
            return float(np.mean(reg)), float(np.std(reg)) or 1.0
    raise SystemExit(f"Sin referencia para {gr} en {s}")


def sin_acento(x):
    return "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn")


# Nombres para el juego (tanda 3): la planilla escribe los apellidos en
# mayúsculas y sin tildes ("GONZALEZ, Angel"). Cada palabra va con la forma más
# común en los nombres que ya hay (el archivo, los planteles, las leyendas, los
# goleadores y los nombres de pila de las mismas planillas): "González",
# "Ángel". Partículas en minúscula (de, del, la, las, los, y). Las planillas
# ponen bien las tildes de los nombres de pila (José, Héctor, Félix), salvo la
# de la mayúscula inicial ("Angel"): ahí manda la forma de los nombres de fuera
# de las planillas ("Carlos Angel" → "Carlos Ángel").
PARTICULAS = {"de", "del", "la", "las", "los", "y"}
FORMAS = defaultdict(Counter)
FORMAS_FUERA = defaultdict(Counter)


def contar_formas(texto, planillas=False):
    for w in re.split(r"[\s,]+", texto or ""):
        if len(w) > 1 and w[0].isupper() and not w.isupper():
            FORMAS[sin_acento(w).lower()][w] += 1
            if not planillas:
                FORMAS_FUERA[sin_acento(w).lower()][w] += 1


def forma(w):
    clave = sin_acento(w).lower()
    if clave in PARTICULAS:
        return clave
    if FORMAS.get(clave):
        f = FORMAS[clave].most_common(1)[0][0]
        fuera = FORMAS_FUERA[clave].most_common(1)[0][0] if FORMAS_FUERA.get(clave) else f
        return fuera if fuera[1:] == f[1:] else f
    return "'".join(x[:1].upper() + x[1:].lower() for x in w.split("'"))


def nombre_juego(anuario):
    """(nombre, apellido) del juego. Los que la planilla da sin coma (apodos de
    brasileños, como "ADROALDO Giordano Martins", o solo el apellido): un solo
    nombre, como Rick (nombre, sin apellido)."""
    if ", " in anuario or anuario.endswith(","):
        ap, _, no = anuario.partition(",")
        ap = " ".join(forma(w) for w in ap.split())
        no = " ".join(forma(w) if w.lower() not in PARTICULAS else w.lower() for w in no.split())
        if not no:
            return ap[:1].upper() + ap[1:], ""
        return no, ap
    apodo = [w for w in anuario.split() if w.isupper()]
    n = " ".join(forma(w) for w in (apodo or anuario.split()))
    return n[:1].upper() + n[1:], ""


# País por la procedencia (tanda 3): si llegó de un club del exterior
PAIS_DE = [
    # (02/01/2027) Peñarol de Mar del Plata, San Juan, Rafaela, Paraná o Elortondo y
    # Concepción del Uruguay son de acá: nueve argentinos figuraban uruguayos
    ("Uruguay", r"(?<!Concepción del )(?<!Concep\. del )(?<!C\. del )Uruguay|Montevideo|Montev\.|\(Mont\.\)|Rampla|Danubio|Defensor \(|Huracán Buceo|(?<!Argentino )(?<!Sp\. )(?<!Sportivo )Peñarol(?! \((?!Mont|Uru))|Wanderers \(Montevideo\)|Montevideo Wanderers|Cerro \(Mont|Cerro de Montevideo|Sud América"),
    ("Paraguay", r"Paraguay|Asunción|Cerro Porteño|Olimpia \(As|Guaraní \(As|Libertad \(As"),
    ("Brasil", r"Brasil|\(Río\)|Río de Janeiro|Sao Paulo|São Paulo|Porto Alegre|Flamengo|Palmeiras|Gremio|Grêmio|Fluminense|Corinthians|Vasco da Gama|Botafogo|Santos \(Br|Cruzeiro|Bahía \(Br"),
    ("Chile", r"\bChile\b|Colo Colo|Valparaíso|Santiago \(Chile\)|Universidad de Chile|Univ\. de Chile|Unión Española|Audax Italiano|Everton \(Viña|Viña del Mar"),
    ("Perú", r"\bPerú\b|\(Lima\)|Alianza Lima|Sporting Cristal|Dep\. Municipal \(Perú\)"),
    ("Bolivia", r"Bolivia|\(La Paz\)|Bolívar \(La Paz\)|The Strongest|Cochabamba"),
    ("Colombia", r"Colombia|Bogotá|Millonarios|Medellín|\bCali\b|Barranquilla"),
    ("Ecuador", r"Ecuador|Guayaquil|Quito"),
    ("Venezuela", r"Venezuela|Caracas"),
    ("México", r"México|Mexico"),
    ("España", r"España|Bilbao|Barcelona|Madrid|Valencia \(Esp|Sevilla|Zaragoza|Español \(Esp"),
    # (02/01/2027) "Deportivo Italiano" y "Sportivo Italiano" son de acá: siete
    # argentinos figuraban italianos
    ("Italia", r"Italia(?!no)|Juventus|Torino|\bMilan\b|Internazionale|\bRoma\b|Napoli|Genoa|Lazio|Fiorentina|Bologna"),
    ("Francia", r"Francia|Marsella|Olympique|Nantes|Mónaco|Monaco"),
    ("Portugal", r"Portugal|Lisboa|Oporto|Porto \(Por|Benfica|Sporting \(Lis"),
]


def pais_por_procedencia(proc):
    for pais, patron in PAIS_DE:
        if re.search(patron, proc or ""):
            return pais
    return None


SUST = defaultdict(Counter)  # tanda 3: puesto de los que solo entraron (el del titular que salió)
if NUMERO in (3, 5, 6):
    for e in LEY:
        contar_formas(f"{e['nombre']} {e['apellido']}")
    for gl in GOLEADORES:
        contar_formas(gl)
    for f in (DATOS / "planteles").glob("*.json"):
        for j in json.load(open(f))["jugadores"]:
            contar_formas(f"{j.get('nombre', '')} {j.get('apellido', '')}")
    for p in json.load(open(DATOS / "BBGM_Argentina_2026_v.2.0_futbol.json"))["players"]:
        contar_formas(f"{p.get('firstName', '')} {p.get('lastName', '')}")
    for n in FILAS_DE:
        contar_formas(n.partition(",")[2], planillas=True)
    # (tanda 6: también los nombres de pila de El Gráfico)
    for n in EG_PERSONAS if NUMERO == 6 else []:
        contar_formas(n.partition(",")[2], planillas=True)
if NUMERO in (3, 5):
    import openpyxl

    wf = openpyxl.load_workbook(FORMACIONES, read_only=True, data_only=True)
    ORDEN = g["ORDEN"]
    sale = defaultdict(list)
    entra = []
    for r in unir_filas(wf["Formaciones"].iter_rows(min_row=2, values_only=True)):
        if not r or r[0] is None:
            continue
        clave = (r[0], r[1], r[2], r[3], r[4], r[5])
        if r[7] == "Titular" and r[9] is not None and r[13] in ORDEN:
            sale[clave + (r[9],)].append(r[13])
        elif r[7] != "Titular" and r[8] is not None:
            entra.append((clave + (r[8],), r[6]))
    for k, n in entra:
        for o in sale.get(k, []):
            SUST[n][ORDEN[o]] += 1

    # Todos los de las planillas con partidos, menos los de las tandas 1 y 2 y
    # las leyendas de la base que siguieron jugando después de 1990 (esperaban:
    # los anuarios llegan hasta 1989; desde el 07/12, en la tanda 4). Un hueco
    # de 10 años o más sin jugar separa a dos jugadores con el mismo nombre
    # (Bernabé Ferreyra, 1932-1939 y 1978)
    ya = {a for a, _, _ in TANDA_1 + TANDA_2 + TANDA_4}
    pendientes = {e["nombreAnuario"] for e in LEY if e.get("nombreAnuario")} - ya
    TANDA = []
    for n in sorted(SOLO31) if NUMERO == 5 else []:
        # Tanda 5 (anuario de 1931): uno por nombre; si el nombre sigue
        # después del hueco, este es el último de sus homónimos
        otros = [s for s in anios_con_pj(n) if s != PRIMERA]
        tramos = sum(1 for a, b in zip([None] + otros, otros) if a is None or b - a >= HUECO)
        no, ap = nombre_juego(n)
        semilla = None
        if n in NOMBRE_CORREGIDO:
            semilla = " ".join(x for x in (no, ap) if x)
            c = NOMBRE_CORREGIDO[n]
            no, ap = (c, ap) if isinstance(c, str) else (c["nombre"], c["apellido"])
        numero = tramos + 1 if otros else None
        c = NOMBRES_USUARIO.get(f"{n}#{numero}") if numero else None
        if c:
            semilla = semilla or " ".join(x for x in (no, ap) if x)
            no, ap = c["nombre"], c["apellido"]
        TANDA.append((n, no, ap, {"anios": {PRIMERA}, "homonimo": numero, **({"semilla": semilla} if semilla else {})}))
    for n in sorted(FILAS_DE) if NUMERO == 3 else []:
        anios = sorted({s for s, _, r in FILAS_DE[n] if (r[6] or 0) > 0 and not (s == PRIMERA and n in SOLO31)})
        if not anios:
            continue
        segs = [[anios[0]]]
        for a, b in zip(anios, anios[1:]):
            if b - a >= HUECO or CORTES.get(n) == b:
                segs.append([])
            segs[-1].append(b)
        if n in ya or n in pendientes:
            if len(segs) > 1:
                print(f"AVISO: {n} ({'tanda 1 o 2' if n in ya else 'leyenda que sigue después de 1990'}) tiene un hueco de {HUECO} años o más: {segs}")
            continue
        no, ap = nombre_juego(n)
        semilla = None
        if n in NOMBRE_CORREGIDO:
            semilla = " ".join(x for x in (no, ap) if x)
            c = NOMBRE_CORREGIDO[n]
            no, ap = (c, ap) if isinstance(c, str) else (c["nombre"], c["apellido"])
        partes = [{"anios": set(seg)} for seg in segs]
        # Homónimos que el hueco no separa (desde la v3.5.9, los que marca el
        # usuario): por los clubes de cada uno, dentro del tramo de esos años
        # Cada parte: (tramo del hueco, primera de su tramo)
        partes = [(i, True, parte) for i, parte in enumerate(partes)]
        if n in SEPARAR:
            nuevas = []
            for i, _, parte in partes:
                anios_p = parte["anios"]
                filas_p = sorted({(s_, CLUBES[c]) for s_, c, r in FILAS_DE[n] if s_ in anios_p and (r[6] or 0) > 0})
                grupos = []
                for g in SEPARAR[n]:
                    g = g if isinstance(g, dict) else {"clubes": g}
                    mias = [(s_, c) for s_, c in filas_p if c in g.get("clubes", {c}) and s_ in g.get("anios", {s_})]
                    if mias:
                        grupos.append((g, mias))
                if len(grupos) <= 1:
                    nuevas.append((i, True, parte))
                    continue
                tomadas = [x for _, mias in grupos for x in mias]
                sobran = set(filas_p) - set(tomadas)
                if sobran or len(tomadas) != len(set(tomadas)):
                    raise SystemExit(f"SEPARAR {n}: filas sin grupo {sorted(sobran)} o en dos grupos")
                for k, (g, mias) in enumerate(grupos):
                    nueva = {"anios": {s_ for s_, _ in mias}}
                    if "clubes" in g:
                        nueva["clubes"] = g["clubes"]
                    if "nombre" in g:
                        nueva["nombre"] = g["nombre"]
                    nuevas.append((i, k == 0, nueva))
            partes = nuevas
            print(f"Separados: {n} en {len(partes)} jugadores: " + "; ".join(f"{x.get('nombre', '')} {sorted(x.get('clubes', []))} {sorted(x['anios'])}" for _, _, x in partes))
        # El número de homónimo: la primera parte de cada tramo del hueco
        # conserva el del tramo; las que agrega SEPARAR siguen después.
        # Las que agrega SEPARAR van al final de la tanda: así ningún otro
        # histórico cambia de pid (las anotaciones del usuario en la página
        # de retirados y desde-juego.ts van por pid); la primera de cada tramo
        # queda en el lugar (y con el pid) del jugador que se separó
        # (el de 1931 de la tanda 5, si lo hay, ya es el len(segs) + 1: desde el
        # 08/12/2026, José Luis Rodríguez)
        siguiente = len(segs) + 1 + (1 if n in SOLO31 else 0)
        for i, primera, parte in partes:
            if primera:
                numero = i + 1
            else:
                numero = siguiente
                siguiente += 1
            extra = {x: v for x, v in parte.items() if x != "nombre"}
            no_f, ap_f, semilla_f = parte.get("nombre", no), ap, semilla
            # El nombre que corrige el usuario para uno solo de los homónimos
            # (historicos/nombres.json, "ANUARIO#N"; desde la v3.5.19)
            c = NOMBRES_USUARIO.get(f"{n}#{numero}") if len(partes) > 1 else None
            if c:
                semilla_f = semilla_f or " ".join(x for x in (no_f, ap_f) if x)
                no_f, ap_f = c["nombre"], c["apellido"]
            fila = (n, no_f, ap_f, {**extra, "homonimo": numero if len(partes) > 1 else None, **({"semilla": semilla_f} if semilla_f else {}), **({"alFinal": True} if not primera and n in SEPARAR_DESPUES_DE_1931 else {})})
            (TANDA if primera else AL_FINAL).append(fila)
# En el orden de SEPARAR (los de cada versión nueva, después de los de antes):
# así tampoco cambia el pid de los que ya se habían separado
AL_FINAL.sort(key=lambda fila: list(SEPARAR).index(fila[0]))
TANDA += AL_FINAL

# Goleadores históricos del usuario (país): por apellido y año de debut
def clave_goleador(texto):
    return sin_acento(texto).lower().replace("-", " ")


GOL_DEBUT = defaultdict(list)
for gl in GOLEADORES.values():
    GOL_DEBUT[gl["debut"]].append(gl)

tanda = []
sin_puesto = []
for item in TANDA:
    anuario, nombre, apellido = item[:3]
    extra = item[3] if len(item) > 3 else {}
    anios = extra.get("anios")
    tres = NUMERO in (3, 5)
    filas_j = [
        x
        for x in FILAS_DE[anuario]
        if (anios is None or x[0] in anios) and ("clubes" not in extra or CLUBES[x[1]] in extra["clubes"]) and not (x[0] == PRIMERA and anuario in SOLO31 and NUMERO != 5)
    ]
    # El nombre con que el cálculo lee sus temporadas: el del anuario o, si es
    # el segundo de un homónimo que jugó a la vez que el otro, "ANUARIO#N"
    calc = f"{anuario}#{extra.get('homonimo')}"
    calc = calc if calc in ORIGINAL else anuario
    if anuario in SEPARAR_CALCULO and {r[3] for _, _, r in filas_j} != {calc}:
        raise SystemExit(f"{anuario} ({extra.get('homonimo')}): SEPARAR y SEPARAR_CALCULO no cortan igual: {sorted({r[3] for _, _, r in filas_j})}")
    if anuario in SEPARAR_CALCULO_DESDE and {r[3] for s_, _, r in filas_j if s_ <= 1966} - {calc}:
        raise SystemExit(f"{anuario} ({extra.get('homonimo')}): CORTES y SEPARAR_CALCULO_DESDE no cortan igual")
    if tres:
        pj_arq = sum(r[6] or 0 for _, _, r in filas_j if r[5] == "Arquero")
        es_arquero = pj_arq * 2 >= sum(r[6] or 0 for _, _, r in filas_j) and pj_arq > 0
    else:
        es_arquero = anuario in ARQ_JA
    # Carrera: temporada y club
    carrera = defaultdict(lambda: {"pj": 0, "titular": 0, "entro": 0, "goles": 0})
    for s, club, r in filas_j:
        c = carrera[(s, club)]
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
        # Tanda 4: una leyenda que no jugó en Primera hasta 1989 queda como
        # está en la base (sin carrera)
        if NUMERO == 4:
            print(f"{nombre} {apellido}: sin partidos en las planillas (1932-1989): queda como está en la base")
            continue
        raise SystemExit(f"{anuario}: sin carrera en las planillas")
    anios_j = {f["temporada"] for f in filas}

    # Puesto
    pos_estimado = False
    if tres:
        # El lugar que más ocupó en las formaciones de toda su carrera:
        # 1932-1966 por partidos de titular, 1967-1989 por partidos de cada
        # temporada (el puesto de la parte 3); si nunca fue titular, el del
        # titular que salió cuando entró él
        cuenta = Counter()
        if min(anios_j) <= 1966:
            for lugar, k in (LUGARES31 if NUMERO == 5 else lugares).get(calc, {}).items():
                cuenta[PUESTO[lugar]] += k
        for s in anios_j:
            d = DET67_DE[calc].get(s)
            if d and d.get("pos"):
                cuenta[d["pos"]] += d["pj"]
        if not cuenta and max(anios_j) >= 1967:
            cuenta = SUST.get(anuario, Counter())
        if es_arquero or (cuenta and cuenta.most_common(1)[0][0] == "C"):
            es_arquero, pos = True, "C"
        elif cuenta:
            pos = cuenta.most_common(1)[0][0]
        else:
            pos, pos_estimado = "SG", True
            sin_puesto.append(anuario)
    elif es_arquero:
        pos = "C"
    elif calc in lugares:
        pos = PUESTO[lugares[calc].most_common(1)[0][0]]
    else:
        # Solo 1967-1989: el puesto que más ocupó en la parte 3, por partidos
        cuenta = Counter()
        for s, d in DET67_DE[calc].items():
            if d.get("pos"):
                cuenta[d["pos"]] += d["pj"]
        if not cuenta:
            raise SystemExit(f"{anuario}: sin puesto (falta --formaciones o nunca fue titular)")
        pos = cuenta.most_common(1)[0][0]
    ley = next((e for e in LEY if e.get("nombreAnuario") == anuario), None) if not tres else None
    # Las leyendas de la base conservan su puesto (el del archivo del usuario;
    # desde la tanda 2): el de las planillas puede ser el de los "halves" de
    # 1932-1966 o el lugar de la formación, no el que jugaba
    pos_anuarios = pos
    if ley:
        pos = ley["pos"]
    deb = min(anios_j)
    # Nacimiento estimado: debut a los 20, sin contar 1931 si siguió jugando
    # (los que ya estaban antes del anuario de 1931 conservan el suyo)
    deb_nac = min((s for s in anios_j if s != PRIMERA), default=deb)
    # ...salvo que así hubiera jugado 1931 con menos de 18 (desde el
    # 19/12/2026; el usuario: "hay jugadores drafteados a los 13 y 14 años de
    # manera incorrecta": Vicente Pérez 1931 y 1938 quedaba nacido en 1918):
    # entonces el debut a los 20 cuenta desde 1931 (siete jugadores)
    deb_edad = deb if deb - (deb_nac - 20) < 18 else deb_nac
    nac = ley["nacimiento"] if ley else deb_edad - 20

    # OVR por temporada
    temporadas = {}
    for s in sorted(anios_j):
        pj = sum(f["pj"] for f in filas if f["temporada"] == s)
        tit = sum(f["titular"] for f in filas if f["temporada"] == s)
        entro = sum(f["entro"] for f in filas if f["temporada"] == s)
        goles = sum(f["goles"] for f in filas if f["temporada"] == s)
        # El homónimo que no es el primero, solo con la suya ("ANUARIO#N", desde
        # la v3.5.19: la +3 de Miguel Ángel López de 1944 había ido al de 1919)
        hom = extra.get("homonimo")
        jer = JER.get(f"{anuario}#{hom}", {}).get("jerarquia", 0) if hom and hom > 1 else JER.get(anuario, {}).get("jerarquia", 0)
        ana = round(analisis_de(f"{anuario}#{hom}" if hom and hom > 1 else anuario, s), 1)
        como = "contra los de su línea ese año"
        d32 = detalle.get((s, calc), {})
        da = arq.get((s, calc), {})
        d67 = det67.get((s, calc), {})
        if "base" in d32 and (not tres or (d32["gr"] == "ARQ") == es_arquero):
            base = d32["base"]
        elif es_arquero and "base" in da and math.isfinite(da["base"]):
            base = da["base"]
        elif "base" in d67 and not es_arquero:
            base = d67["base"]
            como = "contra los de su línea ese año (puesto de la parte 3)"
        else:
            # Sin formación completa, o su línea no tiene 3 regulares ese año
            # (1985, torneo corto): el mismo cálculo, aparte
            club = max((f for f in filas if f["temporada"] == s), key=lambda f: f["pj"])["clubAnuario"]
            t34 = min(tit, 34)
            e34 = min(entro, max(34 - t34, 0))
            gol = goles * (t34 + e34) / max(pj, 1) * gpm26 / gpm.get(s, gpm26)
            c = camp.get(s, {})
            copa = 0.8 if c.get("campeon") == CLUBES.get(club) else 0.2 if CLUBES.get(club) in c.get("subcampeon", []) else 0.0
            gg = "ARQ" if es_arquero else G[pos]
            v = modelo(dict(g=gg, edad=s - nac if s <= 1966 or not FORMACIONES else 27, pj=t34 + e34, min=t34 * 90 + e34 * 25, entro=e34, goles=0 if es_arquero else gol, medio=False, ppg=ppg.get((s, club), 1.38), copa=copa))
            if not FORMACIONES and s >= 1967:
                gr_s = GRUPO[G[pos]]
                mu, sd = ref1966[gr_s]
                base = REF[gr_s][0] + (v - mu) / sd * REF[gr_s][1]
                como = "contra los de su línea de 1966 (sin puestos en 1967-1989)"
            else:
                gr_s = "ARQ" if es_arquero else GRUPO[gg] if s <= 1966 else GRUPO67[gg]
                mu, sd = referencia(s, gr_s)
                r26 = REF if s <= 1966 else REF67
                base = r26[gr_s][0] + (v - mu) / sd * r26[gr_s][1]
                como = "contra los de su línea ese año (aparte: sin formación completa o año corto)"
        t34 = min(tit, 34)
        e34 = min(entro, max(34 - t34, 0))
        temporadas[s] = {
            "temporada": s,
            "pj": pj,
            "base": round(base, 1),
            "analisis": ana,
            "jerarquia": jer,
            "calculado": round(base + ana + jer, 1),
            "como": como,
            # Para la forma de los ratings: minutos y goles en la escala de 2026
            "min": t34 * 90 + e34 * 25,
            "golesForma": round(goles * (t34 + e34) / max(pj, 1) * gpm26 / gpm.get(s, gpm26)),
        }
    # El Gráfico 1989-90 a 1996-97 (--1990, desde la v3.8.0): las temporadas
    # del que sigue jugando (historicos/eg-enlaces.json), con la jerarquía y el
    # análisis como las demás. El puesto de la carrera, el nacimiento, la
    # altura y el draft quedan como estaban
    eg_n = EG_DE.get((anuario, extra.get("homonimo")), [])
    arquero_eg = False
    if eg_n:
        malos = [n for n in eg_n if ENLACES_EG["enlaces"][n]["tanda"] != NUMERO]
        if malos:
            raise SystemExit(f"{anuario}: eg-enlaces.json lo pone en otra tanda ({malos})")
        EG_USADOS.update(eg_n)
        filas_eg, temps_eg = temporadas_eg(eg_n)
        if {f["temporada"] for f in filas_eg} & anios_j:
            raise SystemExit(f"{anuario}: temporadas de El Gráfico que ya estaban")
        hom = extra.get("homonimo")
        clave_a = f"{anuario}#{hom}" if hom and hom > 1 else anuario
        jer = JER.get(clave_a, {}).get("jerarquia", 0)
        arq_eg = sum(f["pj"] for f in filas_eg if temps_eg[f["temporada"]]["posEG"] == "C")
        if (arq_eg * 2 >= sum(f["pj"] for f in filas_eg)) != es_arquero:
            # Arqueros que en 1932-1989 solo tienen un partido de suplente, con el
            # puesto del que salió (Roa, Irusta, Eduardo Domínguez): arqueros
            # en toda la carrera ("arqueroElGrafico")
            if not es_arquero and sum(f["pj"] for f in filas) <= 3:
                arquero_eg = True
                print(f"{anuario}: arquero en El Gráfico ({sum(f['pj'] for f in filas)} partidos de campo en 1932-1989): arquero en toda la carrera")
            else:
                print(f"AVISO: {anuario}: {'arquero' if es_arquero else 'de campo'} en 1932-1989 y no en El Gráfico")
        for s, t in temps_eg.items():
            ana = round(analisis_de(clave_a, s), 1)
            temporadas[s] = {**{k: v for k, v in t.items() if k != "posEG"}, "analisis": ana, "jerarquia": jer, "calculado": round(t["base"] + ana + jer, 1), "posEG": t["posEG"]}
        filas = filas + filas_eg
        if arquero_eg:
            pos, es_arquero = "C", True
    if not METODO_0212:
        orden = sorted(temporadas)
        suave = suavizar([(s, temporadas[s]["calculado"], temporadas[s]["pj"]) for s in orden])
        L = por_carrera(sum(f["pj"] for f in filas), min(orden), max(orden))
        for s, y in zip(orden, suave):
            t = temporadas[s]
            t["suavizado"] = round(y, 1)
            t["carrera"] = round(L, 1)
            # Sin techo (el usuario, 04/12/2026: "para los históricos NO hay ni
            # piso ni techo"; hasta la v3.4, piso de 25). Piso suave desde la
            # v3.5.1 (el usuario, 04/12: "arreglaremos el piso de los ...
            # jugadores entre 0 y 9"; en la v3.5.0, 577 de uno o dos partidos
            # en su mayoría): de 20 para abajo, cada punto vale cada vez menos
            # y nadie baja de 10; de 20 para arriba no cambia nada. Se conserva
            # el orden. "sinPiso": el valor de antes
            v = y + L
            if v < 20:
                t["sinPiso"] = round(v, 1)
            t["ovr"] = round(piso_suave(v))
        hom = extra.get("homonimo")
        tope_pocos(temporadas, f"{anuario}#{hom}" if hom and hom > 1 else anuario)
    # Hasta la tanda 1 (02/12): suavizado de las temporadas con menos de 15
    # partidos, sin la carrera, y piso de 25
    completas = [s for s, t in temporadas.items() if t["pj"] >= REGULAR]
    for s, t in temporadas.items():
        if not METODO_0212:
            continue
        if t["pj"] >= REGULAR or not completas:
            t["ovr"] = max(round(t["calculado"]), 25)
            continue
        antes = [x for x in completas if x < s]
        despues = [x for x in completas if x > s]
        vecinas = ([temporadas[max(antes)]["calculado"]] if antes else []) + ([temporadas[min(despues)]["calculado"]] if despues else [])
        w = t["pj"] / REGULAR
        t["ovr"] = max(round(w * t["calculado"] + (1 - w) * float(np.mean(vecinas))), 25)
        t["suavizada"] = True

    gol = GOLEADORES.get(f"{nombre} {apellido}")
    if tres and not gol:
        ap_n = clave_goleador(apellido or nombre)
        cand = [x for d in (0, -1, 1) for x in GOL_DEBUT.get(deb_nac + d, []) if clave_goleador(x["jugador"]).endswith(" " + ap_n)]
        if len(cand) == 1:
            gol = cand[0]
    proc = None
    if tres:
        primeras = [r for s, _, r in sorted(filas_j, key=lambda x: str(x[0])) if s == deb]
        proc = next((r[14] for r in primeras if r[14]), None)
    pais = PAISES[gol["pais"]] if gol else (pais_por_procedencia(proc) if tres else None) or "Argentina"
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
    if extra.get("homonimo"):
        entrada["homonimo"] = extra["homonimo"]
    if extra.get("semilla"):
        entrada["semilla"] = extra["semilla"]
    if extra.get("alFinal"):
        entrada["alFinal"] = True
        if anuario in SEPARAR_DESPUES_DE_EG:
            entrada["alFinalTotal"] = True
    if pos_estimado:
        entrada["puestoEstimado"] = True
    if arquero_eg:
        entrada["arqueroElGrafico"] = True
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
        # Nunca antes de 1931 (el usuario, 07/12/2026: nada "fuera del rango
        # 1931–2026"): los que debutaron en 1931, draft 1931
        entrada["draft"] = {"club": None if pais != "Argentina" else primera["club"], "anio": max(deb - 1, PRIMERA)}
        if tres:
            # College (tanda 3): el club de donde llegó a su primer club de
            # Primera, según la planilla ("Procedencia"; así corrigió el
            # usuario a Erico, Pontoni y Martino en el juego); si no dice, su
            # club de debut
            if proc:
                entrada["procedencia"] = proc
                if proc in CLUBES:
                    entrada["collegeClub"] = CLUBES[proc]
                else:
                    entrada["college"] = proc
            else:
                entrada["collegeClub"] = primera["club"]
            if gol is None and pais != "Argentina":
                entrada["paisEstimado"] = True
    tanda.append(entrada)
    if not tres:
        serie = ", ".join(f"{t['temporada']} {t['ovr']}{'*' if t.get('suavizada') else ''}" for t in entrada["temporadas"])
        print(f"{nombre} {apellido} ({pos}, {nac}{'?' if not ley else ''}, {entrada.get('altura', 'altura del archivo')} cm): {serie}")
if EG and NUMERO <= 5:
    faltan = sorted(n for n, x in ENLACES_EG["enlaces"].items() if x["tanda"] == NUMERO and n not in EG_USADOS)
    if faltan:
        raise SystemExit(f"eg-enlaces.json: {len(faltan)} sin su histórico en la tanda {NUMERO}: {faltan[:10]}")
    print(f"El Gráfico: {sum(1 for e in tanda if any(f.get('elGrafico') for f in e['carrera']))} jugadores de la tanda {NUMERO} siguen en 1990-1997 ({len(EG_USADOS)} nombres de El Gráfico)")

# Tanda 6 (desde la v3.8.0): los nuevos de El Gráfico 1989-90 a 1996-97, en el
# orden de eg-enlaces.json. Como la tanda 3, con lo que da la ficha de El
# Gráfico: nacimiento y país de nacimiento reales (el país, por el lugar);
# puesto por temporada (posEG: el de los rankings de El Gráfico o uno por la
# línea, "puestoEstimado"); College: la procedencia (1989-90 y 1990-91) o el
# club de debut; draft: el club de su primera temporada y el año de antes (los
# que llegaron en 1992-93 y debutaron en 1991 o 1992, la de 1991-92, que
# falta); sin draft los nacidos afuera. El homónimo de uno de las tandas 1 a 5
# lleva el número que sigue
if NUMERO == 6:
    import anuario_eg

    hom_max = defaultdict(int)
    for _f in Path(SALIDA).parent.glob("tanda-*.json"):
        if 1 <= int(re.search(r"\d+", _f.name).group()) <= 5:
            for e in json.load(open(_f))["jugadores"]:
                hom_max[e["anuario"]] = max(hom_max[e["anuario"]], e.get("homonimo") or 1)
    sin_partidos = []
    for n, x in ENLACES_EG["nuevos"].items():
        p = EG_PERSONAS[n]
        if bool(x.get("homonimos")) != (hom_max[n] > 0):
            raise SystemExit(f"{n}: eg-enlaces.json y las tandas no coinciden en los homónimos")
        filas_eg, temps = temporadas_eg([n])
        if not filas_eg:
            sin_partidos.append(n)
            continue
        hom = hom_max[n] + 1 if hom_max[n] else None
        clave_a = f"{n}#{hom}" if hom else n
        jer = JER.get(clave_a, {}).get("jerarquia", 0)
        for s, t in temps.items():
            ana = round(analisis_de(clave_a, s), 1)
            t.update({"analisis": ana, "jerarquia": jer, "calculado": round(t["base"] + ana + jer, 1)})
        orden = sorted(temps)
        suave = suavizar([(s, temps[s]["calculado"], temps[s]["pj"]) for s in orden])
        L = por_carrera(sum(f["pj"] for f in filas_eg), min(orden), max(orden))
        for s, y in zip(orden, suave):
            t = temps[s]
            t["suavizado"] = round(y, 1)
            t["carrera"] = round(L, 1)
            v = y + L
            if v < 20:
                t["sinPiso"] = round(v, 1)
            t["ovr"] = round(piso_suave(v))
        tope_pocos(temps, clave_a)
        cuenta = Counter()
        for s in orden:
            cuenta[temps[s]["posEG"]] += temps[s]["pj"]
        pos = cuenta.most_common(1)[0][0]
        deb = min(orden)
        # (hasta el 19/12/2026, con 1991-92 sin cargar: debut 1993 y debut de
        # la ficha en 1991 o 1992 → 1992)
        pais = anuario_eg.pais(p["lugar"])
        nombre, apellido = nombre_juego(n)
        # (31/12/2026) Los nuevos desde 1998-99: las tildes de la planilla del
        # usuario mandan sobre la forma más común ("Víctor", "Forlán")
        if any(re.fullmatch(r"solo(1999|2\d{3})", k) for k in p):
            escrito = {sin_acento(w).lower(): w[:1].upper() + w[1:].lower() for w in re.split(r"[\s,]+", n) if sin_acento(w) != w}
            nombre, apellido = (" ".join(escrito.get(sin_acento(w).lower(), w) for w in x_.split()) for x_ in (nombre, apellido))
        primera = min(filas_eg, key=lambda f: (f["temporada"], -f["pj"]))
        entrada = {
            "anuario": n,
            "nombre": nombre,
            "apellido": apellido,
            "pais": pais,
            "pos": pos,
            "nacimiento": p["nacimiento"] or deb - 20,
            "temporadas": [temps[s] for s in orden],
            "carrera": filas_eg,
            "retiro": max(orden),
            "soloElGrafico": True,
        }
        if hom:
            entrada["homonimo"] = hom
        # El nombre que corrige el usuario en la página de retirados
        # (historicos/nombres.json; desde el 19/12/2026: hasta entonces la tanda
        # 6 no lo leía y 32 nombres de la lista del 19/12 quedaban como en El
        # Gráfico): "ANUARIO#N" si es un homónimo, si no el nombre del
        # anuario; el de antes queda como "semilla" (el azar no cambia)
        c = NOMBRES_USUARIO.get(f"{n}#{hom}") if hom else NOMBRE_CORREGIDO.get(n)
        if c:
            no_c, ap_c = (c, apellido) if isinstance(c, str) else (c["nombre"], c["apellido"])
            if (no_c, ap_c) != (nombre, apellido):
                entrada["semilla"] = " ".join(x for x in (nombre, apellido) if x)
                entrada["nombre"], entrada["apellido"] = no_c, ap_c
        if not p["nacimiento"]:
            entrada["nacimientoEstimado"] = True
        if pos90[n]["como"] == "linea":
            entrada["puestoEstimado"] = True
        # (31/12/2026) los nuevos de 1998-99, con la altura y el peso de la
        # guía del Clausura 1999, si están
        if p.get("altura"):
            entrada["altura"] = p["altura"]
        else:
            entrada["altura"] = round(ALTURA[pos] - 3 + diferencia(n))
            entrada["alturaEstimada"] = True
        if p.get("peso"):
            entrada["peso"] = p["peso"]
        entrada["draft"] = {"club": None if pais != "Argentina" else primera["club"], "anio": max(deb - 1, PRIMERA)}
        proc = min(p["procedencia"])[1] if p["procedencia"] else None
        if proc:
            entrada["procedencia"] = proc
            if proc in CLUBES:
                entrada["collegeClub"] = CLUBES[proc]
            else:
                entrada["college"] = proc
        else:
            entrada["collegeClub"] = primera["club"]
        entrada["lugarDeNacimiento"] = p["lugar"]
        tanda.append(entrada)
    # Las leyendas de la base que volvieron de la pausa (desde el 19/12/2026;
    # el usuario: "Volvé a cargar a los 10 en pausa para poder armar 1997";
    # eg-enlaces.json, "leyendas"): al final, con su pid (no mueven el pid ni
    # el pick de nadie), su carrera de El Gráfico y, como las de la tanda 4, su
    # puesto, nacimiento y retiro de la base ("posAnuarios": el de El Gráfico,
    # si es otro; "retiroBase", si jugaron después)
    for n, x in ENLACES_EG.get("leyendas", {}).items():
        ley = next(e for e in LEY if e["pid"] == x["pid"])
        p = EG_PERSONAS[n]
        filas_eg, temps = temporadas_eg([n])
        if not filas_eg:
            raise SystemExit(f"{n}: leyenda sin partidos en El Gráfico")
        jer = JER.get(n, {}).get("jerarquia", 0)
        for s, t in temps.items():
            ana = round(analisis_de(n, s), 1)
            t.update({"analisis": ana, "jerarquia": jer, "calculado": round(t["base"] + ana + jer, 1)})
        orden = sorted(temps)
        suave = suavizar([(s, temps[s]["calculado"], temps[s]["pj"]) for s in orden])
        L = por_carrera(sum(f["pj"] for f in filas_eg), min(orden), max(orden))
        for s, y in zip(orden, suave):
            t = temps[s]
            t["suavizado"] = round(y, 1)
            t["carrera"] = round(L, 1)
            v = y + L
            if v < 20:
                t["sinPiso"] = round(v, 1)
            t["ovr"] = round(piso_suave(v))
        tope_pocos(temps, n)
        cuenta = Counter()
        for s in orden:
            cuenta[temps[s]["posEG"]] += temps[s]["pj"]
        pos_eg = cuenta.most_common(1)[0][0]
        entrada = {
            "anuario": n,
            "nombre": ley["nombre"],
            "apellido": ley["apellido"],
            "pais": anuario_eg.pais(p["lugar"]),
            "pos": ley["pos"],
            "nacimiento": ley["nacimiento"],
            "temporadas": [temps[s] for s in orden],
            "carrera": filas_eg,
            "retiro": max(ley["retiro"], max(orden)),
            "soloElGrafico": True,
            "pid": ley["pid"],
            "volvioDePausa": "2026-12-19",
        }
        if pos_eg != ley["pos"]:
            entrada["posAnuarios"] = pos_eg
        if entrada["retiro"] != ley["retiro"]:
            entrada["retiroBase"] = ley["retiro"]
        tanda.append(entrada)
        print(f"{ley['nombre']} {ley['apellido']} ({ley['pos']}{'; El Gráfico ' + pos_eg if pos_eg != ley['pos'] else ''}, {ley['nacimiento']}): " + ", ".join(f"{t['temporada']} {t['ovr']}" for t in entrada["temporadas"]))
    if sin_partidos:
        print(f"Tanda 6: {len(sin_partidos)} sin partidos en El Gráfico (afuera): {sin_partidos[:10]}")
    ovrs = [t["ovr"] for e in tanda for t in e["temporadas"]]
    mejores = [max(t["ovr"] for t in e["temporadas"]) for e in tanda]
    print(f"Tanda 6: {len(tanda)} jugadores ({sum(1 for e in tanda if e.get('homonimo'))} homónimos de uno de 1931-1989); {len(ovrs)} temporadas; OVR de {min(ovrs)} a {max(ovrs)}; "
          f"mejor OVR de cada uno: {min(mejores)} a {max(mejores)}; puesto por la línea: {sum(1 for e in tanda if e.get('puestoEstimado'))}; "
          f"arqueros: {sum(1 for e in tanda if e['pos'] == 'C')}; del exterior: {sum(1 for e in tanda if e['pais'] != 'Argentina')}; nacimiento estimado: {sum(1 for e in tanda if e.get('nacimientoEstimado'))}; "
          f"leyendas de la base que volvieron de la pausa: {sum(1 for e in tanda if e.get('volvioDePausa'))}")
if NUMERO in (3, 5):
    ovrs = [t["ovr"] for e in tanda for t in e["temporadas"]]
    mejores = [max(t["ovr"] for t in e["temporadas"]) for e in tanda]
    print(f"Tanda {NUMERO}: {len(tanda)} jugadores ({sum(1 for e in tanda if e.get('homonimo'))} de nombres repetidos, separados por un hueco de {HUECO} años); "
          f"{len(ovrs)} temporadas; OVR de {min(ovrs)} a {max(ovrs)}; mejor OVR de cada uno: {min(mejores)} a {max(mejores)}; "
          f"sin puesto en las formaciones: {len(sin_puesto)}; arqueros: {sum(1 for e in tanda if e['pos'] == 'C')}; "
          f"del exterior: {sum(1 for e in tanda if e['pais'] != 'Argentina')}")

NOTA_TANDA = {
    6: " Sexta tanda (desde la v3.8.0, 18/12/2026; el usuario: 'Hacé el armado del nuevo archivo con los nuevos anuarios'): los nuevos de los anuarios de El Gráfico de 1989-90 a 1996-97 (1991-92 desde el 19/12/2026, de las fichas de partido de la revista: historicos/eg-1992-filas.json; sus nuevos, al final), en el orden de historicos/eg-enlaces.json; nacimiento y lugar de nacimiento de la ficha ('lugarDeNacimiento'; 'nacimientoEstimado': la ficha no lo da o no cuadra con el debut); 'posEG': el puesto de cada temporada (rankings de El Gráfico o, con 'puestoEstimado', uno por la línea); 'soloElGrafico': sin puestos-por-temporada.json; 'homonimo': el que sigue al de las tandas 1 a 5 con el mismo nombre. Al final, desde el 19/12/2026 (el usuario: 'Volvé a cargar a los 10 en pausa para poder armar 1997'), las leyendas de la base que volvieron de la pausa ('volvioDePausa', con su 'pid'; eg-enlaces.json, 'leyendas'): su carrera de El Gráfico y su puesto, nacimiento y retiro de la base ('posAnuarios': el de El Gráfico, si es otro).",
    5: " Quinta tanda (07/12/2026, el anuario de 1931 del usuario: 'Este es, oficialmente, el COMIENZO de la historia de la liga: la primera temporada'): los que solo jugaron en 1931 (o en 1931 y, después de un hueco de 10 años, otro con el mismo nombre: 'homonimo', el último), como la tercera tanda; draft 1931.",
    3: " Tercera tanda (04/12/2026, el usuario: 'quiero que carguemos en la v3.5.0 los 9.000+ jugadores'; 'para los históricos NO hay ni piso ni techo'): todos los de las planillas, menos los de las tandas 1 y 2 y las leyendas de la base que siguieron después de 1990. Nombre con las tildes más comunes; 'homonimo': el mismo nombre separado por un hueco de 10 años o más; 'procedencia': de dónde llegó a su primer club (College); 'paisEstimado': por la procedencia; 'puestoEstimado': sin formaciones.",
    4: " Cuarta tanda (07/12/2026, el usuario, con su lista de premios 1967-1989: 'hay jugadores que no están cargados en el archivo (cárgalos)'): las leyendas de la base que siguieron jugando después de 1990, con su carrera de las planillas (hasta 1989), su puesto del archivo ('posAnuarios': el de las planillas, si es otro) y el retiro de la base.",
    2: " Segunda tanda (04/12/2026, el usuario: 'Sí, carga solo a los que se retiraron hasta 1990'): las leyendas de la base retiradas hasta 1990, con su puesto del archivo ('posAnuarios': el de las planillas, si es otro).",
}
# El mismo nombre en dos históricos sin "homonimo" (14/12/2026): pasa cuando el
# usuario le cambia el nombre a uno y queda igual que otro (Alfredo Ricardo
# Pérez, 1929, → "Alfredo Pérez", como el de 1951; Carlos Alberto "Pinza"
# Vidal, 1963, → "Carlos Alberto Vidal", como el de 1947). Lo que anota el
# usuario (historicos/desde-juego.json y rasgos.json) va por nombre: con la
# misma clave, se les aplicaba a los dos. "mismoNombre" hace que la clave lleve
# el nacimiento de la tanda, como los homónimos ("Alfredo Pérez (1929)"); mira
# también las otras tandas guardadas en la misma carpeta.
def _nombre_clave(e):
    return " ".join(x for x in (e["nombre"], e["apellido"]) if x)


_cuenta_nombres = Counter(_nombre_clave(e) for e in tanda if not e.get("homonimo"))
# (las tandas 1 a 5 no miran la 6, desde la v3.8.0: un nuevo de El Gráfico con
# el nombre de uno de antes no le cambia la clave al de antes; la marca va al
# nuevo)
for _f in sorted(Path(SALIDA).parent.glob("tanda-*.json")):
    if _f.resolve() != Path(SALIDA).resolve() and (NUMERO >= 6 or int(re.search(r"\d+", _f.name).group()) <= 5):
        _cuenta_nombres.update(_nombre_clave(e) for e in json.load(open(_f))["jugadores"] if not e.get("homonimo"))
for e in tanda:
    if not e.get("homonimo") and _cuenta_nombres[_nombre_clave(e)] > 1:
        e["mismoNombre"] = True
        print(f"mismo nombre que otro histórico: {_nombre_clave(e)} ({e['nacimiento']}): la clave lleva el nacimiento")
json.dump(
    {
        "_nota": "Tanda de jugadores históricos (fase 3), la arma tools/argentina/historicos-tanda.py con las planillas de los anuarios del usuario y la carga tools/argentina/historicos.ts. Primera tanda (02/12/2026): los 14 grandes de la propuesta de OVR por temporada (fase3/historicos-ovr-propuesta-2026-12-02.md). 'ovr' de cada temporada: base contra los de su línea ese año + jerarquía; '*suavizada': menos de 15 partidos. Altura y nacimiento estimados donde dice (aceptado por el usuario: las alturas no se consiguen)."
        if METODO_0212
        else "Tanda de jugadores históricos (fase 3), la arma tools/argentina/historicos-tanda.py con las planillas de los anuarios del usuario y la carga tools/argentina/historicos.ts. 'ovr' de cada temporada (método del 04/12/2026): 'calculado' (base contra los de su línea ese año + jerarquía), 'suavizado' (sin montaña rusa: pesa cada temporada por sus partidos) y 'carrera' (lo que suman o restan los partidos de toda la carrera). Altura y nacimiento estimados donde dice (aceptado por el usuario: las alturas no se consiguen)."
        + NOTA_TANDA.get(NUMERO, ""),
        "jugadores": tanda,
    },
    open(SALIDA + ".tmp", "w"),
    ensure_ascii=False,
    **({"separators": (",", ":")} if NUMERO in (3, 5, 6) else {"indent": "\t"}),
)
# De una vez (14/12/2026): las cinco tandas se rehacen en paralelo y cada una
# lee las otras ("mismoNombre"); así nunca leen una a medio escribir
os.replace(SALIDA + ".tmp", SALIDA)
print(f"{len(tanda)} jugadores en {SALIDA}")
