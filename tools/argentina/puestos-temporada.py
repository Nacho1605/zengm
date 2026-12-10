# Puesto de cada histórico en cada temporada, con la planilla del proyecto
# "Anuarios" del usuario (06/12/2026): puestos_1932_1989.xlsx, una fila por
# fila de la hoja "Jugadores" (jugador, temporada, torneo y club), con el
# lugar que ocupó en las formaciones del anuario, partido por partido
# ("Observaciones": "Titular 20: 8 como 4 de 5 en la línea 3 (2-3-5); ...").
#
# Uso:
#   python3 -I tools/argentina/puestos-temporada.py PUESTOS.xlsx [ANUARIO_1931.xlsx] data/argentina/historicos/puestos-por-temporada.json
#
# (desde el 07/12/2026, también la hoja "Puestos" del anuario de 1931, igual)
#
# Cómo se decide el puesto de una temporada (todas las filas de ese año, de
# todos sus clubes y torneos, sumadas):
# - cada lugar de la formación vale un puesto del archivo, con las mismas
#   equivalencias que la planilla (hoja "Notas"): arquero C; 2-3-5: zagueros
#   FC y PF, medios 4 y 6 GF, 5 G, punteros SF, insiders PG, 9 F; defensa de
#   4 (desde 1962): puntas GF, 2.º FC, 3.º PF; 4-3-3: puntas de la delantera
#   SF, el del centro F; medio de 3: el del centro G, el primero SG y el
#   tercero PG (la planilla los deja a los dos como "Volante"; en el anuario
#   el medio se escribe 8, 5, 10, y el 10 era el enganche: así lo leía la
#   parte 3 desde el 04/12, numeración clásica); 4-3-1-2: el 1 PG, los 2 F;
#   4-4-2: los de los costados SG, los 2 de arriba F;
# - los lugares que el orden no alcanza a decir (la planilla los deja sin
#   puesto): los dos volantes de la 1-4-2-4 (G, SG o PG) y los dos
#   delanteros del medio (F o PG), los del medio de la 4-4-2 (G o PG) y,
#   desde 1985/86 (sin líneas), del 6.º al 11.º: el puesto que el jugador
#   ocupó en sus otras temporadas, si es uno de esos; si no, la numeración
#   clásica (1-4-2-4: el primer volante G, el segundo SG; delanteros del
#   medio: F con 0,35 goles por partido o más, PG con menos; sin líneas: 6.º
#   SG, 7.º G, 8.º PG, 9.º y 11.º SF, 10.º F);
# - gana el puesto con más partidos; "otro", el segundo si ocupó un cuarto o
#   más de los partidos con puesto (sirve de posición secundaria);
# - arqueros: el que es arquero en la tanda lo es todas las temporadas, y
#   ninguno de campo pasa a arquero;
# - sin ninguna formación ese año (solo entró desde el banco o no figura): el
#   puesto que más ocupó en su carrera, y si no hay ninguno, el de la tanda.
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl
sys.path.insert(0, str(Path(__file__).resolve().parent))
from anuario_unir import filas as unir_filas  # noqa: E402 (los 11 brasileños, 10/12/2026)

*planillas, salida = sys.argv[1:]
D = Path(__file__).resolve().parents[2] / "data" / "argentina"

DEF4 = {1: "GF", 2: "FC", 3: "PF", 4: "GF"}
FIJO = {
    "2-3-5": {1: {1: "FC", 2: "PF"}, 2: {1: "GF", 2: "G", 3: "GF"}, 3: {1: "SF", 2: "PG", 3: "F", 4: "PG", 5: "SF"}},
    "4-2-4": {1: DEF4, 2: {1: "?MED1", 2: "?MED2"}, 3: {1: "SF", 2: "?DEL", 3: "?DEL", 4: "SF"}},
    "4-3-3": {1: DEF4, 2: {1: "SG", 2: "G", 3: "PG"}, 3: {1: "SF", 2: "F", 3: "SF"}},
    "4-3-1-2": {1: DEF4, 2: {1: "SG", 2: "G", 3: "SG"}, 3: {1: "PG"}, 4: {1: "F", 2: "F"}},
    "4-4-2": {1: DEF4, 2: {1: "SG", 2: "?MED4", 3: "?MED4", 4: "SG"}, 3: {1: "F", 2: "F"}},
}
SIN_LINEAS = {2: "GF", 3: "FC", 4: "PF", 5: "GF", 6: "?N6", 7: "?N7", 8: "?N8", 9: "?N9", 10: "?N10", 11: "?N11"}
# Lugares dudosos: puestos posibles y el de la numeración clásica
DUDOSO = {
    "?MED1": ({"G", "SG", "PG"}, "G"),
    "?MED2": ({"G", "SG", "PG"}, "SG"),
    "?MED4": ({"G", "PG", "SG"}, "G"),
    "?DEL": ({"F", "PG"}, None),
    "?N6": ({"SG", "G", "PG"}, "SG"),
    "?N7": ({"G", "SG"}, "G"),
    "?N8": ({"PG", "SG"}, "PG"),
    "?N9": ({"SF", "F", "PG"}, "SF"),
    "?N10": ({"F", "PG"}, "F"),
    "?N11": ({"SF", "F", "PG"}, "SF"),
}
PLANILLA = {
    "Arquero": "C", "Central derecho": "FC", "Central izquierdo": "PF", "Lateral": "GF", "Volante central": "G",
    "Volante": "SG", "Enganche": "PG", "Puntero": "SF", "Centrodelantero": "F",
}
RE_TIT = re.compile(r"Titular (\d+)")
RE_LUGAR = re.compile(
    r"(\d+) como (?:(arquero)|(\d+) de (\d+) en la línea (\d+) \(([\d-]+)\)|(\d+)º de la formación sin líneas)"
)


def temporada(anio, torneo):
    """Como en la tanda: las temporadas partidas, al año en que terminan,
    salvo el Nacional (1985/86: el Nacional 1985 se jugó en 1985)."""
    s = str(anio)
    if "/" not in s:
        return int(s)
    return int(s[:4]) + (0 if "Nacional" in torneo else 1)


# Planilla: filas por (jugador, temporada, club)
filas = defaultdict(list)
n_filas = 0
for xlsx in planillas:
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    for r in list(unir_filas(wb["Puestos"].iter_rows(values_only=True)))[1:]:
        if r[0] is None:
            continue
        n_filas += 1
        filas[(r[3], temporada(r[0], r[1]), r[2])].append(r)
print(f"Planilla: {n_filas} filas")


def lugares(r):
    """Lista de (código o dudoso, partidos) de una fila de la planilla."""
    out = []
    for m in RE_LUGAR.finditer(r[9] or ""):
        n = int(m.group(1))
        if m.group(2):
            out.append(("C", n))
        elif m.group(7):
            k = int(m.group(7))
            out.append((SIN_LINEAS.get(k), n))
        else:
            k, linea, esquema = int(m.group(3)), int(m.group(5)), m.group(6)
            out.append((FIJO.get(esquema, {}).get(linea, {}).get(k), n))
    return out


js = []
# Todas las tandas (la 4, las leyendas que siguieron después de 1990, desde el
# 07/12/2026); cada jugador se decide solo con sus filas
for n in sorted(int(f.stem.split("-")[1]) for f in (D / "historicos").glob("tanda-*.json")):
    js += json.load(open(D / "historicos" / f"tanda-{n}.json"))["jugadores"]

usadas = set()
resultado = {}
cuenta = Counter()
acuerdo = Counter()
desacuerdo = Counter()
cambio_carrera = Counter()
for j in js:
    arquero = j["pos"] == "C"
    por_temp = defaultdict(list)  # temporada -> [(código, partidos)]
    planilla_temp = defaultdict(Counter)  # temporada -> puesto de la planilla (por partidos)
    goles_temp = Counter()
    pj_temp = Counter()
    for c in j["carrera"]:
        k = (j["anuario"], c["temporada"], c["clubAnuario"])
        goles_temp[c["temporada"]] += c.get("goles", 0) or 0
        pj_temp[c["temporada"]] += c.get("pj", 0) or 0
        for r in filas.get(k, []):
            usadas.add(k)
            lu = lugares(r)
            por_temp[c["temporada"]] += lu
            if r[4]:
                planilla_temp[c["temporada"]][PLANILLA[r[4]]] += sum(x for _, x in lu) or 1
    # Tendencia: los lugares que no dejan dudas, en toda la carrera
    tendencia = Counter()
    for lu in por_temp.values():
        for cod, n in lu:
            if cod and not cod.startswith("?") and (cod == "C") == arquero:
                tendencia[cod] += n
    temporadas = {}
    total = Counter()
    for t in sorted({c["temporada"] for c in j["carrera"]}):
        cont = Counter()
        como = "planilla"
        for cod, n in por_temp.get(t, []):
            if cod is None:
                continue
            if cod.startswith("?"):
                posibles, clasico = DUDOSO[cod]
                tend = [(v, p) for p, v in tendencia.items() if p in posibles]
                if tend:
                    cod = max(tend)[1]
                    como = "tendencia" if como == "planilla" else como
                elif clasico:
                    cod = clasico
                    como = "numeracion"
                else:
                    cod = "F" if pj_temp[t] and goles_temp[t] / pj_temp[t] >= 0.35 else "PG"
                    como = "goles"
            if arquero:
                cod = "C"
            elif cod == "C":
                continue
            cont[cod] += n
        if not cont:
            pos = "C" if arquero else (tendencia.most_common(1)[0][0] if tendencia else j["pos"])
            temporadas[str(t)] = {"pos": pos, "como": "sin formacion"}
            cuenta["sin formacion"] += 1
            continue
        orden = sorted(cont.items(), key=lambda x: (-x[1], x[0]))
        pos = orden[0][0]
        fila = {"pos": pos, "como": como}
        tot = sum(cont.values())
        if len(orden) > 1 and orden[1][1] * 4 >= tot:
            fila["otro"] = orden[1][0]
        temporadas[str(t)] = fila
        total.update(cont)
        cuenta[como] += 1
        if planilla_temp[t]:
            p_pl = planilla_temp[t].most_common(1)[0][0]
            (acuerdo if p_pl == pos else desacuerdo)[(p_pl, pos)] += 1
    carrera = "C" if arquero else (total.most_common(1)[0][0] if total else j["pos"])
    cambio_carrera[(j["pos"], carrera)] += 1
    resultado[f"{j['anuario']}|{j['nacimiento']}"] = {"carrera": carrera, "temporadas": temporadas}

sin_jugador = [k for k in filas if k not in usadas]
print(f"Tandas: {len(js)} jugadores, {sum(len(j['carrera']) for j in js)} filas de carrera")
print(f"Filas de la planilla sin jugador en las tandas: {len(sin_jugador)} {sin_jugador[:5]}")
print(f"Temporadas por cómo se decidió: {dict(cuenta)}")
print(
    f"Contra el puesto de la planilla (cuando lo da): igual {sum(acuerdo.values())}, distinto {sum(desacuerdo.values())}: "
    + ", ".join(f"{a}→{b} {n}" for (a, b), n in desacuerdo.most_common(8))
)
cambian = {k: v for k, v in cambio_carrera.items() if k[0] != k[1]}
print(
    f"Puesto de carrera: igual al de la tanda {sum(v for k, v in cambio_carrera.items() if k[0] == k[1])}, distinto {sum(cambian.values())}: "
    + ", ".join(f"{a}→{b} {n}" for (a, b), n in sorted(cambian.items(), key=lambda x: -x[1])[:12])
)
json.dump(
    {
        "_nota": "Puesto de cada histórico en cada temporada (y el de su carrera), de la planilla del proyecto 'Anuarios' del usuario (06/12/2026, tablas-historicas/fuente/puestos_1932_1989.xlsx; desde el 07/12/2026, también 1931, del anuario de 1931: anuario_1931.xlsx), con tools/argentina/puestos-temporada.py (ahí, cómo se decide). Clave: 'ANUARIO|NACIMIENTO' de la tanda. 'como': planilla (el lugar en las formaciones), tendencia (lugar dudoso: el puesto de sus otras temporadas), numeracion (lugar dudoso: la numeración clásica), goles (delantero del medio de la 1-4-2-4: F o PG por goles) o 'sin formacion' (el de su carrera). Lo usa historicos.ts desde la v3.5.8; historicos/puestos.json (el usuario) manda.",
        "jugadores": resultado,
    },
    open(salida, "w"),
    ensure_ascii=False,
    separators=(",", ":"),
)
print(f"Escrito {salida}")
