# Partidos y tablas de 1989/90 a 2025 desde la planilla de RSSSF del usuario
# (desde la v3.7.2; el usuario, 11/12/2026, con la planilla
# rsssf_1989_2025.xlsx: "Acá tenés anuarios un poco más completos de las
# temporadas 1989-2025 (RSSSF)"; después: "Quiero que cargues toda la
# información y armes el v.3.7.2").
#
# Escribe:
# 1. data/argentina/partidos-historicos/1990.json ... 2025.json: todos los
#    partidos de la planilla (14.928), con el formato de 1967-1989. Los de la
#    tabla van con "tipo": "Liga" (los lee cara-a-cara.ts); los de llaves,
#    finales, desempates, liguillas y promociones, con su tipo (fuera de la
#    tabla). Las filas de un partido suspendido que se terminó otro día (la
#    continuación está en otra fila) van como "Anulado" (no cuentan).
# 2. data/argentina/tablas-historicas/1990.json ... 2025.json: las tablas,
#    rehechas con esos partidos, ahora con local y visitante. Los nombres de
#    los torneos, los campeones de cada torneo, las finales y los puntos
#    descontados siguen siendo los de tablas-rsssf.py (páginas "Final Tables"
#    de RSSSF, Wikipedia para las Copas de la Liga y las capturas del usuario
#    para 2025): esta herramienta controla cada tabla nueva contra esas y
#    explica cada diferencia (DIFERENCIAS, abajo).
# 3. data/argentina/premios/fuente/rsssf-goles-1990-2025.json: los
#    goleadores de RSSSF (1989/90-2011/12) y los goles con autor (por partido,
#    con el "idPlanilla" del partido), guardados para los premios de esos años.
# 4. Un informe (data/argentina/tablas-historicas/rsssf-planilla-2026-12-11.md).
#
# Uso: python3 -I tools/argentina/rsssf-planilla.py PLANILLA.xlsx [--escribir]
# Sin --escribir, solo controla y muestra.
import datetime, importlib.util, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
spec = importlib.util.spec_from_file_location("tablas_rsssf", RAIZ / "tools/argentina/tablas-rsssf.py")
TR = importlib.util.module_from_spec(spec)
spec.loader.exec_module(TR)

# Nombres de la planilla (los de 1967-1989, clubes-anuarios.json) y los
# clubes nuevos
ABREV = dict(json.load(open(DATOS / "clubes-anuarios.json"))["clubes"])
ABREV.update({
    "Arsenal": "ARS", "Atlético de Rafaela": "RAF", "Barracas Central": "BAR", "Crucero del Norte": "CDN",
    "Defensa y Justicia": "DYJ", "Deportivo Riestra": "RIE", "Gimnasia (Entre Ríos)": "GCU",
    "Huracán (Tres Arroyos)": "HTA", "Tiro Federal (Rosario)": "TIR",
})


def temporada(t):
    """'1989/90' → 1990; '2014' → 2014 (el año en que termina, como las carreras)."""
    if "/" in t:
        a, b = t.split("/")
        return int(a[:2] + b) if int(b) != 0 else int(a[:2]) * 100 + 100
    return int(t)


assert temporada("1999/00") == 2000 and temporada("1989/90") == 1990 and temporada("2013/14") == 2014

# Torneo de la planilla → torneo de la tabla (None: fuera de la tabla)
NOMBRE_TABLA = {
    "Campeonato 2014 (Transición)": "Transición 2014",
    "Campeonato 2016": "Campeonato 2016 (zonas 1 y 2)",
    "Copa de la Liga Profesional 2020": "Copa Diego Armando Maradona 2020",
    **{f"Torneo LPF {a}": f"Liga Profesional {a}" for a in range(2021, 2025)},
}
ZONAS_TABLA = {
    "Campeonato 2016": {"Grupo 1", "Grupo 2", "Interzonal"},
    "Copa de la Superliga 2020": {"Grupo A", "Grupo B"},
    "Copa de la Liga Profesional 2020": {"Zona 1", "Zona 2", "Zona 3", "Zona 4", "Zona 5", "Zona 6", "Grupo A", "Grupo B"},
}
SIN_TABLA = {"Copa de la Superliga 2019"}  # solo llaves (ida y vuelta) y final
TIPO = {"Final": "Final", "Desempate": "Desempate", "Eliminación": "Eliminatoria", "Promoción": "Promoción"}


def destino(r):
    """(torneo de la tabla o None, tipo del partido)"""
    tor, tipo, inst = r["Torneo"], r["Tipo"], r["Instancia o zona"]
    if tipo in TIPO:
        return None, TIPO[tipo]
    assert tipo in ("Fase regular", "Copa de liga / torneo corto"), tipo
    nombre = NOMBRE_TABLA.get(tor, tor)
    if tor in SIN_TABLA:
        return None, "Final" if inst == "Final" else "Eliminatoria"
    if tor in ZONAS_TABLA:
        if inst in ZONAS_TABLA[tor]:
            return nombre, "Liga"
        return None, "Final" if inst == "Final" else "Eliminatoria"
    if inst is None:
        return nombre, "Liga"
    return None, "Final" if inst == "Final" else "Eliminatoria"


def oficial(txt):
    """'0-1' → [0, 1]; 'Local 0-1 / Visitante 0-0' → ([0, 1], [0, 0]): cada uno
    desde el lado de ese club (goles a favor, en contra)"""
    m = re.fullmatch(r"(\d+)-(\d+)", txt)
    if m:
        return [int(m.group(1)), int(m.group(2))]
    m = re.fullmatch(r"Local (\d+)-(\d+) / Visitante (\d+)-(\d+)", txt)
    assert m, txt
    a, b, c, d = map(int, m.groups())
    return [a, b], [c, d]


# Lo que la planilla deja como jugado y la tabla de RSSSF cuenta distinto,
# con la explicación de la propia planilla (hoja Controles): partidos que no
# se terminaron y que la tabla da por ganados. Se cuentan como la tabla
# (decisión de Claude: un partido suspendido y no completado siempre tuvo un
# resultado oficial, y es el que muestra la tabla).
NO_COMPLETADOS = {
    # (temporada, local, visitante): (goles oficiales, explicación)
    (1991, "LAN", "PLA"): ([0, 1], "La planilla: 'Lanús 0-0 Platense (suspendido a los 46' y no completado): la tabla de RSSSF se lo da ganado a Platense 1-0'. La tabla de 'Final Tables' de RSSSF también. Se cuenta 0-1, como las dos tablas."),
}
# (El Newell's 1-2 Boca de 1989/90, suspendido a los 89' y no completado, va
# 1-2: así lo cuenta la tabla de 'Final Tables'; la de la página de la
# temporada lo cuenta sin el gol de Newell's. El ganador es el mismo.)


def leer(planilla):
    wb = openpyxl.load_workbook(planilla, read_only=True, data_only=True)
    hoja = lambda n: (lambda rs: [dict(zip(rs[0], r)) for r in rs[1:]])(list(wb[n].iter_rows(values_only=True)))
    return hoja("Partidos"), hoja("Tablas"), hoja("Goleadores"), hoja("Goles")


def partidos_de(filas):
    """Los partidos de la planilla en el formato del archivo, por temporada."""
    por = defaultdict(list)
    avisos = []
    usados = set()
    for r in filas:
        s = temporada(r["Temporada"])
        tabla, tipo = destino(r)
        L, V = ABREV[r["Local"]], ABREV[r["Visitante"]]
        gl, gv = r["Goles local"], r["Goles visitante"]
        p = {
            "temporada": s,
            "torneo": tabla or r["Torneo"],
            "anuario": r["Temporada"],
            "fase": r["Instancia o zona"] or "Única",
            "fecha": r["Fecha nro"] if r["Fecha nro"] is not None else r["Instancia o zona"],
            "dia": r["Fecha"].strftime("%d/%m/%Y") if isinstance(r["Fecha"], datetime.datetime) else None,
            "clubLocal": r["Local"],
            "clubVisitante": r["Visitante"],
            "local": L,
            "visitante": V,
            "goles": [gl, gv],
            "tipo": tipo,
            "estado": "Jugado",
        }
        if tabla and tabla != r["Torneo"]:
            p["torneoPlanilla"] = r["Torneo"]
        if r["Penales local"] is not None:
            p["penales"] = f"{r['Penales local']}-{r['Penales visitante']}"
        if r["Alargue"]:
            p["alargue"] = True
        est, of = r["Estado"], r["Resultado oficial (si difiere)"]
        notas = r["Cancha y notas (RSSSF)"] or ""
        obs = [r["Observaciones"]] if r["Observaciones"] else []
        if est == "Jugado":
            assert of is None, r["ID"]
            if (s, L, V) in NO_COMPLETADOS and tabla:
                g, expl = NO_COMPLETADOS[(s, L, V)]
                usados.add((s, L, V))
                p.update(goles=g, estado="Suspendido", resultadoOficial=f"{r['Local']} {g[0]}-{g[1]} {r['Visitante']}")
                if g[0] != g[1]:
                    p["ganador"] = L if g[0] > g[1] else V
                obs.append(f"En cancha: {gl}-{gv}. {expl}")
        elif est in ("Suspendido (se completó otro día)", "Postergado") or (est == "Suspendido" and of is None):
            # La continuación (o el partido jugado otro día) está en otra fila
            p["estado"] = "Anulado"
            p["estadoPlanilla"] = est
            obs.append("No cuenta: el partido se terminó (o se jugó) otro día, en otra fila.")
        elif est.startswith("Suspendido; ambos perdieron") or est.startswith("Suspendido; a "):
            a, b = oficial(of)
            p["estado"] = "Perdido por ambos" if "ambos" in est or (a[0] < a[1] and b[0] < b[1]) else "Resultado distinto para cada club"
            p["goles"] = [None, None]
            p["resultadoPorClub"] = {L: a, V: b}
            p["resultadoOficial"] = est.replace("Suspendido; ", "")
            if gl is not None:
                obs.append(f"En cancha: {gl}-{gv} al suspenderse.")
        else:
            # Suspendido con el resultado que quedó, dado por ganado, puntos del tribunal
            g = oficial(of) if of else [gl, gv]
            assert isinstance(g, list) and None not in g, r["ID"]
            p["estado"] = "Suspendido" if (gl is None or re.search(r"[Ss]uspend|[Aa]bandon", notas)) else "Jugado"
            p["goles"] = g
            p["resultadoOficial"] = f"{r['Local']} {g[0]}-{g[1]} {r['Visitante']}"
            if g[0] != g[1]:
                p["ganador"] = L if g[0] > g[1] else V
            if gl is not None and [gl, gv] != g:
                obs.append(f"En cancha: {gl}-{gv}.")
            obs.insert(0, f"Planilla: {est}.")
        if notas:
            p["notasRsssf"] = notas
        if obs:
            p["observaciones"] = " ".join(obs)
        p["idPlanilla"] = r["ID"]
        p["rsssf"] = f"{r['Página RSSSF']}, línea {r['Línea']}"
        por[s].append(p)
    if usados != set(NO_COMPLETADOS):
        avisos.append(f"NO_COMPLETADOS sin usar: {set(NO_COMPLETADOS) - usados}")
    # Cada fila "Anulado" tiene su continuación: el mismo cruce, en el mismo
    # torneo, contado
    for s, ps in por.items():
        cuenta = Counter((p["torneo"], p["local"], p["visitante"]) for p in ps if p["estado"] != "Anulado")
        for p in ps:
            if p["estado"] == "Anulado" and not cuenta[(p["torneo"], p["local"], p["visitante"])]:
                avisos.append(f"{s} {p['torneo']}: {p['local']}-{p['visitante']} anulado sin continuación")
    return por, avisos


def resultado(p):
    """[(club, local?, [gf, gc], 'g'|'e'|'p')] de un partido de la tabla."""
    out = []
    if p["estado"] in ("Perdido por ambos", "Resultado distinto para cada club"):
        for club, loc in ((p["local"], True), (p["visitante"], False)):
            gf, gc = p["resultadoPorClub"][club]
            r = "p" if p["estado"] == "Perdido por ambos" else ("g" if gf > gc else "e" if gf == gc else "p")
            out.append((club, loc, [gf, gc], r))
        return out
    gl, gv = p["goles"]
    gana = p.get("ganador")
    for club, loc, gf, gc in ((p["local"], True, gl, gv), (p["visitante"], False, gv, gl)):
        if gana:
            r = "g" if gana == club else "p"
        else:
            r = "g" if gf > gc else "e" if gf == gc else "p"
        out.append((club, loc, [gf, gc], r))
    return out


def tablas_de(por, pv_de):
    """{temporada: {torneo: {club: {general, local, visitante}}}} y lo especial de cada torneo."""
    T = defaultdict(lambda: defaultdict(dict))
    especiales = defaultdict(list)
    for s, ps in por.items():
        pv = pv_de(s)
        for p in ps:
            if p["tipo"] != "Liga" or p["estado"] == "Anulado":
                continue
            if "resultadoPorClub" in p:
                especiales[(s, p["torneo"])].append(p)
            for club, loc, (gf, gc), r in resultado(p):
                fila = T[s][p["torneo"]].setdefault(club, {k: dict(pj=0, g=0, e=0, p=0, gf=0, gc=0, pts=0) for k in ("general", "local", "visitante")})
                for parte in ("general", "local" if loc else "visitante"):
                    x = fila[parte]
                    x["pj"] += 1
                    x[r] += 1
                    x["gf"] += gf
                    x["gc"] += gc
                    x["pts"] += pv if r == "g" else 1 if r == "e" else 0
    return T, especiales


CLAVES = ("pj", "g", "e", "p", "gf", "gc", "pts")

# Diferencias entre la tabla de los partidos y la de las páginas "Final
# Tables" de RSSSF (o Wikipedia, o las capturas) que se explican y se
# aceptan: (temporada, torneo) → explicación. Cada diferencia de la tabla
# tiene que estar acá; si aparece una nueva, la herramienta frena.
DIFERENCIAS = {
    (1998, "Apertura 1997"): "San Lorenzo-Huracán (suspendido a los 22'): la página de la temporada de RSSSF (arg98, la de la planilla) dice 'awarded 0-0 loss against both' y su tabla lo cuenta así; la de 'Final Tables' lo daba 0-1 a los dos (un gol en contra más para cada uno). Va 0-0, como la planilla: San Lorenzo y Huracán, 32 goles en contra (antes 33).",
    (1999, "Apertura 1998"): "Las tablas de RSSSF le dan a Newell's un gol a favor más y a Boca uno en contra más, que los resultados no explican (Boca 2-0 Newell's, en la lista de partidos). Va lo de los partidos: Newell's 21 goles a favor (antes 22) y Boca 17 en contra (antes 18).",
    (2014, "Transición 2014"): "La tabla de 'Final Tables' le daba a Quilmes 30 goles en contra y los goles del torneo no cerraban por uno; con los partidos son 31 y cierran.",
}
# Torneos que las páginas 'Final Tables' no traían
TORNEOS_NUEVOS = {
    (2020, "Copa de la Superliga 2020"): "Planilla de RSSSF: se jugó solo la primera fecha (dos grupos de 12) y el torneo no siguió; sin campeón. Las posiciones, por puntos, diferencia de gol y goles a favor.",
}
# Campeones de torneos sin tabla (solo llaves), que entran en
# "campeonesDeTorneo"
CAMPEONES_EXTRA = {
    2019: ("TIG", "Copa de la Superliga 2019 (llaves de ida y vuelta y final; planilla de RSSSF)"),
}
# Puntos descontados que la página de la temporada anota y la de 'Final
# Tables' no (el juego no los muestra: calcula los puntos con ganados y
# empatados)
DESCUENTOS_EXTRA = {
    (1993, "Clausura 1993"): ({"ROS": 2}, "La página de la temporada de RSSSF (arg93, la de la planilla) le descuenta 2 puntos a Rosario Central ('[-2]', 19 puntos); la de 'Final Tables' no (21)."),
}


def comparar(s, nombre, nueva, vieja):
    """Diferencias club por club (en "general", con los puntos sin descuento)."""
    out = []
    v = {f["abbrev"]: f for f in vieja["filas"]}
    for a in sorted(set(nueva) | set(v)):
        if a not in nueva or a not in v:
            out.append(f"{a}: {'solo en la tabla vieja' if a in v else 'solo en los partidos'}")
            continue
        g0 = dict(v[a]["general"])
        g0["pts"] += v[a].get("descuento", 0)
        g1 = nueva[a]["general"]
        d = [f"{k} {g0[k]}→{g1[k]}" for k in CLAVES if g0[k] != g1[k]]
        if d:
            out.append(f"{a}: " + ", ".join(d))
    return out


def armar(planilla):
    partidos, tablas_pl, goleadores, goles = leer(planilla)
    por, avisos = partidos_de(partidos)
    pv_de = lambda s: 3 if s >= 1996 or s == 1989 else 2
    T, especiales = tablas_de(por, pv_de)
    viejas, av_viejas = TR.armar()
    avisos += [f"tablas-rsssf.py: {a}" for a in av_viejas]
    informe = []
    salida = {}
    for s in range(1990, 2026):
        vieja = viejas[s]
        nuevos = T[s]
        tabla = {k: v for k, v in vieja.items() if k not in ("torneos", "sinLocalVisitante")}
        tabla["fuente"] = (
            "Planilla de RSSSF del usuario (11/12/2026, tablas-historicas/fuente/rsssf_1989_2025.xlsx): la tabla sale de los partidos "
            "(partidos-historicos/), con tools/argentina/rsssf-planilla.py. Los torneos, sus campeones y los puntos descontados, de "
            + vieja["fuente"].replace("RSSSF, 'Argentina - Final Tables'", "las páginas 'Argentina - Final Tables' de RSSSF")
        )
        if s in CAMPEONES_EXTRA:
            c, _ = CAMPEONES_EXTRA[s]
            assert "campeonesDeTorneo" in tabla and c not in tabla["campeonesDeTorneo"]
            tabla["campeonesDeTorneo"] = tabla["campeonesDeTorneo"] + [c]
        nombres_v = [t["nombre"] for t in vieja["torneos"]]
        extra = [n for n in nuevos if n not in nombres_v]
        torneos = []
        for tv in vieja["torneos"] + [{"nombre": n, "filas": []} for n in extra]:
            nombre = tv["nombre"]
            if nombre not in nuevos:
                avisos.append(f"{s} {nombre}: no hay partidos")
                continue
            filas_n = nuevos[nombre]
            dif = comparar(s, nombre, filas_n, tv) if tv["filas"] else []
            if tv["filas"]:
                informe.append((s, nombre, dif))
            vf = {f["abbrev"]: f for f in tv["filas"]}
            tor = {k: v for k, v in tv.items() if k not in ("filas", "perdidoPorAmbos", "desbalance", "nota")}
            # Perdidos por ambos y desbalance, de los partidos
            esp = especiales.get((s, nombre), [])
            n = sum(1 for p in esp if p["estado"] == "Perdido por ambos")
            G = sum(f["general"]["g"] - f["general"]["p"] for f in filas_n.values())
            GF = sum(f["general"]["gf"] - f["general"]["gc"] for f in filas_n.values())
            db = {}
            if G != -2 * n:
                db["ganadosMenosPerdidos"] = G + 2 * n
            if GF != -2 * n:
                db["golesMenosRecibidos"] = GF + 2 * n
            sl = {k: sum(f["local"][k] for f in filas_n.values()) for k in CLAVES}
            sv = {k: sum(f["visitante"][k] for f in filas_n.values()) for k in CLAVES}
            lv = [sl["g"] + n - sv["p"], sl["p"] - (sv["g"] + n), sl["e"] - sv["e"], sl["gf"] + n - sv["gc"], sl["gc"] - (sv["gf"] + n)]
            if (db or any(lv)) and not esp:
                avisos.append(f"{s} {nombre}: no cierra sin partidos especiales ({db}, {lv})")
            if n:
                tor["perdidoPorAmbos"] = n
            if db:
                tor["desbalance"] = db
            if any(lv):
                tor["desbalanceLocalVisitante"] = lv
            notas = []
            for p in esp:
                notas.append(f"{p['clubLocal']}-{p['clubVisitante']} ({p['dia']}): {p['resultadoOficial']} (planilla de RSSSF{'; RSSSF: ' + p['notasRsssf'] if p.get('notasRsssf') else ''}).")
            nv = TR.NOTAS.get((s, nombre), {})
            desc_v = {f["abbrev"]: f["descuento"] for f in tv["filas"] if "descuento" in f}
            # La nota de tablas-rsssf.py, solo si explica puntos descontados
            # (los partidos especiales ya tienen la suya, de la planilla)
            if nv.get("descuentos"):
                notas.insert(0, nv["nota"])
            if tv.get("nota") and tv.get("nota") != nv.get("nota"):
                notas.insert(0, tv["nota"])
            extra_d, extra_nota = DESCUENTOS_EXTRA.get((s, nombre), ({}, None))
            for a, d in extra_d.items():
                desc_v[a] = desc_v.get(a, 0) + d
            if extra_nota:
                notas.append(extra_nota)
            if dif:
                if (s, nombre) not in DIFERENCIAS:
                    avisos.append(f"{s} {nombre}: diferencia sin explicar ({'; '.join(dif)})")
                notas.append(DIFERENCIAS.get((s, nombre), "(sin explicar)"))
            if notas:
                tor["nota"] = " ".join(notas)
            filas = []
            orden = [f["abbrev"] for f in tv["filas"]] + sorted(a for a in filas_n if a not in vf)
            for a in orden:
                x = filas_n[a]
                f0 = vf.get(a, {})
                d = desc_v.get(a, 0)
                fila = {"pos": f0.get("pos"), "club": f0.get("club", a), "abbrev": a}
                if "zona" in f0:
                    fila["zona"] = f0["zona"]
                fila["general"] = dict(x["general"], pts=x["general"]["pts"] - d)
                fila["local"] = x["local"]
                fila["visitante"] = x["visitante"]
                if d:
                    fila["descuento"] = d
                filas.append(fila)
            if not tv["filas"]:
                tor["nota"] = TORNEOS_NUEVOS[(s, nombre)]
                # Torneo nuevo (la Copa de la Superliga 2020): posiciones por
                # puntos, diferencia de gol y goles a favor
                filas.sort(key=lambda f: (-f["general"]["pts"], -(f["general"]["gf"] - f["general"]["gc"]), -f["general"]["gf"], f["abbrev"]))
                zonas = {}
                for p in por[s]:
                    if p["torneo"] == nombre and p["tipo"] == "Liga":
                        zonas[p["local"]] = zonas[p["visitante"]] = p["fase"]
                for i, f in enumerate(filas):
                    f["club"] = next(p["clubLocal"] if p["local"] == f["abbrev"] else p["clubVisitante"] for p in por[s] if p["torneo"] == nombre and f["abbrev"] in (p["local"], p["visitante"]))
                    f["zona"] = zonas[f["abbrev"]]
                for z in sorted(set(zonas.values())):
                    for i, f in enumerate(x for x in filas if x["zona"] == z):
                        f["pos"] = i + 1
            if tor.get("campeon"):
                mx = max(f["general"]["pts"] for f in filas)
                if next(f["general"]["pts"] for f in filas if f["abbrev"] == tor["campeon"]) != mx:
                    avisos.append(f"{s} {nombre}: el campeón {tor['campeon']} ya no es el de más puntos")
            tor["filas"] = filas
            torneos.append(tor)
        tabla["torneos"] = torneos
        salida[s] = tabla
    return por, salida, informe, avisos, (tablas_pl, goleadores, goles)


if __name__ == "__main__":
    planilla = sys.argv[1]
    por, salida, informe, avisos, extra = armar(planilla)
    print(sum(len(v) for v in por.values()), "partidos;", Counter(p["tipo"] for v in por.values() for p in v), Counter(p["estado"] for v in por.values() for p in v))
    for s, nombre, dif in informe:
        if dif:
            print(f"{s} {nombre}: " + "; ".join(dif))
    print(f"\n{len(avisos)} avisos")
    for a in avisos:
        print(" -", a)
    if "--escribir" not in sys.argv:
        sys.exit()
    if avisos:
        raise SystemExit("Hay avisos: no escribo nada")
    tablas_pl, goleadores, goles = extra
    fuente = "Planilla de RSSSF del usuario (rsssf_1989_2025.xlsx, 11/12/2026; copia en tablas-historicas/fuente/), con tools/argentina/rsssf-planilla.py"
    for s, ps in sorted(por.items()):
        with open(DATOS / f"partidos-historicos/{s}.json", "w", encoding="utf8") as f:
            f.write('{\n\t"temporada": ' + str(s) + ',\n\t"fuente": ' + json.dumps(fuente, ensure_ascii=False) + ',\n\t"partidos": [\n')
            f.write(",\n".join("\t\t" + json.dumps(x, ensure_ascii=False) for x in ps))
            f.write("\n\t]\n}\n")
    for s, tabla in salida.items():
        (DATOS / f"tablas-historicas/{s}.json").write_text(json.dumps(tabla, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
    G = {
        "_nota": "Goleadores y goles con autor de 1989/90 a 2025, de la planilla de RSSSF del usuario (hojas Goleadores y Goles; rsssf-planilla.py). 'goleadores': las listas que publica RSSSF (hasta 2011/12), con el nombre como lo escribe RSSSF. 'goles': cada gol con autor, con el 'idPlanilla' del partido (el mismo de partidos-historicos/). Los jugadores de esos años todavía no están en el archivo: queda guardado para los premios (Golden Boot) cuando se carguen.",
        "goleadores": [
            {"temporada": temporada(r["Temporada"]), "anuario": r["Temporada"], "torneo": NOMBRE_TABLA.get(r["Torneo"], r["Torneo"]), "lista": r["Lista RSSSF"], "pos": r["Pos"], "jugador": r["Jugador (como lo escribe RSSSF)"], "nacionalidad": r["Nacionalidad"], "club": r["Club"], "abbrev": ABREV.get(r["Club"]), "goles": r["Goles"], "dePenal": r["De penal"], "rsssf": f"{r['Página RSSSF']}, línea {r['Línea']}"}
            for r in goleadores
        ],
        "goles": [
            {"idPlanilla": r["ID partido"], "temporada": temporada(r["Temporada"]), "torneo": NOMBRE_TABLA.get(r["Torneo"], r["Torneo"]), "club": ABREV.get(r["Club que hizo el gol"]), "jugador": r["Jugador (como lo escribe RSSSF)"], "clubJugador": ABREV.get(r["Club del jugador"]), "minuto": r["Minuto"], "penal": bool(r["Penal"]), "enContra": bool(r["En contra"]), **({"observaciones": r["Observaciones"]} if r["Observaciones"] else {})}
            for r in goles
        ],
    }
    with open(DATOS / "premios/fuente/rsssf-goles-1990-2025.json", "w", encoding="utf8") as f:
        f.write('{\n\t"_nota": ' + json.dumps(G["_nota"], ensure_ascii=False) + ',\n\t"goleadores": [\n')
        f.write(",\n".join("\t\t" + json.dumps(x, ensure_ascii=False) for x in G["goleadores"]))
        f.write('\n\t],\n\t"goles": [\n')
        f.write(",\n".join("\t\t" + json.dumps(x, ensure_ascii=False) for x in G["goles"]))
        f.write("\n\t]\n}\n")
    L = [
        "# Planilla de RSSSF 1989/90-2025: partidos y tablas (11/12/2026, v3.7.2)",
        "",
        "Herramienta: `python3 -I tools/argentina/rsssf-planilla.py data/argentina/tablas-historicas/fuente/rsssf_1989_2025.xlsx --escribir`.",
        "",
        f"- Partidos: {sum(len(v) for v in por.values())} en `partidos-historicos/1990.json` a `2025.json`. Por tipo: "
        + ", ".join(f"{k} {v}" for k, v in Counter(p['tipo'] for v in por.values() for p in v).most_common())
        + ". Por estado: "
        + ", ".join(f"{k} {v}" for k, v in Counter(p['estado'] for v in por.values() for p in v).most_common())
        + ".",
        "- Tablas de 1990 a 2025 rehechas con los partidos de liga (tipo \"Liga\"), ahora con local y visitante.",
        f"- Goleadores: {len(G['goleadores'])} filas de las listas de RSSSF; goles con autor: {len(G['goles'])} (`premios/fuente/rsssf-goles-1990-2025.json`).",
        "",
        "## Contra las tablas de antes (páginas 'Final Tables' de RSSSF, Wikipedia y las capturas de 2025)",
        "",
        f"{sum(1 for x in informe if not x[2])} de {len(informe)} torneos dan exactamente lo mismo, club por club (partidos, ganados, empatados, perdidos, goles y puntos).",
        "",
    ]
    for s, nombre, dif in informe:
        if dif:
            L.append(f"- **{s}, {nombre}:** " + "; ".join(dif) + ". " + DIFERENCIAS[(s, nombre)])
    L += ["", "## Lo que se decidió", ""]
    for (s, l, v), (g, expl) in NO_COMPLETADOS.items():
        L.append(f"- {s}, {l}-{v}: {expl}")
    for (s, n), (d, expl) in DESCUENTOS_EXTRA.items():
        L.append(f"- {s}, {n}: {expl}")
    for (s, n), expl in TORNEOS_NUEVOS.items():
        L.append(f"- {s}, {n} (torneo nuevo en la tabla): {expl}")
    for s, (c, expl) in CAMPEONES_EXTRA.items():
        L.append(f"- {s}: {c} entra en los campeones de torneo del año: {expl}.")
    L.append("- Filas de partidos suspendidos que se terminaron otro día (la continuación está en otra fila): \"Anulado\", no cuentan. Cada una tiene su continuación (control de la herramienta).")
    L.append("- Partidos dados por perdidos a los dos o con un resultado distinto para cada club (Colón-Unión 1999): \"resultadoPorClub\", cada uno desde su lado; en la tabla, \"perdidoPorAmbos\", \"desbalance\" y \"desbalanceLocalVisitante\" (lo controla titulos.ts).")
    (DATOS / "tablas-historicas/rsssf-planilla-2026-12-11.md").write_text("\n".join(L) + "\n", encoding="utf8")
    print(f"Escritos {len(por)} archivos de partidos, {len(salida)} tablas, los goles y el informe")
