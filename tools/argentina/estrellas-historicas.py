# Estrellas (All-Star) que el juego elegiría en cada temporada 1931-1989, con
# su cuenta (src/worker/core/allStar/create.ts): 2,5 × EWA + WS de la
# temporada (todos sus clubes), desempate por OVR; con una sola zona (antes de
# 2026), los 36 mejores (2 × allStarNum). El usuario, 08/12/2026: "analizar
# quiénes serían los All-Star en cada temporada cargada entre 1931 y 1989".
# El EWA, sin el retoque de puesto-oficial.ts (solo sirve para el puesto que
# muestra la ficha): PRE es el archivo del armado antes de ese paso
# (colleges.json del armado; armar-v2.sh hasta el paso colleges).
#
# Uso: python3 tools/argentina/estrellas-historicas.py PRE.json ARCHIVO.json SALIDA.json [INFORME.md]
import json, sys, collections
pre, fin, salida = sys.argv[1:4]
informe = sys.argv[4] if len(sys.argv) > 4 else None
lineas = []
_print = print
def print(*a):
    t = " ".join(str(x) for x in a)
    lineas.append(t)
    _print(t)
A = json.load(open(pre)); B = json.load(open(fin))
assert len(A["players"]) == len(B["players"])
abbr = {t["tid"]: t["abbrev"] for t in B["teams"]}
GRUPO = {"C": "Arqueros", "FC": "Centrales", "PF": "Centrales", "GF": "Laterales", "G": "Mediocampistas", "SG": "Mediocampistas", "PG": "Ofensivos", "SF": "Ofensivos", "F": "Delanteros"}
ORDEN = ["Arqueros", "Centrales", "Laterales", "Mediocampistas", "Ofensivos", "Delanteros"]
por = collections.defaultdict(list)
for pa, pb in zip(A["players"], B["players"]):
    assert (pa["firstName"], pa["lastName"], pa["born"]["year"]) == (pb["firstName"], pb["lastName"], pb["born"]["year"])
    nombre = f'{pb["firstName"]} {pb["lastName"]}'.strip()
    rs = {r["season"]: r for r in pb.get("ratings", [])}
    aw = collections.defaultdict(list)
    for a in pb.get("awards", []):
        # (el BDO se llama MVP en el juego desde el 12/12/2026)
        aw[a["season"]].append({"MVP": "BDO"}.get(a.get("shortName"), a.get("shortName")) or a.get("type"))
    temp = collections.defaultdict(lambda: {"ewa": 0, "ws": 0, "gp": 0, "gs": 0, "tids": []})
    for s in pa.get("stats", []):
        if s.get("playoffs") or s["season"] > 1989 or not s.get("gp"):
            continue
        t = temp[s["season"]]
        t["ewa"] += s["ewa"]; t["ws"] += s["ows"] + s["dws"]; t["gp"] += s["gp"]; t["gs"] += s["gs"]
        t["tids"].append(s["tid"])
    for season, t in temp.items():
        r = rs.get(season) or min(rs.values(), key=lambda x: abs(x["season"] - season))
        por[season].append({"nombre": nombre, "nac": pb["born"]["year"], "pos": r["pos"], "ovr": r["ovr"], "club": "/".join(dict.fromkeys(abbr.get(x, "?") for x in t["tids"])),
                            "score": 2.5 * t["ewa"] + t["ws"], "ewa": t["ewa"], "ws": t["ws"], "gp": t["gp"], "gs": t["gs"], "premios": aw.get(season, [])})
N = 36
res = {}
for s in sorted(por):
    xs = sorted(por[s], key=lambda x: (-x["score"], -x["ovr"]))
    res[s] = {"estrellas": xs[:N], "todos": xs}
json.dump({s: [{k: v for k, v in x.items()} for x in r["estrellas"]] for s, r in res.items()}, open(salida, "w"), ensure_ascii=False, indent=1)

# Resumen
def grupo(x): return GRUPO[x["pos"]]
eras = [("1931-1949", 1931, 1949), ("1950-1966", 1950, 1966), ("1967-1989", 1967, 1989)]
print("Temporadas:", len(res), min(res), max(res))
print("Reparto de las Estrellas por línea (y, entre paréntesis, la parte de los titulares de esa línea):")
for nombre, a, b in eras + [("Todo", 1931, 1989)]:
    c = collections.Counter(); tit = collections.Counter()
    for s, r in res.items():
        if a <= s <= b:
            c.update(grupo(x) for x in r["estrellas"])
            tit.update(grupo(x) for x in r["todos"] if x["gp"] >= 15 and x["gs"] / x["gp"] >= 0.7)
    tot = sum(c.values()); tt = sum(tit.values())
    print(" ", nombre, " · ".join(f"{g} {100*c[g]/tot:.0f} % ({100*tit[g]/tt:.0f} %)" for g in ORDEN))
# Premios a mano contra las Estrellas
for tipo in ["BDO", "TOTSA", "TOTSM", "TOTSD", "GoldenGlove", "CB", "FB", "MID", "WNG", "N10", "STR", "DPOY", "GoldenBoot", "PlaymakerAward", "PMK"]:
    si = no = 0
    for s, r in res.items():
        est = {(x["nombre"], x["nac"]) for x in r["estrellas"]}
        for x in r["todos"]:
            if tipo in x["premios"]:
                if (x["nombre"], x["nac"]) in est: si += 1
                else: no += 1
    if si + no: print(f"  {tipo}: {si} de {si+no} serían Estrellas")
# Más veces
veces = collections.Counter(); nom = {}
for s, r in res.items():
    for x in r["estrellas"]:
        veces[(x["nombre"], x["nac"])] += 1
print("Más veces:", "; ".join(f"{n} {v}" for (n, _), v in veces.most_common(25)))
# Por qué: puntaje medio por línea de los titulares
print("Puntaje medio de los titulares (15 PJ, 70 % de titular) por línea:")
for g in ORDEN:
    v = [x["score"] for s, r in res.items() for x in r["todos"] if grupo(x) == g and x["gp"] >= 15 and x["gs"] / x["gp"] >= 0.7]
    print(f"  {g}: {sum(v)/len(v):.1f} ({len(v)})")
corte = [r["estrellas"][-1]["score"] for r in res.values()]
print(f"Corte (el 36.º): de {min(corte):.1f} a {max(corte):.1f}, medio {sum(corte)/len(corte):.1f}")

if informe:
    md = ["# Estrellas (All-Star) 1931-1989 con la cuenta del juego (08/12/2026)", "",
          "El juego elige las Estrellas al 70 % de cada temporada por **2,5 × EWA + WS** de ese año, sin mirar el puesto",
          "(`src/worker/core/allStar/create.ts`). Antes de 2026 hay una sola zona, así que serían los **36 mejores** de la liga",
          "(18 por equipo). Acá, con la temporada entera y con el borrador v3.6.2.8 (rebotes, tapones, robos y minutos nuevos).",
          "El EWA va sin el retoque del puesto oficial (solo sirve para el puesto que muestra la ficha).",
          "Herramienta: `tools/argentina/estrellas-historicas.py`. No cambia el archivo.", "", "## Resumen", "", "```"] + lineas + ["```", "", "## Por temporada", "",
          "Entre paréntesis, el club; con BDO, el Balón de Oro del año."]
    for s_, r in res.items():
        md += ["", f"### {s_} (corte: {r['estrellas'][-1]['score']:.1f})", ""]
        for g in ORDEN:
            xs = [x for x in r["estrellas"] if grupo(x) == g]
            if xs:
                md.append(f"- **{g}** ({len(xs)}): " + " · ".join(f"{x['nombre']} ({x['club']}{', BDO' if 'BDO' in x['premios'] else ''})" for x in xs))
        bdo = [x for x in r["todos"] if "BDO" in x["premios"] and x not in r["estrellas"]]
        for x in bdo:
            md.append(f"- Afuera: el BDO, {x['nombre']} ({x['club']}), {r['todos'].index(x) + 1}.º")
    open(informe, "w").write("\n".join(md) + "\n")
