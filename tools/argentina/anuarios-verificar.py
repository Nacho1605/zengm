# Control propio de una planilla del proyecto "Anuarios" del usuario con el
# formato del pedido de 1967-1989 (tablas-historicas/pedido-anuarios-1967-1989.md).
# Solo lee la planilla. Uso:
#
#   python3 -I tools/argentina/anuarios-verificar.py PLANILLA.xlsx
#
# Controla, sin mirar la hoja "Controles" del proyecto:
# 1. Tablas: G + E + P = PJ, local + visitante = general (PJ, G, E, P, GF,
#    GC), y en cada tabla ganados = perdidos y goles a favor = en contra.
# 2. Partidos contra tablas: para cada tabla (año, torneo, zona), los
#    partidos de liga de esa zona (y los interzonales, en las tablas de la
#    primera fase) dan la fila de cada club: PJ, G, E, P, GF y GC, en
#    general, de local y de visitante. Cuenta como la tabla del anuario: el
#    resultado oficial si lo hay.
# 3. Jugadores: PJ = Titular + Entró, y los goles de los jugadores de cada
#    club en cada torneo contra los goles del club en los partidos de ese
#    torneo (todos los tipos; los "en contra" no están en la hoja).
# 4. Goleadores: los goles de la tabla de goleadores contra los de la hoja
#    Jugadores (mismo jugador, club y torneo).
# 5. Nombres: jugadores que solo se distinguen por tildes, mayúsculas o
#    espacios (deberían ser el mismo).
# Escribe el resultado por pantalla; las diferencias que el proyecto ya
# explicó como error del anuario se marcan aparte.
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import openpyxl

wb = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
hoja = lambda n: [r for r in list(wb[n].iter_rows(values_only=True))[1:] if r and r[0] is not None and r[1] is not None]
TABLAS = hoja("Todas")
PARTIDOS = hoja("Partidos")
JUG = hoja("Jugadores")
GOL = hoja("Goleadores")
CONTROLES = hoja("Controles")
explicados = {(r[0], r[1], r[2]) for r in CONTROLES if str(r[6]).startswith("No cierra (error del anuario)")}
K = ["pj", "g", "e", "p", "gf", "gc"]


def norm(s):
    s = unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)


# 1. Tablas
err1 = []
por_tabla = defaultdict(list)
for r in TABLAS:
    anio, torneo, zona = r[0], r[1], r[27]
    g = dict(zip(K, r[4:10]))
    l = dict(zip(K, r[12:18]))
    v = dict(zip(K, r[19:25]))
    por_tabla[(anio, torneo, zona)].append((r[3], g, l, v))
    if g["g"] + g["e"] + g["p"] != g["pj"]:
        err1.append(f"{anio} {torneo} {zona} {r[3]}: G+E+P != PJ")
    if all(x is not None for x in list(l.values()) + list(v.values())):
        for k in K:
            if l[k] + v[k] != g[k]:
                err1.append(f"{anio} {torneo} {zona} {r[3]}: local + visitante != general ({k})")
                break
# Ganados = perdidos y GF = GC, juntando las zonas de una misma fase (los
# interzonales cruzan zonas)
fases = defaultdict(list)
for (anio, torneo, zona), filas in por_tabla.items():
    fases[(anio, torneo, re.sub(r"Zona [A-H]$", "Zona", zona or ""))] += filas
for t, filas in fases.items():
    if sum(f[1]["g"] for f in filas) != sum(f[1]["p"] for f in filas) or sum(f[1]["gf"] for f in filas) != sum(f[1]["gc"] for f in filas):
        err1.append(f"{t}: ganados != perdidos o GF != GC en la fase")

# 2. Partidos contra tablas. Resultado como lo cuenta la tabla:
# - "Ganado por X": gana X, con los goles de la cancha;
# - "Local a-b Visitante": ese resultado;
# - "Perdido por ambos (0-1)": los dos pierden 0-1.
# Devuelve [(club, lado, goles a favor, en contra, "g"/"e"/"p")]
def cuenta(p):
    local, visita, gl, gv, oficial = p[4], p[5], p[6], p[7], p[10]
    if oficial:
        o = str(oficial)
        if o.startswith("Perdido por ambos"):
            return [(local, "l", 0, 1, "p"), (visita, "v", 0, 1, "p")]
        m = re.fullmatch(r"(.+) (\d+)-(\d+) (.+)", o)
        if m and m.group(1) == local and m.group(4) == visita:
            gl, gv = int(m.group(2)), int(m.group(3))
        elif o.startswith("Ganado por "):
            gana = o[len("Ganado por "):]
            r = "g" if gana == local else "p"
            return [(local, "l", gl or 0, gv or 0, r), (visita, "v", gv or 0, gl or 0, "p" if r == "g" else "g")]
        else:
            raise SystemExit(f"Resultado oficial sin entender: {o}")
    if gl is None or gv is None:
        return []
    r = "g" if gl > gv else "e" if gl == gv else "p"
    return [(local, "l", gl, gv, r), (visita, "v", gv, gl, {"g": "p", "e": "e", "p": "g"}[r])]


zonas_partidos = defaultdict(list)
for p in PARTIDOS:
    if p[8] == "Liga":
        zonas_partidos[(p[0], p[1])].append(p)
err2 = []
cerradas = 0
for (anio, torneo, zona), filas in por_tabla.items():
    clubes = {f[0] for f in filas}
    # Los interzonales cuentan en la tabla de la zona de cada club
    m = re.fullmatch(r"(.*?)Zona [A-H]", zona or "")
    interzonal = f"{m.group(1)}Interzonal" if m else None
    tot = defaultdict(lambda: {lado: dict.fromkeys(K, 0) for lado in ("g", "l", "v")})
    for p in zonas_partidos.get((anio, torneo), []):
        etiqueta = p[14]
        if not (etiqueta == zona or (etiqueta == interzonal)):
            continue
        for club, lado, a, b, res in cuenta(p):
            if club not in clubes:
                continue
            for x in (tot[club]["g"], tot[club][lado]):
                x["pj"] += 1
                x["gf"] += a
                x["gc"] += b
                x[res] += 1
    mal = []
    for club, g, l, v in filas:
        t = tot[club]
        if any(t["g"][k] != g[k] for k in K) or (l["pj"] is not None and any(t["l"][k] != l[k] for k in K)):
            mal.append(club)
    if mal:
        err2.append(((anio, torneo, zona), mal))
    else:
        cerradas += 1

# 3. Jugadores
err3a = [r for r in JUG if (r[6] or 0) != (r[7] or 0) + (r[8] or 0)]
gf_club = defaultdict(int)
for p in PARTIDOS:
    if p[6] is None or p[7] is None:
        continue
    gf_club[(p[0], p[1], p[4])] += p[6]
    gf_club[(p[0], p[1], p[5])] += p[7]
goles_jug = defaultdict(int)
for r in JUG:
    goles_jug[(r[0], r[1], r[2])] += r[9] or 0
dif3 = []
for (anio, torneo, club), gj in goles_jug.items():
    torneos = [t.strip() for t in str(torneo).split(" + ")]
    gc = sum(gf_club.get((anio, t, club), 0) for t in torneos)
    if gj > gc or gc - gj > 3:
        dif3.append((anio, torneo, club, gj, gc))

# 4. Goleadores contra Jugadores
gj_idx = defaultdict(int)
for r in JUG:
    for t in str(r[1]).split(" + "):
        gj_idx[(r[0], t.strip(), r[2], norm(r[3]))] += r[9] or 0
err4 = []
for r in GOL:
    anio, torneo, jugador, club, goles = r[0], r[1], r[3], r[4], r[5]
    v = gj_idx.get((anio, torneo, club, norm(jugador)))
    if v is None:
        err4.append(f"{anio} {torneo} {club} {jugador}: no está en Jugadores")
    elif v != goles and not any(t == torneo for t in []):
        err4.append(f"{anio} {torneo} {club} {jugador}: goleadores {goles}, Jugadores {v}")

# 5. Nombres
formas = defaultdict(set)
for r in JUG:
    formas[norm(r[3])].add(r[3])
dobles = {k: v for k, v in formas.items() if len(v) > 1}

print(f"Tablas: {len(TABLAS)} filas en {len(por_tabla)} tablas; errores internos: {len(err1)}")
for e in err1[:20]:
    print("  ", e)
print(f"Partidos contra tablas: {cerradas} de {len(por_tabla)} tablas cierran")
for t, mal in err2:
    print(f"   no cierra {t}: {', '.join(mal)}{'  (explicado por el proyecto: error del anuario)' if t in explicados else ''}")
print(f"Jugadores: {len(JUG)} filas; PJ != Titular + Entró: {len(err3a)}")
print(f"  goles de los jugadores contra los del club ({len(goles_jug)} club-torneo): {len(dif3)} con más goles de jugadores que del club o 4+ de diferencia")
for d in dif3[:30]:
    print("    ", d)
print(f"Goleadores: {len(GOL)} filas; distintos de la hoja Jugadores: {len(err4)}")
for e in err4[:30]:
    print("   ", e)
print(f"Nombres: {len(formas)} jugadores distintos; escritos de dos formas (tildes o mayúsculas): {len(dobles)}")
for k, v in list(dobles.items())[:30]:
    print("   ", sorted(v))
