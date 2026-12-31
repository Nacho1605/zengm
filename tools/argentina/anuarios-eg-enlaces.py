# Quién es quién en los anuarios de El Gráfico 1989-90 a 1996-97 (desde la
# v3.8.0): cada jugador de la planilla es un histórico que ya está en las
# tandas (sigue su carrera), uno nuevo (la tanda 6), una leyenda de la base
# que volvió de la pausa (al final de la tanda 6) o uno de los retirados en
# pausa (retirados/en-pausa.json: quedan afuera, como hasta ahora). Solo lee;
# escribe data/argentina/historicos/eg-enlaces.json, que lee
# historicos-tanda.py --1990, y un informe. Uso:
#
#   python3 -I tools/argentina/anuarios-eg-enlaces.py PLANILLA_EG.xlsx data/argentina/historicos/eg-enlaces.json INFORME.md
#
# Correr con las tandas 1 a 5 de antes de la v3.8.0 (o rehechas: el enlace usa
# solo sus temporadas de 1931-1989, que no cambian).
#
# Cómo se decide (la planilla marca "Figura en 1967-1989" por el nombre; con el
# mismo nombre hay homónimos):
# - el mismo jugador si no pasaron 10 años o más sin jugar entre su última
#   temporada de las tandas y la primera de El Gráfico (la regla de los
#   homónimos de las tandas), o si el debut que da El Gráfico es el de su
#   carrera en las tandas (Maradona, Burruchaga o Ramón Díaz, que volvieron de
#   afuera), y su nacimiento no lo hace debutar con menos de 16 años (Abrigo,
#   nacido en 1974, no es el de Newell's 1980). El debut que da
#   El Gráfico no alcanza para separarlos: Chaco For Ever les pone 1989 a los
#   que jugaron los Nacionales de los 80 (Esquivel);
# - si cuadran dos homónimos, el que jugó en el club del debut o en los de El
#   Gráfico y, si no, el de la carrera más reciente;
# - si no cuadra ninguno, es otro jugador con el mismo nombre (nuevo, tanda 6);
# - las leyendas de la base que no tenían carrera en 1967-1989 y no están en
#   pausa siguen en la tanda 4;
# - los retirados en pausa (retirados/en-pausa.json): afuera, por el nombre
#   completo y el nacimiento (±4: el de la base puede estar corrido, Riquelme
#   1982 y 1978 en El Gráfico); los que volvieron de la pausa (los 10 del
#   19/12/2026: Riquelme, Verón, Palermo...; "volvieron" en en-pausa.json), igual,
#   a "leyendas": la tanda 6 los carga al final, con su pid.
import json
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anuario_eg  # noqa: E402

PLANILLA, SALIDA, INFORME = sys.argv[1:4]
RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"


def sin(x):
    return "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn").upper()


def tokens(x):
    x = "".join(c for c in unicodedata.normalize("NFD", x) if unicodedata.category(c) != "Mn").upper()
    return {w for w in x.replace(",", " ").replace(".", " ").split() if len(w) > 1}


wa = openpyxl.load_workbook(DATOS / "tablas-historicas/fuente/anuarios_1967_1989_parte2.xlsx", read_only=True, data_only=True)
N67 = {r[3] for r in wa["Jugadores"].iter_rows(min_row=2, values_only=True) if r and r[3]}
filas, personas, avisos = anuario_eg.leer(PLANILLA, N67)

# Los históricos de las tandas, por el nombre del anuario
CAND = defaultdict(list)
for f in sorted((DATOS / "historicos").glob("tanda-*.json")):
    k = int(f.stem.split("-")[1])
    if k > 5:
        continue
    for e in json.load(open(f))["jugadores"]:
        ts = [t["temporada"] for t in e["temporadas"] if t["temporada"] <= 1989]
        if not ts:
            continue
        CAND[e["anuario"]].append({"tanda": k, "homonimo": e.get("homonimo"), "primera": min(ts), "ultima": max(ts), "clubes": sorted({c["club"] for c in e["carrera"] if c["temporada"] <= 1989}), "nacimiento": e["nacimiento"]})
LEY = {e["nombreAnuario"]: e for e in json.load(open(DATOS / "leyendas.json"))["jugadores"] if e.get("nombreAnuario")}
POR_APELLIDO = defaultdict(list)
for _n, _cs in CAND.items():
    for _c in _cs:
        POR_APELLIDO[sin(_n.partition(",")[0])].append((_n, _c))


def _una_letra(a, b):
    return anuario_eg._parecido(a, b) and abs(len(a) - len(b)) <= 1 and a[:1] == b[:1]


def compatibles(a, b):
    """Los nombres de pila de uno están en los del otro (en cualquier orden,
    con una letra de diferencia: Wilfrido y Wilfredo, Ceferino y Seferino)."""
    A, B = sorted((anuario_eg._de_pila(a), anuario_eg._de_pila(b)), key=len)
    return bool(A) and all(any(_una_letra(x, y) for y in B) for x in A)


# Otra grafía que no es el mismo: Zabala (El Gráfico: debut en 1989 en Racing
# de Córdoba) no es el César Zabala de Talleres de 1989
NO_ENLAZAR = {"ZABALA, César Fabián"}


def variantes(n, p):
    """Otra grafía del mismo jugador en las tandas (nombres de pila en otro
    orden o incompletos: "REDONDO, Carlos Fernando" y "REDONDO, Fernando
    Carlos"): mismo apellido, nombres compatibles, el debut de El Gráfico
    dentro de su carrera y el nacimiento que cuadra."""
    B, D = p["nacimiento"], p["debutAnio"]
    out = []
    if n in NO_ENLAZAR:
        return out
    for ap, lista in POR_APELLIDO.items():
        if not anuario_eg._parecido(ap, sin(n.partition(",")[0])):
            continue
        for a, c in lista:
            if a != n and compatibles(a, n) and D is not None and c["primera"] - 2 <= D <= c["ultima"] + 1 and (B is None or c["primera"] - B >= 16):
                out.append((a, c))
    return out
PAUSA = json.load(open(DATOS / "retirados/en-pausa.json"))["jugadores"]
# Los que volvieron de la pausa (desde el 19/12/2026; el usuario: "Volvé a
# cargar a los 10 en pausa para poder armar 1997"): leyendas de la base con su
# pid, al final de la tanda 6 ("leyendas")
VOLVIERON = json.load(open(DATOS / "retirados/en-pausa.json")).get("volvieron", [])

# Los que El Gráfico escribe con otro apellido (31/12/2026: Abbondancieri es
# Roberto Abbondanzieri; el usuario le corrigió el nombre)
ALIAS_PAUSA = {"ABBONDANCIERI, Roberto Carlos": {"ROBERTO", "ABBONDANZIERI"}}
# El mismo aunque pasen 10 años o más (31/12/2026): Alex Gustavo Rodríguez,
# Deportivo Armenio 1988 y 1989 y Chacarita 2000 (la guía de El Gráfico: debut
# el 14/05/1988)
MISMO_A_MANO = {"RODRIGUEZ, Alex Gustavo"}
enlaces, nuevos, pausa, volvieron = {}, {}, {}, {}
dudas = []
grafias = []
for n, p in sorted(personas.items()):
    B, D = p["nacimiento"], p["debutAnio"]
    clubes_eg = {f["abrev"] for f in p["filas"]}
    primera_eg = min(f["temporada"] for f in p["filas"])
    # En pausa
    t = tokens(n) | ALIAS_PAUSA.get(n, set())
    for lista, destino in ((PAUSA, pausa), (VOLVIERON, volvieron)):
        # (31/12/2026) sin nacimiento en El Gráfico, el de la pausa tiene que
        # tener 16 años o más en esa temporada: el Carlos Sánchez de Instituto
        # en 2000 no es el nacido en 1986 (retirado de la planilla de libres)
        en_pausa = [x for x in lista if tokens(x["nombre"]) <= t and (primera_eg - x["nacimiento"] >= 16 if B is None else abs(x["nacimiento"] - B) <= 4)]
        if en_pausa:
            destino[n] = {"nombre": en_pausa[0]["nombre"], "nacimiento": en_pausa[0]["nacimiento"], "pid": en_pausa[0]["pid"]}
            break
    if n in pausa or n in volvieron:
        continue
    cands = CAND.get(n, [])
    if not cands and n in LEY:
        enlaces[n] = {"anuario": n, "homonimo": None, "tanda": 4, "como": "leyenda de la base sin carrera en 1967-1989"}
        continue
    if not cands:
        vs = variantes(n, p)
        if len(vs) == 1:
            a, c = vs[0]
            enlaces[n] = {"anuario": a, "homonimo": c["homonimo"], "tanda": c["tanda"], "como": "otra grafía"}
            grafias.append(f"- {n} → **{a}** ({c['primera']}-{c['ultima']} {'/'.join(c['clubes'])}; El Gráfico: nacido en {p['nacimiento']}, debut {p['debutAnio']} en {p['debutClub']})")
            continue
        if len(vs) > 1:
            dudas.append(f"- **{n}**: puede ser " + " o ".join(f"{a} ({c['primera']}-{c['ultima']})" for a, c in vs) + "; queda como jugador nuevo")
        nuevos[n] = {"como": "no está en 1932-1989" if not p["figura"] else "en 1967-1989 solo jugó liguillas o torneos de clasificación (fuera de las tandas)"}
        continue
    ok = []
    for c in cands:
        nac_ok = B is None or c["primera"] - B >= 16
        mismo_debut = D is not None and c["primera"] - 2 <= D <= c["ultima"] + 1
        if nac_ok and (primera_eg - c["ultima"] < 10 or mismo_debut or n in MISMO_A_MANO):
            club = bool(clubes_eg & set(c["clubes"])) or any(sin(p["debutClub"] or "").startswith(sin(x)[:4]) for x in c["clubes"])
            ok.append((c, "club" if club else "hueco"))
    if not ok:
        nuevos[n] = {"como": "homónimo de uno de 1932-1989 (10 años o más sin jugar, o el nacimiento no cuadra)", "homonimos": [{k: c[k] for k in ("tanda", "homonimo", "primera", "ultima")} for c in cands]}
        dudas.append(f"- **{n}** (El Gráfico: nacido en {B}, debut {D} en {p['debutClub']}; {sorted(clubes_eg)} desde {primera_eg}): otro jugador. En las tandas: " + "; ".join(f"{c['primera']}-{c['ultima']} {'/'.join(c['clubes'])}" for c in cands))
        continue
    c, como = max(ok, key=lambda x: (x[1] == "club", x[0]["ultima"]))
    enlaces[n] = {"anuario": n, "homonimo": c["homonimo"], "tanda": c["tanda"], "como": como}
    if len(cands) > 1 or D > c["ultima"] + 1 or primera_eg - c["ultima"] >= 5:
        dudas.append(f"- **{n}** (El Gráfico: nacido en {B}, debut {D} en {p['debutClub']}; {sorted(clubes_eg)} desde {primera_eg}): el de las tandas {c['primera']}-{c['ultima']} {'/'.join(c['clubes'])}" + (f" (homónimo {c['homonimo']})" if c["homonimo"] else "") + f"" + (f"; El Gráfico da el debut en {D}" if D > c["ultima"] + 1 else "") + (f"; los otros: " + "; ".join(f"{x['primera']}-{x['ultima']} {'/'.join(x['clubes'])}" for x in cands if x is not c) if len(cands) > 1 else ""))
# Descongelados solos (desde el 25/12/2026; el usuario: "cuando aparezca la
# primera ficha de un congelado, como en el caso de 1998 de Bermúdez, Córdoba
# y Milito, se descongelará automáticamente"): la leyenda de la base en pausa
# que tiene una fila de El Gráfico con partidos pasa a "volvieron" de
# retirados/en-pausa.json (se escribe acá, con "volvio" y "automatico") y a
# "leyendas" (al final de la tanda 6, con su pid). Los retirados de la planilla
# de libres en pausa no: esos esperan su arreglo (TRASPASO §7, 18) y quedan en
# "enPausa", con un aviso
EN_PAUSA = DATOS / "retirados/en-pausa.json"
descongelados = []
for n, v in list(pausa.items()):
    x = next(x for x in PAUSA if x["pid"] == v["pid"])
    filas = sorted((f for f in personas[n]["filas"] if f["pj"] > 0), key=lambda f: f["temporada"])
    if not filas:
        continue
    if x.get("grupo") != "leyenda de la base":
        print(f"AVISO: {v['nombre']} (en pausa, {x.get('grupo')}) tiene fichas de El Gráfico y sigue en pausa")
        continue
    descongelados.append((n, x, f"primera ficha de El Gráfico: {filas[0]['temporada']} {filas[0]['abrev']}"))
if descongelados:
    raw = EN_PAUSA.read_text()
    cfg = json.loads(raw)
    for n, x, como in descongelados:
        cfg["jugadores"] = [y for y in cfg["jugadores"] if y["pid"] != x["pid"]]
        cfg["volvieron"].append(dict(x, volvio=__import__("datetime").date.today().isoformat(), automatico=como))
        volvieron[n] = pausa.pop(n)
        print(f"Descongelado: {x['nombre']} ({como})")
    EN_PAUSA.write_text(json.dumps(cfg, ensure_ascii=False, indent="\t") + ("\n" if raw.endswith("\n") else ""))
    volvieron = dict(sorted(volvieron.items()))
# Los que figuran sin ningún partido (5): afuera de la tanda 6; si después
# juegan (1991-92), entran al final como cualquier nuevo
sin_partidos = sorted(n for n in nuevos if not any(f["pj"] > 0 for f in personas[n]["filas"]))
for n in sin_partidos:
    del nuevos[n]
# Los nuevos en el orden de la vez anterior y los que se agregan, al final (el
# orden de la tanda 6 es el de "nuevos": así, con otra temporada, por ejemplo
# 1991-92, no cambia el pid de ninguno de los que ya estaban)
if Path(SALIDA).exists():
    antes = list(json.load(open(SALIDA)).get("nuevos", {}))
    orden = {n: i for i, n in enumerate(antes)}
    nuevos = dict(sorted(nuevos.items(), key=lambda kv: (orden.get(kv[0], len(orden)), list(nuevos).index(kv[0]))))
    salen = [n for n in antes if n not in nuevos]
    if salen:
        print(f"AVISO: {len(salen)} nuevos de la vez anterior ya no lo son (cambia el pid de los que siguen): {salen[:10]}")
json.dump({
    "_nota": "Quién es quién en los anuarios de El Gráfico 1989-90 a 1996-97 (sin 1991-92), lo escribe tools/argentina/anuarios-eg-enlaces.py y lo lee historicos-tanda.py --1990 (desde la v3.8.0). 'enlaces': el nombre de El Gráfico → el histórico de las tandas que sigue (anuario, homonimo, tanda). 'nuevos': jugadores nuevos (tanda 6). 'leyendas': leyendas de la base que volvieron de la pausa (retirados/en-pausa.json, 'volvieron'; desde el 19/12/2026): con su pid, al final de la tanda 6. 'enPausa': retirados en pausa (retirados/en-pausa.json), afuera. 'sinPartidos': nuevos que figuran sin ningún partido, afuera.",
    "enlaces": enlaces,
    "nuevos": nuevos,
    "leyendas": volvieron,
    "enPausa": pausa,
    "sinPartidos": sin_partidos,
}, open(SALIDA, "w"), ensure_ascii=False, indent="\t")
L = ["# Anuarios de El Gráfico 1989-90 a 1996-97: quién es quién", "",
     f"Lo arma `tools/argentina/anuarios-eg-enlaces.py` (v3.8.0). De {len(personas)} jugadores de la planilla (con las grafías juntadas):", "",
     f"- {len(enlaces)} siguen la carrera de un histórico que ya estaba;",
     f"- {len(nuevos)} son nuevos (tanda 6) y {len(sin_partidos)} figuran sin ningún partido (afuera);",
     f"- {len(volvieron)} son leyendas de la base que volvieron de la pausa (al final de la tanda 6, con su pid): " + ", ".join(f"{v['nombre']}" for v in volvieron.values()) + ";",
     f"- {len(pausa)} son retirados en pausa y quedan afuera: " + ", ".join(f"{v['nombre']}" for v in pausa.values()) + ".", "",
     "## Grafías juntadas y avisos de la planilla", ""] + [f"- {a}" for a in avisos] + ["", "## El mismo jugador con otra grafía en 1967-1989 (nombres de pila en otro orden o incompletos)", ""] + grafias + ["", "## Casos para mirar (homónimos, huecos largos o enlace por el club)", ""] + dudas + [""]
open(INFORME, "w").write("\n".join(L))
print(f"{len(enlaces)} enlaces, {len(nuevos)} nuevos, {len(volvieron)} leyendas que volvieron de la pausa, {len(pausa)} en pausa; {len(dudas)} casos para mirar")
