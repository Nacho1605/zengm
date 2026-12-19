# Temporada 1991-92 (Apertura 1991 y Clausura 1992) desde las páginas de El
# Gráfico, fecha por fecha (el usuario, 18/12/2026: no hay anuario de 1991-92;
# manda las capturas de cada fecha y Claude las pasa tal cual a
# data/argentina/tablas-historicas/fuente/1991-92/TORNEO-fecha-NN.txt).
#
# Uso: python3 -I tools/argentina/eg-1992.py [CARPETA] [--informe SALIDA.md] [--json SALIDA.json]
#
# Lee las fechas transcriptas y controla cada una:
# - el partido existe en partidos-historicos/1992.json (RSSSF) con el mismo
#   resultado (y la fecha, si la revista la da);
# - los goleadores suman el resultado y están en la cancha;
# - 11 titulares por equipo, cada marca (x) con su nota y cada cambio con el
#   minuto;
# - cada jugador contra los históricos de las tandas (historicos/tanda-*.json,
#   1931-1997 con El Gráfico): el de su club en 1990, 1991 o 1993; si no, el
#   que jugó en 1990-1993 o entre 1985 y 1999 (con edad para jugar en
#   1991-92); otra grafía en su club; dudosos y sin anuario.
# Con --json escribe lo leído (minutos, puntajes, goles) para armar la
# temporada cuando estén todas las fechas. No toca el archivo.
#
# Partido suspendido y continuado otro día (Quilmes - Ferro, 15ª del
# Clausura: suspendido a los 82', los 8 minutos que faltaban el 24/6, con
# otros jugadores): dos bloques con el mismo partido, el primero con
# "suspendido: 82'" y el segundo con "continuacion: 82'" (empieza en ese
# minuto; los cambios, con el minuto del partido). En 1992.json son dos
# filas: la suspendida ("Suspended" en sus notas) y la que se completó.
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
CARPETA = DATOS / "tablas-historicas/fuente/1991-92"
CERCA = (1985, 1999)  # temporadas en las que se busca al jugador fuera de su club

NOMBRE = r"[^()]+?"
RE_JUG = re.compile(r"^\s*(" + NOMBRE + r")\s*\((\d+|-)\)\s*((?:\(x+\)\s*)?)$")
RE_NOTA = re.compile(r"^(?:\((x+)\)\s*)?(.*)$")
RE_CAMBIO = re.compile(r"^(Lesionado, reemplazado|Reemplazado) por (" + NOMBRE + r")\s*\((\d+|-)\)\s*(?:\((x+)\)\s*)?(?:a los (\d+)')?\.$")
RE_EXPULSION = re.compile(r"^Expulsado a los (\d+)'(?: por ([^;.]+))?[.;]\s*(?:(" + NOMBRE + r") ocupó el arco\.)?$")
RE_GOL = re.compile(r"^(.+?) (\d+)'(?: \(([^)]+)\))?$")


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z ]", " ", s.replace("'", "")).split()


# Puesto de cada lugar de la formación (desde el 19/12/2026; el usuario: "en
# los anuarios, estas están separadas por 'punto y coma' (;), por ejemplo, en
# una 4-3-1-2, Arquero; Lateral, Central, Central, Lateral; Volante, Volante
# (Pivote), Volante; Enganche; Delantero Centro, Delantero Centro"). Por los
# grupos que separa el ";": el arquero; la defensa (el primer grupo; si es de 1
# o 2, líbero o stoppers, también el siguiente); el ataque (el último); el
# medio (los de entre los dos: un grupo de 1 pegado al ataque es el enganche y
# uno pegado a la defensa, el pivote). "X": interior o enganche (en la 4-4-2
# la revista los pone en cualquier orden: lo decide el jugador, en
# historicos-ovr-temporada.py). None: la revista no separa las líneas (1-4-6,
# 1-8-2...).
def puestos_formacion(tam):
    if sum(tam) != 11 or tam[0] != 1 or len(tam) < 4:
        return None
    resto = list(tam[1:])
    d, resto = ([resto[0]], resto[1:]) if resto[0] >= 3 else (resto[:2], resto[2:])
    if len(resto) < 2 or resto[-1] > 3:
        return None
    ata, medio = resto[-1], resto[:-1]
    if len(d) == 2 and d[0] == 1:
        defensa = ["FC"] + {4: ["GF", "FC", "PF", "GF"], 3: ["GF", "PF", "GF"], 2: ["FC", "PF"]}.get(d[1], [None] * d[1])
    elif d == [2, 2]:
        defensa = ["FC", "PF", "GF", "GF"]
    else:
        defensa = {4: ["GF", "FC", "PF", "GF"], 3: ["FC", "FC", "PF"], 5: ["GF", "FC", "FC", "PF", "GF"]}.get(sum(d))
    if defensa is None or None in defensa:
        return None
    eng = len(medio) >= 2 and medio[-1] == 1
    piv = len(medio) >= 2 and medio[0] == 1
    m = sum(medio) - eng - piv
    if medio == [2, 2]:
        centro = ["G", "G", "X", "X"]
    elif m == 1:
        centro = ["X"] if piv else ["G"]
    elif m == 2:
        centro = ["SG", "X"] if piv else ["G", "SG"] if eng else ["G", "X"]
    elif m == 3:
        centro = ["SG", "X", "SG"] if piv else ["SG", "G", "SG"]
    elif m == 4:
        centro = ["SG", "SG", "X", "SG"] if piv else ["SG", "G", "SG", "SG"] if eng else ["SG", "G", "X", "X"]
    elif m == 5:
        centro = ["GF", "SG", "G", "X", "GF"] if len(defensa) <= 3 else ["SG", "SG", "G", "X", "SG"]
    elif m == 0:
        centro = []
    else:
        return None
    centro = (["G"] if piv else []) + centro + (["PG"] if eng else [])
    ataque = {1: ["F"], 2: ["F", "F"], 3: ["SF", "F", "SF"]}[ata]
    return ["C"] + defensa + centro + ataque


def leer_fecha(ruta):
    torneo = fecha = None
    partidos, equipo_fecha = [], None
    p = None
    for linea in ruta.read_text(encoding="utf8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") and not linea.startswith("##"):
            continue
        if linea.startswith("torneo:"):
            torneo = linea.split(":", 1)[1].strip()
            continue
        if linea.startswith("fecha:") and p is None:
            fecha = int(linea.split(":", 1)[1])
            continue
        m = re.fullmatch(r"## (\w+) (\d+) - (\d+) (\w+)", linea)
        if m:
            p = {"local": m[1], "visitante": m[4], "goles": [int(m[2]), int(m[3])], "equipos": {}, "goleadores": {m[1]: [], m[4]: []}}
            for c in (m[1], m[4]):
                p["equipos"][c] = {"titulares": [], "notas": [], "suplentes": [], "dt": None}
            partidos.append(p)
            continue
        if linea == "## Equipo de la fecha":
            p, equipo_fecha = None, []
            continue
        if equipo_fecha is not None:
            if linea.startswith("árbitro:"):
                equipo_fecha.append({"arbitro": linea.split(":", 1)[1].strip()})
            else:
                for g, grupo in enumerate(linea.rstrip(".").split(";")):
                    for j in grupo.split(","):
                        mm = re.fullmatch(r"\s*(.+?) \((\d+)\) (\w+)\s*", j)
                        equipo_fecha.append({"jugador": mm[1], "puntaje": int(mm[2]), "club": mm[3], "linea": g})
            continue
        if " | " in linea or re.match(r"^(jugado|cancha|calificación):", linea):
            for parte in linea.split(" | "):
                k, v = parte.split(":", 1)
                p[k.strip()] = v.strip()
            continue
        if linea.startswith("detalle:"):
            p["detalle"] = linea.split(":", 1)[1].strip()
            continue
        m = re.fullmatch(r"goles (\w+): (.+)", linea)
        if m:
            for g in m[2].split(", "):
                mm = RE_GOL.fullmatch(g.strip())
                p["goleadores"][m[1]].append({"jugador": mm[1], "minuto": int(mm[2]), "tipo": mm[3]})
            continue
        m = re.fullmatch(r"(\w+) suplentes: (.+)\.", linea)
        if m:
            p["equipos"][m[1]]["suplentes"] = [s.strip() for s in m[2].split(",")]
            continue
        m = re.fullmatch(r"(\w+) DT: (.+)\.", linea)
        if m:
            p["equipos"][m[1]]["dt"] = m[2]
            continue
        m = re.fullmatch(r"(\w+) (\(x+\) )?(.+)", linea)
        if m and m[1] in p["equipos"] and not linea.startswith(m[1] + ":"):
            p["equipos"][m[1]]["notas"].append(((m[2] or "").strip(" ()"), m[3]))
            continue
        m = re.fullmatch(r"(\w+): (.+)\.", linea)
        if m and m[1] in p["equipos"]:
            pf = puestos_formacion([len(grupo.split(",")) for grupo in m[2].split(";")])
            for g, grupo in enumerate(m[2].split(";")):
                for j in grupo.split(","):
                    mm = RE_JUG.fullmatch(j)
                    if not mm:
                        raise SystemExit(f"{ruta.name}: no se lee el jugador «{j}»")
                    p["equipos"][m[1]]["titulares"].append(
                        {"jugador": mm[1].strip(), "puntaje": None if mm[2] == "-" else int(mm[2]), "marca": mm[3].strip(" ()") or None, "linea": g})
            for i, t in enumerate(p["equipos"][m[1]]["titulares"][-11:] if pf else []):
                t["puesto"] = pf[i]
            continue
        raise SystemExit(f"{ruta.name}: no se lee la línea «{linea}»")
    return {"archivo": ruta.name, "torneo": torneo, "fecha": fecha, "partidos": partidos, "equipoDeLaFecha": equipo_fecha}


avisos_cambio = []


def jugaron(p, club, problemas, donde):
    """Cada jugador que entró a la cancha: minutos, puntaje, titular."""
    e = p["equipos"][club]
    fin = int(p["suspendido"].rstrip("'")) if "suspendido" in p else 90
    inicio = int(p["continuacion"].rstrip("'")) if "continuacion" in p else 0
    lista = [dict(t, titular=True, desde=inicio, hasta=fin) for t in e["titulares"]]
    if len(lista) != 11:
        problemas.append(f"{donde} {club}: {len(lista)} titulares")
    marcas = {t["marca"]: t for t in lista if t["marca"]}
    usadas = set()
    for marca, texto in e["notas"]:
        if not marca:
            libres = [k for k in marcas if k not in usadas]
            if len(libres) != 1:
                problemas.append(f"{donde} {club}: nota sin marca «{texto}»")
                continue
            marca = libres[0]
        if marca not in marcas:
            problemas.append(f"{donde} {club}: ({marca}) sin jugador marcado")
            continue
        usadas.add(marca)
        sale = marcas[marca]
        m = RE_CAMBIO.fullmatch(texto)
        if m:
            if m[5] is None:  # la revista no da el minuto (Borrelli, River, fecha 3): el entretiempo
                avisos_cambio.append(f"{donde} {club}: {m[2].strip()} entra sin minuto en la revista; se toma el 45'")
            minuto = int(m[5] or 45)
            sale["hasta"] = minuto
            sale["sale"] = "lesionado" if m[1].startswith("Lesionado") else "cambio"
            lista.append({"jugador": m[2].strip(), "puntaje": None if m[3] == "-" else int(m[3]), "titular": False,
                          "desde": minuto, "hasta": fin, "entraPor": sale["jugador"], "linea": sale["linea"], "puesto": sale.get("puesto")})
            if m[4]:  # el que entró también salió (D'Ascanio, Central, fecha 3)
                marcas[m[4]] = lista[-1]
            continue
        if texto == "Sin dato (página cortada).":  # la captura no llega a la nota (Ferro, fecha 6): juega entero
            avisos_cambio.append(f"{donde} {club}: ({marca}) {sale['jugador']}, nota cortada en la captura; se toma el partido entero")
            continue
        m = re.fullmatch(r"Se retiró lesionado a los (\d+)'\.", texto)
        if m:  # salió sin reemplazo (Trobbiani, Talleres, fecha 9)
            sale["hasta"] = int(m[1])
            sale["sale"] = "lesionado"
            continue
        m = RE_EXPULSION.fullmatch(texto)
        if m:
            sale["hasta"] = int(m[1])
            sale["sale"] = "expulsado"
            sale["motivo"] = (m[2] or "").strip()
            if m[3]:
                sale["alArco"] = m[3].strip()
            continue
        problemas.append(f"{donde} {club}: no se lee la nota «{texto}»")
    for k in marcas:
        if k not in usadas:
            problemas.append(f"{donde} {club}: ({k}) sin nota")
    for j in lista:
        j["minutos"] = j["hasta"] - j["desde"]
        j.pop("marca", None)
    return lista


def coincide(corto, largo):
    """¿El nombre de la revista ("R.A. Díaz", "Monzón", "Pedro Damián Monzón")
    puede ser el otro de la revista o el del anuario ya normalizado?"""
    a, b = norm(corto), norm(largo)
    return bool(a) and len(a) <= len(b) and b[-1] == a[-1] or (a and b and a[-1] == b[-1])


def candidatos_eg(nombre, filas_club):
    """Filas del anuario del club que pueden ser el jugador: el apellido de la
    revista tiene que ser el del anuario; los nombres de pila que da la revista
    (o sus iniciales), los del anuario."""
    t = norm(nombre)
    salida = []
    for n in filas_club:
        ape, _, pila = n.partition(",")
        ape, pila = norm(ape), norm(pila)
        if len(t) < len(ape) or t[len(t) - len(ape):] != ape:
            continue
        resto = t[: len(t) - len(ape)]
        if all(any(x == y or (len(x) == 1 and y.startswith(x)) for y in pila) for x in resto):
            salida.append(n)
    return salida


def nacimiento(k):
    return int(k.rsplit("(", 1)[1][:4])


def enlazar(nombre, club, anuario, historicos):
    """(histórico, tipo, otros): el de su club en 1990-1993; si no, el que jugó
    en 1990-1993 en otro club; si no, en CERCA. Sin nadie con el nombre: otra
    grafía del apellido u otro nombre de pila (ver abajo)."""
    def filas(k, a, b, cl=None):
        return [(t, c) for t, c in historicos[k] if a <= t <= b and (cl is None or c == cl)]

    # con edad para jugar en 1991-92 (16 a 41 años)
    c = [k for k in candidatos_eg(nombre, anuario) if 1950 <= nacimiento(k) <= 1975]
    for prueba, tipo in ((lambda k: filas(k, 1990, 1993, club), "club"), (lambda k: filas(k, 1990, 1993), "otro club"),
                         (lambda k: filas(k, *CERCA), "otro club")):
        g = [k for k in c if prueba(k)]
        if len(g) == 1:
            return g[0], tipo, None
        if len(g) > 1:
            return None, "dudoso", g
    t = norm(nombre)
    parecidos = []
    # (en su club: apellido parecido y el primer nombre de pila; en cualquier
    # club: los mismos dos o más nombres de pila y un apellido algo parecido,
    # "Osvaldo Jorge Ferreyra" = PEREYRA, Osvaldo Jorge)
    for k, n in anuario.items():
        if not filas(k, 1990, 1993) or not 1950 <= nacimiento(k) <= 1975:
            continue
        ape, _, pila = n.partition(",")
        ape, pila = norm(ape), norm(pila)
        if len(t) < len(ape):
            continue
        resto = t[: len(t) - len(ape)]
        r = SequenceMatcher(None, " ".join(t[len(t) - len(ape):]), " ".join(ape)).ratio()
        if filas(k, 1990, 1993, club) and r >= 0.85 and \
                (not resto or pila and (resto[0] == pila[0] or len(resto[0]) == 1 and pila[0].startswith(resto[0]))) \
                or len(resto) >= 2 and resto == pila and r >= 0.75:
            parecidos.append(k)
    if len(parecidos) == 1:
        return parecidos[0], "grafía", None
    if len(parecidos) > 1:
        return None, "dudoso", parecidos
    # sin nadie: los del mismo nombre de otros años y apellidos parecidos de
    # otros clubes en 1990-1993 (solo de aviso)
    otros = [k for k in candidatos_eg(nombre, anuario) if k not in c or not filas(k, *CERCA)]
    for k, n in anuario.items():
        ape = norm(n.partition(",")[0])
        if not filas(k, 1990, 1993) or not 1950 <= nacimiento(k) <= 1975 or len(t) < len(ape) or k in otros:
            continue
        r = SequenceMatcher(None, " ".join(t[len(t) - len(ape):]), " ".join(ape)).ratio()
        if 0.8 <= r < 1 or r == 1 and len(t) == len(ape):
            otros.append(k)
    return None, "sin anuario", otros


def main():
    args = sys.argv[1:]
    carpeta = Path(args[0]) if args and not args[0].startswith("--") else CARPETA
    informe = args[args.index("--informe") + 1] if "--informe" in args else None
    salida_json = args[args.index("--json") + 1] if "--json" in args else None
    partidos_rsssf = json.loads((DATOS / "partidos-historicos/1992.json").read_text(encoding="utf8"))["partidos"]
    # Todos los históricos de las tandas (1931-1997, con El Gráfico): nombre
    # del anuario, nacimiento y carrera (temporada y club)
    historicos = {}
    for t in sorted((DATOS / "historicos").glob("tanda-*.json")):
        for j in json.loads(t.read_text(encoding="utf8"))["jugadores"]:
            clave = f"{j['anuario']} ({j['nacimiento']})"
            historicos[clave] = {(c["temporada"], c["club"]) for c in j.get("carrera", [])}
    anuario = {k: k.rsplit(" (", 1)[0] for k in historicos}

    fechas = [leer_fecha(r) for r in sorted(carpeta.glob("*.txt"))]
    problemas, avisos = [], []
    enlaces = Counter()
    lineas_md = []
    jugadores = defaultdict(lambda: {"partidos": []})
    for fe in fechas:
        for p in fe["partidos"]:
            donde = f"{fe['torneo']} f{fe['fecha']} {p['local']}-{p['visitante']}"
            r = [x for x in partidos_rsssf if x["torneo"] == fe["torneo"] and x["local"] == p["local"] and x["visitante"] == p["visitante"]]
            if len(r) == 2 and ("suspendido" in p or "continuacion" in p):  # suspendido y continuado otro día
                r = [x for x in r if ("Suspended" in x.get("notasRsssf", "")) == ("suspendido" in p)]
            if len(r) != 1:
                problemas.append(f"{donde}: no está en 1992.json")
            else:
                r = r[0]
                if r["fecha"] != fe["fecha"]:
                    problemas.append(f"{donde}: en 1992.json es de la fecha {r['fecha']}")
                if r["goles"] != p["goles"] and "suspendido" in p:
                    avisos.append(f"{donde}: suspendido a los {p['suspendido']} con {p['goles']}; en 1992.json {r['goles']} (el resultado que dio el Tribunal; los minutos, los jugados)")
                elif r["goles"] != p["goles"]:
                    problemas.append(f"{donde}: {p['goles']} y en 1992.json {r['goles']}")
                if "jugado" in p and p["jugado"] != r["dia"]:
                    avisos.append(f"{donde}: la revista dice {p['jugado']}; RSSSF, {r['dia']} (queda el de la revista)")
                p["dia"] = p.get("jugado", r["dia"])
            listas = {c: jugaron(p, c, problemas, donde) for c in (p["local"], p["visitante"])}
            for i, club in enumerate((p["local"], p["visitante"])):
                lista = listas[club]
                rival = listas[p["visitante"] if i == 0 else p["local"]]
                if len(p["goleadores"][club]) != p["goles"][i]:
                    problemas.append(f"{donde} {club}: {len(p['goleadores'][club])} goleadores para {p['goles'][i]} goles")
                for g in p["goleadores"][club]:
                    en_contra = g["tipo"] == "en contra"
                    quien = [j for j in (rival if en_contra else lista) if coincide(g["jugador"], j["jugador"]) and
                             all(x[0] == y[0] for x, y in zip(norm(g["jugador"])[:-1], norm(j["jugador"])[:-1]))]
                    if len(quien) != 1:
                        problemas.append(f"{donde} {club}: el gol de {g['jugador']} no tiene dueño claro ({len(quien)})")
                        continue
                    j = quien[0]
                    if not j["desde"] <= g["minuto"] <= j["hasta"] + (1 if j["hasta"] >= 90 else 0):
                        problemas.append(f"{donde} {club}: {g['jugador']} hace un gol a los {g['minuto']}' sin estar en la cancha")
                    j.setdefault("golesEnContra" if en_contra else "goles", []).append(g["minuto"])
                for j in lista:
                    k, tipo, otros = enlazar(j["jugador"], club, anuario, historicos)
                    enlaces[tipo] += 1
                    if k:
                        j["historico"] = k
                    if tipo == "otro club":
                        cerca = sorted((t, cl) for t, cl in historicos[k] if CERCA[0] <= t <= CERCA[1])
                        avisos.append(f"{donde} {club}: {j['jugador']} = {k}, cerca de 1992 solo con {', '.join(f'{cl} {t}' for t, cl in cerca)}")
                    elif tipo == "grafía":
                        cerca = sorted((t, cl) for t, cl in historicos[k] if 1990 <= t <= 1993)
                        avisos.append(f"{donde} {club}: {j['jugador']} = {k} (otra grafía o nombre de pila; en 1990-1993: {', '.join(f'{cl} {t}' for t, cl in cerca)})")
                    elif tipo == "dudoso":
                        mismo = len({norm(x.partition(',')[0])[-1] for x in otros}) == 1 and \
                            max(nacimiento(x) for x in otros) - min(nacimiento(x) for x in otros) <= 1 and \
                            set.intersection(*(set(norm(x.rsplit(' (', 1)[0].partition(',')[2])) for x in otros))
                        avisos.append(f"{donde} {club}: {j['jugador']} puede ser {' o '.join(sorted(otros))}"
                                      + (" (¿el mismo jugador dos veces en las tandas?)" if mismo else ""))
                    elif tipo == "sin anuario":
                        avisos.append(f"{donde} {club}: {j['jugador']} no está en los anuarios de {CERCA[0]} a {CERCA[1]}"
                                      + (f"; parecidos: {', '.join(otros[:3])}" if otros else ""))
                    clave = (club, j.get("historico") or j["jugador"])
                    jugadores[clave]["partidos"].append({"torneo": fe["torneo"], "fecha": fe["fecha"], "rival": p["visitante"] if i == 0 else p["local"],
                                                         "titular": j["titular"], "minutos": j["minutos"], **({"continuacion": True} if "continuacion" in p else {}), "puntaje": j["puntaje"],
                                                         "goles": len(j.get("goles", [])), "golesEnContra": len(j.get("golesEnContra", [])), "linea": j["linea"], "puesto": j.get("puesto")})
                p["equipos"][club]["jugaron"] = lista
    n_p = sum(1 for fe in fechas for p in fe["partidos"] if "continuacion" not in p)  # la continuación de un suspendido no es otro partido
    lineas_md.append(f"# 1991-92 desde El Gráfico: control de las fechas transcriptas\n")
    lineas_md.append(f"Fechas: {', '.join(f'{fe['torneo']} {fe['fecha']}' for fe in fechas)}. Partidos: {n_p} (de 380).\n")
    lineas_md.append(f"Jugadores por partido unidos a un histórico de su club (1990-1993): {enlaces['club']}; de otro club ({CERCA[0]}-{CERCA[1]}): {enlaces['otro club']}; "
                     f"con otra grafía: {enlaces['grafía']}; dudosos: {enlaces['dudoso']}; sin anuario: {enlaces['sin anuario']}.\n")
    lineas_md.append("## Problemas\n")
    lineas_md += [f"- {x}" for x in problemas] or ["- ninguno"]
    lineas_md.append("\n## Avisos\n")
    avisos = avisos_cambio + avisos
    lineas_md += [f"- {x}" for x in avisos] or ["- ninguno"]
    texto = "\n".join(lineas_md) + "\n"
    if informe:
        Path(informe).write_text(texto, encoding="utf8")
    print(texto)
    if salida_json:
        Path(salida_json).write_text(json.dumps({"fechas": fechas, "jugadores": [
            {"club": c, "jugador": n, **v} for (c, n), v in sorted(jugadores.items())]}, ensure_ascii=False, indent=1), encoding="utf8")
    if problemas:
        sys.exit(1)


if __name__ == "__main__":
    main()
