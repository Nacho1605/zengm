# Premios de 1990-1997 con las reglas de 1931-1989 (19/12/2026; el usuario:
# "No puede quedar ningún trofeo sin ganador; además, tienen que seguir las
# mismas reglas que establecimos para los premios 1931-1989, por ejemplo, que
# el MVP sea también el ganador de su premio posicional y aparezca en el
# All-League correspondiente. Corregí eso, con total libertad creativa").
#
# Parte de premios/a-mano.json (las listas del usuario, hasta la 41) y de la
# propuesta de premios de puesto con el puesto de cada temporada
# (premios-puestos-1990-1997.py), con las decisiones de abajo (DECISIONES), y
# controla y arregla las reglas de 1931-1989:
#  1. ningún premio individual sin ganador;
#  2. cada premio de puesto, a uno que jugó ese puesto ese año (el de las
#     tandas: STR F, WNG SF, N10 PG, MID G y SG, FB GF, CB FC y PF);
#  3. el MVP gana el premio de su puesto (el arquero, el Guante) y está en el
#     equipo ideal de su línea (el arquero no: no hay arqueros en los equipos);
#  4. el DPOY, lo mismo: es el mejor de su puesto y va al TOTS-D (el volante,
#     al TOTS-M);
#  4b. el nuevo ganador de un premio de puesto entra a su equipo ideal (como en
#     la revisión de 1931-1989: "si cambian, el MVP y los premios de puesto");
#  5. si el MVP es del campeón, el FMVP es el MVP;
#  6. un premio de puesto por jugador y año;
#  7. en cada equipo ideal (TOTS-D, TOTS-M, TOTS-A y All-Rookie), como mucho 2
#     del mismo club (el club en el que más jugó ese año); cada uno en la línea
#     de su puesto (DEF: FC, PF, GF; MED: G, SG, PG; ATA: SF, F) y en un solo
#     equipo por año;
#  8. el ROY, en el All-Rookie; los dos, solo debutantes;
#  9. el Golden Boot, el que hizo más goles.
# Cuando una regla saca a alguien de un equipo ideal, entra el mejor de esa
# línea por el puntaje de la propuesta (premios-1990-1997.py: OVR del año,
# promedio de El Gráfico, campeón, lista mundial y rankings), con 15 partidos o
# más, que no esté en otro equipo y sin pasar los 2 del mismo club.
#
# No toca premios/a-mano.json: escribe el informe y la lista para
# premios-lista.ts. Uso:
#
#   python3 -I tools/argentina/premios-reglas-1990-1997.py ARCHIVO.json INFORME.md LISTA.txt
import copy
import json
import runpy
import sys
from collections import Counter
from pathlib import Path

ARCHIVO, INFORME, LISTA = sys.argv[1:4]
D = Path(__file__).resolve().parents[2] / "data/argentina"
sys.argv = [sys.argv[0], ARCHIVO, "/dev/null"]
g = runpy.run_path(str(Path(__file__).resolve().parent / "premios-1990-1997.py"))
filas, MIN_PJ, sin = g["filas"], g["MIN_PJ"], g["anuario_eg"].sin_acento
ANIOS = range(1990, 1998)
CAMP = {x["temporada"]: x["campeon"] for x in json.load(open(D / "campeones.json"))["temporadas"]}
AMANO = json.load(open(D / "premios/a-mano.json"))["temporadas"]

PUESTO = {"STR": ("F",), "WNG": ("SF",), "N10": ("PG",), "MID": ("G", "SG"), "FB": ("GF",), "CB": ("FC", "PF"), "Golden Glove": ("C",)}
DE_PUESTO = {p: k for k, ps in PUESTO.items() for p in ps}
LINEA = {"C": "ARQ", "FC": "DEF", "PF": "DEF", "GF": "DEF", "G": "MED", "SG": "MED", "PG": "MED", "SF": "ATA", "F": "ATA"}
EQUIPO = {"DEF": "TOTS-D", "MED": "TOTS-M", "ATA": "TOTS-A"}
INDIVIDUALES = ["BDO", "FMVP", "DPOY", "Golden Boot", "Playmaker Award", "Golden Glove", "ROY", "SUB", "MIP", "STR", "WNG", "N10", "MID", "FB", "CB"]
EQUIPOS = ["TOTS-D", "TOTS-M", "TOTS-A", "All-Rookie"]

# Las decisiones (premio de puesto: el nuevo ganador y el porqué). De la
# propuesta del 19/12/2026 (premios/listas/propuesta-2026-12-19-puestos-1990-1996.txt),
# con estos cambios: el STR de 1993 queda con Medina Bello (es el MVP: regla
# 3); el STR de 1996, a Flores (jugó 33 partidos; Francescoli, apenas por
# delante en el puntaje, es tu SUB de ese año, con 20); y los WNG de 1992 y
# 1996, que en la propuesta quedaban sin ganador, a Ortega.
DECISIONES = {
    (1991, "WNG"): ("Carlos Alfaro Moreno", "el mejor puntero del año (E. F. González jugó de centrodelantero)"),
    (1991, "N10"): ("Rubén Paz", "jugó de enganche ese año; Borghi, de volante"),
    (1991, "MID"): ("Claudio Borghi", "jugó de volante ese año; Paz, de enganche"),
    (1992, "WNG"): ("Ariel Arnaldo Ortega", "el mejor puntero del año, con 14 partidos (nadie jugó de puntero 15 o más; el que sigue, Sponton, 8): no puede quedar vacío"),
    (1992, "MID"): ("José María Bianco", "el mejor volante del año (Paz jugó de enganche)"),
    (1993, "WNG"): ("Jorge Orlando López", "el mejor puntero del año (S. Martínez jugó de centrodelantero)"),
    (1993, "MID"): ("Gustavo Miguel Zapata", "el mejor volante del año (Gorosito jugó de enganche)"),
    (1993, "FB"): ("José Alberto Batista", "el mejor lateral del año (Trotta jugó de central)"),
    (1993, "CB"): ("Roberto Trotta", "con su puesto de ese año (central) supera a Barrios"),
    (1994, "WNG"): ("Ariel Arnaldo Ortega", "el mejor puntero del año (S. Martínez jugó de centrodelantero)"),
    (1994, "STR"): ("Sergio Daniel Martínez", "de centrodelantero supera a Crespo (y es el Golden Boot)"),
    (1995, "WNG"): ("Ariel Arnaldo Ortega", "el mejor puntero del año (Flores jugó de centrodelantero)"),
    (1995, "N10"): ("Alberto Márcico", "el mejor enganche del año (Palma jugó de volante)"),
    (1995, "MID"): ("Omar Arnaldo Palma", "de volante supera a Galetto"),
    (1996, "WNG"): ("Ariel Arnaldo Ortega", "puntero en todas sus otras temporadas (1992-1995 y 1997); en 1996 El Gráfico lo pone de enganche. El único puntero de ese año con partidos, Sponton, tiene 14 y OVR 55: no puede quedar vacío"),
    (1996, "STR"): ("José Oscar Flores", "de centrodelantero supera a Artime; Francescoli, apenas por delante, es tu SUB de ese año (20 partidos), y Flores jugó 33"),
}
# Puesto del año que manda el premio (el armado ya lo hace: un premio de puesto
# manda sobre el puesto de ese año)
PUESTO_POR_DECISION = {(1996, "Ariel Arnaldo Ortega"): "SF"}

# Clubes de la lista 41 con pocos partidos: el club de los equipos ideales y
# del tope de 2 es el que más jugó (Monserrat, 33 en RIV y 1 en SLO)


def fila_de(s, w):
    xs = [r for r in filas.values() if r["s"] == s and sin(r["nombre"]) == sin(w["nombre"])]
    if len(xs) > 1 and w.get("nac"):
        xs = [r for r in xs if r["nac"] == w["nac"]] or xs
    if len(xs) > 1 and w.get("club"):
        xs = [r for r in xs if w["club"] in r["clubes"]] or xs
    if len(xs) != 1:
        raise SystemExit(f"{s}: {w['nombre']} ({w.get('club')}): {len(xs)} filas en las tandas")
    return xs[0]


def pos_de(s, r):
    return PUESTO_POR_DECISION.get((s, r["nombre"]), r["pos"])


def clave_orden(r):
    return (-r["puntaje"], -r["ovr"], r["nombre"])


T = {s: {x["premio"]: [dict(w) for w in x["ganadores"]] for x in AMANO[str(s)]} for s in ANIOS}
ANTES = copy.deepcopy(T)
cambios = {s: [] for s in ANIOS}  # (premio, texto)


def gan(s, premio):
    return [fila_de(s, w) for w in T[s].get(premio, [])]


def club_escrito(s, r):
    # el club que ya le escribiste ese año en otro premio (Borghi 1991, UNI)
    for ws in T[s].values():
        for w in ws:
            if w["nombre"] == r["nombre"] and w.get("club") in r["clubes"]:
                return w["club"]
    return r["club"]


def poner(s, premio, r, porque, club=None):
    club = club or club_escrito(s, r)
    viejo = [w["nombre"] for w in T[s].get(premio, [])]
    T[s][premio] = [{"nombre": r["nombre"], "club": club or r["club"]} | ({"nac": r["nac"]} if sum(1 for x in filas.values() if x["s"] == s and x["nombre"] == r["nombre"]) > 1 else {})]
    if viejo != [r["nombre"]]:
        cambios[s].append((premio, f"{', '.join(viejo) or '(vacío)'} → **{r['nombre']}** ({club or r['club']}): {porque}"))


def por_nombre(s, nombre):
    xs = [r for r in filas.values() if r["s"] == s and r["nombre"] == nombre]
    assert len(xs) == 1, (s, nombre, len(xs))
    return xs[0]


# 1. Las decisiones de los premios de puesto
for (s, premio), (nombre, porque) in DECISIONES.items():
    poner(s, premio, por_nombre(s, nombre), porque)

for s in ANIOS:
    E = [r for r in filas.values() if r["s"] == s and r["pj"] >= MIN_PJ and "puntaje" in r]
    # 2. Ningún premio sin ganador: el SUB de 1992 (las fichas de 1991-92 dan
    # los cambios: el que más entró desde el banco que fue titular, con 10
    # partidos o más, por el puntaje)
    if "SUB" not in T[s]:
        R = [r for r in filas.values() if r["s"] == s and "puntaje" in r]
        # (sin los que ya tienen un premio individual ese año: Ortega, el
        # primero, es el WNG)
        ya = {w["nombre"] for p in INDIVIDUALES for w in T[s].get(p, [])}
        sub = sorted((r for r in R if r["pj"] >= 10 and r["titular"] * 2 < r["pj"] and r["pos"] != "C" and r["nombre"] not in ya), key=clave_orden)
        poner(s, "SUB", sub[0], f"el mejor de los que entraron desde el banco más veces de las que fueron titulares ({sub[0]['pj'] - sub[0]['titular']} de {sub[0]['pj']} partidos), sin contar a los que ya tienen otro premio individual ese año (Ortega, el primero, es el WNG)")
    # 3 y 4. MVP y DPOY: el premio de su puesto
    for premio in ("BDO", "DPOY"):
        r = gan(s, premio)[0]
        pp = DE_PUESTO[pos_de(s, r)]
        if r["nombre"] not in [x["nombre"] for x in gan(s, pp)]:
            poner(s, pp, r, f"es el {'MVP' if premio == 'BDO' else 'DPOY'} del año: gana también el premio de su puesto")
    # 5. FMVP = MVP si el MVP es del campeón
    mvp = gan(s, "BDO")[0]
    if CAMP[s] in mvp["clubes"] and gan(s, "FMVP")[0]["nombre"] != mvp["nombre"]:
        poner(s, "FMVP", mvp, "el MVP es del campeón")

# 6 y 7. Equipos ideales
def arreglar_equipo(s, eq):
    E = [r for r in filas.values() if r["s"] == s and r["pj"] >= MIN_PJ and "puntaje" in r]
    miembros = gan(s, eq)
    lin = {v: k for k, v in EQUIPO.items()}.get(eq)
    protegidos = set()
    for premio in ("BDO", "DPOY"):
        r = gan(s, premio)[0]
        if LINEA[pos_de(s, r)] == lin:
            protegidos.add(r["clave"])
    por_que = {}
    for premio in ("BDO", "DPOY"):
        r = gan(s, premio)[0]
        por_que.setdefault(r["clave"], "es el MVP del año" if premio == "BDO" else "es el DPOY del año")
    # el FMVP, si ya estaba, tampoco sale (José Horacio Basualdo 1993)
    fm = gan(s, "FMVP")[0]
    if fm["clave"] in {m["clave"] for m in miembros}:
        protegidos.add(fm["clave"])
    # los nuevos ganadores de puesto (DECISIONES) entran a su equipo ideal, como
    # en la revisión de 1931-1989 (premios-combinada.py: "si cambian, el MVP y
    # los premios de puesto")
    for (s_, premio), (nombre, _) in DECISIONES.items():
        r = por_nombre(s, nombre) if s_ == s else None
        if r and LINEA[pos_de(s, r)] == lin and T[s][premio][0]["nombre"] == nombre:
            protegidos.add(r["clave"])
            por_que.setdefault(r["clave"], f"nuevo ganador del {premio}: entra a su equipo ideal")
    # los de los premios de su línea, si ya estaban, no salen
    for premio in PUESTO:
        for r in gan(s, premio):
            if LINEA[pos_de(s, r)] == lin and r["clave"] in {m["clave"] for m in miembros}:
                protegidos.add(r["clave"])
    otros = {m["clave"] for e in EQUIPO.values() if e != eq for m in gan(s, e)}
    motivos = []
    # el MVP o el DPOY que falta entra
    for clave in protegidos - {m["clave"] for m in miembros}:
        r = filas[(s, clave)]
        miembros.append(r)
        motivos.append((r, None, por_que.get(clave, "tiene el premio de su línea")))
    # fuera de su línea, o en dos equipos (sale del que no es su línea)
    for m in list(miembros):
        if lin and LINEA[pos_de(s, m)] != lin:
            miembros.remove(m)
            motivos.append((None, m, f"jugó de {pos_de(s, m)} ese año: no es de la línea del {eq}"))
    # más de 2 del mismo club: sale el de menos puntaje que no esté protegido
    while True:
        cuenta = Counter(m["club"] for m in miembros)
        club = next((c for c, n in cuenta.items() if n > 2), None)
        if club is None:
            break
        sale = min((m for m in miembros if m["club"] == club and m["clave"] not in protegidos), key=lambda m: (m["puntaje"], m["ovr"]))
        miembros.remove(sale)
        motivos.append((None, sale, f"tercero de {club} (como mucho 2 del mismo club)"))
    # si sobran (entró el MVP o el DPOY), sale el de menos puntaje sin proteger
    while len(miembros) > 5:
        sale = min((m for m in miembros if m["clave"] not in protegidos), key=lambda m: (m["puntaje"], m["ovr"]))
        miembros.remove(sale)
        motivos.append((None, sale, "dejó su lugar (el de menos puntaje de los que no tienen premio de su línea)"))
    # los lugares libres: el mejor de la línea
    while len(miembros) < 5:
        cuenta = Counter(m["club"] for m in miembros)
        if eq == "All-Rookie":
            cands = [r for r in filas.values() if r["s"] == s and r["debut"] and r["pj"] >= 10 and "puntaje" in r]
        else:
            cands = [r for r in E if LINEA[pos_de(s, r)] == lin and r["clave"] not in otros]
        cands = [r for r in cands if r["clave"] not in {m["clave"] for m in miembros} and cuenta[r["club"]] < 2]
        entra = sorted(cands, key=clave_orden)[0]
        miembros.append(entra)
        motivos.append((entra, None, "el mejor de la línea que quedaba (puntaje de la propuesta)"))
    if motivos:
        viejo = [w["nombre"] for w in T[s][eq]]
        clubes = {w["nombre"]: w["club"] for w in T[s][eq]}
        # el club: el que escribiste, si ya estaba; el de más partidos, si entra
        T[s][eq] = [{"nombre": m["nombre"], "club": clubes.get(m["nombre"], m["club"])} | ({"nac": m["nac"]} if sum(1 for x in filas.values() if x["s"] == s and x["nombre"] == m["nombre"]) > 1 else {}) for m in miembros]
        txt = "; ".join((f"entra **{a['nombre']}** ({a['club']}, {a['pos']}, {a['puntaje']:.1f})" if a else f"sale **{b['nombre']}** ({b['club']}, {b['pos']}, {b['puntaje']:.1f})") + f": {t}" for a, b, t in motivos)
        cambios[s].append((eq, f"{', '.join(viejo)} → {', '.join(w['nombre'] for w in T[s][eq])}. {txt}"))


for s in ANIOS:
    for eq in EQUIPOS:
        if eq == "All-Rookie":
            # ROY en el All-Rookie y solo debutantes
            roy = gan(s, "ROY")[0]
            miembros = gan(s, eq)
            malos = [m for m in miembros if not m["debut"]]
            if roy["nombre"] not in [m["nombre"] for m in miembros] or malos or max(Counter(m["club"] for m in miembros).values()) > 2:
                arreglar_equipo(s, eq)
            continue
        arreglar_equipo(s, eq)

# 8 y 9. Controles finales (deben dar 0)
problemas = []
for s in ANIOS:
    for premio in INDIVIDUALES:
        if len(T[s].get(premio, [])) != 1:
            problemas.append(f"{s} {premio}: {len(T[s].get(premio, []))} ganadores")
    for premio, ps in PUESTO.items():
        r = gan(s, premio)[0]
        if pos_de(s, r) not in ps:
            problemas.append(f"{s} {premio}: {r['nombre']} jugó de {pos_de(s, r)}")
    deps = Counter(gan(s, p)[0]["nombre"] for p in PUESTO)
    problemas += [f"{s}: {n} con dos premios de puesto" for n, k in deps.items() if k > 1]
    for premio in ("BDO", "DPOY"):
        r = gan(s, premio)[0]
        if r["nombre"] != gan(s, DE_PUESTO[pos_de(s, r)])[0]["nombre"]:
            problemas.append(f"{s} {premio} {r['nombre']}: sin el premio de su puesto")
        lin = LINEA[pos_de(s, r)]
        if lin != "ARQ" and r["nombre"] not in [m["nombre"] for m in gan(s, EQUIPO[lin])]:
            problemas.append(f"{s} {premio} {r['nombre']}: fuera del {EQUIPO[lin]}")
    for (s_, premio), (nombre, _) in DECISIONES.items():
        if s_ == s:
            r = por_nombre(s, nombre)
            if nombre not in [m["nombre"] for m in gan(s, EQUIPO[LINEA[pos_de(s, r)]])]:
                problemas.append(f"{s} {premio} {nombre}: fuera de su equipo ideal")
    mvp = gan(s, "BDO")[0]
    if CAMP[s] in mvp["clubes"] and gan(s, "FMVP")[0]["nombre"] != mvp["nombre"]:
        problemas.append(f"{s}: el MVP es del campeón y el FMVP es otro")
    if CAMP[s] not in gan(s, "FMVP")[0]["clubes"]:
        problemas.append(f"{s}: el FMVP no jugó en el campeón")
    todos = Counter()
    for eq in EQUIPOS:
        ms = gan(s, eq)
        if len(ms) != 5:
            problemas.append(f"{s} {eq}: {len(ms)} jugadores")
        for c, k in Counter(m["club"] for m in ms).items():
            if k > 2:
                problemas.append(f"{s} {eq}: {k} de {c}")
        if eq != "All-Rookie":
            todos.update(m["nombre"] for m in ms)
            problemas += [f"{s} {eq}: {m['nombre']} jugó de {pos_de(s, m)}" for m in ms if EQUIPO.get(LINEA[pos_de(s, m)]) != eq]
        else:
            problemas += [f"{s} All-Rookie: {m['nombre']} no es debutante" for m in ms if not m["debut"]]
    problemas += [f"{s}: {n} en {k} equipos" for n, k in todos.items() if k > 1]
    if gan(s, "ROY")[0]["nombre"] not in [m["nombre"] for m in gan(s, "All-Rookie")] or not gan(s, "ROY")[0]["debut"]:
        problemas.append(f"{s}: el ROY no es debutante o no está en el All-Rookie")
    goleador = max((r for r in filas.values() if r["s"] == s), key=lambda r: (r["goles"], -r["pj"]))
    gb = gan(s, "Golden Boot")[0]
    if gb["goles"] < goleador["goles"]:
        problemas.append(f"{s} Golden Boot: {gb['nombre']} {gb['goles']} goles; {goleador['nombre']} {goleador['goles']}")
    # MIP: que haya subido
    mip = gan(s, "MIP")[0]
    a = filas.get((s - 1, mip["clave"]))
    if a and a["ovr"] >= mip["ovr"]:
        problemas.append(f"{s} MIP {mip['nombre']}: no subió ({a['ovr']} → {mip['ovr']})")

# Informe y lista
L = ["# Premios 1990-1997 con las reglas de 1931-1989 (19/12/2026)", "",
     "Pedido del usuario: \"No puede quedar ningún trofeo sin ganador; además, tienen que seguir las mismas reglas que establecimos para los premios 1931-1989, "
     "por ejemplo, que el MVP sea también el ganador de su premio posicional y aparezca en el All-League correspondiente. Corregí eso, con total libertad creativa\". "
     "Lo arma `tools/argentina/premios-reglas-1990-1997.py` (las reglas, en su encabezado) sobre tus listas 40 y 41 y la propuesta de premios de puesto del 19/12. "
     "El puntaje de cada jugador es el de la propuesta (`premios-1990-1997.py`).", ""]
n = 0
for s in ANIOS:
    if cambios[s]:
        L += [f"## {s}", ""]
        for premio, txt in cambios[s]:
            L.append(f"- **{premio}**: {txt}")
            n += 1
        L.append("")
L += ["## Controles", "", f"- Reglas 1 a 9 en las 8 temporadas: {len(problemas)} problemas." + ("" if not problemas else " " + "; ".join(problemas)), ""]
Path(INFORME).write_text("\n".join(L), encoding="utf8")
corto = {"BDO": "MVP", "Golden Boot": "GoldenBoot", "Playmaker Award": "PlaymakerAward", "Golden Glove": "GoldenGlove", "TOTS-D": "TOTSD", "TOTS-M": "TOTSM", "TOTS-A": "TOTSA", "All-Rookie": "AllRookie"}
out = []
for s in ANIOS:
    ps = [p for p in T[s] if T[s][p] != ANTES[s].get(p)]
    if not ps:
        continue
    out.append(f"PREMIOS {s}")
    for p in ps:
        out.append(f"{corto.get(p, p)}: " + "; ".join(f"{w['nombre']}" + (f" ({w['nac']})" if w.get("nac") else "") + f" ({w['club']})" for w in T[s][p]))
    out.append("")
Path(LISTA).write_text("\n".join(out), encoding="utf8")
print(f"{INFORME}: {n} cambios; {len(problemas)} problemas")
for p in problemas:
    print("  -", p)
