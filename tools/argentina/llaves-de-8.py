"""Llaves de 8 clubes de 1931 a 2025, series al mejor de 3 (desde el 14/12/2026).

El usuario, 14/12/2026: "¿Podemos ampliar TODOS los playoffs de 1931 hasta
2025 a ocho equipos por postemporada?" y "Total libertad creativa" (v3.7.3.4:
1931-1966 y 1986-2025; 1967-1985 quedaban como estaban). Después de la
v3.7.3.4: "Volver a revisar los cruces en playoffs porque siguen habiendo
cosas raras (como #3 vs. #7 en octavos de final en vez de #2 vs. #7 o #3 vs.
#6). También, cambiar todos los playoffs a 'mejor de 3' en vez de a un solo
partido". Desde entonces, todas las temporadas de 1931 a 2025 (también
1967-1985, que hasta ahí tenían los lados Metropolitano y Nacional, y 1985,
que tenía la llave real de 16) con la misma llave natural y series al mejor
de 3. La versión de la v3.7.3.4, tal cual, en
llaves-de-8-historicas-v3.7.3.4.json.

Uso:
    python3 -I tools/argentina/llaves-de-8.py [--escribir]

Lee campeones.json, finales-historicas.json (la final de 1931-1966 y
1986-2025), playoffs-historicos.json (la final de 1967-1985, los campeones de
cada torneo de 1967-1984 y sus cruces), semifinales-historicas.json y
llaves-de-8-historicas-v3.7.3.4.json (resultados de antes: si se repite un
cruce con el mismo ganador, su partido queda como el primero de la serie), las
tablas (tablas-historicas/AÑO.json) y los partidos
(partidos-historicos/AÑO.json). Escribe llaves-de-8-historicas.json, que leen
titulos.ts, cara-a-cara.ts y conversion/playoffs.ts: cuartos, semifinales y
final de cada año, cada cruce con sus partidos.

Reglas (de Claude, con la libertad creativa del usuario):
1. Los 8: los dos de la final (y un segundo subcampeón de la lista, 1939) y
   los campeones de cada torneo del año entran siempre; el resto, los mejores
   de la tabla del año (puntos que muestra el juego, el mejor récord del año,
   la diferencia de gol y los goles a favor, como titulos.ts).
2. Semillas: el orden de la tabla, pero los campeones de un torneo del año
   van entre los cuatro primeros (como los campeones de división de la NBA):
   así un campeón con un mal año en la tabla anual no cae al 8.º y la final
   real nunca queda en cuartos.
3. Cuartos siempre naturales: 1-8, 4-5, 3-6 y 2-7. Semifinales: el ganador de
   1-8 contra el de 4-5 y el de 3-6 contra el de 2-7; si los dos de la final
   caen del mismo lado, el ganador de 1-8 juega con el de 3-6 y el de 4-5 con
   el de 2-7 (los cuartos no cambian).
4. Los de la final ganan sus cuartos y su semifinal; el campeón, la final.
5. Cruces reales: eliminaciones por el título de ese año (1967-1985, los del
   Metropolitano y el Nacional; 1986-2025, como semifinales.py: no liguillas
   de copas, promociones ni desempates). Si los dos clubes de un cruce de la
   llave se eliminaron de verdad ese año y el ganador real puede ganar ahí,
   va el real. En unos cuartos sin finalistas, si nada lo decide, pasa el
   que tiene un cruce real con el finalista de su lado; si no,
   se sortea: el mejor ubicado pasa con 50 % + 3,5 % por cada lugar de
   diferencia, así hay sorpresas.
6. Series al mejor de 3: gana el primero que gana dos partidos. Los partidos
   reales del cruce (todas sus vueltas, en su orden) van primero; un empate
   real se define por penales (los reales, si los hubo; si no, los gana el
   que pasó: "penalesInventados"); si con todos no cierra una serie (1985:
   la final de cuatro partidos), queda la mayor cantidad posible, en su orden
   ("realesSinUsar", los otros). Si no hay real, el partido de antes (la
   final, la semifinal o el cruce de la v3.7.3.4 con el mismo ganador). El
   resto, inventado: el que pasó gana cada partido que falta con la
   probabilidad de cada partido (50 % + 3,5 % por lugar de diferencia), así
   hay series 2-0 y 2-1; marcador sorteado (semilla fija) entre los partidos
   de eliminación reales de 1986-2025 que se definieron en los 90 minutos
   (hasta 4 goles del ganador y 3 de diferencia).
Local de cada serie: el mejor ubicado. Local de un partido inventado: el
mejor ubicado en el primero y el tercero; en el segundo, el que no fue
local en el primero; en los reales, el real.
"""

import json
import random
import re
import sys
from itertools import product
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2] / "data" / "argentina"
ANIOS = list(range(1931, 2027))  # desde el 24/12/2026, con 2026 (rsssf-2026.py)
# Torneos de eliminación que no definen el título del año (semifinales.py)
NO_TITULO = re.compile(r"Liguilla|Octogonal|Clasificaci|Promoci|Libertadores|descenso", re.I)
# 1967-1985: solo las eliminaciones del Metropolitano y del Nacional (no los
# desempates de puestos ni del descenso, el Petit Torneo ni los partidos
# clasificatorios)
TORNEOS_1967 = {"Campeonato Metropolitano", "Campeonato Nacional"}
# Lugares de la llave (las semillas del juego, en su orden): cuartos
CUARTOS = [(1, 8), (4, 5), (3, 6), (2, 7)]
# Si los dos de la final caen del mismo lado: 1-8 con 3-6 y 4-5 con 2-7
CUARTOS_OTRO_LADO = [(1, 8), (3, 6), (4, 5), (2, 7)]
VENTAJA_POR_LUGAR = 0.035


def leer(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def puntos_victoria(s):
    return 3 if s >= 1996 or s == 1989 else 2


def tabla_del_anio(s, campeon):
    """Orden de la tabla del año como las semillas de titulos.ts."""
    tb = leer(RAIZ / "tablas-historicas" / f"{s}.json")
    pv = puntos_victoria(s)
    acc = {}
    for tor in tb.get("torneos", [tb]):
        for r in tor["filas"]:
            if r.get("abbrev") is None:
                continue
            g = r["general"]
            a = acc.setdefault(r["abbrev"], {"pts": 0, "conDescuento": 0, "dif": 0, "gf": 0})
            a["pts"] += pv * g["g"] + g["e"]
            a["conDescuento"] += g["pts"]
            a["dif"] += g["gf"] - g["gc"]
            a["gf"] += g["gf"]
    # El mejor récord (titulos.ts, mejorDe): el de más puntos con los
    # descuentos; con empate, el campeón, si no el primero de la tabla
    mx = max(a["conDescuento"] for a in acc.values())
    arriba = [k for k, a in acc.items() if a["conDescuento"] == mx]
    mejor = campeon if campeon in arriba else arriba[0]
    orden = sorted(acc, key=lambda k: (-acc[k]["pts"], -(k == mejor), -acc[k]["dif"], -acc[k]["gf"], k))
    return tb, acc, orden


def partidos(s):
    d = leer(RAIZ / "partidos-historicos" / f"{s}.json")
    return d["partidos"] if isinstance(d, dict) else d


def cruces_reales(s):
    """Cruces de eliminación por el título: {(ganador, perdedor): [partidos]}."""
    if s < 1967:
        return {}
    por_par = {}
    for x in partidos(s):
        if x.get("tipo") == "Liga" or x.get("estado") != "Jugado" or x.get("temporadaRegular") or NO_TITULO.search(x.get("torneo", "")):
            continue
        if s < 1986 and (x.get("tipo") not in ("Eliminatoria", "Final") or x.get("torneo") not in TORNEOS_1967):
            continue
        if x["local"] is None or x["visitante"] is None:
            continue
        por_par.setdefault((x["torneo"], frozenset([x["local"], x["visitante"]])), []).append(x)
    res = {}
    for (torneo, par), ps in por_par.items():
        if len(par) != 2:
            continue
        a, b = sorted(par)
        grupos = [[p] for p in ps] if torneo.startswith("Final Apertura 2008") else [ps]
        for grupo in grupos:
            goles = {a: 0, b: 0}
            for p in grupo:
                goles[p["local"]] += p["goles"][0]
                goles[p["visitante"]] += p["goles"][1]
            if goles[a] != goles[b]:
                ganador = a if goles[a] > goles[b] else b
            else:
                ult = grupo[-1]
                if not ult.get("penales"):
                    continue
                pl, pv = map(int, ult["penales"].split("-"))
                ganador = ult["local"] if pl > pv else ult["visitante"]
            perdedor = b if ganador == a else a
            res.setdefault((ganador, perdedor), []).extend(
                {
                    "local": x["local"],
                    "visitante": x["visitante"],
                    "goles": x["goles"],
                    **({"penales": x["penales"]} if x.get("penales") else {}),
                    "torneo": x["torneo"],
                    "fase": x.get("fase"),
                    "dia": x.get("dia"),
                    "real": True,
                }
                for x in grupo
            )
    return res


def pool_marcadores():
    pool = []
    for s in range(1986, 2026):
        for x in partidos(s):
            if x.get("tipo") == "Liga" or x.get("estado") != "Jugado" or x.get("penales"):
                continue
            g0, g1 = x["goles"]
            if g0 is None or g0 == g1:
                continue
            if max(g0, g1) <= 4 and abs(g0 - g1) <= 3:
                pool.append((max(g0, g1), min(g0, g1)))
    return sorted(pool)


def ganador_partido(g):
    """El que gana un partido (goles; con empate, los penales reales); None si no se sabe."""
    a, b = g["goles"]
    if a != b:
        return g["local"] if a > b else g["visitante"]
    if g.get("penales"):
        x, y = map(int, g["penales"].split("-"))
        return g["local"] if x > y else g["visitante"]
    return None


def prefijo_valido(seq, W):
    gw = gl = 0
    for x in seq:
        if gw == 2 or gl == 2:
            return False
        if x == W:
            gw += 1
        else:
            gl += 1
    return gl < 2


def serie(W, Lo, previos, pW, mejor, peor, pool, azar):
    """Una serie al mejor de 3 que gana W (regla 6). previos: los partidos
    reales (o el de antes), en su orden."""
    n = len(previos)
    mejor_eleccion = None
    for mask in range(1 << n):
        idx = [i for i in range(n) if mask >> i & 1]
        libres = [i for i in idx if ganador_partido(previos[i]) is None]
        for asig in product([W, Lo], repeat=len(libres)):
            gan = {i: ganador_partido(previos[i]) for i in idx}
            gan.update(zip(libres, asig))
            seq = [gan[i] for i in idx]
            if not prefijo_valido(seq, W):
                continue
            clave = (-len(idx), sum(1 for a in asig if a == Lo), idx)
            if mejor_eleccion is None or clave < mejor_eleccion[0]:
                mejor_eleccion = (clave, idx, gan)
    _, idx, gan = mejor_eleccion
    juegos = []
    for i in idx:
        g = dict(previos[i])
        g["ganador"] = gan[i]
        if ganador_partido(previos[i]) is None:
            g["penalesInventados"] = True
        juegos.append(g)
    sin_usar = [previos[i] for i in range(n) if i not in idx]
    gw = sum(1 for g in juegos if g["ganador"] == W)
    gl = len(juegos) - gw
    # Lo que falta: los finales posibles, con la probabilidad de cada partido
    faltan = {(0, 0): ["WW", "WLW", "LWW"], (1, 0): ["W", "LW"], (0, 1): ["WW"], (1, 1): ["W"], (2, 0): [""], (2, 1): [""]}[(gw, gl)]
    pesos = [pW ** f.count("W") * (1 - pW) ** f.count("L") for f in faltan]
    r = random.Random(azar)
    u = r.random() * sum(pesos)
    for f, p in zip(faltan, pesos):
        u -= p
        if u <= 0:
            break
    for k, x in enumerate(f):
        j = len(juegos)
        gana = W if x == "W" else Lo
        pierde = Lo if gana == W else W
        # El mejor ubicado, local en el primero y el tercero; en el segundo, el
        # que no fue local en el primero
        if j == 1:
            local = peor if juegos[0]["local"] == mejor else mejor
        else:
            local = mejor
        visit = peor if local == mejor else mejor
        gg, gp = pool[random.Random(f"{azar}|{j}").randrange(len(pool))]
        juegos.append({"local": local, "visitante": visit, "goles": [gg, gp] if local == gana else [gp, gg], "ganador": gana})
    assert sum(1 for g in juegos if g["ganador"] == W) == 2 and len(juegos) <= 3, (W, Lo, juegos)
    return juegos, sin_usar


def main():
    escribir = "--escribir" in sys.argv
    campeones = {x["temporada"]: x for x in leer(RAIZ / "campeones.json")["temporadas"]}
    finales = {x["temporada"]: x for x in leer(RAIZ / "finales-historicas.json")["finales"]}
    llaves_6785 = {x["temporada"]: x for x in leer(RAIZ / "playoffs-historicos.json")["llaves"]}
    semis_viejas = {x["temporada"]: x for x in leer(RAIZ / "semifinales-historicas.json")["semifinales"]}
    llaves_v3734 = {x["temporada"]: x for x in leer(RAIZ / "llaves-de-8-historicas-v3.7.3.4.json")["llaves"]}
    pool = pool_marcadores()
    salida, informe = [], []
    cambios_de_lado, sorpresas, garantias = [], 0, []
    cuenta = {"reales": 0, "deAntes": 0, "inventados": 0, "penalesInventados": 0, "realesSinUsar": 0, "2-0": 0, "2-1": 0}
    for s in ANIOS:
        c = campeones[s]
        ll_vieja = llaves_6785.get(s)
        # La final (regla 4) y sus partidos
        if ll_vieja:
            cf = ll_vieja["rondas"][-1][0]
            fin = [cf["ganador"], cf["visitante"] if cf["ganador"] == cf["local"] else cf["local"]]
            final_previos = [{**p, "real": not cf["inventado"]} for p in cf["partidos"]]
            final_inventada = cf["inventado"]
        else:
            fi = finales[s]
            fin = [fi["campeon"], fi["subcampeon"]]
            juegos = fi.get("partidos") or [[fi["goles"][fi["local"]], fi["goles"][fi["visitante"]]]]
            final_previos = [{"local": fi["local"], "visitante": fi["visitante"], "goles": list(g), "real": not fi["inventado"]} for g in juegos]
            final_inventada = fi["inventado"]
        assert fin[0] == c["campeon"] and fin[1] in c.get("subcampeon", []), s
        tb, acc, orden = tabla_del_anio(s, c["campeon"])
        # Campeones de cada torneo del año (regla 2)
        if ll_vieja and s <= 1984 and ll_vieja["rondas"][-1][0]["inventado"]:
            # La final de los campeones del Metropolitano y del Nacional
            campeones_torneo = [x["ganador"] for x in ll_vieja["rondas"][1]]
        else:
            campeones_torneo = [c["campeon"]] + [x for x in tb.get("campeonesDeTorneo", []) if x in acc]
        campeones_torneo = list(dict.fromkeys(campeones_torneo))
        forzados = list(dict.fromkeys(fin + c.get("subcampeon", []) + campeones_torneo))
        assert all(x in acc for x in forzados), (s, forzados)
        ocho = forzados + [a for a in orden if a not in forzados][: 8 - len(forzados)]
        assert len(ocho) == 8, s
        ocho.sort(key=orden.index)
        arriba = [a for a in ocho if a in campeones_torneo]
        resto = [a for a in ocho if a not in campeones_torneo]
        arriba = sorted(arriba + resto[: max(0, 4 - len(arriba))], key=orden.index)
        por_semilla = arriba + [a for a in ocho if a not in arriba]
        semilla = {a: i + 1 for i, a in enumerate(por_semilla)}
        for a in campeones_torneo:
            if semilla[a] != ocho.index(a) + 1:
                garantias.append(f"{s} {a} {ocho.index(a) + 1}.º→{semilla[a]}")
        # Llave (regla 3)
        lado_std = {x: i // 2 for i, par in enumerate(CUARTOS) for x in par}
        f0, f1 = semilla[fin[0]], semilla[fin[1]]
        assert f0 + f1 != 9, f"{s}: los de la final, rivales en cuartos"
        if lado_std[f0] == lado_std[f1]:
            cuartos_lugares = CUARTOS_OTRO_LADO
            cambios_de_lado.append(s)
        else:
            cuartos_lugares = CUARTOS
        lugar = {k: por_semilla[k - 1] for k in range(1, 9)}
        reales = cruces_reales(s)
        # Resultados de antes (regla 6): {(ganador, perdedor): [partidos]}
        viejas = {}

        def de_antes(cr, origen):
            perd = cr["visitante"] if cr["ganador"] == cr["local"] else cr["local"]
            viejas.setdefault((cr["ganador"], perd), [{**p, "real": not cr["inventado"], **({"deAntes": origen} if cr["inventado"] else {})} for p in cr["partidos"]])

        for cr in semis_viejas.get(s, {}).get("cruces", []):
            de_antes(cr, "semifinales de 1986-2025 (v3.7.3.0-v3.7.3.3)")
        if ll_vieja:
            for ronda in ll_vieja["rondas"][:-1]:
                for cr in ronda:
                    de_antes(cr, "llave de 1967-1985 (v3.1-v3.7.3.4)")
        for ronda in llaves_v3734.get(s, {}).get("rondas", []):
            for cr in ronda:
                de_antes(cr, "llave de 8 de la v3.7.3.4")

        def pW(W, Lo):
            return min(0.85, max(0.15, 0.5 + VENTAJA_POR_LUGAR * (semilla[Lo] - semilla[W])))

        def cruce(a, b, ganador, azar, previos_final=None):
            perdedor = b if ganador == a else a
            mejor, peor = (a, b) if semilla[a] < semilla[b] else (b, a)
            nota = None
            if previos_final is not None:
                # La final: con su local verdadero si está en los partidos
                # del año (1967-2025); si no, la de finales-historicas.json
                previos = reales.get((ganador, perdedor)) if any(g.get("real") for g in previos_final) and (ganador, perdedor) in reales else previos_final
            elif (ganador, perdedor) in reales:
                previos = reales[(ganador, perdedor)]
            else:
                previos = viejas.get((ganador, perdedor), [])
            juegos, sin_usar = serie(ganador, perdedor, previos, pW(ganador, perdedor), mejor, peor, pool, azar)
            reales_usados = [g for g in juegos if g.get("real")]
            if reales_usados:
                nota = "Partidos reales: " + ", ".join(dict.fromkeys(f"{g.get('torneo', 'final')}{', ' + g['fase'] if g.get('fase') else ''}" for g in reales_usados))
            for g in juegos:
                cuenta["reales" if g.get("real") else "deAntes" if g.get("deAntes") else "inventados"] += 1
                cuenta["penalesInventados"] += 1 if g.get("penalesInventados") else 0
            cuenta["realesSinUsar"] += sum(1 for g in sin_usar if g.get("real"))
            gl = sum(1 for g in juegos if g["ganador"] == perdedor)
            cuenta[f"2-{gl}"] += 1
            return {
                "local": mejor,
                "visitante": peor,
                "ganador": ganador,
                "victorias": {ganador: 2, perdedor: gl},
                "juegos": juegos,
                "inventado": not reales_usados,
                **({"nota": nota} if nota else {}),
                **({"realesSinUsar": [g for g in sin_usar if g.get("real")]} if any(g.get("real") for g in sin_usar) else {}),
            }

        def real(g, p):
            return (g, p) in reales

        # Cuartos (reglas 4 y 5)
        pares = [(lugar[x], lugar[y]) for x, y in cuartos_lugares]
        finalista_del_lado = {}
        for i, (a, b) in enumerate(pares):
            for f in fin:
                if f in (a, b):
                    finalista_del_lado[i // 2] = f
        cuartos = []
        for i, (a, b) in enumerate(pares):
            if a in fin or b in fin:
                g = a if a in fin else b
            elif real(a, b) and not real(b, a):
                g = a
            elif real(b, a) and not real(a, b):
                g = b
            else:
                f = finalista_del_lado[i // 2]
                con = [x for x in (a, b) if real(f, x)]
                if len(con) == 1:
                    g = con[0]
                else:
                    mejor, peor = (a, b) if semilla[a] < semilla[b] else (b, a)
                    g = mejor if random.Random(f"cuartos-{s}-{a}-{b}").random() < pW(mejor, peor) else peor
                    sorpresas += 1 if g == peor else 0
            cuartos.append(cruce(a, b, g, f"serie|{s}|0|{i}"))
        semis = []
        for j in range(2):
            a, b = cuartos[2 * j]["ganador"], cuartos[2 * j + 1]["ganador"]
            assert (a in fin) != (b in fin), (s, a, b)
            semis.append(cruce(a, b, a if a in fin else b, f"serie|{s}|1|{j}"))
        final = cruce(fin[0], fin[1], fin[0], f"serie|{s}|2|0", final_previos)
        assert sorted(x["ganador"] for x in semis) == sorted(fin), s
        salida.append(
            {
                "temporada": s,
                "final": fin,
                "equipos": [
                    {
                        "abbrev": a,
                        "semilla": semilla[a],
                        "lugarEnLaTabla": orden.index(a) + 1,
                        "puntosEnElAnio": acc[a]["pts"],
                        **({"campeonDeTorneo": True} if a in campeones_torneo else {}),
                        **({"siempre": "final" if a in fin else "campeón de un torneo del año" if a in campeones_torneo else "subcampeón de la lista"} if a in forzados else {}),
                    }
                    for a in por_semilla
                ],
                **({"semifinalesCruzadas": True} if cuartos_lugares is CUARTOS_OTRO_LADO else {}),
                **({"finalInventada": True} if final_inventada else {}),
                "rondas": [cuartos, semis, [final]],
            }
        )

        def txt(cr):
            w = cr["ganador"]
            l = cr["visitante"] if w == cr["local"] else cr["local"]
            js = ", ".join(f"{g['local']} {g['goles'][0]}-{g['goles'][1]} {g['visitante']}" + (f" pen {g['penales']}" if g.get("penales") else " pen" if g.get("penalesInventados") else "") + (" (real)" if g.get("real") else "") for g in cr["juegos"])
            return f"{w}({semilla[w]}) {cr['victorias'][w]}-{cr['victorias'][l]} {l}({semilla[l]}) [{js}]"

        informe.append(
            f"{s}: " + " | ".join(f"{r}: " + "; ".join(txt(x) for x in ronda) for r, ronda in zip(("cuartos", "semis", "final"), salida[-1]["rondas"]))
            + (" [semifinales cruzadas]" if cuartos_lugares is CUARTOS_OTRO_LADO else "")
        )
    print("\n".join(informe))
    n = len(salida)
    print(f"Llaves de 8: {n} temporadas ({ANIOS[0]}-{ANIOS[-1]}), {7 * n} series ({cuenta['2-0']} 2-0, {cuenta['2-1']} 2-1); partidos: {cuenta['reales']} reales, {cuenta['deAntes']} de antes, {cuenta['inventados']} inventados ({cuenta['penalesInventados']} empates reales con penales que no se conocen); reales que no entran: {cuenta['realesSinUsar']}; sorpresas en cuartos sin finalistas: {sorpresas} de {2 * n}")
    print(f"Semifinales cruzadas (los de la final, del mismo lado): {', '.join(map(str, cambios_de_lado)) or 'ninguno'}")
    print(f"Campeones de torneo subidos a los 4 primeros: {', '.join(garantias) or 'ninguno'}")
    if escribir:
        nota = __doc__.strip().split("\n\n")[0] + " Las reglas, en tools/argentina/llaves-de-8.py."
        out = {"_nota": nota, "llaves": salida}
        (RAIZ / "llaves-de-8-historicas.json").write_text(json.dumps(out, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")
        print("Escrito: data/argentina/llaves-de-8-historicas.json")


main()
