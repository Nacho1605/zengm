# Premios de puesto de 1990-1997 con el puesto de cada temporada (19/12/2026;
# el usuario: "¿podrías darme los nuevos ganadores de los premios 1990-1997 en
# los cuales sus posiciones estaban mal anotadas, como el FB 1993 de Trotta?
# Asimismo, analiza si los cambios de posición afectan también a otros
# premios de forma indirecta, por ejemplo, otorgarle el CB 1993 a Trotta luego
# del cambio de posición porque se lo merece más que Barrios").
#
# Con los números de la propuesta (premios-1990-1997.py: el puntaje del año,
# con el OVR, el promedio de El Gráfico, campeón y rankings) y el puesto de cada
# temporada de las tandas (el de los datos, sin el retoque que hace el armado
# cuando un premio de puesto no coincide):
# 1. directos: el ganador de un premio de puesto (STR, WNG, N10, MID, FB, CB)
#    que ese año jugó en otro puesto → el mejor de ese puesto (si es otro
#    premiado, se dice);
# 2. indirectos: ese jugador en el premio de su puesto real, si su puntaje
#    pasa al ganador de ese premio;
# 3. las reglas que tocan: el DPOY es el mejor de su puesto (central → CB,
#    lateral → FB, pivote → MID), y los equipos ideales, por la línea.
# No toca el archivo. Uso:
#
#   python3 -I tools/argentina/premios-puestos-1990-1997.py ARCHIVO.json SALIDA.md
import json
import runpy
import sys
from pathlib import Path

ARCHIVO, SALIDA = sys.argv[1], sys.argv[2]
D = Path(__file__).resolve().parents[2] / "data/argentina"
sys.argv = [sys.argv[0], ARCHIVO, "/dev/null"]
g = runpy.run_path(str(Path(__file__).resolve().parent / "premios-1990-1997.py"))
filas, MIN_PJ, ficha = g["filas"], g["MIN_PJ"], g["ficha"]
sin = g["anuario_eg"].sin_acento

PUESTO = {"STR": ("F",), "WNG": ("SF",), "N10": ("PG",), "MID": ("G", "SG"), "FB": ("GF",), "CB": ("FC", "PF")}
DE_PUESTO = {p: k for k, ps in PUESTO.items() for p in ps}
NOMBRE = {"STR": "STR (centrodelantero)", "WNG": "WNG (puntero)", "N10": "N10 (enganche)", "MID": "MID (pivote o volante)", "FB": "FB (lateral)", "CB": "CB (central)"}
AMANO = json.load(open(D / "premios/a-mano.json"))["temporadas"]


def fila_de(s, g_):
    xs = [r for r in filas.values() if r["s"] == s and sin(r["nombre"]) == sin(g_["nombre"])]
    if len(xs) > 1 and g_.get("club"):
        xs = [r for r in xs if g_["club"] in r["clubes"]] or xs
    return xs[0] if len(xs) == 1 else None


def ganadores(s, premio):
    for x in AMANO.get(str(s), []):
        if x["premio"] == premio:
            return x["ganadores"]
    return []


def lugar(r, cands):
    orden = sorted(cands, key=lambda x: (-x["puntaje"], -x["ovr"], x["nombre"]))
    return next((f"{i + 1}.º" for i, x in enumerate(orden) if x["clave"] == r["clave"]), "fuera de su puesto o con menos de 15 PJ")


L = ["# Premios de puesto 1990-1997 con el puesto de cada temporada (19/12/2026)", "",
     "Pedido del usuario: \"¿podrías darme los nuevos ganadores de los premios 1990-1997 en los cuales sus posiciones estaban mal anotadas, como el FB 1993 de Trotta? "
     "Asimismo, analiza si los cambios de posición afectan también a otros premios de forma indirecta\". Lo arma `tools/argentina/premios-puestos-1990-1997.py` "
     f"con los números de la propuesta (`premios-1990-1997.py`: puntaje del año = OVR + promedio de El Gráfico + campeón + rankings) y el puesto de cada temporada "
     "de las tandas (sin el retoque del armado por el premio). Entran los de 15 partidos o más. No toca el archivo.", ""]
cambios = []
for s in range(1990, 1998):
    E = [r for r in filas.values() if r["s"] == s and r["pj"] >= MIN_PJ and "puntaje" in r]
    bloque = []
    for premio, ps in PUESTO.items():
        for g_ in ganadores(s, premio):
            r = fila_de(s, g_)
            if r is None:
                bloque.append(f"- **{premio}**: {g_['nombre']} ({g_.get('club')}): no lo encuentro en las tandas")
                continue
            if r["pos"] in ps:
                continue
            cands = [x for x in E if x["pos"] in ps]
            bloque.append(f"- **{NOMBRE[premio]}**: {g_['nombre']} ({g_.get('club')}) jugó de **{r['pos']}** ese año ({r['pj']} PJ, puntaje {r['puntaje']:.1f}).")
            if not cands:
                # Nadie de ese puesto con 15 partidos (los punteros, casi
                # todos centrodelanteros desde las formaciones de 1991-92)
                pocos = sorted((x for x in filas.values() if x["s"] == s and x["pos"] in ps and "puntaje" in x), key=lambda x: (-x["puntaje"], -x["ovr"]))
                bloque.append(f"  - Nadie jugó de {'/'.join(ps)} con {MIN_PJ} partidos o más: el premio quedaría **sin ganador**" + (". Con menos partidos: " + "; ".join(f"{x['nombre']} ({x['club']}, {x['pj']} PJ, {x['puntaje']:.1f})" for x in pocos[:3]) + "." if pocos else "."))
                cambios.append((s, premio, g_["nombre"], "sin ganador"))
            else:
                nuevo = max(cands, key=lambda x: (x["puntaje"], x["ovr"]))
                otros = sorted(cands, key=lambda x: (-x["puntaje"], -x["ovr"]))[1:3]
                bloque.append(f"  - Nuevo ganador: **{nuevo['nombre']}** ({nuevo['club']}, {nuevo['pos']}, puntaje {nuevo['puntaje']:.1f})" + (". Detrás: " + "; ".join(f"{x['nombre']} ({x['club']}, {x['puntaje']:.1f})" for x in otros) if otros else "") + ".")
                cambios.append((s, premio, g_["nombre"], nuevo["nombre"]))
            # Indirecto: el premio de su puesto real
            real = DE_PUESTO.get(r["pos"])
            if real:
                cands_r = [x for x in E if x["pos"] in PUESTO[real]]
                gs = ganadores(s, real)
                rg = [fila_de(s, x) for x in gs]
                rg = [x for x in rg if x]
                if rg and r["clave"] in [x["clave"] for x in rg]:
                    bloque.append(f"  - En su puesto ({real}) ya es el ganador.")
                elif rg:
                    w = rg[0]
                    mejor = max(cands_r, key=lambda x: (x["puntaje"], x["ovr"]))
                    if r["puntaje"] > w["puntaje"]:
                        bloque.append(f"  - **Indirecto, {NOMBRE[real]}**: con su puesto real queda {lugar(r, cands_r)} ({r['puntaje']:.1f}), por encima del ganador, {w['nombre']} ({w['club']}, {w['puntaje']:.1f}, {lugar(w, cands_r)}): **pasaría a {mejor['nombre']}**" + ("." if mejor["clave"] == r["clave"] else f" ({mejor['club']}, {mejor['puntaje']:.1f}), el mejor del puesto."))
                        cambios.append((s, real, w["nombre"], mejor["nombre"]))
                    else:
                        bloque.append(f"  - Indirecto, {real}: con su puesto real queda {lugar(r, cands_r)} ({r['puntaje']:.1f}); el ganador, {w['nombre']} ({w['club']}, {w['puntaje']:.1f}), sigue.")
                else:
                    bloque.append(f"  - {real} {s}: sin ganador en tu lista.")
    # Reglas: DPOY y equipos ideales
    for g_ in ganadores(s, "DPOY"):
        r = fila_de(s, g_)
        if r and r["pos"] != "C":
            real = DE_PUESTO.get(r["pos"])
            w = [x for x in (fila_de(s, y) for y in ganadores(s, real)) if x]
            if w and w[0]["clave"] != r["clave"]:
                bloque.append(f"- Regla del DPOY: {g_['nombre']} ({r['pos']}) no es el {real} de {s} ({w[0]['nombre']}).")
    for tots, linea in (("TOTS-D", "DEF"), ("TOTS-M", "MED"), ("TOTS-A", "ATA")):
        for g_ in ganadores(s, tots):
            r = fila_de(s, g_)
            if r and r["linea"] != linea and not (tots == "TOTS-M" and r["pos"] == "G"):
                bloque.append(f"- {tots}: {g_['nombre']} jugó de {r['pos']} ({r['linea']}) ese año.")
    if bloque:
        L += [f"## {s}", ""] + bloque + [""]
# 4. Los premios de puesto que el usuario eligió con la propuesta vieja (antes
# de los puestos con las formaciones de 1991-92, commit 98f025e6: casi todos
# los delanteros eran punteros): el ganador sigue en su puesto, pero ahora hay
# alguien que cambió de puesto con más puntaje
import subprocess
POS_ANTES = {}
for n in range(1, 7):
    t = json.loads(subprocess.run(["git", "show", f"98f025e6:data/argentina/historicos/tanda-{n}.json"], capture_output=True, check=True, cwd=D.parents[1]).stdout)
    for e in t["jugadores"]:
        for x in e["temporadas"]:
            if x.get("posEG"):
                POS_ANTES[(f"{e['anuario']} ({e['nacimiento']})", x["temporada"])] = x["posEG"]
hechos = {(s_, p_) for s_, p_, _, _ in cambios}
pool = []
for s in range(1990, 1997):  # (1997: la lista del usuario ya salió de la propuesta nueva)
    E = [r for r in filas.values() if r["s"] == s and r["pj"] >= MIN_PJ and "puntaje" in r]
    for premio, ps in PUESTO.items():
        if (s, premio) in hechos:
            continue
        for g_ in ganadores(s, premio):
            w = fila_de(s, g_)
            if w is None or w["pos"] not in ps:
                continue
            cands = sorted((x for x in E if x["pos"] in ps), key=lambda x: (-x["puntaje"], -x["ovr"]))
            arriba = [x for x in cands if x["puntaje"] > w["puntaje"] and POS_ANTES.get((x["clave"], s), x["pos"]) not in ps]
            if not arriba:
                continue
            mejor = cands[0]
            pool.append(f"- **{s} {NOMBRE[premio]}**: ganó {w['nombre']} ({w['club']}, puntaje {w['puntaje']:.1f}, {lugar(w, cands)} del puesto). Ahora lo superan, por el cambio de puesto: "
                        + "; ".join(f"{x['nombre']} ({x['club']}, {x['puntaje']:.1f}, antes {POS_ANTES.get((x['clave'], s), 'sin cargar')})" for x in arriba[:4])
                        + (f" y {len(arriba) - 4} más" if len(arriba) > 4 else "") + f". El mejor del puesto: **{mejor['nombre']}** ({mejor['club']}, {mejor['puntaje']:.1f}).")
            cambios.append((s, premio, g_["nombre"], mejor["nombre"]))
if pool:
    L += ["## Premios con candidatos nuevos por el cambio de puesto", "",
          "Tu lista de 1990-1996 salió de la propuesta de antes de los puestos con las formaciones (casi todos los delanteros eran punteros). "
          "Acá, los premios de puesto cuyo ganador jugó en ese puesto pero ahora queda detrás de alguien que cambió de puesto ('antes': su puesto en la propuesta vieja).", ""] + pool + [""]
L += ["## Resumen: cambios propuestos", ""]
cambios = list(dict.fromkeys(cambios))  # (el directo y el indirecto pueden dar el mismo)
L += [f"- {s} {p}: {a} → {b}" for s, p, a, b in cambios] or ["- Ninguno."]
Path(SALIDA).write_text("\n".join(L) + "\n", encoding="utf8")
print(f"{SALIDA}: {len(cambios)} cambios propuestos")
for c in cambios:
    print(" ", *c)
