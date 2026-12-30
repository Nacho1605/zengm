#!/usr/bin/env python3
# Temporada 1999 (Apertura 1998 y Clausura 1999) de El Gráfico, fecha por
# fecha, como la transcribe a mano el usuario desde los tomos de la revista
# (30/12/2026; el ejemplo y sus respuestas, en
# data/argentina/tablas-historicas/fuente/1998-99/). No toca el archivo: lee
# las fechas, las controla y escribe lo leído (puestos, minutos, puntajes,
# goles y +/- de cada jugador) para armar la temporada cuando estén el
# Apertura y el Clausura.
#
# Uso: python3 -I tools/argentina/eg-1999.py ARCHIVO.json [FECHA.txt ...] [--informe SALIDA.md] [--json SALIDA.json]
#   (sin fechas: todas las de la carpeta 1998-99 que se llaman TORNEO-AÑO-fecha-NN.txt)
#
# Formato del usuario (tal cual):
#   "Estudiantes 2 - 0 Colón (goles)": los goles de cada club terminan con su
#   abreviatura ("Martens 89' FCO"); "en contra", "penal", "cabeza", "tiro
#   libre"; "Latorre 46' tiro libre y 60'"; "Piersimone x2" (sin minutos).
#   "EST 4-4-2: arquero puntaje; defensores; ...": las líneas (los ";") y la
#   formación las elige el usuario según lo que considera que jugó cada equipo;
#   el orden de los jugadores dentro de cada línea es el de la revista (de
#   derecha a izquierda). "*" marca al que sale (o se va expulsado); su nota,
#   abajo: "*Nombre puntaje a los MM'" (el que entra, con o sin puntaje),
#   "*Lesionado, Nombre ...", "*Nombre (**) a los MM'" (el que entra y después
#   sale), "*Expulsado por ... a los MM'". "Sup: Nombre GK, Nombre": el banco;
#   "[a confirmar] Apellido". "(Bolivia)": el país.
#   Antes de "FECHA N:", las notas de la revista ("Los pibes del 2000": "1. SG
#   Nombre (1977) 177 cm / 73 kg"): el puesto que da la revista es el perfil del
#   jugador ese año.
#
# Puesto de cada partido (método propuesto al usuario el 30/12/2026, a
# confirmar con la fecha 1):
# - la línea, la del usuario; el arquero, C;
# - en la defensa manda el lugar: en una línea de 4 (o de 5) las puntas son
#   laterales (GF) y los de adentro centrales; de los centrales, FC o PF por su
#   perfil (pie), y sin perfil de central, el de la derecha FC y el de la
#   izquierda PF;
# - en el medio y adelante manda el perfil del jugador (la nota de la revista;
#   si no, su última temporada del archivo con 10 partidos o más, de 1996 a
#   1998; si no, 1996-1998 pesadas por partidos; si no, toda su carrera): en la punta de un medio de 4 puede ser SG o SF; el que
#   tiene perfil de otra línea va al puesto más parecido de la suya (un
#   delantero en el medio, SF; un defensor en el medio, G); sin perfil, el
#   lugar (medio de 3: interiores SG y el del centro G; medio de 4: puntas SG
#   y de los dos del centro, G el primero; con 3 defensores, las puntas del
#   medio son carrileros, GF; el "1" pegado al ataque, enganche PG; ataque de
#   2, F; de 3, SF-F-SF);
# - el enganche (el "1" de la 4-3-1-2) es PG: lo eligió el usuario;
# - el que entra toma el lugar del que sale; si su perfil es de la otra punta
#   de la cancha (un delantero por un defensor, o al revés), el equipo cambió
#   el dibujo y va con su perfil.
# Gol y cambio en el mismo minuto: el gol, antes del cambio.

import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
CARPETA = DATOS / "tablas-historicas/fuente/1998-99"

# abreviaturas del usuario → las del archivo
ALIAS = {"GLP": "GIM", "GYJ": "GJU", "CEN": "ROS"}

# correcciones del usuario (30/12/2026; notas-usuario-2026-12-30.txt y
# apertura-1998-fecha-01.txt): (club, como está escrito) → nombre bueno
NOMBRES = {
    ("EST", "Juan Manuel Fernández"): "José Manuel Fernández",  # error de El Gráfico
    ("EST", "Luciano Galleti"): "Luciano Galletti",  # error del usuario
}
# minutos que el usuario dio aparte: (torneo, fecha, club, goleador) → minutos
MINUTOS_GOLES = {("Apertura 1998", 1, "EST", "Piersimone"): [73, 90]}

TIPOS_GOL = ("tiro libre", "en contra", "penal", "cabeza")
DEF, MED, ATA = "defensa", "medio", "ataque"
LINEA_PUESTO = {"C": "arco", "GF": DEF, "FC": DEF, "PF": DEF, "G": MED, "SG": MED, "PG": MED, "SF": MED, "F": ATA}
ORDEN_LINEAS = {"arco": -1, DEF: 0, MED: 1, ATA: 2}

RE_NOTA_REVISTA = re.compile(r"^\d+\.\s+([A-Z]{1,2}(?:/[A-Z]{1,2})?)\s+(.+?)\s+\((\d{4})\)\s+(\d+)\s*cm\s*/\s*(\d+)\s*kg")
RE_PARTIDO = re.compile(r"^(?P<l>.+?) (?P<gl>\d+) - (?P<gv>\d+) (?P<v>.+) \((?P<goles>[^()]*)\)\s*$")
RE_EQUIPO = re.compile(r"^(?P<ab>[A-Z]{3})(?: (?P<form>\d(?:-\d)+))?:\s*(?P<resto>.+)$")
RE_MINUTO = re.compile(r"a los (\d+)\D*$")


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z ]", " ", s.replace("'", "")).split()


def jugador_token(tok):
    """'Sebastián Ariel Romero 4**' → (nombre, puntaje, marca, país)."""
    pais = None
    m = re.search(r"\(([A-Za-zÁÉÍÓÚáéíóúñÑ ]+)\)", tok)
    if m:
        pais, tok = m.group(1), tok.replace(m.group(0), " ")
    marca = max(re.findall(r"\*+", tok), key=len, default="")
    tok = " ".join(tok.replace("*", " ").split())
    m = re.search(r"\s(\d{1,2})$", " " + tok)
    puntaje = None
    if m:
        puntaje, tok = int(m.group(1)), tok[: m.start(1) - 1].strip()
    return tok, puntaje, len(marca), pais


def goles_texto(txt):
    """Los goles del encabezado: [(club o None, nombre, minuto o None, tipos)]."""
    salida, grupo = [], []
    for tok in [t.strip() for t in txt.split(",") if t.strip()]:
        club = None
        m = re.search(r"\s([A-Z]{3})$", tok)
        if m:
            club, tok = m.group(1), tok[: m.start()].strip()
        m = re.match(r"^(?P<nom>.+?)\s+(?P<resto>x\d+|\d.*)$", tok)
        if not m:
            raise SystemExit(f"Gol sin leer: {tok!r}")
        nom, resto = m.group("nom"), m.group("resto")
        if resto.startswith("x"):
            grupo += [(nom, None, ())] * int(resto[1:])
        else:
            for parte in resto.split(" y "):
                mm = re.match(r"^(\d+)\D*?(?:\s+(.*))?$", parte.strip())
                tipos = tuple(t for t in TIPOS_GOL if mm.group(2) and t in mm.group(2))
                grupo.append((nom, int(mm.group(1)), tipos))
        if club:
            salida += [(ALIAS.get(club, club),) + g for g in grupo]
            grupo = []
    salida += [(None,) + g for g in grupo]
    return salida


def leer(ruta):
    """Notas de la revista y partidos de una fecha."""
    torneo = " ".join(w.capitalize() for w in ruta.stem.split("-fecha-")[0].split("-"))
    notas, partidos, fecha = [], [], None
    p = eq = None
    for linea in ruta.read_text(encoding="utf8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#") or linea.startswith("---"):
            continue
        m = re.match(r"^FECHA (\d+):?$", linea)
        if m:
            fecha = int(m.group(1))
            continue
        if fecha is None:
            m = RE_NOTA_REVISTA.match(linea)
            if m:
                pos = m.group(1).split("/")
                notas.append({"puesto": pos[0], "segundo": pos[1] if len(pos) > 1 else None, "nombre": m.group(2),
                              "nacimiento": int(m.group(3)), "cm": int(m.group(4)), "kg": int(m.group(5))})
            continue
        m = RE_PARTIDO.match(linea)
        if m and not RE_EQUIPO.match(linea):
            p = {"torneo": torneo, "fecha": fecha, "local": m.group("l"), "visitante": m.group("v"),
                 "goles": [int(m.group("gl")), int(m.group("gv"))], "golesTexto": goles_texto(m.group("goles")),
                 "equipos": []}
            partidos.append(p)
            continue
        m = RE_EQUIPO.match(linea)
        if m:
            ab = ALIAS.get(m.group("ab"), m.group("ab"))
            lineas = []
            for grupo in m.group("resto").split(";"):
                lineas.append([jugador_token(t) for t in grupo.split(",") if t.strip()])
            eq = {"club": ab, "comoLoEscribe": m.group("ab"), "formacion": m.group("form"), "lineas": lineas,
                  "banco": [], "notas": []}
            p["equipos"].append(eq)
            continue
        if linea.startswith("Sup:"):
            for t in linea[4:].split(","):
                t = t.strip()
                gk = t.endswith(" GK")
                conf = t.startswith("[a confirmar]")
                nom = t.replace("[a confirmar]", "").replace(" GK", "").strip()
                eq["banco"].append({"nombre": nom, "arquero": gk, "aConfirmar": conf})
            continue
        m = re.match(r"^(\*+)\s*(.*)$", linea)
        if m:
            eq["notas"].append((len(m.group(1)), m.group(2)))
            continue
        raise SystemExit(f"{ruta.name}: línea sin leer: {linea!r}")
    return notas, partidos


class Archivo:
    """Los jugadores del archivo: nombre, nacimiento, clubes y puestos."""

    def __init__(self, ruta):
        ab = {int(r["tid"]): r["abreviatura"] for r in csv.DictReader(open(DATOS / "equipos.csv", encoding="utf8"))}
        liga = json.loads(Path(ruta).read_text(encoding="utf8"))
        self.jugadores = []
        for p in liga["players"]:
            pj = Counter()
            clubes = {}
            for s in p.get("stats", []):
                if s.get("playoffs") or not s.get("gp"):
                    continue
                pj[s["season"]] += s["gp"]
                clubes.setdefault(s["season"], set()).add(ab.get(s["tid"]))
            pos = {r["season"]: r.get("pos") for r in p.get("ratings", [])}
            pila, ape = norm(p["firstName"]), norm(p["lastName"])
            if not ape:  # un solo nombre (Rick): el nombre es el apellido
                pila, ape = [], pila
            self.jugadores.append({
                "pid": p["pid"], "nombre": " ".join((p["firstName"] + " " + p["lastName"]).split()),
                "pila": pila, "ape": ape, "nac": p["born"]["year"],
                "pj": pj, "clubes": clubes, "pos": pos, "tid": p["tid"]})

    def enlazar(self, nombre, club):
        """(jugador, tipo, otros): el del club en 1998; si no, el que jugó en
        1996-1998; si no, en 1990-1998; si no, cualquiera con edad para jugar."""
        t = norm(nombre)
        cands = []
        for j in self.jugadores:
            if not 1955 <= j["nac"] <= 1983 or not j["ape"]:
                continue
            completo = j["pila"] + j["ape"]
            if not set(j["ape"]) <= set(t) and not (len(t) == 1 and t[0] == j["ape"][-1]):
                if not set(completo) <= set(t):
                    continue
            resto = [w for w in t if w not in j["ape"]]
            pila = [w for w in j["pila"] if w not in j["ape"]]

            def esta(w):
                return any(w == y or (len(w) == 1 and y.startswith(w)) for y in pila)

            if resto and not all(esta(w) for w in resto) and not (pila and all(w in t for w in pila)):
                continue
            cands.append((sum(1 for w in resto if esta(w)), j))
        for tipo, prueba in (("club", lambda j: club in j["clubes"].get(1998, ())),
                             ("otro club", lambda j: any(j["pj"].get(y) for y in (1996, 1997, 1998))),
                             ("antes", lambda j: any(j["pj"].get(y) for y in range(1990, 1999))),
                             ("sin años cerca", lambda j: True)):
            g = [(n, j) for n, j in cands if prueba(j)]
            if g:
                mejor = max(n for n, _ in g)
                g = [j for n, j in g if n == mejor]
                if len(g) == 1:
                    return g[0], tipo, []
                return None, "dudoso", g
        # sin nadie: el mismo apellido en su club en 1997-1998 con otro nombre
        # de pila (la revista, el usuario o el archivo pueden estar mal): duda
        mismo = [j for j in self.jugadores if 1955 <= j["nac"] <= 1983 and j["ape"] and
                 len(t) > len(j["ape"]) and t[-len(j["ape"]):] == j["ape"] and
                 any(club in j["clubes"].get(y, ()) for y in (1997, 1998))]
        if len(mismo) == 1:
            return mismo[0], "otro nombre de pila", []
        if mismo:
            return None, "dudoso", mismo
        return None, "nuevo", []


def perfil(j, notas):
    """(puesto, segundo, de dónde): la nota de la revista; si no, 1996-1998
    del archivo pesado por partidos; si no, la carrera."""
    if j is None:
        return None, None, "sin perfil"
    for n in notas:
        if n.get("pid") == j["pid"]:
            return n["puesto"], n["segundo"], "nota de la revista"
    for y in (1998, 1997, 1996):  # la última temporada con 10 partidos o más
        if j["pj"].get(y, 0) >= 10 and j["pos"].get(y):
            c = Counter()
            for z in range(1996, 1999):
                if j["pj"].get(z) and j["pos"].get(z) and j["pos"][z] != j["pos"][y]:
                    c[j["pos"][z]] += j["pj"][z]
            return j["pos"][y], c.most_common(1)[0][0] if c else None, str(y)
    for anios, de in ((range(1996, 1999), "1996-1998"), (j["pj"].keys(), "carrera")):
        c = Counter()
        for y in anios:
            if j["pj"].get(y) and j["pos"].get(y):
                c[j["pos"][y]] += j["pj"][y]
        if c:
            dos = c.most_common(2)
            return dos[0][0], dos[1][0] if len(dos) > 1 else None, de
    return None, None, "sin perfil"


def lugares(tam):
    """El lugar de cada jugador: (línea, rol, lado) por la formación del usuario."""
    sal = [("arco", "arquero", None)]
    d, medio, ata = tam[1], tam[2:-1], tam[-1]
    tres_atras = d <= 3
    centrales = [i for i in range(d) if not (d >= 4 and i in (0, d - 1))]
    for i in range(d):
        if i not in centrales:
            sal.append((DEF, "lateral", "derecha" if i == 0 else "izquierda"))
            continue
        k = centrales.index(i)
        lado = "derecha" if k == 0 else "izquierda" if k == len(centrales) - 1 else "centro"
        sal.append((DEF, "central", lado))
    for k, m in enumerate(medio):
        if len(medio) >= 2 and k == len(medio) - 1 and m == 1:
            sal.append((MED, "enganche", None))
            continue
        if len(medio) >= 2 and k == 0 and m == 1:
            sal.append((MED, "pivote", None))
            continue
        for i in range(m):
            punta = m >= 3 and i in (0, m - 1)
            if punta and m >= 4 and tres_atras:
                rol = "carrilero"
            elif punta:
                rol = "punta del medio" if m == 4 else "interior"
            else:
                rol = "centro del medio"
            sal.append((MED, rol, "derecha" if i == 0 else "izquierda" if i == m - 1 else "centro"))
    for i in range(ata):
        sal.append((ATA, "punta" if ata == 3 and i != 1 else "delantero", None))
    return sal


def defecto(lugar, idx_centro):
    linea, rol, lado = lugar
    if linea == "arco":
        return "C"
    if rol == "lateral" or rol == "carrilero":
        return "GF"
    if rol == "central":
        return "FC" if lado == "derecha" else "PF" if lado == "izquierda" else "FC"
    if rol == "enganche":
        return "PG"
    if rol == "pivote":
        return "G"
    if rol in ("interior", "punta del medio"):
        return "SG"
    if rol == "centro del medio":
        return "G" if idx_centro == 0 else "SG"
    return "SF" if rol == "punta" else "F"


def elegir(lugar, idx_centro, pf, de, entra=False):
    """(puesto, por qué, duda)."""
    linea, rol, lado = lugar
    base = defecto(lugar, idx_centro)
    if linea == "arco":
        return "C", "arquero", None
    if pf is None:
        return base, f"{rol} (sin perfil: el lugar)", None
    lp = LINEA_PUESTO.get(pf)
    if entra and lp in ORDEN_LINEAS and abs(ORDEN_LINEAS[lp] - ORDEN_LINEAS[linea]) >= 2:
        return pf, f"entra por uno de otra punta de la cancha: el equipo cambió el dibujo, va con su perfil ({de})", \
            "cambió el dibujo"
    if linea == DEF:
        if rol == "lateral":
            return "GF", f"punta de la defensa (perfil {pf}, {de})", None if pf == "GF" else f"su perfil es {pf}"
        if pf in ("FC", "PF"):
            return pf, f"central (perfil {pf}, {de})", None
        donde = "del centro" if lado == "centro" else f"de la {lado}"
        return base, f"central {donde} (perfil {pf}, {de})", f"su perfil es {pf}"
    if linea == MED:
        if rol == "enganche":
            return "PG", f"enganche (perfil {pf}, {de})", None if pf == "PG" else f"su perfil es {pf}"
        if rol == "carrilero":
            if pf in ("GF", "SG", "SF", "G"):
                return pf, f"carrilero (perfil {pf}, {de})", None
            if pf == "F":
                return "SF", f"carrilero; su perfil es delantero ({de}): extremo", "delantero de carrilero"
            return base, f"carrilero (perfil {pf}, {de})", f"su perfil es {pf}"
        if pf in ("G", "SG", "PG", "SF"):
            return pf, f"{rol} (perfil {pf}, {de})", None
        if pf == "F":
            return "SF", f"{rol}; su perfil es delantero ({de}): extremo", "delantero en el medio"
        cerca = "G" if pf in ("FC", "PF") or rol in ("centro del medio", "pivote") else "SG"
        return cerca, f"{rol} (perfil {pf}, {de})", f"su perfil es {pf}"
    if pf in ("F", "SF"):
        return pf, f"{rol} (perfil {pf}, {de})", None
    return base, f"{rol} (perfil {pf}, {de})", f"su perfil es {pf}"


def procesar(p, arch, notas, rsssf, avisos):
    clave = (p["torneo"], p["fecha"])
    loc, vis = p["equipos"][0]["club"], p["equipos"][1]["club"]
    r = [x for x in rsssf if x["torneo"] == p["torneo"] and x["fecha"] == p["fecha"]
         and x["local"] == loc and x["visitante"] == vis]
    if not r:
        avisos.append(f"{loc}-{vis}: no está en partidos-historicos/1999.json")
    elif r[0]["goles"] != p["goles"]:
        avisos.append(f"{loc}-{vis}: {p['goles']} en la revista y {r[0]['goles']} en RSSSF")
    p["rsssf"] = r[0]["dia"] if r else None
    for eq in p["equipos"]:
        tam = [len(l) for l in eq["lineas"]]
        if sum(tam) != 11 or tam[0] != 1:
            avisos.append(f"{eq['club']}: {sum(tam)} titulares ({tam})")
        if eq["formacion"] and [int(x) for x in eq["formacion"].split("-")] != tam[1:]:
            avisos.append(f"{eq['club']}: la formación {eq['formacion']} no es la de las líneas ({tam})")
        eq["formacion"] = eq["formacion"] or "-".join(str(x) for x in tam[1:])
        lug = lugares(tam)
        jugadores, por_marca = [], {}
        k = 0
        centro = {}
        for li, l in enumerate(eq["lineas"]):
            for nom, punt, marca, pais in l:
                lugar = lug[k]
                key = (li, lugar[1])
                idx = centro.get(key, 0)
                centro[key] = idx + 1
                jugadores.append({"escrito": nom, "nombre": NOMBRES.get((eq["club"], nom), nom), "puntaje": punt,
                                  "pais": pais, "titular": True, "entro": 0, "salio": 90, "lugar": lugar,
                                  "idx": idx if lugar[1] == "centro del medio" else 0, "marca": marca})
                if marca:
                    por_marca[marca] = jugadores[-1]
                k += 1
        for marca, txt in eq["notas"]:
            sale = por_marca.get(marca)
            if sale is None:
                avisos.append(f"{eq['club']}: la nota {'*' * marca} no tiene jugador")
                continue
            mm = RE_MINUTO.search(txt)
            if not mm:
                avisos.append(f"{eq['club']}: nota sin minuto: {txt!r}")
                continue
            minuto = int(mm.group(1))
            cuerpo = txt[: mm.start()].strip()
            if cuerpo.startswith("Expulsado"):
                sale["salio"], sale["expulsado"] = minuto, cuerpo
                continue
            lesion = cuerpo.startswith("Lesionado")
            cuerpo = re.sub(r"^Lesionado,\s*", "", cuerpo)
            otra = re.search(r"\((\*+)\)", cuerpo)
            cuerpo = re.sub(r"\(\*+\)", " ", cuerpo)
            nom, punt, _, pais = jugador_token(cuerpo)
            sale["salio"] = minuto
            if lesion:
                sale["lesionado"] = True
            nuevo = {"escrito": nom, "nombre": NOMBRES.get((eq["club"], nom), nom), "puntaje": punt, "pais": pais,
                     "titular": False, "entro": minuto, "salio": 90, "lugar": sale["lugar"], "idx": sale["idx"],
                     "porQuien": sale["nombre"]}
            jugadores.append(nuevo)
            if otra:
                por_marca[len(otra.group(1))] = nuevo
        for j in jugadores:
            a, tipo, otros = arch.enlazar(j["nombre"], eq["club"])
            j["archivo"], j["enlace"] = a, tipo
            if tipo == "otro nombre de pila":
                avisos.append(f"{eq['club']} {j['nombre']}: en el archivo, {a['nombre']} ({a['nac']}), del club en "
                              f"1997-1998: ¿el mismo?")
            if tipo == "dudoso":
                avisos.append(f"{eq['club']} {j['nombre']}: dudoso entre " + "; ".join(
                    f"{o['nombre']} ({o['nac']})" for o in otros))
            pf, seg, de = perfil(a, notas)
            j["perfil"] = (pf, seg, de)
            j["puesto"], j["porQue"], j["duda"] = elegir(j["lugar"], j["idx"], pf, de, entra=not j["titular"])
            j["minutos"] = j["salio"] - j["entro"]
            j["goles"], j["masMenos"] = [], 0
        banco = []
        for b in eq["banco"]:
            a, tipo, _ = arch.enlazar(b["nombre"], eq["club"]) if not b["aConfirmar"] else (None, "a confirmar", [])
            banco.append(dict(b, archivo=a, enlace=tipo))
        eq["jugadores"], eq["bancoEnlazado"] = jugadores, banco
    # goles: cada uno a un jugador en cancha
    porclub = {eq["club"]: eq for eq in p["equipos"]}
    cuenta = Counter()
    sin_minuto = False
    for club, nom, minuto, tipos in p["golesTexto"]:
        en_contra = "en contra" in tipos
        if club is None:
            club = next((c for c, eq in porclub.items() if any(coincide(nom, j["nombre"]) for j in eq["jugadores"])), None)
        if club is None:
            avisos.append(f"gol de {nom}: sin club")
            continue
        if minuto is None:
            lista = MINUTOS_GOLES.get(clave + (club, nom))
            ya = cuenta[(club, nom)]
            minuto = lista[ya] if lista and ya < len(lista) else None
            cuenta[(club, nom)] += 1
        del_gol = [c for c in porclub if c != club][0] if en_contra else club
        autor = [j for j in porclub[del_gol]["jugadores"] if coincide(nom, j["nombre"])]
        if len(autor) != 1:
            avisos.append(f"gol de {nom} ({club}): {len(autor)} jugadores con ese nombre")
            continue
        autor = autor[0]
        if minuto is not None and not (autor["entro"] < minuto <= autor["salio"] or autor["entro"] == 0 == minuto):
            avisos.append(f"gol de {nom} a los {minuto}': no estaba en la cancha ({autor['entro']}'-{autor['salio']}')")
        if not en_contra:
            autor["goles"].append((minuto, tipos))
        else:
            autor.setdefault("enContra", []).append(minuto)
        if minuto is None:
            sin_minuto = True
            continue
        for c, eq in porclub.items():
            for j in eq["jugadores"]:
                if j["entro"] < minuto <= j["salio"] or (j["titular"] and minuto == 0):
                    j["masMenos"] += 1 if c == club else -1
    for i, eq in enumerate(p["equipos"]):
        hechos = sum(1 for c, *_ in p["golesTexto"] if (c or "") == eq["club"]) + \
            sum(1 for c, n, *_ in p["golesTexto"] if c is None and any(coincide(n, j["nombre"]) for j in eq["jugadores"]))
        if hechos != p["goles"][i]:
            avisos.append(f"{eq['club']}: {hechos} goles anotados y {p['goles'][i]} en el resultado")
    if sin_minuto:
        avisos.append(f"{loc}-{vis}: goles sin minuto (el +/- no se puede contar)")


def coincide(corto, largo):
    a, b = norm(corto), norm(largo)
    if not a or not b:
        return False
    ape = a[-1]
    if ape not in b:
        return False
    pila = a[:-1]
    resto = b[: b.index(ape)]
    return all(any(w == y or (len(w) == 1 and y.startswith(w)) for y in resto) for w in pila)


def informe(fechas, avisos, notas):
    o = ["# Temporada 1999 de El Gráfico: lectura de las fechas", "",
         "Lo escribe `tools/argentina/eg-1999.py` (método en su encabezado). No toca el archivo.", ""]
    if notas:
        o += ["## Notas de la revista", "", "| Puesto | Jugador | En el archivo |", "|---|---|---|"]
        for n in notas:
            o.append(f"| {n['puesto'] + ('/' + n['segundo'] if n['segundo'] else '')} | {n['nombre']} ({n['nacimiento']}) "
                     f"{n['cm']} cm / {n['kg']} kg | {n.get('enArchivo', 'no está')} |")
        o.append("")
    o += [f"## Avisos ({len(avisos)})", ""] + [f"- {a}" for a in avisos] + [""]
    for p in fechas:
        o.append(f"## {p['torneo']}, fecha {p['fecha']}: {p['equipos'][0]['club']} {p['goles'][0]} - "
                 f"{p['goles'][1]} {p['equipos'][1]['club']} ({p['rsssf'] or 'sin RSSSF'})")
        o.append("")
        for eq in p["equipos"]:
            o += [f"### {eq['club']} {eq['formacion']}", "",
                  "| Jugador | En el archivo | Puesto | Por qué | Min | Puntaje | Goles | +/- |", "|---|---|---|---|---|---|---|---|"]
            for j in eq["jugadores"]:
                a = j["archivo"]
                enl = f"{a['nombre']} ({a['nac']}; {j['enlace']})" if a else j["enlace"]
                quien = j["escrito"] + (f" → {j['nombre']}" if j["nombre"] != j["escrito"] else "")
                if not j["titular"]:
                    quien += f" (entra a los {j['entro']}' por {j['porQuien']})"
                if j.get("expulsado"):
                    quien += f" ({j['expulsado'].lower()} a los {j['salio']}')"
                goles = ", ".join(f"{m}'" if m is not None else "?" for m, _ in j["goles"])
                if j.get("enContra"):
                    goles += (", " if goles else "") + "en contra " + ", ".join(f"{m}'" for m in j["enContra"])
                duda = f" **Duda: {j['duda']}.**" if j["duda"] else ""
                o.append(f"| {quien} | {enl} | {j['puesto']} | {j['porQue']}.{duda} | {j['minutos']} | "
                         f"{j['puntaje'] if j['puntaje'] is not None else '–'} | {goles} | {j['masMenos']:+d} |")
            banco = ", ".join(b["nombre"] + (" (arquero)" if b["arquero"] else "") +
                              (f" [{b['archivo']['nombre']} ({b['archivo']['nac']})]" if b["archivo"] else f" [{b['enlace']}]")
                              for b in eq["bancoEnlazado"])
            o += ["", f"Banco: {banco}.", ""]
    return "\n".join(o) + "\n"


def main():
    args = sys.argv[1:]
    sal_inf = args[args.index("--informe") + 1] if "--informe" in args else None
    sal_json = args[args.index("--json") + 1] if "--json" in args else None
    pos = [a for i, a in enumerate(args) if not a.startswith("--") and (i == 0 or args[i - 1] not in ("--informe", "--json"))]
    arch = Archivo(pos[0])
    rutas = [Path(x) for x in pos[1:]] or sorted(CARPETA.glob("*-fecha-[0-9][0-9].txt"))
    rsssf = json.loads((DATOS / "partidos-historicos/1999.json").read_text(encoding="utf8"))["partidos"]
    avisos, todas, notas = [], [], []
    for ruta in rutas:
        n, partidos = leer(ruta)
        for x in n:
            a, tipo, otros = arch.enlazar(x["nombre"], None)
            if a:
                x["pid"], x["enArchivo"] = a["pid"], f"{a['nombre']} ({a['nac']})"
            else:
                x["enArchivo"] = tipo + (": " + "; ".join(f"{o['nombre']} ({o['nac']})" for o in otros) if otros else "")
        notas += n
        for p in partidos:
            procesar(p, arch, notas, rsssf, avisos)
        todas += partidos
        hechos = {(p["equipos"][0]["club"], p["equipos"][1]["club"]) for p in partidos}
        f = {p["fecha"] for p in partidos}
        t = {p["torneo"] for p in partidos}
        for x in rsssf:
            if x["torneo"] in t and x["fecha"] in f and (x["local"], x["visitante"]) not in hechos:
                avisos.append(f"falta {x['local']} {x['goles'][0]}-{x['goles'][1]} {x['visitante']} ({x['torneo']}, fecha {x['fecha']})")
    print(f"{len(todas)} partidos, {sum(len(e['jugadores']) for p in todas for e in p['equipos'])} jugadores en cancha; "
          f"{len(avisos)} avisos")
    for a in avisos:
        print("-", a)
    if sal_inf:
        Path(sal_inf).write_text(informe(todas, avisos, notas), encoding="utf8")
    if sal_json:
        def limpio(j):
            j = dict(j)
            a = j.pop("archivo")
            j["pid"] = a["pid"] if a else None
            j.pop("marca", None)
            return j
        out = []
        for p in todas:
            q = {k: v for k, v in p.items() if k != "equipos"}
            q["equipos"] = [{"club": e["club"], "formacion": e["formacion"],
                             "jugadores": [limpio(j) for j in e["jugadores"]],
                             "banco": [dict({k: v for k, v in b.items() if k != "archivo"},
                                            pid=b["archivo"]["pid"] if b["archivo"] else None) for b in e["bancoEnlazado"]]}
                            for e in p["equipos"]]
            out.append(q)
        Path(sal_json).write_text(json.dumps({"_nota": "Lo escribe tools/argentina/eg-1999.py; no lo lee el armado todavía.",
                                              "notas": notas, "partidos": out}, ensure_ascii=False, indent=1) + "\n",
                                  encoding="utf8")


if __name__ == "__main__":
    main()
