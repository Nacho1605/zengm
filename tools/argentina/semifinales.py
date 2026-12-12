"""Semifinales de las temporadas 1986-2025 (desde el 12/12/2026).

El usuario, 12/12/2026: "A partir de 1986 hagamos semifinales, para evitar
los casos como Boca, Lanús y Rosario" (el mejor récord del año fuera de la
llave en 2007, 2008, 2009 y 2025), y "bien se dijo que en 2025 hay
play-offs, hasta te mandé capturas de pantalla con los cruces"; antes: "para
las temporadas con Copa de la Liga y/o una liga con formato play-offs (como
la de 2025) inspirarse en los resultados reales obtenidos y para las finales
reales (como la de 1991) anotarlos tal cual".

Uso:
    python3 tools/argentina/semifinales.py [--escribir]

Lee campeones.json, finales-historicas.json (la final de cada año, que no
cambia), las tablas (tablas-historicas/AÑO.json) y los partidos
(partidos-historicos/AÑO.json). Escribe semifinales-historicas.json, que lee
titulos.ts (y playoffs.ts para 1986-1989).

Cada año, cuatro clubes: los dos de la final (campeón y subcampeón) y dos
semifinalistas, que pierden. Reglas (de Claude):
1. El mejor de la tabla del año que no está en la final entra siempre (lo
   que pidió el usuario). Puntos del año = los que muestra el juego (ganados
   y empatados de todas las tablas del año, con los puntos de su época);
   empate: diferencia de gol y goles a favor.
2. Eliminaciones reales: los cruces de un torneo por el título de ese año
   (playoffs de 2025, Copas de la Liga 2020-2024, Copa de la Superliga 2019,
   finales del Apertura 2006 y 2008, Copa Campeonato 2013/14...; no las
   liguillas de copas, promociones ni desempates por el descenso) que ganó
   un finalista. Si el mejor del punto 1 fue eliminado de verdad por un
   finalista, juegan esa semifinal con el resultado real. El otro finalista
   juega contra el mejor (por la tabla) de los que eliminó de verdad; si no
   eliminó a ninguno, contra el siguiente de la tabla, con resultado
   inventado.
3. Si el mejor no fue eliminado por ningún finalista: juega contra un
   finalista sin eliminaciones reales (resultado inventado); si los dos
   tienen, contra el que eliminó al más flojo, y el otro juega su cruce
   real. Si ninguno tiene: los dos mejores de la tabla fuera de la final; el
   mejor de los cuatro por la tabla juega contra el más flojo que pueda (uno
   de cada lado de la final).
4. Resultado inventado: un partido, marcador sorteado (semilla fija
   "semi-AÑO-CLUB") entre los partidos de eliminación reales de 1986-2025
   que se definieron en los 90 minutos (hasta 4 goles del ganador y 3 de
   diferencia), ganado por el finalista.
5. Llave natural (desde el 12/12/2026, después de la v3.7.3.0; el usuario:
   "Hay años en los cuales los emparejamientos dan para que sean anotados de
   manera natural (#1 vs. #4; #2 vs. #3) pero no logran hacerlo (p. ej:
   2009)... Revisar todos los años y corregir"): con los mismos cuatro
   clubes, si se puede armar #1-#4 y #2-#3 (los de la final no son #1 y #4
   ni #2 y #3), se arma así con resultados inventados, aunque se pierda un
   cruce real; salvo que los dos cruces sean reales (2025, los playoffs del
   año: decisión del usuario). Cambian 2009, 2022 y 2023.
Las semillas que se ven en el juego las pone titulos.ts por la tabla del año.
"""

import json
import random
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2] / "data" / "argentina"
DESDE, HASTA = 1986, 2025
# Torneos de eliminación que no definen el título del año
NO_TITULO = re.compile(r"Liguilla|Octogonal|Clasificaci|Promoci|Libertadores|descenso", re.I)


def leer(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def puntos_victoria(s):
    return 3 if s >= 1996 or s == 1989 else 2


def tabla_del_anio(s):
    tb = leer(RAIZ / "tablas-historicas" / f"{s}.json")
    pv = puntos_victoria(s)
    acc = {}
    for tor in tb.get("torneos", [tb]):
        for r in tor["filas"]:
            if r.get("abbrev") is None:
                continue
            g = r["general"]
            a = acc.setdefault(r["abbrev"], [0, 0, 0])
            a[0] += pv * g["g"] + g["e"]
            a[1] += g["gf"] - g["gc"]
            a[2] += g["gf"]
    return acc


def partidos(s):
    d = leer(RAIZ / "partidos-historicos" / f"{s}.json")
    return d["partidos"] if isinstance(d, dict) else d


def cruces_reales(s):
    """Cruces de eliminación por el título: {(ganador, perdedor): [partidos]}."""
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
        if torneo.startswith("Final Apertura 2008"):
            # Triangular: cada partido es un cruce
            grupos = [[p] for p in ps]
        else:
            grupos = [ps]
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
    for s in range(DESDE, HASTA + 1):
        for x in partidos(s):
            if x.get("tipo") == "Liga" or x.get("estado") != "Jugado" or x.get("penales"):
                continue
            g0, g1 = x["goles"]
            if g0 is None or g0 == g1:
                continue
            # Solo marcadores comunes de una eliminación (como las finales
            # inventadas): hasta 4 goles del ganador y 3 de diferencia
            if max(g0, g1) <= 4 and abs(g0 - g1) <= 3:
                pool.append((max(g0, g1), min(g0, g1)))
    return sorted(pool)


def main():
    escribir = "--escribir" in sys.argv
    campeones = {x["temporada"]: x for x in leer(RAIZ / "campeones.json")["temporadas"]}
    finales = {x["temporada"]: x for x in leer(RAIZ / "finales-historicas.json")["finales"]}
    pool = pool_marcadores()
    salida = []
    informe = []
    natural = []
    for s in range(DESDE, HASTA + 1):
        c, fi = campeones[s], finales[s]
        fin = [fi["campeon"], fi["subcampeon"]]
        assert fi["campeon"] == c["campeon"] and fi["subcampeon"] in c.get("subcampeon", [])
        t = tabla_del_anio(s)
        orden = sorted(t, key=lambda a: (-t[a][0], -t[a][1], -t[a][2], a))
        fuera = [a for a in orden if a not in fin]
        reales = cruces_reales(s)
        victimas = {f: sorted([p for (g, p) in reales if g == f and p not in fin], key=orden.index) for f in fin}
        mejor = fuera[0]
        rival = {}
        dueno = [f for f in fin if mejor in victimas[f]]
        if dueno:
            f = dueno[0]
            rival[f] = mejor
            otro = fin[1] if f == fin[0] else fin[0]
            vs = [v for v in victimas[otro] if v != mejor]
            rival[otro] = vs[0] if vs else next(a for a in fuera if a != mejor)
        else:
            con = [f for f in fin if victimas[f]]
            if len(con) == 1:
                f = con[0]
                otro = fin[1] if f == fin[0] else fin[0]
                rival[otro] = mejor
                rival[f] = victimas[f][0]
            elif len(con) == 2:
                # El mejor, contra el que eliminó al más flojo
                f_flojo = max(fin, key=lambda f: orden.index(victimas[f][0]))
                otro = fin[1] if f_flojo == fin[0] else fin[0]
                rival[f_flojo] = mejor
                rival[otro] = victimas[otro][0]
            else:
                cuatro = sorted(fin + fuera[:2], key=orden.index)
                primero = cuatro[0]
                if primero in fin:
                    rival[primero] = [a for a in cuatro if a not in fin][-1]
                else:
                    f = [a for a in cuatro if a in fin][-1]
                    rival[f] = primero
                f2 = next(f for f in fin if f not in rival)
                rival[f2] = next(a for a in cuatro if a not in fin and a not in rival.values())
        assert len(set(rival.values())) == 2 and not set(rival.values()) & set(fin)
        # Regla 5 (desde el 12/12/2026, después de la v3.7.3.0): llave natural.
        # Con los mismos cuatro clubes, si los cruces no quedan #1-#4 y #2-#3
        # pero se podría (los de la final no son #1 y #4 ni #2 y #3), se arman
        # así, con resultado inventado; manda sobre un cruce real, salvo que
        # los dos sean reales (2025: los playoffs del año)
        cuatro = sorted(fin + list(rival.values()), key=orden.index)
        semilla = {a: i + 1 for i, a in enumerate(cuatro)}
        pares = sorted(tuple(sorted((semilla[f], semilla[p]))) for f, p in rival.items())
        posible = sorted(semilla[f] for f in fin) not in ([1, 4], [2, 3])
        todos_reales = all((f, p) in reales for f, p in rival.items())
        if pares != [(1, 4), (2, 3)] and posible and not todos_reales:
            rival = {f: cuatro[4 - semilla[f]] for f in fin}
            natural.append(s)
        cruces = []
        for f in fin:
            p = rival[f]
            ps = reales.get((f, p))
            if ps:
                cruces.append(
                    {
                        "local": ps[0]["local"],
                        "visitante": ps[0]["visitante"],
                        "ganador": f,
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
                )
            else:
                r = random.Random(f"semi-{s}-{f}")
                gg, gp = pool[r.randrange(len(pool))]
                local = f if orden.index(f) < orden.index(p) else p
                visit = p if local == f else f
                goles = [gg, gp] if local == f else [gp, gg]
                cruces.append(
                    {
                        "local": local,
                        "visitante": visit,
                        "ganador": f,
                        "partidos": [{"local": local, "visitante": visit, "goles": goles}],
                        "inventado": True,
                    }
                )
        # Primero la semifinal del mejor de la tabla
        cruces.sort(key=lambda cr: min(orden.index(cr["local"]), orden.index(cr["visitante"])))
        salida.append(
            {
                "temporada": s,
                "final": fin,
                "puntosEnElAnio": {a: t[a][0] for a in fin + [rival[f] for f in fin]},
                "mejorFueraDeLaFinal": mejor,
                "cruces": cruces,
            }
        )
        txt = "; ".join(
            f"{cr['ganador']}-{cr['local'] if cr['visitante'] == cr['ganador'] else cr['visitante']} "
            + ("real (" + ", ".join(f"{x['local']} {x['goles'][0]}-{x['goles'][1]} {x['visitante']}" + (f" pen {x['penales']}" if x.get("penales") else "") for x in cr["partidos"]) + ")" if not cr["inventado"] else "inventado " + "-".join(map(str, cr["partidos"][0]["goles"])))
            for cr in cruces
        )
        informe.append(f"{s}: final {fin[0]}-{fin[1]}; mejor fuera {mejor} ({t[mejor][0]}); {txt}")
    print("\n".join(informe))
    reales = sum(1 for x in salida for cr in x["cruces"] if not cr["inventado"])
    print(f"Semifinales: {len(salida)} temporadas, {2 * len(salida)} cruces ({reales} reales)")
    print(f"Llave natural en lugar del cruce real (regla 5): {', '.join(map(str, natural)) or 'ninguna'}")
    if escribir:
        nota = __doc__.strip().split("\n\n")[0] + " Las reglas, en tools/argentina/semifinales.py."
        out = {"_nota": nota, "semifinales": salida}
        (RAIZ / "semifinales-historicas.json").write_text(
            json.dumps(out, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8"
        )
        print("Escrito: data/argentina/semifinales-historicas.json")


main()
