# Salón de la Fama propio (desde la v3.5.17; reglas nuevas desde la v3.6.10).
# El usuario, 07/12/2026: "Borrar el Hall of Fame de todos los jugadores que
# lo tienen en el archivo en este momento (armar una lista en el repositorio
# con sus nombres para no olvidarlos). Acto seguido, armar tu propio Hall of
# Fame con los jugadores que tenemos cargados en el archivo hasta el momento.
# Te doy libertad creativa." El 11/12 (v3.6.10): "descongeles el Salón de la
# Fama solo por este mensaje. No hay reglas estrictas para el HOF – te doy
# total libertad creativa."
#
#   python3 tools/argentina/salon-de-la-fama.py ARCHIVO.json [--escribir]
#
# Elige a los miembros entre los retirados del archivo y, con --escribir, los
# guarda en data/argentina/salon-de-la-fama/miembros.json (lo aplica
# salon-de-la-fama.ts al armar; el usuario puede sumar o sacar a mano) y el
# cuadro de data/argentina/salon-de-la-fama/miembros.md. Sin --escribir,
# compara con la lista guardada (control de cada versión: tiene que salir
# igual).
#
# Reglas desde la v3.6.10 (detalle en salon-de-la-fama/LEEME.md, con las de
# antes en la historia):
# - Puntaje de carrera = 3 por cada Estrella (All-Star: los 36 mejores de cada
#   año, por línea) + los premios (BDO 10; DPOY 6; los de puesto y el Golden
#   Glove 5; FMVP, Golden Boot y Playmaker 3; equipos ideales 2; ROY 1; MIP,
#   SUB y All-Rookie 0,5) + 1 por título + 4 por cada lista mundial (los 23
#   mejores del mundo de ese año) y 2 más por cada podio + 1,5 por cada punto
#   de nivel (promedio de sus 5 mejores OVR) por encima de 60.
# - 115 lugares (131 desde el 19/12/2026, con 1990-1997; 133 desde el 26/12/2026, con 1998; 136 desde el 02/01/2027, con 1999 y 2000): el 75 % se reparte entre las 7 líneas según lo que jugó cada
#   una en toda la historia (titularidades), así ninguna queda afuera; el
#   resto, a los mejores puntajes de cualquier línea.
# - Además, los que estuvieron en dos listas mundiales o en un podio: lo que
#   el mundo vio de ellos alcanza.
# - Inducción: cinco años después del retiro (como en los salones de verdad),
#   a lo sumo la última temporada jugada (2025), o la del retiro si es
#   después.
# Hasta la v3.6.9, las cuatro puertas (carrera con los pesos del GOAT de la
# v3.5.14, jerarquía positiva, leyendas de la base con 62 o más y después de
# 1989); la herramienta de entonces: git show ed6636e3:tools/argentina/salon-de-la-fama.py
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ARCHIVO = sys.argv[1]
ESCRIBIR = "--escribir" in sys.argv
RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
SALIDA = DATOS / "salon-de-la-fama/miembros.json"
CUADRO = DATOS / "salon-de-la-fama/miembros.md"

# (desde el 19/12/2026, con 1990-1997: 131, la misma proporción por temporada
# que los 115 de 1931-1989, 67 temporadas en lugar de 59; el usuario:
# "descongela el HOF y actualizalo")
# (desde el 26/12/2026, con 1998: 133, la misma proporción, 68 temporadas: 115 × 68 / 59
# = 132,5; el usuario: "descongela el Salón de la Fama. Harás el recálculo, ahora que
# actualizamos All-Leagues y All-Stars")
# (desde el 02/01/2027, con 1999 y 2000: 136, la misma proporción, 70 temporadas: 115 × 70 / 59
# = 136,4; el usuario: "actualizá el Salón de la Fama")
LUGARES = 136
PISO = 0.75
ESPERA = 5
ESTRELLA = 3
TITULO = 1
LISTA = 4
PODIO = 2
NIVEL = 1.5
NIVEL_DESDE = 60

# Pesos de los premios (por el nombre corto del archivo)
PESOS = {
    "BDO": 10,
    "MVP": 10,  # el BDO, con su nombre corto del juego desde el 12/12/2026
    "DPOY": 6,
    "CB": 5,
    "FB": 5,
    "MID": 5,
    "WNG": 5,
    "N10": 5,
    "STR": 5,
    "GoldenGlove": 5,
    "FMVP": 3,
    "GoldenBoot": 3,
    "PlaymakerAward": 3,
    "PMK": 3,
    "TOTSA": 2,
    "TOTSM": 2,
    "TOTSD": 2,
    "ROY": 1,
    "MIP": 0.5,
    "SUB": 0.5,
    "AllRookie": 0.5,
    "TOTSR": 0.5,
}
# Como se escriben en las listas del usuario
VISTA = {"GoldenGlove": "Golden Glove", "GoldenBoot": "Golden Boot", "PlaymakerAward": "Playmaker", "PMK": "PMK", "TOTSA": "TOTS-A", "TOTSM": "TOTS-M", "TOTSD": "TOTS-D", "AllRookie": "All-Rookie", "TOTSR": "TOTS-R"}
LINEA = {"C": "ARQ", "FC": "CEN", "PF": "CEN", "GF": "LAT", "G": "MED", "SG": "MED", "PG": "MED-OF", "SF": "EXT", "F": "DEL"}
LINEAS = ["ARQ", "CEN", "LAT", "MED", "MED-OF", "EXT", "DEL"]

d = json.load(open(ARCHIVO))
temporada = d["gameAttributes"]["season"]
if isinstance(temporada, list):
    temporada = temporada[-1]["value"]
ULTIMA = temporada - 1

ret = []
for p in d["players"]:
    if p["tid"] != -3:
        continue
    nombre = f'{p["firstName"]} {p["lastName"]}'.strip()
    ovrs = sorted((r["ovr"] for r in p["ratings"] if r.get("season") is not None), reverse=True)
    filas = [s for s in p["stats"] if s["tid"] >= 0 and not s.get("playoffs")]
    temporadas = sorted({s["season"] for s in filas})
    # (sin los lugares 2 a 5 de las votaciones, desde el 12/12/2026: premios-lugares.ts)
    premios = Counter(a["shortName"] for a in p.get("awards", []) if a.get("shortName") in PESOS
                      and (a.get("numTeams") is not None or (a.get("rank") or 1) == 1))
    tipos = Counter(a.get("type") for a in p.get("awards", []) if a.get("type"))
    ret.append(
        {
            "pid": p["pid"],
            "nombre": nombre,
            "nacimiento": p["born"]["year"],
            "pos": p["pos"],
            "linea": LINEA[p["pos"]],
            "nivel": sum(ovrs[:5]) / len(ovrs[:5]) if ovrs else 0,
            "gs": sum(s.get("gs", 0) for s in filas),
            "desde": temporadas[0] if temporadas else None,
            "hasta": temporadas[-1] if temporadas else None,
            "retiro": p.get("retiredYear"),
            "estrellas": tipos.get("All-Star", 0),
            "titulos": tipos.get("Won Championship", 0),
            "premios": dict(premios),
            "listas": [],
        }
    )

# Listas mundiales: las del análisis del OVR (historicos/analisis-ovr.json,
# por la clave del anuario), llevadas a cada retirado por su nombre y sus
# temporadas (no por el nacimiento: el usuario corrigió el de varios en el
# juego); el que no se puede ubicar sin dudas frena
analisis = json.load(open(DATOS / "historicos/analisis-ovr.json"))["jugadores"]
por_nombre = defaultdict(list)
for o in ret:
    por_nombre[o["nombre"]].append(o)
ubicadas = 0
for f in sorted((DATOS / "historicos").glob("tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        hom = e.get("homonimo") or 1
        clave = f"{e['anuario']}#{hom}" if hom > 1 else e["anuario"]
        listas = analisis.get(clave, {}).get("listas")
        if not listas:
            continue
        n = " ".join(x for x in (e["nombre"], e["apellido"]) if x)
        ss = [t["temporada"] for t in e["temporadas"]]
        c = por_nombre.get(n, [])
        if len(c) > 1:
            c = [o for o in c if o["desde"] is not None and o["desde"] <= max(ss) and o["hasta"] >= min(ss)] or c
        if len(c) > 1:
            c = [o for o in c if abs(o["desde"] - min(ss)) <= 1] or c
        if len(c) != 1:
            raise SystemExit(f"{n} ({clave}): {len(c)} retirados posibles para sus listas mundiales")
        c[0]["listas"] = listas
        ubicadas += 1

for o in ret:
    o["podios"] = sum(1 for x in o["listas"] if "º" in x)
    o["p_estrellas"] = ESTRELLA * o["estrellas"]
    o["p_premios"] = sum(PESOS[k] * v for k, v in o["premios"].items())
    o["p_titulos"] = TITULO * o["titulos"]
    o["p_listas"] = LISTA * len(o["listas"]) + PODIO * o["podios"]
    o["p_nivel"] = NIVEL * max(0, o["nivel"] - NIVEL_DESDE)
    o["puntaje"] = o["p_estrellas"] + o["p_premios"] + o["p_titulos"] + o["p_listas"] + o["p_nivel"]

claves = Counter((o["nombre"], o["nacimiento"]) for o in ret)
ret.sort(key=lambda o: (-o["puntaje"], -o["nivel"], o["pid"]))

# Pisos por línea: el 75 % de los lugares, según las titularidades de cada
# línea en toda la historia
gs_linea = Counter()
for o in ret:
    gs_linea[o["linea"]] += o["gs"]
total = sum(gs_linea.values())
pisos = {L: round(PISO * LUGARES * gs_linea[L] / total) for L in LINEAS}

miembros = {}
for L in LINEAS:
    for i, o in enumerate([o for o in ret if o["linea"] == L][: pisos[L]]):
        miembros[o["pid"]] = (o, "línea", f"{i + 1}.º de su línea")
# El resto de los lugares, a los mejores puntajes de cualquier línea
for i, o in enumerate(ret):
    if len(miembros) >= LUGARES:
        break
    if o["pid"] not in miembros:
        miembros[o["pid"]] = (o, "general", f"{i + 1}.º de la historia")
corte = min(o["puntaje"] for o, _, _ in miembros.values())
# Dos listas mundiales o un podio
for o in ret:
    if o["pid"] not in miembros and (len(o["listas"]) >= 2 or o["podios"] >= 1):
        miembros[o["pid"]] = (o, "lista mundial", (f"{len(o['listas'])} listas mundiales" if len(o["listas"]) > 1 else "1 lista mundial") + (f", {o['podios']} en el podio" if o["podios"] else ""))

lista = []
for o, via, por in miembros.values():
    if claves[(o["nombre"], o["nacimiento"])] > 1:
        # (desde el 26/12/2026: el armado lo busca por su pid, salon-de-la-fama.ts;
        # antes frenaba. Jorge Alberto Comas, 1960: el de 1980-1989 y el de 1978)
        print(f"Aviso: {o['nombre']} ({o['nacimiento']}) tiene el mismo nombre y año que otro retirado: va por su pid ({o['pid']})")
    lista.append(
        {
            "nombre": o["nombre"],
            "nacimiento": o["nacimiento"],
            "pid": o["pid"],
            "puesto": o["pos"],
            "linea": o["linea"],
            "puerta": via,
            "por": por,
            "puntaje": round(o["puntaje"], 1),
            "induccion": min((o["retiro"] or o["hasta"] or ULTIMA) + ESPERA, max(ULTIMA, o["retiro"] or 0)),
        }
    )
lista.sort(key=lambda m: (m["induccion"], -m["puntaje"], m["nombre"]))

por_pid = {o["pid"]: o for o in ret}
lugar = {o["pid"]: i + 1 for i, o in enumerate(ret)}

print(f"{len(ret)} retirados ({ubicadas} con listas mundiales); {len(lista)} miembros")
print("Pisos por línea:", ", ".join(f"{L} {pisos[L]}" for L in LINEAS), f"(corte de los lugares generales: {corte:.1f})")
print("Por puerta:", dict(Counter(m["puerta"] for m in lista)))
print("Por línea:", dict(Counter(m["linea"] for m in lista)))
print("Por década de inducción:", sorted(Counter(m["induccion"] // 10 * 10 for m in lista).items()))
for L in LINEAS:
    fuera = [o for o in ret if o["linea"] == L and o["pid"] not in miembros][:3]
    print(f"  {L}: primeros afuera: " + "; ".join(f"{o['nombre']} {o['puntaje']:.1f}" for o in fuera))


def lo_que_peso(o):
    partes = []
    if o["estrellas"]:
        partes.append(f"{o['estrellas']} Estrella{'s' if o['estrellas'] > 1 else ''}")
    prem = sorted(o["premios"].items(), key=lambda kv: (-PESOS[kv[0]] * kv[1], kv[0]))
    if prem:
        partes.append(", ".join(f"{VISTA.get(k, k)} {v}" if v > 1 else VISTA.get(k, k) for k, v in prem))
    if o["titulos"]:
        partes.append(f"{o['titulos']} título{'s' if o['titulos'] > 1 else ''}")
    if o["listas"]:
        partes.append(f"lista mundial {', '.join(o['listas'])}")
    partes.append(f"nivel {o['nivel']:.1f}")
    return "; ".join(partes)


if ESCRIBIR:
    SALIDA.parent.mkdir(exist_ok=True)
    nota = (
        "Salón de la Fama propio (desde la v3.5.17; reglas nuevas desde la v3.6.10: el usuario, 11/12/2026, 'No hay "
        "reglas estrictas para el HOF – te doy total libertad creativa'). Lo arma tools/argentina/salon-de-la-fama.py "
        "y lo aplica tools/argentina/salon-de-la-fama.ts al armar (borra el que había y pone hof y el premio "
        "'Inducted into the Hall of Fame' con la temporada de 'induccion'). Reglas en salon-de-la-fama/LEEME.md. Se "
        "busca por pid (si el nombre o el nacimiento coinciden) o, si no, por nombre y año de nacimiento; para sumar "
        "a alguien a mano, una entrada con nombre, nacimiento, induccion y puerta 'usuario'."
    )
    json.dump({"_nota": nota, "miembros": lista}, open(SALIDA, "w"), ensure_ascii=False, indent="\t")
    SALIDA.open("a").write("\n")
    filas = []
    for L in LINEAS:
        ms = sorted([m for m in lista if m["linea"] == L], key=lambda m: -m["puntaje"])
        filas.append(f"\n## {L} ({len(ms)})\n")
        filas.append("| Jugador | Años | Puerta | Puntaje | Inducción | Lo que pesó |")
        filas.append("|---|---|---|---|---|---|")
        for m in ms:
            o = por_pid[m["pid"]]
            anios = f"{o['desde']}-{o['hasta']}" if o["desde"] else "sin carrera en el archivo"
            filas.append(
                f"| {m['nombre']} ({m['nacimiento']}) | {anios} | {m['puerta']} ({m['por']}) | {m['puntaje']} | {m['induccion']} | {lo_que_peso(o)} |"
            )
    filas.append("\n## Los primeros afuera de cada línea\n")
    for L in LINEAS:
        fuera = [o for o in ret if o["linea"] == L and o["pid"] not in miembros][:5]
        filas.append(f"- **{L}:** " + "; ".join(f"{o['nombre']} ({o['nacimiento']}) {o['puntaje']:.1f}, {lugar[o['pid']]}.º" for o in fuera))
    CUADRO.write_text(
        "# Salón de la Fama: los miembros\n\n"
        "Lo escribe `tools/argentina/salon-de-la-fama.py --escribir` (reglas en `LEEME.md`). Por línea, de mayor "
        "a menor puntaje. \"Nivel\" = promedio de sus 5 mejores OVR.\n" + "\n".join(filas) + "\n"
    )
    print(f"Escrito {SALIDA.relative_to(RAIZ)} y {CUADRO.relative_to(RAIZ)}")
else:
    guardada = json.load(open(SALIDA))["miembros"]
    a = {(m["nombre"], m["nacimiento"]): m for m in guardada if m.get("puerta") != "usuario"}
    b = {(m["nombre"], m["nacimiento"]): m for m in lista}
    nuevos = sorted(set(b) - set(a))
    salen = sorted(set(a) - set(b))
    print(f"Contra la lista guardada ({len(guardada)}): {len(nuevos)} entrarían, {len(salen)} saldrían")
    for k in nuevos:
        print("  entraría", k)
    for k in salen:
        print("  saldría", k)
