"""Llaves de 8 clubes en 1931-1966 y 1986-2025 (desde el 14/12/2026).

El usuario, 14/12/2026: "¿Podemos ampliar TODOS los playoffs de 1931 hasta
2025 a ocho equipos por postemporada?" y, después del análisis
(fase3/playoffs-8-equipos-2026-12-14.md): "Total libertad creativa y armado de
nueva versión". 1967-1984 ya eran de 8 (los dos lados de la llave, el
Metropolitano y el Nacional) y 1985 es la llave real de 16 de la ronda de
ganadores del Nacional (opción 1 del 13/12, del usuario): quedan como están.

Uso:
    python3 tools/argentina/llaves-de-8.py [--escribir]

Lee campeones.json, finales-historicas.json (la final de cada año, que no
cambia), semifinales-historicas.json (las semifinales de 1986-2025 hasta el
14/12: si la misma semifinal vuelve a darse, se conserva su resultado), las
tablas (tablas-historicas/AÑO.json) y los partidos
(partidos-historicos/AÑO.json). Escribe llaves-de-8-historicas.json, que lee
titulos.ts (y conversion/playoffs.ts para 1931-1966 y 1986-1989): los cuartos
y las semifinales de cada año; la final es la de finales-historicas.json.

Reglas (de Claude, con la libertad creativa del usuario):
1. Los 8: los dos de la final y los campeones de cada torneo del año
   ("campeonesDeTorneo" de la tabla) entran siempre; el resto, los mejores de
   la tabla del año. Orden de la tabla = el de las semillas del juego
   (titulos.ts): puntos que muestra el juego (ganados y empatados, con los
   puntos de su época), después el mejor récord del año (el de más puntos con
   los descuentos; con empate, el campeón), la diferencia de gol y los goles
   a favor.
2. Llave fija, como la arma el juego: cuartos 1-8, 4-5, 3-6 y 2-7; en
   semifinales, el ganador de 1-8 contra el de 4-5 (lado A: 1, 8, 4, 5) y el
   de 3-6 contra el de 2-7 (lado B). Si los dos de la final caen del mismo
   lado (1992, 1993, 2005, 2007, 2012, 2013, 2014, 2019 y 2021), el peor
   ubicado de los dos pasa al otro lado: cambia de lugar con su espejo (1 y
   2, 8 y 7, 4 y 3, 5 y 6). Así ninguna final real queda imposible.
3. Los de la final ganan sus cuartos y su semifinal.
4. Cruces reales (1986-2025, como semifinales.py: eliminaciones de un torneo
   por el título de ese año; no liguillas de copas, promociones ni
   desempates por el descenso): si dos clubes de un cruce de la llave se
   eliminaron de verdad ese año y el ganador real puede ganar ahí (no le
   gana a uno de la final), va el cruce real. En unos cuartos sin
   finalistas, si nada lo decide, pasa el que después tiene un cruce real
   en la semifinal contra el finalista de su lado (inspirado en lo real).
5. Semifinales que ya estaban (semifinales-historicas.json): si se repite el
   cruce, su resultado (real o inventado) queda igual.
6. Lo demás, inventado: un partido, marcador sorteado (semilla fija) entre
   los partidos de eliminación reales de 1986-2025 que se definieron en los
   90 minutos (hasta 4 goles del ganador y 3 de diferencia; los mismos que
   semifinales.py). En unos cuartos sin finalistas, el ganador también se
   sortea: el mejor ubicado pasa con 50 % + 3,5 % por cada lugar de
   diferencia (4-5: 53,5 %; 3-6: 60,5 %), así hay sorpresas.
7. 2025, los playoffs reales del año (como en semifinales.py, donde 2025
   conservó sus dos cruces reales; el usuario: "bien se dijo que en 2025 hay
   play-offs, hasta te mandé capturas de pantalla con los cruces"): con los
   mismos 8, la llave que junta más cruces reales (después, la que conserva
   las semifinales reales de antes y la más cercana a la llave fija), en
   lugar de la llave fija.
Local: el mejor ubicado (como en el juego); en los cruces reales, el real.
"""

import json
import random
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2] / "data" / "argentina"
ANIOS = list(range(1931, 1967)) + list(range(1986, 2026))
REALES_DESDE = 1986
# Torneos de eliminación que no definen el título del año (semifinales.py)
NO_TITULO = re.compile(r"Liguilla|Octogonal|Clasificaci|Promoci|Libertadores|descenso", re.I)
# Lugares de la llave (las semillas del juego, en su orden): cuartos
CUARTOS = [(1, 8), (4, 5), (3, 6), (2, 7)]
ESPEJO = {1: 2, 2: 1, 8: 7, 7: 8, 4: 3, 3: 4, 5: 6, 6: 5}
LADO_A = {1, 8, 4, 5}
VENTAJA_POR_LUGAR = 0.035
# Regla 7: años con la llave de más cruces reales
MAS_REALES = {2025}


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
    """Cruces de eliminación por el título: {(ganador, perdedor): [partidos]} (semifinales.py)."""
    por_par = {}
    for x in partidos(s):
        if x.get("tipo") == "Liga" or x.get("estado") != "Jugado" or NO_TITULO.search(x.get("torneo", "")):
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
            res.setdefault((ganador, perdedor), []).extend(grupo)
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


def llave_mas_real(ocho, semilla, fin, reales, viejas):
    """Regla 7: el lugar de cada club en la llave con más cruces reales."""
    from itertools import permutations

    def real(g, p):
        return (g, p) in reales

    mejor, vistas = None, set()
    for perm in permutations(ocho):
        lugar = dict(zip(range(1, 9), perm))
        pares = [tuple(sorted((lugar[x], lugar[y]))) for x, y in CUARTOS]
        clave_llave = frozenset([frozenset([pares[0], pares[1]]), frozenset([pares[2], pares[3]])])
        if clave_llave in vistas:
            continue
        vistas.add(clave_llave)
        lado = {a: i // 2 for i, par in enumerate(pares) for a in par}
        if lado[fin[0]] == lado[fin[1]]:
            continue
        n_reales, viejas_reales = 0, 0
        for j in range(2):
            q = [pares[2 * j], pares[2 * j + 1]]
            f = fin[0] if lado[fin[0]] == j else fin[1]
            con_f = next(x for x in q if f in x)
            otro = next(x for x in q if f not in x)
            rival_f = con_f[0] if con_f[1] == f else con_f[1]
            if real(f, rival_f):
                n_reales += 1
                viejas_reales += (f, rival_f) in viejas
            a, b = otro
            if real(a, b) or real(b, a):
                n_reales += 1
                g = [x for x in (a, b) if real(x, b if x == a else a)]
                ganadores = g
            else:
                ganadores = [a, b]
            if any(real(f, w) for w in ganadores):
                n_reales += 1
                viejas_reales += any((f, w) in viejas for w in ganadores if real(f, w))
        distancia = sum(abs(k - semilla[lugar[k]]) for k in lugar)
        clave = (-n_reales, -viejas_reales, distancia)
        if mejor is None or clave < mejor[0]:
            mejor = (clave, lugar)
    return mejor[1]


def main():
    escribir = "--escribir" in sys.argv
    campeones = {x["temporada"]: x for x in leer(RAIZ / "campeones.json")["temporadas"]}
    finales = {x["temporada"]: x for x in leer(RAIZ / "finales-historicas.json")["finales"]}
    semis_viejas = {x["temporada"]: x for x in leer(RAIZ / "semifinales-historicas.json")["semifinales"]}
    pool = pool_marcadores()
    salida, informe = [], []
    cambios_de_lado, sorpresas, reales_usados, semis_conservadas = [], 0, 0, 0
    for s in ANIOS:
        c, fi = campeones[s], finales[s]
        fin = [fi["campeon"], fi["subcampeon"]]
        assert fi["campeon"] == c["campeon"] and fi["subcampeon"] in c.get("subcampeon", [])
        tb, acc, orden = tabla_del_anio(s, c["campeon"])
        forzados = list(dict.fromkeys(fin + [x for x in tb.get("campeonesDeTorneo", []) if x in acc]))
        assert all(x in acc for x in forzados), (s, forzados)
        ocho = forzados + [a for a in orden if a not in forzados][: 8 - len(forzados)]
        assert len(ocho) == 8, s
        ocho.sort(key=orden.index)
        semilla = {a: i + 1 for i, a in enumerate(ocho)}
        # Lugar de cada semilla en la llave (regla 2: cambio de lado)
        lugar = {k: ocho[k - 1] for k in range(1, 9)}
        cambio = None
        reales = cruces_reales(s) if s >= REALES_DESDE else {}
        viejas = {}
        for cr in semis_viejas.get(s, {}).get("cruces", []):
            perd = cr["visitante"] if cr["ganador"] == cr["local"] else cr["local"]
            viejas[(cr["ganador"], perd)] = cr
        if s in MAS_REALES:
            lugar = llave_mas_real(ocho, semilla, fin, reales, viejas)
        elif (semilla[fin[0]] in LADO_A) == (semilla[fin[1]] in LADO_A):
            peor = max(fin, key=lambda a: semilla[a])
            k = semilla[peor]
            otro = lugar[ESPEJO[k]]
            lugar[k], lugar[ESPEJO[k]] = otro, peor
            cambio = {"club": peor, "semilla": k, "lugar": ESPEJO[k], "conQuien": otro}
            cambios_de_lado.append(s)

        def real(g, p):
            return reales.get((g, p))

        def cruce(a, b, ganador, semilla_azar, etapa):
            nonlocal reales_usados, semis_conservadas
            perdedor = b if ganador == a else a
            if etapa == "semi" and (ganador, perdedor) in viejas:
                semis_conservadas += 1
                v = dict(viejas[(ganador, perdedor)])
                v["conservada"] = True
                if not v["inventado"]:
                    reales_usados += 1
                return v
            ps = real(ganador, perdedor)
            if ps:
                reales_usados += 1
                return {
                    "local": ps[0]["local"],
                    "visitante": ps[0]["visitante"],
                    "ganador": ganador,
                    "partidos": [
                        {
                            "local": x["local"],
                            "visitante": x["visitante"],
                            "goles": x["goles"],
                            **({"penales": x["penales"]} if x.get("penales") else {}),
                            "torneo": x["torneo"],
                            "fase": x.get("fase"),
                            "dia": x.get("dia"),
                        }
                        for x in ps
                    ],
                    "inventado": False,
                    "nota": f"Cruce real: {ps[0]['torneo']}, {', '.join(dict.fromkeys(str(x.get('fase')) for x in ps))}",
                }
            r = random.Random(semilla_azar)
            gg, gp = pool[r.randrange(len(pool))]
            local = a if semilla[a] < semilla[b] else b
            visit = b if local == a else a
            goles = [gg, gp] if local == ganador else [gp, gg]
            return {"local": local, "visitante": visit, "ganador": ganador, "partidos": [{"local": local, "visitante": visit, "goles": goles}], "inventado": True}

        # Cuartos
        pares = [(lugar[x], lugar[y]) for x, y in CUARTOS]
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
                # Regla 4: el que después tiene su semifinal real
                f = finalista_del_lado[i // 2]
                con = [x for x in (a, b) if real(f, x) or (f, x) in viejas]
                if len(con) == 1:
                    g = con[0]
                else:
                    mejor, peor = (a, b) if semilla[a] < semilla[b] else (b, a)
                    p = 0.5 + VENTAJA_POR_LUGAR * (semilla[peor] - semilla[mejor])
                    g = mejor if random.Random(f"cuartos-{s}-{a}-{b}").random() < p else peor
                    if g == peor:
                        sorpresas += 1
            cuartos.append(cruce(a, b, g, f"cuartos-{s}-{a}-{b}-marcador", "cuartos"))
        # Semifinales
        semis = []
        for j in range(2):
            a, b = cuartos[2 * j]["ganador"], cuartos[2 * j + 1]["ganador"]
            g = a if a in fin else b
            assert g in fin and (a in fin) != (b in fin), (s, a, b)
            semis.append(cruce(a, b, g, f"semi-{s}-{g}", "semi"))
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
                        **({"siempre": "final" if a in fin else "campeón de un torneo del año"} if a in forzados else {}),
                    }
                    for a in ocho
                ],
                **({"cambioDeLado": cambio} if cambio else {}),
                **({"llaveDeMasReales": True} if s in MAS_REALES else {}),
                "rondas": [cuartos, semis],
            }
        )

        def txt(cr):
            # Local y visitante con su semilla, el marcador y el que pasa
            l, v = cr["local"], cr["visitante"]
            if cr["inventado"]:
                m = "-".join(map(str, cr["partidos"][0]["goles"]))
            else:
                m = "real " + ", ".join(f"{x['goles'][0]}-{x['goles'][1]}" + (f" pen {x['penales']}" if x.get("penales") else "") for x in cr["partidos"])
            return f"{l}({semilla[l]}) {m} {v}({semilla[v]}) → {cr['ganador']}"

        afuera = [a for a in forzados if orden.index(a) >= 8]
        informe.append(
            f"{s}: final {fin[0]}({semilla[fin[0]]})-{fin[1]}({semilla[fin[1]]})"
            + (f" [cambio de lado: {cambio['club']} {cambio['semilla']}→{cambio['lugar']}]" if cambio else "")
            + (" [llave de más cruces reales]" if s in MAS_REALES else "")
            + (f" [siempre, fuera de los 8 de la tabla: {', '.join(f'{a} ({orden.index(a) + 1}.º)' for a in afuera)}]" if afuera else "")
            + "; cuartos: " + "; ".join(txt(x) for x in cuartos)
            + "; semis: " + "; ".join(txt(x) for x in semis)
        )
    print("\n".join(informe))
    n = len(salida)
    print(f"Llaves de 8: {n} temporadas, {6 * n} cruces nuevos antes de la final ({reales_usados} reales); semifinales de antes que se repiten: {semis_conservadas}; sorpresas en cuartos sin finalistas: {sorpresas} de {2 * n}")
    print(f"Cambio de lado (los de la final, del mismo lado): {', '.join(map(str, cambios_de_lado)) or 'ninguno'}")
    if escribir:
        nota = __doc__.strip().split("\n\n")[0] + " Las reglas, en tools/argentina/llaves-de-8.py."
        out = {"_nota": nota, "llaves": salida}
        (RAIZ / "llaves-de-8-historicas.json").write_text(json.dumps(out, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")
        print("Escrito: data/argentina/llaves-de-8-historicas.json")


main()
