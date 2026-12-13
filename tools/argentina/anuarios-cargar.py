# Carga de 1967-1989 desde la planilla del proyecto "Anuarios" del usuario
# (desde la v3.1). Uso:
#
#   python3 -I tools/argentina/anuarios-cargar.py PLANILLA.xlsx
#
# Escribe, con los criterios que decidió el usuario el 02/12/2026
# (fase3/anuarios-1967-1989-parte2.md):
# 1. data/argentina/tablas-historicas/AÑO.json (1967-1989): una tabla por
#    campeonato del año ("torneos"), calculada con los partidos de liga de
#    todas sus fases (zonas, interzonales, rondas finales), con el resultado
#    oficial. Cuentan solo los campeonatos (Metropolitano, Nacional y
#    Primera División; "a criterio de Claude"): no el Reclasificatorio, el
#    Promocional, el Petit Torneo, los clasificatorios ni las liguillas. Los
#    puntos descontados, de las tablas del anuario ("descuento"). 1988/89, con
#    3 puntos por victoria (sin el punto de los penales, que el juego no
#    puede mostrar). Los clubes que no están en el archivo van con abbrev
#    null (el usuario los crea en el juego; hasta entonces no tienen fila).
#    Control: cada club en cada campeonato contra la suma de las tablas del
#    anuario.
# 2. data/argentina/partidos-historicos/AÑO.json (1967-1989): todos los
#    partidos de la planilla, con "campeonato": false en los torneos que no
#    cuentan. Lo lee cara-a-cara.ts.
# 3. data/argentina/playoffs-historicos.json (1967-1985): una llave de 8
#    clubes por temporada (pedido del usuario: "que se inventen playoffs un
#    poco más elaborados basados en los datos reales"). Ver playoffs() abajo.
# 4. data/argentina/campeones.json: campeón y subcampeón de 1967-1985 (el
#    ganador y el perdedor de la final de la llave).
# Temporadas: el año de los partidos; las partidas, el año en que terminan
# (1985/86 → 1986), salvo el Nacional del anuario 1985/86, que se jugó en
# 1985.
import json
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
CLUBES = json.load(open(DATOS / "clubes-anuarios.json"))
ABBREV = CLUBES["clubes"]
FUERA = set(CLUBES["fueraDelArchivo"])
CAMPEONATOS = ("Campeonato Metropolitano", "Campeonato Nacional", "Campeonato de Primera División")
PLANILLA = Path(sys.argv[1]).name

wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
hoja = lambda n: [r for r in list(wb[n].iter_rows(values_only=True))[1:] if r and r[0] is not None and r[1] is not None]
TORNEOS = {(r[0], r[1]): r for r in hoja("Torneos")}
TODAS = hoja("Todas")
PARTIDOS = hoja("Partidos")


def abbrev(club):
    if club in ABBREV:
        return ABBREV[club]
    if club in FUERA:
        return None
    raise SystemExit(f"Club sin ubicar: {club}")


def fecha(dia):
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", str(dia or ""))
    return (int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else None


# Temporada de cada torneo
anios_partidos = defaultdict(Counter)
for p in PARTIDOS:
    f = fecha(p[3])
    if f:
        anios_partidos[(p[0], p[1])][f[0]] += 1


def temporada(anio, torneo):
    m = re.fullmatch(r"(\d{4})/(\d{2})", str(anio))
    if not m:
        return int(anio)
    fin = int(m.group(1)[:2] + m.group(2))
    if torneo == "Campeonato Nacional":
        return anios_partidos[(anio, torneo)].most_common(1)[0][0]
    return fin


# El Nacional 1985 (13/12/2026; el usuario eligió la opción 1 de
# fase3/temporada-1985-2026-12-13.md: "Vamos con la opción 1"): en el juego,
# la temporada regular son las zonas y la ronda de perdedores (38 partidos,
# que entran en la tabla de 1985) y los playoffs, la ronda de ganadores y las
# finales (una llave real de 16, llave_1985 abajo)
def perdedores_1985(p):
    return p[1] == "Campeonato Nacional" and temporada(p[0], p[1]) == 1985 and str(p[14]).startswith("Ronda de perdedores")


def regular(p):
    """De la temporada regular del juego: los de liga y, en 1985, la ronda de perdedores"""
    return p[8] == "Liga" or perdedores_1985(p)


# Resultado de un partido como lo cuenta la tabla
def resultado(p):
    """[(club, lado, gf, gc, 'g'|'e'|'p')], ganador oficial (club) o None, perdido por ambos"""
    local, visita, gl, gv, oficial = p[4], p[5], p[6], p[7], p[10]
    if oficial:
        o = str(oficial)
        if o.startswith("Perdido por ambos"):
            return [(local, "l", 0, 1, "p"), (visita, "v", 0, 1, "p")], None, True
        m = re.fullmatch(r"(.+) (\d+)-(\d+) (.+)", o)
        if m and m.group(1) == local and m.group(4) == visita:
            a, b = int(m.group(2)), int(m.group(3))
            r = "g" if a > b else "e" if a == b else "p"
            gana = local if a > b else visita if b > a else None
            cancha = None if gl is None or gv is None else ("g" if gl > gv else "e" if gl == gv else "p")
            return [(local, "l", a, b, r), (visita, "v", b, a, {"g": "p", "e": "e", "p": "g"}[r])], (gana if cancha != r else None), False
        if o.startswith("Ganado por "):
            gana = o[len("Ganado por "):]
            r = "g" if gana == local else "p"
            return [(local, "l", gl or 0, gv or 0, r), (visita, "v", gv or 0, gl or 0, "p" if r == "g" else "g")], gana, False
        raise SystemExit(f"Resultado oficial sin entender: {o}")
    if gl is None or gv is None:
        raise SystemExit(f"{p[0]} {p[1]} {local}-{visita}: sin goles ni resultado oficial")
    r = "g" if gl > gv else "e" if gl == gv else "p"
    return [(local, "l", gl, gv, r), (visita, "v", gv, gl, {"g": "p", "e": "e", "p": "g"}[r])], None, False


# 1. Tablas por temporada, desde los partidos de liga de los campeonatos
K = ["pj", "g", "e", "p", "gf", "gc"]
tablas = defaultdict(lambda: defaultdict(lambda: defaultdict(lambda: {lado: dict.fromkeys(K, 0) for lado in ("general", "local", "visitante")})))
perdido_ambos = Counter()
for p in PARTIDOS:
    if p[1] not in CAMPEONATOS or not regular(p):
        continue
    s = temporada(p[0], p[1])
    filas, _, ambos = resultado(p)
    if ambos:
        perdido_ambos[(s, p[1])] += 1
    for club, lado, gf, gc, r in filas:
        for parte in ("general", "local" if lado == "l" else "visitante"):
            x = tablas[s][p[1]][club][parte]
            x["pj"] += 1
            x["gf"] += gf
            x["gc"] += gc
            x[r] += 1

# Descuentos y control contra las tablas del anuario (suma de las tablas de
# todas las fases de liga del campeonato)
anuario = defaultdict(lambda: {lado: dict.fromkeys(K, 0) for lado in ("general", "local", "visitante")})
incompleto = defaultdict(set)  # partes que alguna tabla del club no publica
descuento = Counter()
for r in TODAS:
    if r[1] not in CAMPEONATOS:
        continue
    s = temporada(r[0], r[1])
    a = anuario[(s, r[1], r[3])]
    for parte, ini in (("general", 4), ("local", 12), ("visitante", 19)):
        vals = r[ini : ini + 6]
        if all(v is not None for v in vals):
            for k, v in zip(K, vals):
                a[parte][k] += v
        else:
            incompleto[(s, r[1], r[3])].add(parte)
    pv = 3 if s == 1989 else 2
    if r[10] is not None:
        d = pv * r[5] + r[6] - r[10]
        if s == 1989:
            d = 0  # 1988/89: la diferencia es el punto de los penales, que no se carga
        if d > 0:
            descuento[(s, r[1], r[3])] += d
# Fases de liga sin tabla en el anuario (sus partidos no se pueden
# controlar): el triangular final del Nacional 1968
sin_tabla = defaultdict(lambda: {lado: dict.fromkeys(K, 0) for lado in ("general", "local", "visitante")})
fases_con_tabla = {(temporada(r[0], r[1]), r[1], r[27]) for r in TODAS}
fases_sin_tabla = set()
for p in PARTIDOS:
    if p[1] in CAMPEONATOS and regular(p) and p[14] not in ("Interzonal",) and not str(p[14]).endswith("Interzonal"):
        s = temporada(p[0], p[1])
        if (s, p[1], p[14]) not in fases_con_tabla:
            fases_sin_tabla.add((s, p[1], p[14]))
            filas, _, _ = resultado(p)
            for club, lado, gf, gc, r in filas:
                for parte in ("general", "local" if lado == "l" else "visitante"):
                    y = sin_tabla[(s, p[1], club)][parte]
                    y["pj"] += 1
                    y["gf"] += gf
                    y["gc"] += gc
                    y[r] += 1
diferencias = []
for s, tors in tablas.items():
    for torneo, clubes in tors.items():
        for club, x in clubes.items():
            a = anuario.get((s, torneo, club))
            if not a:
                diferencias.append(f"{s} {torneo} {club}: sin tabla en el anuario")
                continue
            for parte in ("general", "local", "visitante"):
                if parte in incompleto[(s, torneo, club)]:
                    continue
                extra = sin_tabla.get((s, torneo, club), {}).get(parte, dict.fromkeys(K, 0))
                if a[parte]["pj"] and any(x[parte][k] - extra[k] != a[parte][k] for k in K):
                    diferencias.append(f"{s} {torneo} {club} ({parte}): partidos {[x[parte][k] for k in K]}, anuario {[a[parte][k] for k in K]}")

fuentes = f"Planilla del proyecto Anuarios del usuario ({PLANILLA}), calculada con los partidos de liga de cada campeonato (anuarios-cargar.py)"
for s in range(1967, 1990):
    pv = 3 if s == 1989 else 2
    torneos = []
    for torneo in sorted(tablas[s], key=lambda t: CAMPEONATOS.index(t)):
        filas = []
        for club, x in tablas[s][torneo].items():
            d = descuento.get((s, torneo, club), 0)
            fila = {"club": club, "abbrev": abbrev(club)}
            for parte in ("general", "local", "visitante"):
                y = dict(x[parte])
                y["pts"] = pv * y["g"] + y["e"] - (d if parte == "general" else 0)
                fila[parte] = y
            if d:
                fila["descuento"] = d
            filas.append(fila)
        filas.sort(key=lambda f: (-f["general"]["pts"], -(f["general"]["gf"] - f["general"]["gc"]), -f["general"]["gf"], f["club"]))
        for i, f in enumerate(filas):
            f = {"pos": i + 1, **f}
            filas[i] = f
        t = {"nombre": torneo, "filas": filas}
        if perdido_ambos[(s, torneo)]:
            t["perdidoPorAmbos"] = perdido_ambos[(s, torneo)]
        torneos.append(t)
    if not torneos:
        raise SystemExit(f"{s}: sin campeonatos")
    out = {"temporada": s, "fuente": fuentes, "puntosPorVictoria": pv, "torneos": torneos}
    if s == 1985:
        out["nota"] = "Nacional 1985 (desde el 13/12/2026, opción 1 de fase3/temporada-1985-2026-12-13.md, elegida por el usuario): la tabla suma las zonas y la ronda de perdedores (la temporada regular del juego); la ronda de ganadores y las finales son los playoffs (playoffs-historicos.json, una llave real de 16)."
    if s == 1989:
        out["nota"] = "1988/89: 3 puntos por victoria y los empates se definían por penales (un punto más al que ganaba); el juego no puede mostrar ese punto, así que va sin él."
    json.dump(out, open(DATOS / f"tablas-historicas/{s}.json", "w"), ensure_ascii=False, indent="\t")
    open(DATOS / f"tablas-historicas/{s}.json", "a").write("\n")

# 2. Partidos por temporada
por_temp = defaultdict(list)
for p in PARTIDOS:
    s = temporada(p[0], p[1])
    filas, gana, ambos = resultado(p)
    x = {
        "temporada": s,
        "torneo": p[1],
        "anuario": p[0],
        "fase": p[14],
        "fecha": p[2],
        "dia": p[3],
        "clubLocal": p[4],
        "clubVisitante": p[5],
        "local": abbrev(p[4]),
        "visitante": abbrev(p[5]),
        "goles": [p[6], p[7]],
        "tipo": p[8],
        "estado": "Perdido por ambos" if ambos else p[9],
    }
    if p[1] not in CAMPEONATOS:
        x["campeonato"] = False
    if perdedores_1985(p):
        x["temporadaRegular"] = True  # la ronda de perdedores de 1985: en la tabla (cara-a-cara.ts)
    if gana:
        x["ganador"] = abbrev(gana) if abbrev(gana) else gana
        if not abbrev(gana):
            x["ganadorFuera"] = True
    for k, i in (("resultadoOficial", 10), ("cancha", 11), ("pagina", 12), ("idaVuelta", 15), ("penales", 16), ("publico", 17), ("recaudacion", 18), ("observaciones", 13)):
        if p[i] not in (None, ""):
            x[k] = p[i]
    por_temp[s].append(x)
for s, ps in por_temp.items():
    with open(DATOS / f"partidos-historicos/{s}.json", "w") as f:
        f.write('{\n\t"temporada": ' + str(s) + ',\n\t"fuente": ' + json.dumps(f"Planilla del proyecto Anuarios del usuario ({PLANILLA})", ensure_ascii=False) + ',\n\t"partidos": [\n')
        f.write(",\n".join("\t\t" + json.dumps(x, ensure_ascii=False) for x in ps))
        f.write("\n\t]\n}\n")


# 3. Llaves de playoffs 1967-1985
#
# Por temporada, 8 clubes en tres rondas: las semifinales de cada campeonato
# (4 clubes del Metropolitano y 4 del Nacional), la final de cada uno y la
# final entre los dos campeones, que gana el que sacó más puntos en el año
# (decisión del usuario, 02/12). Lado A: el campeonato del campeón del año;
# lado B: el otro. En cada lado: 1.º el campeón, 2.º el subcampeón, 3.º y 4.º
# los semifinalistas reales (el rival que cada uno le ganó en la semifinal) o,
# si el campeonato no tuvo semifinales, los que siguieron en la tabla. Un club
# va una sola vez: si ya está en el otro lado, entra el siguiente de su
# campeonato. Si el mismo club ganó los dos, el lado B lo encabeza el
# subcampeón del otro. 1985 (solo el Nacional, con doble eliminación): los 8
# que más lejos llegaron, en una llave común.
# Resultados: el cruce real si existió (todas sus vueltas: ida, vuelta,
# desempate), con el mismo ganador; si no, inventado (un partido, con un
# marcador sorteado entre los resultados reales de eliminación de 1967-1985,
# semilla fija), "inventado": true.
def ko(torneo_filtro=None):
    xs = [p for p in PARTIDOS if p[1] in CAMPEONATOS and p[8] != "Liga" and temporada(p[0], p[1]) <= 1985]
    return xs


puntos_anio = defaultdict(Counter)  # temporada -> club -> puntos (todos los partidos de los campeonatos)
for p in PARTIDOS:
    s = temporada(p[0], p[1])
    if p[1] not in CAMPEONATOS or s > 1985:
        continue
    filas, _, _ = resultado(p)
    for club, _, _, _, r in filas:
        puntos_anio[s][club] += {"g": 2, "e": 1, "p": 0}[r]
for (s, torneo, club), d in descuento.items():
    if s <= 1985:
        puntos_anio[s][club] -= d

marcadores = [(max(p[6], p[7]), min(p[6], p[7])) for p in ko() if p[6] is not None and p[7] is not None and p[6] != p[7]]


def cruces(s, torneo):
    """Cruces reales de eliminación: {(a, b) ordenado: [partidos en orden, con su fase]} (la última fase entre los dos)"""
    xs = defaultdict(list)
    for p in PARTIDOS:
        if p[1] == torneo and temporada(p[0], p[1]) == s and p[8] != "Liga":
            xs[(tuple(sorted((p[4], p[5]))), p[14])].append(p)
    ultimo = {}
    for (par, fase), ps in xs.items():
        ps.sort(key=lambda p: fecha(p[3]) or (0, 0, 0))
        if par not in ultimo or (fecha(ps[-1][3]) or (0,)) > (fecha(ultimo[par][-1][3]) or (0,)):
            ultimo[par] = ps
    return ultimo


def ganador_cruce(ps):
    """Quién pasó un cruce real: goles en total, después goles de visitante, después penales"""
    tot = Counter()
    afuera = Counter()
    for p in ps:
        filas, gana, _ = resultado(p)
        if len(ps) == 1 and gana:
            return gana
        for club, lado, gf, gc, _ in filas:
            tot[club] += gf
            if lado == "v":
                afuera[club] += gf
    a, b = ps[0][4], ps[0][5]
    if tot[a] != tot[b]:
        return a if tot[a] > tot[b] else b
    if len(ps) == 2 and afuera[a] != afuera[b]:
        return a if afuera[a] > afuera[b] else b
    pen = ps[-1][16]
    if pen:
        x, y = map(int, str(pen).split("-"))
        return ps[-1][4] if x > y else ps[-1][5]
    return None


def orden_torneo(s, torneo):
    """Clubes del campeonato del mejor al peor: campeón, subcampeón, hasta dónde llegaron en la eliminación, la ronda final y los puntos"""
    t = TORNEOS[next(k for k in TORNEOS if k[1] == torneo and temporada(k[0], k[1]) == s)]
    campeon, sub = t[5], t[6]
    ultima = {}
    for p in PARTIDOS:
        if p[1] == torneo and temporada(p[0], p[1]) == s and p[8] != "Liga" and not str(p[14]).startswith("Desempate"):
            f = fecha(p[3]) or (0, 0, 0)
            for c in (p[4], p[5]):
                ultima[c] = max(ultima.get(c, (0, 0, 0)), f)
    final_tabla = {}
    for r in TODAS:
        if r[1] == torneo and temporada(r[0], r[1]) == s and re.search(r"final|Campeonato|2ª", str(r[27])):
            final_tabla[r[3]] = min(final_tabla.get(r[3], 99), r[2])
    clubes = tablas[s][torneo]
    def clave(c):
        x = clubes[c]["general"]
        pts = 2 * x["g"] + x["e"] - descuento.get((s, torneo, c), 0)
        return (c != campeon, c != sub, tuple(-v for v in ultima.get(c, (0, 0, 0))), final_tabla.get(c, 99), -pts, -(x["gf"] - x["gc"]), -x["gf"], c)
    return sorted(clubes, key=clave), campeon, sub


def llave_1985(s, torneo):
    """1985 (desde el 13/12/2026): la ronda de ganadores del Nacional, que es un
    cuadro de 16 (1.ª fase de ida y vuelta, 2.ª y 3.ª a un partido) y la final
    entre los dos que la ganaron, con sus cuatro partidos (ida, vuelta, la final
    ganadores-perdedores y la decisiva). Todo real. En la llave, cada cruce va
    con sus dos de la ronda anterior (primero el lado del campeón); semilla =
    hasta dónde llegó (después, los puntos del año; titulos.ts las vuelve a
    ordenar por la tabla)"""
    ps = [p for p in PARTIDOS if p[1] == torneo and temporada(p[0], p[1]) == s and p[8] != "Liga" and not perdedores_1985(p)]
    fases = [("Ronda de ganadores – 1ª fase",), ("Ronda de ganadores – 2ª fase",), ("Ronda de ganadores – 3ª fase",), ("Final", "Final ganadores-perdedores")]
    rondas_pares = []
    for fs in fases:
        xs = defaultdict(list)
        for p in ps:
            if str(p[14]) in fs:
                xs[tuple(sorted((p[4], p[5])))].append(p)
        for v in xs.values():
            v.sort(key=lambda p: fecha(p[3]) or (0, 0, 0))
        rondas_pares.append(xs)
    if [len(x) for x in rondas_pares] != [8, 4, 2, 1] or sum(len(v) for x in rondas_pares for v in x.values()) != len(ps):
        raise SystemExit(f"{s}: la ronda de ganadores no es un cuadro de 16 ({[len(x) for x in rondas_pares]})")
    gana = [{par: ganador_cruce(v) for par, v in x.items()} for x in rondas_pares]
    t = TORNEOS[next(k for k in TORNEOS if k[1] == torneo and temporada(k[0], k[1]) == s)]
    (final,) = rondas_pares[3]
    if gana[3][final] != t[5] or set(final) != {t[5], t[6]}:
        raise SystemExit(f"{s}: la final de la llave no da el campeón y el subcampeón del anuario")
    # Orden del cuadro, desde la final: cada cruce, con los dos que lo jugaron
    # (primero el que lo ganó)
    orden = [[final]]
    for r in (2, 1, 0):
        sig = []
        for par in orden[0]:
            g = gana[r + 1][par]
            for c in (g, par[0] if par[1] == g else par[1]):
                antes = [x for x in rondas_pares[r] if c in x]
                if len(antes) != 1 or gana[r][antes[0]] != c:
                    raise SystemExit(f"{s}: {c} no llegó a la ronda {r + 2} ganando la {r + 1}")
                sig.append(antes[0])
        orden.insert(0, sig)
    # Semillas: hasta dónde llegó (campeón, subcampeón, semifinales, cuartos,
    # octavos) y, dentro de cada grupo, los puntos del año
    llego = {}
    for r, cruces_r in enumerate(orden):
        for par in cruces_r:
            for c in par:
                llego[c] = r + (1 if c == gana[r][par] else 0)
    clubes = sorted(llego, key=lambda c: (-llego[c], c != t[5], -puntos_anio[s][c], c))
    semillas = {c: i + 1 for i, c in enumerate(clubes)}
    rondas = []
    for r, cruces_r in enumerate(orden):
        rondas.append([])
        for par in cruces_r:
            a, b = par
            local, visita = (a, b) if semillas[a] < semillas[b] else (b, a)
            reales = rondas_pares[r][par]
            serie = {"local": abbrev(local), "visitante": abbrev(visita), "ganador": abbrev(gana[r][par]), "partidos": []}
            for p in reales:
                filas, g_of, _ = resultado(p)
                j = {"local": abbrev(p[4]), "visitante": abbrev(p[5]), "goles": [filas[0][2], filas[0][3]]}
                if g_of:
                    j["ganador"] = abbrev(g_of)
                if p[16]:
                    j["penales"] = p[16]
                if p[15]:
                    j["idaVuelta"] = p[15]
                j["fase"] = p[14]
                j["dia"] = p[3]
                serie["partidos"].append(j)
            serie["inventado"] = False
            serie["nota"] = f"Cruce real: {torneo} {reales[0][0]}, " + " y ".join(dict.fromkeys(str(p[14]) for p in reales))
            rondas[-1].append(serie)
    return {
        "temporada": s,
        "torneo": torneo,
        "equipos": [{"abbrev": abbrev(c), "club": c, "semilla": semillas[c], "torneo": torneo, "puntosEnElAnio": puntos_anio[s][c]} for c in clubes],
        "rondas": rondas,
        "campeon": abbrev(t[5]),
        "subcampeon": abbrev(t[6]),
    }


def playoffs():
    llaves = []
    rng_global = random.Random("playoffs-historicos")
    for s in range(1967, 1986):
        tors = [t for t in CAMPEONATOS if t in tablas[s]]
        if s == 1985:
            llaves.append(llave_1985(s, tors[0]))
            continue
        usados = set()
        def tomar(orden, excluir=()):
            for c in orden:
                if c not in usados and c not in excluir and abbrev(c):
                    usados.add(c)
                    return c
            raise SystemExit(f"{s}: no alcanzan los clubes")
        if len(tors) == 1:
            # 1985: una llave con los 8 que más lejos llegaron (hasta el
            # 13/12/2026; desde entonces, llave_1985: no pasa por acá)
            orden, campeon, sub = orden_torneo(s, tors[0])
            ocho = [c for c in orden if abbrev(c)][:8]
            semillas = {c: i + 1 for i, c in enumerate(ocho)}
            lados = None
            cr = cruces(s, tors[0])
            torneo_de = {c: tors[0] for c in ocho}
        else:
            datos = {t: orden_torneo(s, t) for t in tors}
            camp = {t: datos[t][1] for t in tors}
            if camp[tors[0]] == camp[tors[1]]:
                A = "Campeonato Metropolitano" if "Campeonato Metropolitano" in tors else tors[0]
            else:
                A = max(tors, key=lambda t: (puntos_anio[s][camp[t]], t == "Campeonato Metropolitano"))
            B = next(t for t in tors if t != A)
            cr = {t: cruces(s, t) for t in tors}
            lado = {X: [None] * 4 for X in (A, B)}
            # 1. Los campeones (si el mismo club ganó los dos, el lado B lo
            # encabeza el subcampeón del otro) y los subcampeones
            lado[A][0] = tomar(datos[A][0])
            mismo = camp[A] == camp[B]
            lado[B][0] = tomar(datos[B][0])
            lado[A][1] = tomar(datos[A][0])
            if not mismo:
                lado[B][1] = tomar(datos[B][0])
            # 2. Los rivales reales, primero en el lado A. En cada lado, la
            # segunda ronda es la final del campeonato y la primera, las
            # semifinales (el rival que cada uno le ganó). Si el mismo club ganó
            # los dos, la final de la llave es la final real del campeonato B:
            # en el lado B, la segunda ronda es su semifinal y la primera, sus
            # cuartos de final
            def victima(X, c, fase):
                for par, ps in cr[X].items():
                    if c in par and str(ps[0][14]) == fase and ganador_cruce(ps) == c:
                        return par[0] if par[1] == c else par[1]
                return None
            plan = {A: [(0, 3, "Semifinal"), (1, 2, "Semifinal")]}
            plan[B] = [(0, 1, "Semifinal"), (0, 3, "Cuartos de final"), (1, 2, "Cuartos de final")] if mismo else [(0, 3, "Semifinal"), (1, 2, "Semifinal")]
            for X in (A, B):
                for i, j, fase in plan[X]:
                    if lado[X][j] is None and lado[X][i] is not None:
                        rival = victima(X, lado[X][i], fase)
                        if rival and rival not in usados and abbrev(rival):
                            usados.add(rival)
                            lado[X][j] = rival
            # 3. Lo que falta, con el orden de cada campeonato
            for X in (A, B):
                for j in (1, 2, 3):
                    if lado[X][j] is None:
                        lado[X][j] = tomar(datos[X][0])
            ocho = lado[A] + lado[B]
            # Semillas: A 1, 4, 5, 8; B 2, 3, 6, 7
            semillas = dict(zip(ocho, (1, 4, 5, 8, 2, 3, 6, 7)))
            lados = {"A": A, "B": B}
            torneo_de = {**{c: A for c in lado[A]}, **{c: B for c in lado[B]}}
        # Rondas (orden de la llave del juego: 1-8, 4-5, 3-6, 2-7)
        por_semilla = {v: k for k, v in semillas.items()}
        def mejor(a, b):
            return a if semillas[a] < semillas[b] else b
        def jugar(a, b, ronda, i, gana):
            pierde = b if gana == a else a
            local, visita = (a, b) if semillas[a] < semillas[b] else (b, a)
            tor = torneo_de[gana] if torneo_de[gana] == torneo_de[pierde] else None
            reales = None
            if tor:
                cx = cr[tor] if lados else cr
                ps = cx.get(tuple(sorted((a, b))))
                if ps and ganador_cruce(ps) == gana:
                    reales = ps
            if lados and ronda == 2 and not reales:
                # La final entre los campeones: si el mismo club ganó los dos, es
                # la final real del otro campeonato
                for t in tors:
                    ps = cr[t].get(tuple(sorted((a, b))))
                    if ps and str(ps[0][14]) == "Final" and ganador_cruce(ps) == gana:
                        reales = ps
            serie = {"local": abbrev(local), "visitante": abbrev(visita), "ganador": abbrev(gana)}
            if reales:
                serie["partidos"] = []
                for p in reales:
                    filas, g_of, _ = resultado(p)
                    j = {"local": abbrev(p[4]), "visitante": abbrev(p[5]), "goles": [filas[0][2], filas[0][3]]}
                    if g_of:
                        j["ganador"] = abbrev(g_of)
                    if p[16]:
                        j["penales"] = p[16]
                    if p[15]:
                        j["idaVuelta"] = p[15]
                    j["fase"] = p[14]
                    j["dia"] = p[3]
                    serie["partidos"].append(j)
                serie["inventado"] = False
                serie["nota"] = f"Cruce real: {reales[0][1]} {reales[0][0]}, {reales[0][14]}"
            else:
                r = random.Random(f"playoff|{s}|{ronda}|{i}")
                w, l = r.choice(marcadores)
                serie["partidos"] = [{"local": abbrev(local), "visitante": abbrev(visita), "goles": [w, l] if gana == local else [l, w]}]
                serie["inventado"] = True
            return serie
        # Ganadores: en cada cruce de ronda 1 y 2, el de mejor semilla (el que
        # llegó más lejos); la final, el campeón del año
        r1 = [(1, 8), (4, 5), (3, 6), (2, 7)]
        rondas = [[], [], []]
        ganadores1 = []
        for i, (x, y) in enumerate(r1):
            a, b = por_semilla[x], por_semilla[y]
            g = mejor(a, b)
            rondas[0].append(jugar(a, b, 0, i, g))
            ganadores1.append(g)
        ganadores2 = []
        for i in range(2):
            a, b = ganadores1[2 * i], ganadores1[2 * i + 1]
            g = mejor(a, b)
            rondas[1].append(jugar(a, b, 1, i, g))
            ganadores2.append(g)
        a, b = ganadores2
        if lados:
            g = a if puntos_anio[s][a] >= puntos_anio[s][b] else b
            if camp[A] == camp[B]:
                g = camp[A]
        else:
            g = mejor(a, b)
        rondas[2].append(jugar(a, b, 2, 0, g))
        campeon = g
        sub = b if g == a else a
        llaves.append({
            "temporada": s,
            **({"lados": lados} if lados else {"torneo": tors[0]}),
            "equipos": [{"abbrev": abbrev(c), "club": c, "semilla": semillas[c], "torneo": torneo_de[c], "puntosEnElAnio": puntos_anio[s][c]} for c in sorted(ocho, key=lambda c: semillas[c])],
            "rondas": rondas,
            "campeon": abbrev(campeon),
            "subcampeon": abbrev(sub),
        })
    return llaves


llaves = playoffs()
salida = {
    "_nota": "Llaves de playoffs de 1967 a 1985 (desde la v3.1; pedido del usuario del 02/12/2026: la final entre los campeones del Metropolitano y del Nacional, que gana el que sacó más puntos en el año, y 'playoffs un poco más elaborados basados en los datos reales'). La escribe tools/argentina/anuarios-cargar.py con la planilla de los anuarios; la lee titulos.ts. Tres rondas a un cruce: las semifinales de cada campeonato, la final de cada uno y la final de los campeones. 'inventado': false = cruce real (todas sus vueltas); true = un partido inventado con un marcador sorteado entre los reales de eliminación de 1967-1985. Si el mismo club ganó los dos campeonatos (1972, 1975, 1976, 1979), la final es contra el subcampeón del otro. 1985: solo el Nacional; hasta el 13/12/2026, los 8 que más lejos llegaron; desde entonces (opción 1 de fase3/temporada-1985-2026-12-13.md), la ronda de ganadores, un cuadro real de 16 en cuatro rondas, con la final Argentinos-Vélez y sus cuatro partidos (la ronda de perdedores es temporada regular: está en la tabla).",
    "llaves": llaves,
}
with open(DATOS / "playoffs-historicos.json", "w") as f:
    f.write('{\n\t"_nota": ' + json.dumps(salida["_nota"], ensure_ascii=False) + ',\n\t"llaves": [\n')
    f.write(",\n".join("\t\t" + json.dumps(x, ensure_ascii=False) for x in llaves))
    f.write("\n\t]\n}\n")

# 4. Campeones 1967-1985 en campeones.json
c = json.load(open(DATOS / "campeones.json"))
c["temporadas"] = [x for x in c["temporadas"] if not (1967 <= x["temporada"] <= 1985 and x.get("origen") == "playoffs-historicos")]
for ll in llaves:
    if any(x["temporada"] == ll["temporada"] for x in c["temporadas"]):
        raise SystemExit(f"{ll['temporada']}: ya tiene campeón en campeones.json")
    c["temporadas"].append({
        "temporada": ll["temporada"],
        "campeon": ll["campeon"],
        "subcampeon": [ll["subcampeon"]],
        "torneo": "Metropolitano y Nacional" if "lados" in ll else "Nacional 1985",
        "origen": "playoffs-historicos",
    })
c["temporadas"].sort(key=lambda x: x["temporada"])
c["pendientes"] = [p for p in c["pendientes"] if not str(p).startswith("1967 a 1985")]
json.dump(c, open(DATOS / "campeones.json", "w"), ensure_ascii=False, indent="\t")
open(DATOS / "campeones.json", "a").write("\n")

print(f"Tablas 1967-1989: {sum(len(t) for t in tablas.values())} campeonatos; fases de liga sin tabla en el anuario: {sorted(fases_sin_tabla)}")
print(f"Diferencias contra las tablas del anuario (solo lo que publica): {len(diferencias)}")
for d in diferencias:
    print("   ", d)
print(f"Partidos: {sum(len(v) for v in por_temp.values())} en {len(por_temp)} temporadas")
print(f"Descuentos: {', '.join(f'{s} {t[12:]} {cl} −{d}' for (s, t, cl), d in sorted(descuento.items(), key=lambda x: str(x)))}")
reales = sum(1 for ll in llaves for r in ll["rondas"] for x in r if not x["inventado"])
print(f"Llaves 1967-1985: {len(llaves)}; cruces reales {reales} de {sum(len(r) for ll in llaves for r in ll['rondas'])}")
for ll in llaves:
    print(f"  {ll['temporada']}: {ll['campeon']} campeón, {ll['subcampeon']} subcampeón | " + " / ".join(
        ", ".join(f"{x['ganador']} a {x['visitante'] if x['ganador'] == x['local'] else x['local']}{'' if x['inventado'] else ' (real)'}" for x in r) for r in ll["rondas"]))

# 5. Resumen legible de las llaves (data/argentina/fase3/playoffs-1967-1985.md)
nombre = {abbrev(c): c for c in set(ABBREV) if abbrev(c)}
md = [
    "# Playoffs 1967-1985",
    "",
    "Los arma `tools/argentina/anuarios-cargar.py` con la planilla de los anuarios",
    "(`data/argentina/playoffs-historicos.json`).",
    "",
    "- 8 clubes por temporada:",
    "  - las semifinales de cada campeonato;",
    "  - la final de cada uno;",
    "  - la final entre los dos campeones, que gana el que sacó más puntos en el",
    "    año.",
    "- Si el mismo club ganó los dos, la final es contra el subcampeón del otro, y",
    "  ese lado arranca en sus cuartos de final.",
    "- 1985: solo el Nacional. Desde el 13/12/2026, la ronda de ganadores: 16",
    "  clubes en cuatro rondas, todo real (la ronda de perdedores es temporada",
    "  regular).",
    "- **Real** = el cruce que se jugó, con todos sus partidos.",
    "- *Inventado* = un partido con un marcador sorteado entre los reales de",
    "  eliminación de esos años.",
    "- En el juego, los goles pasan a puntos con la escala de la v2.35.",
    "",
]
RONDAS = ["Semifinales", "Finales de cada campeonato", "Final"]
for ll in llaves:
    md.append(f"## {ll['temporada']}: campeón {nombre[ll['campeon']]}")
    md.append("")
    if "lados" in ll:
        pts = {e["abbrev"]: e["puntosEnElAnio"] for e in ll["equipos"]}
        md.append(f"Lado 1: {ll['lados']['A'].replace('Campeonato ', '')}; lado 2: {ll['lados']['B'].replace('Campeonato ', '')}. Puntos en el año: {nombre[ll['campeon']]} {pts[ll['campeon']]}, {nombre[ll['subcampeon']]} {pts[ll['subcampeon']]}.")
        md.append("")
    for i, r in enumerate(ll["rondas"] if "lados" in ll else ll["rondas"]):
        titulo = RONDAS[i] if "lados" in ll else ["Octavos de final", "Cuartos de final", "Semifinales", "Final"][-len(ll["rondas"]):][i]
        partes = []
        for x in r:
            res = "; ".join(f"{nombre[p['local']]} {p['goles'][0]}-{p['goles'][1]} {nombre[p['visitante']]}" + (f" (pen. {p['penales']})" if p.get("penales") else "") for p in x["partidos"])
            partes.append(f"- {'**' + nombre[x['ganador']] + '**'} pasa: {res} — {'real' if not x['inventado'] else '*inventado*'}")
        md.append(f"**{titulo}**")
        md.append("")
        md += partes
        md.append("")
open(DATOS / "fase3/playoffs-1967-1985.md", "w").write("\n".join(md))
