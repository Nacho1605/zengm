# Revisión objetiva de los premios a mano 1932-1966 (v3.5.9, 06/12/2026; el
# usuario: "es mucho más probable que YO cometa un error que lo cometas vos.
# Tenés libertad creativa para solucionar todos los problemas que encuentres
# con respecto a la asignación de awards... acá debería premiar la
# objetividad").
#
# Uso:
#   python3 tools/argentina/premios-objetivos.py D.json JUGADORES_1932_1966.xlsx LISTA.txt INFORME.md [MARGEN]
#
# Escribe LISTA.txt con el formato de premios-lista.ts (solo los premios que
# cambian) e INFORME.md con cada cambio y sus números.
#
# La medida de cada temporada ("puntaje") es la misma con que se arma el OVR de
# los históricos (historicos-ovr-temporada.py: minutos, titularidades, goles en
# la escala de su época, puntos por partido del club, campeón, contra los de su
# línea ese año, a la escala de hoy), sin la jerarquía, sin el suavizado y con
# la edad fija en 27 (la edad de los históricos es estimada, debut a los 20, y
# no debe decidir un premio; 1967-1989 ya se mide así).
#
# Regla: el elegido se queda si está a menos de MARGEN puntos (4) del mejor
# que podía ganarlo; si no, el premio pasa al mejor.
# - Los que podían ganarlo: los titulares de ese año (la mitad de los partidos
#   del que más jugó en su club o más), del puesto o la línea del premio en esa
#   temporada (el puesto de puestos-por-temporada.json y puestos.json; un
#   premio de un puesto manda sobre el puesto de ese año).
# - BDO: todos. DPOY: centrales, laterales y volantes centrales. MID:
#   volantes (hasta 1961, también los medios GF). TOTS-D/M/A: la línea, como
#   en premios-valores.ts.
# - Golden Glove: el arquero de la valla menos vencida (goles en contra por
#   partido de su club, tablas-historicas/AÑO.json), entre los titulares; el
#   elegido se queda si su club recibió menos de 0,15 goles por partido más
#   que la mejor valla.
# - BDO, ROY y All-Rookie (todas las líneas): los puntos sobre el titular
#   promedio de su línea (en la escala de hoy el arquero titular promedio
#   tiene 63 y el atacante 56; sin esto, los arqueros ganarían solos).
# - ROY y All-Rookie: los que debutaron en Primera ese año (también los que
#   llegaron del exterior: es su primera temporada en la liga, como los eligió
#   el usuario) con un cuarto de los partidos del que más jugó en su club;
#   1932, sin revisar (no hay 1931). Debutantes estrictos desde la v3.5.11
#   (el usuario: "que se solucionen los problemas con los All-Rookie que no
#   son debutantes estrictos en la liga en los años de selección"); hasta la
#   v3.5.10, el elegido también valía con 3 partidos o menos antes.
# - MIP: el elegido se queda si es titular, ya había jugado y mejoró 3 puntos
#   o más contra su temporada anterior; si no, el que más mejoró contra su
#   última temporada de titular (sin eso, gana el que pasó de suplente a
#   titular: los minutos pesan mucho en el puntaje).
# - Defensores (DPOY, CB, FB, TOTS-D): el puntaje de un defensor casi solo ve
#   sus minutos y la fuerza de su club; para cambiar al elegido, además, el
#   club del otro tuvo que recibir menos goles por partido (0,05 o más).
# - Un jugador, en un solo equipo ideal por año.
# - Equipos ideales: cada uno de los cinco contra el mejor de su mismo puesto
#   que no está en el equipo, sin pasar el reparto por club (2 del mismo club;
#   3 si fue el campeón); se cambia de a uno, empezando por el más flojo.
#   All-Rookie: los cinco mejores debutantes, sin puestos, con el mismo reparto
#   por club.
# - SUB, Golden Boot, Playmaker y FMVP no se revisan (los dos del medio ya son
#   los datos; los otros no tienen una medida).
import json
import os
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "data/argentina"
NOMINADOS = "--nominados" in sys.argv
ARGS = [a for a in sys.argv[1:] if a != "--nominados"]
D_JSON, XLSX, LISTA, INFORME = ARGS[:4]
MARGEN = float(ARGS[4]) if len(ARGS) > 4 else 4.0
MARGEN_VALLA = 0.15

# Puntaje con la edad fija en 27: el mismo script, con esa sola diferencia
src = (RAIZ / "tools/argentina/historicos-ovr-temporada.py").read_text().replace("edad=s - nac", "edad=27")
argv = sys.argv
sys.argv = ["historicos-ovr-temporada.py", D_JSON, XLSX, os.devnull]
g = {"__name__": "__main__", "__file__": str(RAIZ / "tools/argentina/historicos-ovr-temporada.py")}
exec(compile(src, "historicos-ovr-temporada.py", "exec"), g)
sys.argv = argv
B27 = {(s, n): (d["base"], d["gr"]) for (s, n), d in g["detalle"].items() if "base" in d}
MEDIA = {gr: v[0] for gr, v in g["REF"].items()}
LINEA_CARRERA = {"C": "ARQ", "FC": "DEF", "PF": "DEF", "GF": "MED", "G": "MED", "SG": "MED", "PG": "ATA", "SF": "ATA", "F": "ATA"}

norm = lambda s: " ".join(unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower().split())
js = []
for n in (1, 2, 3):
    js += json.load(open(D / f"historicos/tanda-{n}.json"))["jugadores"]
dj = json.load(open(D / "historicos/desde-juego.json"))["jugadores"]
ppt = json.load(open(D / "historicos/puestos-por-temporada.json"))["jugadores"]
pu = json.load(open(D / "historicos/puestos.json"))
camp = {c["temporada"]: c["campeon"] for c in json.load(open(D / "campeones.json"))["temporadas"]}

# Goles en contra por partido de cada club, por temporada
valla = {}
for s in range(1932, 1967):
    t = json.load(open(D / f"tablas-historicas/{s}.json"))
    gc, pj = Counter(), Counter()
    for f in [f for x in t.get("torneos", [t]) for f in x["filas"]]:
        gc[f["abbrev"]] += f["general"]["gc"]
        pj[f["abbrev"]] += f["general"]["pj"]
    valla[s] = {c: gc[c] / pj[c] for c in pj if pj[c]}

H = []
for j in js:
    nom = " ".join(x for x in (j["nombre"], j["apellido"]) if x)
    nac = dj.get(nom, {}).get("nacimiento", j["nacimiento"])
    pt = ppt[j["anuario"] + "|" + str(j["nacimiento"])]
    pos = {int(k): v["pos"] for k, v in pt["temporadas"].items()}
    k = f"{nom} ({nac})"
    if k in pu["jugadores"]:
        pos = {s: pu["jugadores"][k] for s in pos}
    for r, v in pu["temporadas"].get(k, {}).items():
        if r == "carrera":
            continue
        a, b = (list(map(int, r.split("-"))) + [None])[:2]
        for s in range(a, (b or a) + 1):
            if s in pos:
                pos[s] = v.split("/")[0]
    h = dict(
        nombre=nom, nac=nac, pos=pos, arquero=j["pos"] == "C",
        sc={t["temporada"]: B27.get((t["temporada"], j["anuario"]), (t.get("base", t["ovr"]),))[0] for t in j["temporadas"]},
        # Para los premios de todas las líneas (BDO, ROY, All-Rookie): sobre el
        # titular promedio de su línea (en la escala de hoy, el arquero titular
        # promedio tiene 63 y el atacante 56: sin esto, los arqueros ganan solos)
        sx={t["temporada"]: (lambda b: b[0] - MEDIA[b[1] if len(b) > 1 else LINEA_CARRERA[j["pos"]]])(B27.get((t["temporada"], j["anuario"]), (t.get("base", t["ovr"]),))) for t in j["temporadas"]},
        pj=Counter(), goles=Counter(), cpj=defaultdict(Counter),
        debut=min(c["temporada"] for c in j["carrera"]), exterior=not (j.get("draft") or {}).get("club"),
        anuario=j["anuario"], carrera=j["carrera"],
    )
    for c in j["carrera"]:
        h["pj"][c["temporada"]] += c["pj"]
        h["goles"][c["temporada"]] += c["goles"]
        h["cpj"][c["temporada"]][c["club"]] += c["pj"]
    H.append(h)
club = lambda h, s: h["cpj"][s].most_common(1)[0][0]
porNom = defaultdict(list)
for h in H:
    porNom[norm(h["nombre"])].append(h)


def buscar(gn, s):
    c = [h for h in porNom.get(norm(gn["nombre"]), []) if not gn.get("nac") or h["nac"] == gn["nac"]]
    if len(c) > 1 and gn.get("club"):
        c = [h for h in c if gn["club"] in h["cpj"][s]] or c
    if len(c) > 1:
        c = [h for h in c if s in h["pj"]]
    return c[0] if len(c) == 1 else None


def txt(h, s):
    n = h["nombre"] + (f" ({h['nac']})" if len(porNom[norm(h["nombre"])]) > 1 else "")
    return f"{n} ({club(h, s)})"


AM = json.load(open(D / "premios/a-mano.json"))["temporadas"]
DESTINO = {"CB": "FC", "FB": "GF", "N10": "PG", "WNG": "SF", "STR": "F", "MID": "SG"}
for s in range(1932, 1967):
    for x in AM.get(str(s), []):
        if x["premio"] in DESTINO:
            for gn in x["ganadores"]:
                h = buscar(gn, s)
                ya = {"CB": {"FC", "PF"}, "MID": {"G", "SG"}}.get(x["premio"], {DESTINO[x["premio"]]})
                if h and h["pos"].get(s) not in ya:
                    h["pos"][s] = DESTINO[x["premio"]]


def grupo(p, s):
    pre = s < 1962
    return {
        "BDO": None, "DPOY": {"FC", "PF", "GF", "G"}, "CB": {"FC", "PF"}, "FB": {"GF"},
        "MID": {"G", "SG", "GF"} if pre else {"G", "SG"}, "N10": {"PG"}, "WNG": {"SF"}, "STR": {"F"},
        "TOTS-D": {"FC", "PF"} if pre else {"FC", "PF", "GF"},
        "TOTS-M": {"G", "SG", "GF"} if pre else {"G", "SG", "PG"},
        "TOTS-A": {"PG", "SF", "F"},
    }[p]


NOMBRE = {"BDO": "BDO", "Golden Glove": "Golden Glove", "DPOY": "DPOY", "CB": "CB", "FB": "FB", "MID": "MID", "N10": "N10",
          "WNG": "WNG", "STR": "STR", "ROY": "ROY", "MIP": "MIP"}
EQUIPOS = ("TOTS-D", "TOTS-M", "TOTS-A", "All-Rookie")
# Titular: la mitad de los partidos del que más jugó en su club ese año (los
# partidos de las planillas suman copas: 64 en 1936)
TOPE = defaultdict(Counter)
for h in H:
    for s in h["pj"]:
        TOPE[s][club(h, s)] = max(TOPE[s][club(h, s)], h["pj"][s])
titular = lambda h, s: s in h["pj"] and h["pj"][s] >= TOPE[s][club(h, s)] / 2
DEFENSA = {"DPOY", "CB", "FB", "TOTS-D"}

# Con --nominados (v3.5.11; el usuario, 06/12/2026: la lista mundial "es un
# muy buen artefacto para mejorar nuestra selección de awards, la cual ahora
# mismo está basada en matemáticas y estadísticas y puede dejar algún que otro
# factor importante por fuera"): los 23 mejores del mundo de cada año
# (premios/fuente/lista-mundial-1920-1994.json). Sus años son de temporada
# europea: la lista N cubre la segunda mitad de nuestra temporada N-1 y la
# primera de la N (Micheli, en la de 1955 por sus 17 goles de 1954; Minella,
# en la de 1941 por sus 29 partidos de 1940; Alcalde, Sarlanga, Varela y Di
# Stéfano, en la del año en que llegaron). Cada lista suma media porción a
# cada una de las dos temporadas, solo si fue titular en ella: un empujón al
# puntaje, no un premio (el que no rindió esa temporada no lo aprovecha).
NOMINADO, PODIO = 2.0, 2.0  # por lista; en las dos listas, 4 (y 4 más si fue podio en las dos)
EMPUJON = defaultdict(Counter)  # (temporada) -> h id -> puntos
DE_LISTA = defaultdict(list)  # (temporada, id) -> ["lista 1955", "lista 1956 (2.º)"...]
PODIOS = defaultdict(list)  # (temporada, id) -> [1, 2]: su lugar en el podio de cada lista
if NOMINADOS:
    CL = {"Argentinos Juniors": "ARG", "Boca Juniors": "BOC", "Estudiantes de La Plata": "EST", "Huracán": "HUR", "Independiente": "IND",
          "Newell's Old Boys": "NOB", "Racing Club": "RAC", "River Plate": "RIV", "Rosario Central": "ROS", "San Lorenzo": "SLO", "Vélez Sarsfield": "VEL"}
    MUNDIAL = json.load(open(D / "premios/fuente/lista-mundial-1920-1994.json"))["anios"]
    por_ap = defaultdict(list)
    for h in H:
        por_ap[norm(h["anuario"].partition(",")[0])].append(h)
    # Nombres que la lista escribe de otra forma que las planillas
    OTRO_NOMBRE = {("DOMINGOS da Guia", ""): ("DA GUIA", "Domingos"), ("ARICO SUÁREZ", "Pedro"): ("SUAREZ", "Pedro"),
                   ("CORBATTA", "Omar"): ("CORBATTA", "Oreste")}
    sin_encontrar = []
    for k, v in MUNDIAL.items():
        N = int(k)
        if not 1932 <= N <= 1967:
            continue
        for x in v["jugadores"]:
            if x["liga"] != "ARG":
                continue
            club_x = CL[x["club"]]
            ap_x, no_x = OTRO_NOMBRE.get((x["apellido"], x["nombre"]), (x["apellido"], x["nombre"]))
            pn = norm(no_x).split()
            c = [h for h in por_ap.get(norm(ap_x), []) if not pn or pn[0] in norm(h["anuario"].partition(",")[2]).split()]
            c = [h for h in c if any(f["club"] == club_x and N - 1 <= f["temporada"] <= N for f in h["carrera"])]
            if len(c) != 1:
                sin_encontrar.append(f"{N} {x['apellido']}, {x['nombre']} ({x['club']})")
                continue
            h = c[0]
            puesto = next((i + 1 for i, pp in enumerate(v["podio"]) if norm(x["apellido"]).split()[0] in norm(pp).split() and (not pn or pn[0] in norm(pp).split())), None)
            for t in (N - 1, N):
                if 1932 <= t <= 1966 and titular(h, t):
                    EMPUJON[t][id(h)] += NOMINADO / 2 + (PODIO / 2 if puesto else 0)
                    DE_LISTA[(t, id(h))].append(f"lista {N}" + (f" ({puesto}.º)" if puesto else ""))
                    if puesto:
                        PODIOS[(t, id(h))].append(puesto)
    for t, xs in EMPUJON.items():
        for h in H:
            if id(h) in xs:
                h["sc"][t] += xs[id(h)]
                h["sx"][t] += xs[id(h)]
    print(f"Nominados de clubes argentinos en la lista mundial 1932-1967: {sum(len(xs) for xs in EMPUJON.values())} temporadas con empujón; sin encontrar: {sin_encontrar}")


def mejor_defensa(b, h, s):
    """Premios de defensores: además del puntaje (que para ellos casi solo
    ve minutos y la fuerza del club), su club tuvo que recibir menos goles."""
    return not titular(h, s) or valla[s].get(club(b, s), 9) < valla[s].get(club(h, s), 9) - 0.05


lista = defaultdict(list)
informe = []
cuenta = Counter()
revisados = Counter()
for s in range(1932, 1967):
    xs = [h for h in H if s in h["pj"]]
    reg = [h for h in xs if titular(h, s)]
    # Debutantes: los que debutaron ese año (estrictos desde la v3.5.11; el
    # elegido vale aunque haya jugado menos de un cuarto de los partidos)
    deb = [h for h in xs if h["debut"] == s and h["pj"][s] >= TOPE[s][club(h, s)] / 4]
    deb_ok = lambda h: h in deb or h["debut"] == s
    # Cada jugador, en un solo equipo ideal por año (el PG va en TOTS-M y TOTS-A
    # desde 1962)
    en_equipo = {x["premio"]: [buscar(gn, s) for gn in x["ganadores"]] for x in AM.get(str(s), []) if x["premio"].startswith("TOTS")}

    def mejora(h):
        # contra su última temporada de titular (sin esto gana el que pasó de
        # suplente a titular: los minutos pesan mucho en el puntaje)
        a = [t for t in h["sc"] if t < s and titular(h, t)]
        return h["sc"][s] - h["sc"][max(a)] if a else None

    final = {}
    for x in AM.get(str(s), []):
        p = x["premio"]
        if p in NOMBRE:
            if p == "ROY" and s == 1932:
                continue
            gn = x["ganadores"][0]
            h = buscar(gn, s)
            if h is None:
                raise SystemExit(f"{s} {p}: no encuentro a {gn}")
            revisados[p] += 1
            if p == "Golden Glove":
                cand = [(-valla[s].get(club(y, s), 9), y) for y in reg if y["arquero"]]
                v = -valla[s].get(club(h, s), 9) if h in reg else -9
                margen = MARGEN_VALLA
            elif p == "MIP":
                # El MIP no se mide contra el mejor (el puntaje mezcla nivel y
                # minutos): el elegido se queda si es titular, había jugado antes y
                # mejoró 3 puntos o más contra su temporada anterior (el que salta de
                # suplente a figura también vale). Si no, va al que más mejoró
                # entre los titulares que ya lo habían sido.
                antes = [t for t in h["sc"] if t < s]
                if h in reg and antes and h["sc"][s] - h["sc"][max(antes)] >= 3:
                    continue
                cand = [(mejora(y), y) for y in reg if mejora(y) is not None]
                v = None
                margen = MARGEN
            elif p == "ROY":
                cand = [(y["sx"][s], y) for y in deb] + ([(h["sx"][s], h)] if deb_ok(h) and h not in deb else [])
                v = h["sx"][s] if deb_ok(h) else None
                margen = MARGEN
            else:
                G = grupo(p, s)
                m = "sx" if p == "BDO" else "sc"
                cand = [(y[m][s], y) for y in reg if G is None or (not y["arquero"] and y["pos"].get(s) in G)]
                if p in DEFENSA:
                    cand = [z for z in cand if z[1] is h or mejor_defensa(z[1], h, s)]
                v = h[m][s] if h in reg else None
                margen = MARGEN
            if not cand:
                continue
            best = max(cand, key=lambda z: z[0])
            if best[1] is h or (v is not None and best[0] - v < margen):
                continue
            cuenta[p] += 1
            lista[s].append(f"{p}: {txt(best[1], s)}")
            if p == "Golden Glove":
                q = lambda y: f"{valla[s].get(club(y, s), 0):.2f} goles en contra por partido de su club, {y['pj'][s]} PJ"
            elif p == "MIP":
                q = lambda y: (f"mejora {y['sc'][s] - y['sc'][max(t for t in y['sc'] if t < s)]:+.1f} contra {max(t for t in y['sc'] if t < s)}" if any(t < s for t in y["sc"]) else "debutante") + ("" if titular(y, s) else ", no era titular")
            else:
                q = lambda y: (f"{y['sx'][s]:+.1f} sobre el titular promedio de su línea" if p in ("BDO", "ROY") else f"puntaje {y['sc'][s]:.1f}") + f", {y['pj'][s]} PJ, {y['goles'][s]} goles, {y['pos'].get(s)}" + (f", su club recibió {valla[s].get(club(y, s), 0):.2f} por partido" if p in DEFENSA else "")
            por_que = "" if (h in reg if p != "ROY" else deb_ok(h)) else (" (no era titular)" if p != "ROY" else " (ya había jugado o jugó poco)")
            informe.append(f"| {s} | {p} | {txt(h, s)}{por_que}: {q(h)} | {txt(best[1], s)}: {q(best[1])} |")
        elif p in EQUIPOS:
            if p == "All-Rookie" and s == 1932:
                continue
            team = [buscar(gn, s) for gn in x["ganadores"]]
            if None in team:
                raise SystemExit(f"{s} {p}: no encuentro a alguno de {x['ganadores']}")
            revisados[p] += len(team)
            orig = list(team)
            pool = deb if p == "All-Rookie" else reg
            G = None if p == "All-Rookie" else grupo(p, s)
            cambios = []
            for _ in range(5):
                hecho = None
                m = "sx" if p == "All-Rookie" else "sc"
                vale_ya = (lambda y: deb_ok(y)) if p == "All-Rookie" else (lambda y: y in pool)
                for h in sorted(team, key=lambda y: y[m][s] if vale_ya(y) else -99):
                    otros = [y for y in team if y is not h]
                    cc = Counter(club(y, s) for y in otros)

                    def vale(y):
                        if y in team or cc[club(y, s)] >= (3 if club(y, s) == camp.get(s) else 2):
                            return False
                        if p == "All-Rookie":
                            return True
                        if y["arquero"] or any(y in v for k, v in en_equipo.items() if k != p):
                            return False
                        if p in DEFENSA and not mejor_defensa(y, h, s):
                            return False
                        return y["pos"].get(s) in G and (h["pos"].get(s) not in G or y["pos"].get(s) == h["pos"].get(s))

                    c = [y for y in pool if vale(y)]
                    if not c:
                        continue
                    b = max(c, key=lambda y: y[m][s])
                    vh = h[m][s] if vale_ya(h) else -99
                    if b[m][s] - vh >= MARGEN:
                        hecho = (h, b)
                        break
                if not hecho:
                    break
                h, b = hecho
                team[team.index(h)] = b
                if p in en_equipo:
                    en_equipo[p] = team
                nota = "" if vale_ya(h) else (" (no era titular)" if p != "All-Rookie" else " (no era debutante de acá o jugó poco)")
                cambios.append(f"{txt(h, s)}{nota} {h[m][s]:+.1f} → {txt(b, s)} {b[m][s]:+.1f} ({b['pj'][s]} PJ, {b['goles'][s]} goles, {b['pos'].get(s)})" if m == "sx" else f"{txt(h, s)}{nota} {h[m][s]:.1f} → {txt(b, s)} {b[m][s]:.1f} ({b['pj'][s]} PJ, {b['goles'][s]} goles, {b['pos'].get(s)})")
            final[p] = (team, orig)
            if team != orig:
                cuenta[p] += len(cambios)
                lista[s].append(f"{p}: " + "; ".join(txt(y, s) for y in team))
                informe.append(f"| {s} | {p} | {'; '.join(cambios)} | |")

    # Con --nominados: el que está en las dos listas que cubren su temporada
    # (entre los 23 mejores del mundo todo el año) y fue titular va al equipo
    # ideal de su línea. Sale el más flojo de su mismo puesto que no está en
    # ninguna de las dos listas (si no hay de su puesto, el más flojo de la
    # línea), sin pasar el reparto por club (si su club ya tiene el cupo, sale
    # el más flojo de su club).
    if NOMINADOS:
        # BDO: el de acá que fue podio en las dos listas de su temporada (el
        # mejor del mundo, o casi, todo el año). DPOY: el defensor (central,
        # lateral o volante central) que está en las dos listas. Si hay más de
        # uno, el de mejor podio o puntaje; si el elegido ya cumple, se queda.
        for q, quien in (("BDO", lambda y: len(PODIOS.get((s, id(y)), [])) == 2),
                         ("DPOY", lambda y: len(DE_LISTA.get((s, id(y)), [])) == 2 and not y["arquero"] and y["pos"].get(s) in grupo("DPOY", s))):
            x = next((x for x in AM.get(str(s), []) if x["premio"] == q), None)
            c = [y for y in reg if quien(y)]
            if not x or not c:
                continue
            h = buscar(x["ganadores"][0], s)
            if h in c:
                continue
            b = min(c, key=lambda y: (sum(PODIOS.get((s, id(y)), [9, 9])), -y["sc"][s]))
            cuenta[q] += 1
            lista[s] = [l for l in lista[s] if not l.startswith(q + ":")] + [f"{q}: {txt(b, s)}"]
            dato = lambda y: f"{y['pj'][s]} PJ, {y['goles'][s]} goles, {y['pos'].get(s)}" + (f": {', '.join(DE_LISTA[(s, id(y))])}" if DE_LISTA.get((s, id(y))) else "")
            informe.append(f"| {s} | {q} | {txt(h, s)} ({dato(h)}) → {txt(b, s)} ({dato(b)}; {'podio en' if q == 'BDO' else 'en'} las dos listas mundiales de su temporada) | |")
        fuertes = [h for h in reg if len(DE_LISTA.get((s, id(h)), [])) == 2]
        for h in sorted(fuertes, key=lambda y: -y["sc"][s]):
            if any(h in t for t, _ in final.values() if t):
                continue
            ps = [q for q in ("TOTS-D", "TOTS-M", "TOTS-A") if q in final and h["pos"].get(s) in grupo(q, s)]
            if not ps:
                continue
            q = ps[0]
            team, orig = final[q]
            libres = [y for y in team if not DE_LISTA.get((s, id(y)))]
            cupo = 3 if club(h, s) == camp.get(s) else 2
            if sum(1 for y in team if club(y, s) == club(h, s)) >= cupo:
                libres = [y for y in libres if club(y, s) == club(h, s)]
            mismo = [y for y in libres if y["pos"].get(s) == h["pos"].get(s)]
            if not (mismo or libres):
                informe.append(f"| {s} | {q} | {txt(h, s)} está en las dos listas pero no hay a quién sacar | |")
                continue
            sale = min(mismo or libres, key=lambda y: y["sc"][s])
            team = [h if y is sale else y for y in team]
            final[q] = (team, orig)
            en_equipo[q] = team
            cuenta[q] += 1
            lista[s] = [l for l in lista[s] if not l.startswith(q + ":")] + [f"{q}: " + "; ".join(txt(y, s) for y in team)]
            informe.append(f"| {s} | {q} | {txt(sale, s)} {sale['sc'][s]:.1f} → {txt(h, s)} {h['sc'][s]:.1f} ({h['pj'][s]} PJ, {h['goles'][s]} goles, {h['pos'].get(s)}; en las dos listas mundiales de su temporada: {', '.join(DE_LISTA[(s, id(h))])}) | |")

with open(LISTA, "w") as f:
    f.write("\n\n".join(f"PREMIOS {s}\n" + "\n".join(v) for s, v in sorted(lista.items())) + "\n")
total = sum(cuenta.values())
with open(INFORME, "w") as f:
    f.write("\n".join([
        "| Año | Premio | Estaba | Pasa a |",
        "|---|---|---|---|",
        *informe,
    ]) + "\n")
print(f"Premios revisados: {sum(revisados.values())} ({dict(revisados)})")
print(f"Cambian: {total} ({dict(cuenta)}); margen {MARGEN} puntos, valla {MARGEN_VALLA}")
print(f"Escritos {LISTA} y {INFORME}")
