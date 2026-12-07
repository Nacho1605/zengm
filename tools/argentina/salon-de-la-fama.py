# Salón de la Fama propio (desde la v3.5.17). El usuario, 07/12/2026: "Borrar
# el Hall of Fame de todos los jugadores que lo tienen en el archivo en este
# momento (armar una lista en el repositorio con sus nombres para no
# olvidarlos). Acto seguido, armar tu propio Hall of Fame con los jugadores
# que tenemos cargados en el archivo hasta el momento. Te doy libertad
# creativa."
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
# Las cuatro puertas (detalle en salon-de-la-fama/LEEME.md):
# 1. Carrera (100 lugares): puntaje = premios + títulos + nivel por
#    titularidades, con los pesos de la fórmula del GOAT (v3.5.14), pero el
#    nivel es el OVR real (promedio de sus 5 mejores temporadas) y no el
#    estimado con estadísticas. Los 100 lugares se reparten entre las 7
#    líneas según las titularidades de toda la historia de cada una (lo
#    parejo, la misma vara del GOAT): cada línea entra en el Salón con el peso
#    que tuvo en la cancha.
# 2. Jerarquía: los que tienen jerarquía positiva (historicos/jerarquia.json:
#    lo que los números no ven; los que el usuario puso "entre los que
#    descollaban").
# 3. Leyendas de la base con 62 o más (leyendas.json): muchas brillaron
#    después de 1989, años que el archivo no tiene (sin carrera ni premios).
# 4. Carrera después de 1989 (sin premios cargados todavía): nivel por
#    titularidades entre los 30 mejores de la historia.
# Inducción: cinco años después del retiro (como los salones de verdad), a
# lo sumo la última temporada jugada (2025), o la del retiro si es después.
import json
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ARCHIVO = sys.argv[1]
ESCRIBIR = "--escribir" in sys.argv
RAIZ = Path(__file__).resolve().parents[2]
DATOS = RAIZ / "data/argentina"
SALIDA = DATOS / "salon-de-la-fama/miembros.json"
CUADRO = DATOS / "salon-de-la-fama/miembros.md"

LUGARES = 100
LEYENDA_MIN = 62
TOP_DESPUES = 30
ESPERA = 5

# Pesos de los premios: los de la fórmula del GOAT (v3.5.14)
PESOS = {
    "Ballon d'Or": 10,
    "Defender of the Year": 8,
    "Center-Back of the Year": 7,
    "Full-Back of the Year": 7,
    "Midfielder of the Year": 7,
    "Winger of the Year": 7,
    "Golden Glove": 4,
    "Number 10 of the Year": 4,
    "Striker of the Year": 4,
    "All-Midfield": 3,
    "All-Defense": 2,
    "All-Attack": 2,
    "Finals MVP": 2,
    "Liguilla MVP": 2,
    "Golden Boot": 1,
    "Playmaker of the Year": 1,
    "Breakthrough of the Year": 1,
    "Super Sub of the Year": 1,
    "Most Improved Player": 1,
    "All-Rookie": 0.5,
}
CORTO = {
    "Ballon d'Or": "BDO",
    "Defender of the Year": "DPOY",
    "Center-Back of the Year": "CB",
    "Full-Back of the Year": "FB",
    "Midfielder of the Year": "MID",
    "Winger of the Year": "WNG",
    "Golden Glove": "Golden Glove",
    "Number 10 of the Year": "N10",
    "Striker of the Year": "STR",
    "All-Midfield": "TOTS-M",
    "All-Defense": "TOTS-D",
    "All-Attack": "TOTS-A",
    "Finals MVP": "FMVP",
    "Liguilla MVP": "LMVP",
    "Golden Boot": "Golden Boot",
    "Playmaker of the Year": "Playmaker",
    "Breakthrough of the Year": "ROY",
    "Super Sub of the Year": "SUB",
    "Most Improved Player": "MIP",
    "All-Rookie": "All-Rookie",
}
TITULO = 3
LINEA = {"C": "ARQ", "FC": "CEN", "PF": "CEN", "GF": "LAT", "G": "MED", "SG": "MED", "PG": "MED-OF", "SF": "EXT", "F": "DEL"}
LINEAS = ["ARQ", "CEN", "LAT", "MED", "MED-OF", "EXT", "DEL"]


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


d = json.load(open(ARCHIVO))
temporada = d["gameAttributes"]["season"]
if isinstance(temporada, list):
    temporada = temporada[-1]["value"]
ULTIMA = temporada - 1

leyendas = {e["pid"]: e for e in json.load(open(DATOS / "leyendas.json"))["jugadores"]}

# Jerarquía: por el nombre del anuario; las leyendas, por su pid, y los
# demás, por el nombre y el apellido de su tanda y su nacimiento (desde la
# v3.5.18: el de historicos/desde-juego.json, si el usuario lo cambió; el
# homónimo que no es el primero no lleva la jerarquía, como en
# historicos-tanda.py)
jer = json.load(open(DATOS / "historicos/jerarquia.json"))["jugadores"]
desde_juego = json.load(open(DATOS / "historicos/desde-juego.json"))["jugadores"]
jer_pid = {}
jer_nombre = {}
for e in leyendas.values():
    if e.get("nombreAnuario") in jer:
        jer_pid[e["pid"]] = jer[e["nombreAnuario"]]["jerarquia"]
for f in sorted((DATOS / "historicos").glob("tanda-*.json")):
    t = json.load(open(f))
    for e in t if isinstance(t, list) else t["jugadores"]:
        k_jer = f"{e.get('anuario')}#{e['homonimo']}" if (e.get("homonimo") or 1) > 1 else e.get("anuario")
        if k_jer in jer and "pid" not in e:
            n = " ".join(x for x in (e["nombre"], e["apellido"]) if x)
            clave = f"{n} ({e['nacimiento']})" if e.get("homonimo") else n
            nac = desde_juego.get(clave, {}).get("nacimiento", e["nacimiento"])
            jer_nombre[(sin_tildes(n), nac)] = jer[k_jer]["jerarquia"]

ret = []
for p in d["players"]:
    if p["tid"] != -3:
        continue
    nombre = f'{p["firstName"]} {p["lastName"]}'.strip()
    ovrs = sorted((r["ovr"] for r in p["ratings"] if r.get("season") is not None), reverse=True)
    filas = [s for s in p["stats"] if s["tid"] >= 0 and not s.get("playoffs")]
    temporadas = sorted({s["season"] for s in filas})
    premios = Counter(a.get("name") or a.get("type") for a in p.get("awards", []))
    nivel = sum(ovrs[:5]) / len(ovrs[:5]) if ovrs else 0
    gs = sum(s.get("gs", 0) for s in filas)
    o = {
        "pid": p["pid"],
        "nombre": nombre,
        "nacimiento": p["born"]["year"],
        "pos": p["pos"],
        "linea": LINEA[p["pos"]],
        "nivel": nivel,
        "gs": gs,
        "desde": temporadas[0] if temporadas else None,
        "hasta": temporadas[-1] if temporadas else None,
        "retiro": p.get("retiredYear"),
        "titulos": premios.get("Won Championship", 0),
        "premios": {CORTO[k]: v for k, v in premios.items() if k in PESOS},
        "leyenda": leyendas.get(p["pid"]),
    }
    o["p_premios"] = sum(PESOS[k] * v for k, v in premios.items() if k in PESOS)
    o["p_titulos"] = TITULO * o["titulos"]
    o["p_nivel"] = 0.05 * max(nivel - 45, 0) ** 1.5 * min(gs, 700) / 100
    o["puntaje"] = o["p_premios"] + o["p_titulos"] + o["p_nivel"]
    if p["pid"] in jer_pid:
        o["jerarquia"] = jer_pid[p["pid"]]
    elif o["leyenda"] is None and (sin_tildes(nombre), p["born"]["year"]) in jer_nombre:
        o["jerarquia"] = jer_nombre[(sin_tildes(nombre), p["born"]["year"])]
    ret.append(o)

claves = Counter((o["nombre"], o["nacimiento"]) for o in ret)
ret.sort(key=lambda o: (-o["puntaje"], -o["p_nivel"], o["pid"]))

# 1. Carrera: lugares por línea según las titularidades de cada una
gs_linea = Counter()
for o in ret:
    gs_linea[o["linea"]] += o["gs"]
total = sum(gs_linea.values())
cuota = {L: LUGARES * gs_linea[L] / total for L in LINEAS}
cupos = {L: int(cuota[L]) for L in LINEAS}
for L in sorted(LINEAS, key=lambda L: -(cuota[L] - cupos[L]))[: LUGARES - sum(cupos.values())]:
    cupos[L] += 1

miembros = {}
for L in LINEAS:
    for i, o in enumerate([o for o in ret if o["linea"] == L][: cupos[L]]):
        miembros[o["pid"]] = (o, "carrera", f"{i + 1}.º de su línea")

# 2. Jerarquía positiva
for o in ret:
    if o.get("jerarquia", 0) > 0 and o["pid"] not in miembros:
        miembros[o["pid"]] = (o, "jerarquía", f"jerarquía +{o['jerarquia']}")

# 3. Leyendas de la base con 62 o más
for o in ret:
    if o["leyenda"] is not None and o["leyenda"]["ovr"] >= LEYENDA_MIN and o["pid"] not in miembros:
        miembros[o["pid"]] = (o, "leyenda", f"leyenda de la base, {o['leyenda']['ovr']}")

# 4. Después de 1989, sin premios cargados: nivel por titularidades entre los
# 30 mejores de la historia
por_nivel = sorted(ret, key=lambda o: -o["p_nivel"])
corte_nivel = por_nivel[TOP_DESPUES - 1]["p_nivel"]
for i, o in enumerate(por_nivel[:TOP_DESPUES]):
    if o["leyenda"] is None and (o["hasta"] or 0) > 1989 and o["pid"] not in miembros:
        miembros[o["pid"]] = (o, "después de 1989", f"{i + 1}.º de la historia en nivel por titularidades")

lista = []
for o, via, por in miembros.values():
    if claves[(o["nombre"], o["nacimiento"])] > 1:
        raise SystemExit(f"{o['nombre']} ({o['nacimiento']}): hay dos retirados con ese nombre y ese año")
    lista.append(
        {
            "nombre": o["nombre"],
            "nacimiento": o["nacimiento"],
            "puesto": o["pos"],
            "linea": o["linea"],
            "puerta": via,
            "por": por,
            "puntaje": round(o["puntaje"], 1),
            "induccion": min((o["retiro"] or o["hasta"] or ULTIMA) + ESPERA, max(ULTIMA, o["retiro"] or 0)),
        }
    )
lista.sort(key=lambda m: (m["induccion"], -m["puntaje"], m["nombre"]))

datos = {o["pid"]: o for o in ret}
por_clave = {(o["nombre"], o["nacimiento"]): o for o in ret}

print(f"{len(ret)} retirados; {len(lista)} miembros")
print("Lugares por línea (carrera):", ", ".join(f"{L} {cupos[L]}" for L in LINEAS))
print("Por puerta:", dict(Counter(m["puerta"] for m in lista)))
print("Por línea:", dict(Counter(m["linea"] for m in lista)))
print("Por década de inducción:", sorted(Counter(m["induccion"] // 10 * 10 for m in lista).items()))
for L in LINEAS:
    fuera = [o for o in ret if o["linea"] == L and o["pid"] not in miembros][:3]
    print(f"  {L}: primeros afuera: " + "; ".join(f"{o['nombre']} {o['puntaje']:.1f}" for o in fuera))

if ESCRIBIR:
    SALIDA.parent.mkdir(exist_ok=True)
    nota = (
        "Salón de la Fama propio (desde la v3.5.17; el usuario, 07/12/2026: 'armar tu propio Hall of Fame con "
        "los jugadores que tenemos cargados en el archivo hasta el momento. Te doy libertad creativa'). Lo arma "
        "tools/argentina/salon-de-la-fama.py y lo aplica tools/argentina/salon-de-la-fama.ts al armar (borra el "
        "que había y pone hof y el premio 'Inducted into the Hall of Fame' con la temporada de 'induccion'). "
        "Reglas en salon-de-la-fama/LEEME.md. Se busca por nombre y año de nacimiento; para sumar a alguien a "
        "mano, una entrada con nombre, nacimiento, induccion y puerta 'usuario'."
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
            o = por_clave[(m["nombre"], m["nacimiento"])]
            prem = ", ".join(f"{k} {v}" if v > 1 else k for k, v in sorted(o["premios"].items(), key=lambda kv: -PESOS[next(a for a, c in CORTO.items() if c == kv[0])] * kv[1]))
            anios = f"{o['desde']}-{o['hasta']}" if o["desde"] else "sin carrera en el archivo"
            pesa = []
            if prem:
                pesa.append(prem)
            if o["titulos"]:
                pesa.append(f"{o['titulos']} título{'s' if o['titulos'] > 1 else ''}")
            if o["gs"]:
                pesa.append(f"{o['gs']} titularidades, nivel {o['nivel']:.1f}")
            if m["puerta"] != "carrera":
                pesa.append(m["por"])
            filas.append(f"| {m['nombre']} ({m['nacimiento']}) | {anios} | {m['puerta']} | {m['puntaje']} | {m['induccion']} | {'; '.join(pesa)} |")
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
