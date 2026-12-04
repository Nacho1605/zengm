# Control propio de la parte 3 de los anuarios 1967-1989 del proyecto
# "Anuarios" del usuario (hojas Goles y Formaciones; llegó el 04/12/2026),
# contra la parte 2 (Partidos, Jugadores y Goleadores). Solo lee. Uso:
#
#   python3 -I tools/argentina/anuarios-parte3-verificar.py PARTE3.xlsx PARTE2.xlsx
#
# No mira las hojas Controles ni Resumen del proyecto (se comparan después,
# a mano). Controla:
# 1. Goles: en cada partido, los goles de la hoja suman el resultado en
#    cancha de la parte 2 (los en contra, para el rival). Partidos con el
#    mismo año, torneo, fecha y clubes (repetidos o suspendidos y vueltos a
#    jugar) se cuentan juntos.
# 2. Formaciones: los dos clubes de cada partido jugado; 11 titulares por
#    club, con Orden 1 a 11 sin repetir; cada suplente que entró con un
#    titular que salió en el mismo minuto.
# 3. Goles y formaciones: el autor de cada gol jugó ese partido y estaba en
#    cancha en ese minuto.
# 4. Jugadores (parte 2): PJ, Titular, Entró, Goles, De penal y Expulsiones de
#    cada jugador contra lo que suman las dos hojas.
# 5. Goleadores (parte 2) contra la hoja Goles.
# 6. Puestos: el Orden de los titulares en los jugadores conocidos (para ver
#    cómo escribe el anuario las formaciones).
import re
import sys
import unicodedata
from collections import Counter, defaultdict

import openpyxl


def hoja(archivo, nombre):
    wb = openpyxl.load_workbook(archivo, read_only=True, data_only=True)
    return [r for r in list(wb[nombre].iter_rows(values_only=True))[1:] if r and r[0] is not None and r[1] is not None]


GOL, FOR = hoja(sys.argv[1], "Goles"), hoja(sys.argv[1], "Formaciones")
PAR, JUG, GOLEADORES = hoja(sys.argv[2], "Partidos"), hoja(sys.argv[2], "Jugadores"), hoja(sys.argv[2], "Goleadores")


def norm(s):
    return re.sub(r"[^a-z]", "", unicodedata.normalize("NFD", str(s)).encode("ascii", "ignore").decode().lower())


clave = lambda r: (r[0], r[1], r[2], r[3], r[4])  # año, torneo, fecha, local, visitante (Goles y Formaciones)
clave_p = lambda r: (r[0], r[1], r[2], r[4], r[5])  # lo mismo en Partidos

# Partidos de la parte 2: resultado en cancha, sumado si la clave se repite
res = defaultdict(lambda: [0, 0])
veces = Counter()
sin_marcador = set()
for r in PAR:
    k = clave_p(r)
    veces[k] += 1
    if r[6] is None:
        sin_marcador.add(k)
        continue
    res[k][0] += r[6]
    res[k][1] += r[7]

# 1. Goles por partido
goles = defaultdict(lambda: [0, 0])
for r in GOL:
    k = clave(r)
    local, visita, club = r[3], r[4], r[5]
    a_favor = club if r[8] != "en contra" else (visita if club == local else local)
    goles[k][0 if a_favor == local else 1] += 1
sin_partido = [k for k in goles if k not in veces]
distintos = [(k, goles[k], res[k]) for k in goles if k in res and goles[k] != res[k]]
sin_detalle = [k for k, g in res.items() if sum(g) > 0 and k not in goles]

# 2. Formaciones
por_club = defaultdict(list)
for r in FOR:
    por_club[(clave(r), r[5])].append(r)
form_sin_partido = {k for k, _ in por_club if k not in veces}
falta_form = [(k, c) for k in veces if k not in sin_marcador for c in (k[3], k[4]) if (k, c) not in por_club]
no11, orden_mal, cambios_mal = [], [], []
for (k, c), rs in por_club.items():
    tit = [r for r in rs if r[7] == "Titular"]
    sup = [r for r in rs if r[7] == "Suplente"]
    rep = veces[k] if k in veces else 1
    if len(tit) != 11 * rep:
        no11.append((k, c, len(tit)))
    elif rep == 1 and sorted(r[13] for r in tit) != list(range(1, 12)):
        orden_mal.append((k, c, sorted(r[13] for r in tit)))
    if rep == 1 and sorted(r[8] for r in sup) != sorted(r[9] for r in rs if r[9] is not None):
        cambios_mal.append((k, c, sorted(r[8] for r in sup), sorted(r[9] for r in rs if r[9] is not None)))

# 3. Autor del gol en cancha
en_cancha = {}
for (k, c), rs in por_club.items():
    for r in rs:
        en_cancha[(k, c, norm(r[6]))] = (r[8] or 0, r[9] or 999, r[10] or 999)
gol_sin_form, gol_fuera = [], []
for r in GOL:
    k = clave(r)
    if (k, r[5]) not in por_club:
        continue
    if r[6] is None:
        continue
    x = en_cancha.get((k, r[5], norm(r[6])))
    if x is None:
        gol_sin_form.append((k, r[5], r[6], r[7]))
    elif not (x[0] <= r[7] <= min(x[1], x[2])) and r[7] <= 90:
        gol_fuera.append((k, r[5], r[6], r[7], x))

# 4. Jugadores. La parte 2 junta dos torneos en una fila en algunos clubes
# ("Campeonato Metropolitano + Petit Torneo"): se cuentan juntos. Los torneos
# sin filas en Jugadores (Clasificación Copa Libertadores) quedan afuera.
junto = {}
for r in JUG:
    if " + " in r[1]:
        for t in r[1].split(" + "):
            junto[(r[0], t, r[2])] = r[1]
torneo = lambda r, club: junto.get((r[0], r[1], club), r[1])
con_fila = {(r[0], r[1]) for r in JUG}
cuenta = defaultdict(Counter)
for r in FOR:
    if (r[0], torneo(r, r[5])) not in con_fila:
        continue
    j = cuenta[(r[0], torneo(r, r[5]), r[5], norm(r[6]))]
    j["PJ"] += 1
    j["Titular" if r[7] == "Titular" else "Entró"] += 1
    j["Expulsiones"] += 1 if r[10] is not None else 0
sin_autor = [r for r in GOL if r[6] is None]
for r in GOL:
    if r[8] != "en contra" and r[6] is not None and (r[0], torneo(r, r[5])) in con_fila:
        j = cuenta[(r[0], torneo(r, r[5]), r[5], norm(r[6]))]
        j["Goles"] += 1
        j["De penal"] += 1 if r[8] == "penal" else 0
COL = {"PJ": 6, "Titular": 7, "Entró": 8, "Goles": 9, "De penal": 10, "Expulsiones": 11}
dif = {c: [] for c in COL}
vistos = set()
for r in JUG:
    k = (r[0], r[1], r[2], norm(r[3]))
    vistos.add(k)
    for c, i in COL.items():
        if (r[i] or 0) != cuenta[k][c]:
            dif[c].append((r[0], r[1], r[2], r[3], r[i], cuenta[k][c]))
no_en_jug = [k for k in cuenta if k not in vistos]

# 5. Goleadores
idx = Counter()
for r in GOL:
    if r[8] != "en contra" and r[6] is not None:
        idx[(r[0], r[1], r[5], norm(r[6]))] += 1
dif_gol = [(r[0], r[1], r[3], r[4], r[5], idx.get((r[0], r[1], r[4], norm(r[3])), 0)) for r in GOLEADORES if idx.get((r[0], r[1], r[4], norm(r[3])), 0) != r[5]]

print(f"Partidos de la parte 2: {len(PAR)} ({len(veces)} claves; {sum(1 for v in veces.values() if v > 1)} repetidas; {len(sin_marcador)} sin marcador en cancha)")
print(f"1. Goles: {len(GOL)} filas en {len(goles)} partidos; sin partido en la parte 2: {len(sin_partido)}; no dan el resultado: {len(distintos)}; partidos con goles sin detalle: {len(sin_detalle)}")
for x in distintos:
    print("   ", x)
for x in sin_detalle:
    print("    sin detalle:", x, res[x])
print(f"2. Formaciones: {len(FOR)} filas, {len(por_club)} formaciones; sin partido: {len(form_sin_partido)}; faltan: {len(falta_form)}; titulares distintos de 11: {len(no11)}; Orden distinto de 1 a 11: {len(orden_mal)}; cambios que no cierran (entró/salió): {len(cambios_mal)}")
for x in falta_form + no11 + orden_mal[:10] + cambios_mal[:10]:
    print("   ", x)
print(f"3. Goles sin autor (el anuario no lo da o es ambiguo; con su nota): {len(sin_autor)}; con autor que no está en la formación: {len(gol_sin_form)}; hechos fuera de sus minutos en cancha: {len(gol_fuera)}")
for x in gol_sin_form[:15] + gol_fuera[:15]:
    print("   ", x)
print(f"4. Jugadores (parte 2): {len(JUG)} filas; en las formaciones o en los goles sin fila en Jugadores: {len(no_en_jug)}")
for x in no_en_jug[:10]:
    print("   ", x)
for c in COL:
    print(f"   {c} distinto: {len(dif[c])}")
    for x in dif[c][:8]:
        print("      ", x)
print(f"5. Goleadores (parte 2): {len(GOLEADORES)} filas; distintos de la hoja Goles: {len(dif_gol)}")
for x in dif_gol[:15]:
    print("   ", x)

# 6. Orden de los titulares
orden = defaultdict(Counter)
for r in FOR:
    if r[7] == "Titular":
        orden[r[6]][r[13]] += 1
print("6. Orden de los titulares (veces) en jugadores conocidos:")
for q in ["FILLOL", "PERNIA", "PERFUMO", "PASSARELLA", "TARANTINI", "GIUSTI, Ricardo", "GALLEGO, Américo", "BOCHINI", "MARADONA, Diego", "HOUSEMAN", "LUQUE, Leopoldo", "MAS, Oscar"]:
    for k in orden:
        if str(k).upper().startswith(q.upper()) and sum(orden[k].values()) >= 20:
            c = orden[k]
            print(f"    {k}: " + ", ".join(f"{o}: {c[o]}" for o in sorted(c) if c[o] >= 3))
total = Counter()
for c in orden.values():
    total[max(c, key=c.get)] += 1
print("    Orden más usado de cada jugador (cuántos):", dict(sorted(total.items())))
