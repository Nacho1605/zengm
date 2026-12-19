# Candidatos a los premios de 1990-1997 (19/12/2026; el usuario: "Prepará un
# MD con posibles premiados para el período (cinco base para cada premio, más
# menciones honoríficas)"). Como premios-1967-1989.py: no toca el archivo ni
# premios/a-mano.json; el usuario elige.
#
# Uso:
#   python3 -I tools/argentina/premios-1990-1997.py ARCHIVO.json SALIDA.md [--anios 1997]
#
# ARCHIVO.json: un armado con 1990-1997 (de él salen solo las asistencias, que
# son estimadas). Lo demás, de las tandas (historicos/tanda-*.json: OVR de cada
# temporada, con el promedio de El Gráfico adentro; partidos, titulares y
# goles de los anuarios), de la planilla de El Gráfico (promedio y rankings),
# de las tablas del año y de campeones.json. El algoritmo está explicado en el
# MD, en el mismo orden que el código.
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import anuario_eg  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "data/argentina"
ARCHIVO, SALIDA = sys.argv[1], sys.argv[2]
# --anios 1997 (o 1996,1997): solo esos años en el informe (desde el
# 19/12/2026, la propuesta de 1997 con los 10 que volvieron de la pausa); las
# cuentas son las mismas (cada año contra los suyos)
SOLO = {int(x) for x in sys.argv[sys.argv.index("--anios") + 1].split(",")} if "--anios" in sys.argv else None
PLANILLA = D / "tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx"
ANIOS = range(1990, 1998)
MIN_PJ = 15  # para entrar en un premio (la mitad larga de un torneo)
MENCION = 1.5  # menciones: a menos de esto del quinto (o del último del quinteto suplente)
MAX_MENCIONES = 6
K_DEF = 8.0  # puntos por cada gol en contra menos cada partido que el promedio del año
LINEA = {"C": "ARQ", "FC": "DEF", "PF": "DEF", "GF": "DEF", "G": "MED", "SG": "MED", "PG": "MED", "SF": "ATA", "F": "ATA"}

# 1. Cada temporada de cada jugador, de las tandas
filas = {}  # (s, clave) -> dict
for f in sorted((D / "historicos").glob("tanda-*.json")):
    for e in json.load(open(f))["jugadores"]:
        clave = f"{e['anuario']} ({e['nacimiento']})"
        temp = {t["temporada"]: t for t in e["temporadas"]}
        carrera = defaultdict(list)
        for c in e.get("carrera", []):
            carrera[c["temporada"]].append(c)
        primera = min(carrera) if carrera else None
        for s in range(1989, 1998):
            if s not in temp or s not in carrera:
                continue
            cs = carrera[s]
            club = max(cs, key=lambda c: c["pj"])["club"]
            pos = temp[s].get("posEG") or e["pos"]
            filas[(s, clave)] = {
                "s": s, "clave": clave, "anuario": e["anuario"], "nombre": f"{e['nombre']} {e['apellido']}".strip(),
                "nac": e["nacimiento"], "ovr": temp[s]["ovr"], "pos": pos, "linea": LINEA[pos], "club": club,
                "clubes": [c["club"] for c in cs], "pj": sum(c["pj"] for c in cs), "titular": sum(c.get("titular", 0) for c in cs),
                "goles": sum(c.get("goles", 0) for c in cs), "debut": primera == s and e.get("tanda") != "x",
            }

# 2. El promedio de El Gráfico de la temporada (la planilla y, en 1991-92, las
# fichas de partido) y los rankings de la revista
filas_eg, personas_eg, _ = anuario_eg.leer(PLANILLA)
ENL = json.load(open(D / "historicos/eg-enlaces.json"))["enlaces"]
por_club = {(r["s"], c, r["anuario"]): k for k, r in filas.items() for c in r["clubes"]}


def de_eg(s, abrev, nombre):
    # (desde el 19/12/2026, con todas las formas del nombre: leer() sin los
    # nombres de 1967-1989 elige otra forma que eg-enlaces.json, y a los que la
    # planilla escribe de dos maneras, "BENITEZ, Ramón Arsenio" y "BENITEZ,
    # Arsenio Ramón", no les llegaba el promedio; el usuario: "Te olvidaste
    # completamente, por momentos, de los puntajes de El Gráfico")
    formas = [nombre] + sorted(personas_eg.get(nombre, {}).get("formas", set()) - {nombre})
    for n in formas:
        for a in (n, ENL.get(n, {}).get("anuario")):
            if a and (s, abrev, a) in por_club:
                return por_club[(s, abrev, a)]
    return None


prom = defaultdict(lambda: [0.0, 0])
for f in filas_eg:
    k = de_eg(f["temporada"], f["abrev"], f["jugador"])
    if k and "prom" in f:
        prom[k][0] += f["prom"] * f["calif"]
        prom[k][1] += f["calif"]
for k, (sm, n) in prom.items():
    filas[k]["prom"] = sm / n
    filas[k]["calif"] = n

clubes_eg = json.load(open(D / "clubes-anuarios.json"))["clubes"]
wb = openpyxl.load_workbook(PLANILLA, read_only=True, data_only=True)
RANK = defaultdict(list)  # clave -> [(texto, bonus)]
# El lugar de cada uno: el orden de las filas en su lista (el "Orden" de la
# planilla es el casillero: el puesto en el equipo ideal, la línea en el
# ranking por puesto; en el top ten viene vacío)
lugar = Counter()
for r in wb["Rankings"].iter_rows(min_row=2, values_only=True):
    if not r[0]:
        continue
    s = anuario_eg.temporada(r[0])
    lista = r[2]
    grupo = (r[0], r[1], lista) if lista in ("Top ten", "Mejor de cada club") else (r[0], r[1], lista, r[3], r[4])
    lugar[grupo] += 1
    orden = r[4] if lista.startswith(("Ranking por puesto", "Mejores por puesto")) and isinstance(r[4], int) else lugar[grupo]
    abrev = clubes_eg.get(r[7])
    nombre = next(iter(n for n, p in personas_eg.items() if r[5] in p["formas"]), r[5])
    k = de_eg(s, abrev, nombre)
    if not k:
        continue
    if lista == "Top ten":
        RANK[k].append((f"top ten del {r[1].replace('Temporada ', '')} ({orden}.º)", 1.5 if orden <= 3 else 1.0))
    elif lista.startswith("Equipo ideal") and orden == 1:
        RANK[k].append((f"equipo ideal del {r[1]}", 1.0))
    elif lista.startswith(("Ranking por puesto", "Mejores por puesto")) and orden <= 2:
        RANK[k].append((f"{orden}.º de su puesto en {r[1].replace('Temporada ', '')}", 1.0 if orden == 1 else 0.5))
    elif lista == "Mejor de cada club":
        RANK[k].append((f"mejor de su club en el {r[1]}", 0.5))
# 1991-92 no tiene esas hojas (los rankings de la revista están como texto en
# tablas-historicas/fuente/1991-92/): el top ten por el promedio de las fichas
cal92 = [r for r in filas.values() if r["s"] == 1992 and r.get("calif", 0) >= 20]
for i, r in enumerate(sorted(cal92, key=lambda r: -r["prom"])[:10]):
    RANK[(1992, r["clave"])].append((f"top ten del año por el promedio de las fichas ({i + 1}.º)", 1.5 if i < 3 else 1.0))

# 3. El club: puntos y goles en contra del año (todos sus torneos), campeón y
# subcampeón
CAMP = {x["temporada"]: x for x in json.load(open(D / "campeones.json"))["temporadas"]}
TABLA = {}
for s in ANIOS:
    t = json.load(open(D / f"tablas-historicas/{s}.json"))
    acc = defaultdict(Counter)
    for tor in t.get("torneos", [t]):
        for x in tor["filas"]:
            g = x["general"]
            acc[x["abbrev"]].update({"pj": g["pj"], "pts": g.get("pts", 2 * g["g"] + g["e"]), "gc": g["gc"], "gf": g["gf"]})
    gc = {c: v["gc"] / v["pj"] for c, v in acc.items()}
    media = sum(gc.values()) / len(gc)
    orden = sorted(acc, key=lambda c: (-acc[c]["pts"], -(acc[c]["gf"] - acc[c]["gc"])))
    TABLA[s] = {c: {"lugar": orden.index(c) + 1, "gcpp": gc[c], "defensa": (media - gc[c]) * K_DEF} for c in acc}

# 4. La lista mundial (BigSoccer): desde 1986 la lista N es nuestra temporada N
MUNDIAL = json.load(open(D / "premios/fuente/lista-mundial-1920-1994.json"))["anios"]
NOM = defaultdict(list)
for N in ANIOS:
    for j in MUNDIAL.get(str(N), {}).get("jugadores", []):
        if j.get("liga") != "ARG":
            continue
        ap = anuario_eg.sin_acento(j["apellido"])
        ks = [k for k, r in filas.items() if r["s"] == N and anuario_eg.sin_acento(r["anuario"].partition(",")[0]) == ap and r["pj"] >= MIN_PJ]
        if len(ks) == 1:
            NOM[ks[0]].append(N)

# 5. Las asistencias (estimadas, del archivo armado)
liga = json.load(open(ARCHIVO))
ABBR = {t["tid"]: t["abbrev"] for t in liga["teams"]}
AST = {}
por_nombre = defaultdict(list)
for k, r in filas.items():
    por_nombre[(anuario_eg.sin_acento(r["nombre"]), r["nac"])].append(k)
for p in liga["players"]:
    if p.get("tid") != -3:
        continue
    n = anuario_eg.sin_acento(f"{p.get('firstName', '')} {p.get('lastName', '')}".strip())
    for st in p.get("stats", []):
        if st.get("playoffs") or not 1990 <= st["season"] <= 1997:
            continue
        for k in por_nombre.get((n, p["born"]["year"]), []):
            if k[0] == st["season"]:
                AST[k] = AST.get(k, 0) + st.get("ast", 0)

# 6. El puntaje de cada candidato. Desde el 19/12/2026 (el usuario: "Te
# olvidaste completamente, por momentos, de los puntajes de El Gráfico"), el
# promedio de El Gráfico suma aparte, además de lo que ya pesa en el OVR:
# K_EG puntos por cada desvío sobre los de su línea ese año (10 partidos
# calificados o más; con menos, se acerca a la media). 1996-97 no tiene
# promedios.
K_EG = 2.0
K_CAL = 5
por_linea = defaultdict(list)
for r in filas.values():
    if r.get("calif", 0) >= 10:
        por_linea[(r["s"], r["linea"])].append(r["prom"])
for r in filas.values():
    xs = por_linea.get((r["s"], r["linea"]), [])
    if "prom" in r and len(xs) >= 5:
        mu = sum(xs) / len(xs)
        sd = (sum((x - mu) ** 2 for x in xs) / len(xs)) ** 0.5 or 1
        peso = r["calif"] / (r["calif"] + K_CAL)
        r["zEG"] = (r["prom"] - mu) / sd * peso
        r["bEG"] = K_EG * r["zEG"]
for k, r in filas.items():
    if r["s"] not in TABLA:
        continue
    c = CAMP.get(r["s"], {})
    extra = []
    if r["club"] == c.get("campeon"):
        extra.append(("campeón", 2.0))
    elif r["club"] in c.get("subcampeon", []):
        extra.append(("subcampeón", 1.0))
    if k in NOM:
        extra.append(("lista mundial", 3.0))
    eg = sorted(RANK.get(k, []), key=lambda x: -x[1])
    b_eg = min(sum(b for _, b in eg), 2.5)
    r["extra"] = extra + ([(", ".join(t for t, _ in eg), b_eg)] if eg else [])
    r["puntaje"] = r["ovr"] + sum(b for _, b in extra) + b_eg + r.get("bEG", 0.0)
    r["defensa"] = TABLA[r["s"]].get(r["club"], {}).get("defensa", 0.0)
    r["ast"] = AST.get(k)


def ficha(r, mas=""):
    t = f"{r['nombre']} ({r['club']}, {r['pos']}) — OVR {r['ovr']}, {r['pj']} PJ"
    if r["goles"]:
        t += f", {r['goles']} goles"
    if "prom" in r:
        t += f", promedio EG {r['prom']:.2f} ({r['calif']})" + (f" [{r['bEG']:+.1f}]" if "bEG" in r else "")
    if mas:
        t += f", {mas}"
    if r.get("extra"):
        t += "; " + "; ".join(x for x, _ in r["extra"])
    return t


def ranking(cands, clave, n=5, margen=MENCION, mas=lambda r: ""):
    cands = sorted(cands, key=lambda r: (-clave(r), -r["ovr"], r["nombre"]))
    base = cands[:n]
    if not base:
        return ["- (nadie)"]
    corte = clave(base[-1]) - margen
    men = [r for r in cands[n:] if clave(r) >= corte][:MAX_MENCIONES]
    L = [f"{i + 1}. {ficha(r, mas(r))}" for i, r in enumerate(base)]
    if men:
        L.append("   - Menciones: " + "; ".join(f"{r['nombre']} ({r['club']}, {clave(r):.1f}" + (f", EG {r['prom']:.2f}" if "prom" in r else "") + ")" for r in men))
    return L


def quintetos(cands, clave, n=5):
    """Titular y suplente: los mejores, como mucho 2 del mismo club en cada uno."""
    cands = sorted(cands, key=lambda r: (-clave(r), -r["ovr"], r["nombre"]))
    usados, L = set(), []
    for titulo in ("Titular", "Suplente"):
        q, por = [], Counter()
        for r in cands:
            if r["clave"] in usados or por[r["club"]] >= 2:
                continue
            q.append(r)
            por[r["club"]] += 1
            usados.add(r["clave"])
            if len(q) == n:
                break
        L.append(f"- {titulo}: " + "; ".join(f"{r['nombre']} ({r['club']}, {r['pos']}, {clave(r):.1f})" for r in q))
    resto = [r for r in cands if r["clave"] not in usados]
    if resto and len(usados) >= 2 * n:
        ult = min(clave(r) for r in cands if r["clave"] in usados)
        men = [r for r in resto if clave(r) >= ult - MENCION][:MAX_MENCIONES]
        if men:
            L.append("- Menciones: " + "; ".join(f"{r['nombre']} ({r['club']}, {clave(r):.1f})" for r in men))
    return L


P = lambda r: r["puntaje"]
L = [f"# Posibles premiados {'-'.join(str(x) for x in sorted(SOLO)) if SOLO else '1990-1997'} (propuesta, 19/12/2026)", "",
     "Pedido del usuario: \"Prepará un MD con posibles premiados para el período (cinco base para cada premio, más menciones honoríficas)\". "
     f"Lo arma `tools/argentina/premios-1990-1997.py` con el borrador {Path(ARCHIVO).name.replace('BBGM_Argentina_2026_', '').replace('_futbol.json', '')} (1991-92 ya cargada; desde el borrador v.3.8.0.4, también los 10 que volvieron de la pausa: Riquelme, Verón, Palermo, Salas, Ibarra...). No toca el archivo: elegís vos y, "
     "cuando quieras, se pasa como lista (`premios-lista.ts`).", "",
     "## El algoritmo", "",
     f"1. Cada temporada de cada jugador, de las tandas: el OVR del año (contra los de su línea ese año, con el promedio de El Gráfico adentro), el puesto del año, partidos, titulares y goles de los anuarios (1991-92, de las fichas de partido). Entran los de {MIN_PJ} partidos o más (en el SUB, 10).",
     "2. Más, en el puntaje: campeón del año +2, subcampeón +1; lista mundial de BigSoccer +3 (solo 1990-1994: en 1991, Batistuta y Ruggeri); rankings de El Gráfico, como mucho +2,5 en total: top ten +1,5 (1.º a 3.º) o +1; equipo ideal del torneo (primero de su puesto) +1; 1.º de su puesto en la temporada +1 (2.º +0,5); mejor de su club en un torneo +0,5. 1991-92 no tiene esas hojas: su top ten sale del promedio de las fichas (20 partidos calificados o más).",
     f"3. Menciones honoríficas: los que quedan a menos de {MENCION} puntos del quinto (como mucho {MAX_MENCIONES}).",
     "4. Por premio:",
     "   - **MVP (Ballon d'Or):** el puntaje, cualquier puesto.",
     "   - **FMVP:** tres nombres, los de más puntaje del campeón del año.",
     f"   - **DPOY:** arqueros, defensores y pivotes (C, FC, PF, GF, G): puntaje + la valla de su club ({K_DEF:g} puntos por cada gol en contra por partido menos que el promedio del año). Regla: el DPOY es el mejor de su puesto ese año (arquero → Guante; central → CB; lateral → FB; pivote → MID) y va al TOTS-D, o al TOTS-M si es volante.",
     "   - **Golden Glove:** arqueros, puntaje + valla.",
     "   - **Golden Boot:** los goles (empate: menos partidos). Menciones: a 2 goles del quinto.",
     "   - **Playmaker:** las asistencias del archivo (estimadas por puesto y goles, en la escala del motor de básquet: no hay pases de gol en los anuarios; solo una guía). Menciones: a 2 del quinto.",
     "   - **De puesto:** STR (F), WNG (SF), N10 (PG), MID (G y SG), FB (GF), CB (FC y PF), por el puntaje.",
     "   - **TOTS-A, TOTS-M, TOTS-D y All-Rookie:** dos quintetos (titular y suplente), como mucho 2 del mismo club en cada uno.",
     "   - **ROY y All-Rookie:** solo debutantes estrictos (su primera temporada en la liga).",
     "   - **SUB:** en 1991-92, los que entraron desde el banco más veces de las que fueron titulares (10 partidos o más: las fichas dan los cambios). Los otros años, por los partidos sin calificación de El Gráfico (en 1991-92, 96 de cada 100 fueron entrando desde el banco y 43 de cada 100 entradas no tuvieron calificación): los que entraron en la mitad de sus partidos o más, de un solo club y solo en los clubes con puntajes en el 85 % de sus partidos o más (hay páginas sin promedios). 1996-97 no tiene calificaciones: sin SUB.",
     f"   - **Puntajes de El Gráfico:** además de lo que pesan en el OVR, suman aparte {K_EG:g} puntos por cada desvío sobre los de su línea ese año (entre corchetes en cada ficha).",
     "   - **MIP:** lo que subió el OVR contra el año anterior (15 partidos o más en los dos).", ""]

for s in ANIOS:
    if SOLO and s not in SOLO:
        continue
    R = [r for r in filas.values() if r["s"] == s and "puntaje" in r]
    E = [r for r in R if r["pj"] >= MIN_PJ]
    c = CAMP[s]
    L += [f"## {s} ({c['torneo']}; campeón {c['campeon']}, subcampeón {', '.join(c['subcampeon'])})", ""]
    L += ["### MVP (Ballon d'Or)", ""] + ranking(E, P) + [""]
    L += ["### FMVP (tres nombres)", ""] + ranking([r for r in E if r["club"] == c["campeon"]], P, n=3) + [""]
    dpoy = [r for r in E if r["pos"] in ("C", "FC", "PF", "GF", "G")]
    L += ["### DPOY", ""] + ranking(dpoy, lambda r: r["puntaje"] + r["defensa"], mas=lambda r: f"valla del club {TABLA[s][r['club']]['gcpp']:.2f} por partido") + [""]
    L += ["### Golden Glove", ""] + ranking([r for r in E if r["pos"] == "C"], lambda r: r["puntaje"] + r["defensa"], mas=lambda r: f"valla del club {TABLA[s][r['club']]['gcpp']:.2f} por partido") + [""]
    goleo = [r for r in R if r["goles"]]
    L += ["### Golden Boot", ""] + ranking(goleo, lambda r: r["goles"] - r["pj"] / 1000, margen=2) + [""]
    pm = [r for r in E if r.get("ast") is not None]
    L += ["### Playmaker (asistencias estimadas, en la escala del motor)", ""] + ranking(pm, lambda r: r["ast"], margen=2, mas=lambda r: f"{r['ast']} asistencias estimadas") + [""]
    for nom, pos in (("STR", ("F",)), ("WNG", ("SF",)), ("N10", ("PG",)), ("MID", ("G", "SG")), ("FB", ("GF",)), ("CB", ("FC", "PF"))):
        L += [f"### {nom}", ""] + ranking([r for r in E if r["pos"] in pos], P) + [""]
    for nom, lin in (("TOTS-A", "ATA"), ("TOTS-M", "MED"), ("TOTS-D", "DEF")):
        L += [f"### {nom}", ""] + quintetos([r for r in E if r["linea"] == lin], P) + [""]
    deb = [r for r in R if r["debut"] and r["pj"] >= 10]
    L += ["### ROY (debutantes, 10 partidos o más)", ""] + ranking(deb, P) + [""]
    L += ["### All-Rookie", ""] + quintetos(deb, P) + [""]
    if s == 1992:
        sub = [r for r in R if r["pj"] >= 10 and r["titular"] * 2 < r["pj"]]
        L += ["### SUB (entraron desde el banco más veces de las que fueron titulares)", ""] + ranking(sub, P, mas=lambda r: f"{r['pj'] - r['titular']} veces desde el banco") + [""]
    elif any("calif" in r for r in R):
        # (desde el 19/12/2026; el usuario: "no hiciste el análisis... de
        # cuántas veces 'X' jugador entró al campo de juego") los partidos sin
        # calificación de El Gráfico: en 1991-92, 96 de cada 100 fueron
        # entrando desde el banco, y 43 de cada 100 entradas no tuvieron
        # calificación. Entradas estimadas = sin calificación / 0,43; entra el
        # que entró desde el banco en la mitad de sus partidos o más.
        # (solo los clubes con puntajes en casi todos sus partidos: hay
        # páginas del anuario sin promedios, y ahí "sin calificación" no
        # quiere decir que entró desde el banco)
        cob = defaultdict(lambda: [0, 0])
        for r in R:
            cob[r["club"]][0] += r.get("calif", 0)
            cob[r["club"]][1] += r["pj"]
        for r in R:
            r["sinCalif"] = r["pj"] - r.get("calif", 0)
        sub = [r for r in R if r["pj"] >= 10 and r.get("calif", 0) >= 1 and len(r["clubes"]) == 1 and cob[r["club"]][0] >= 0.85 * cob[r["club"]][1]
               and r["sinCalif"] / 0.43 >= r["pj"] / 2]
        L += ["### SUB (entraron desde el banco en la mitad de sus partidos o más, por los partidos sin calificación)", ""] + ranking(
            sub, P, mas=lambda r: f"{r['sinCalif']} partidos sin calificación (unas {min(r['pj'], round(r['sinCalif'] / 0.43))} entradas)") + [""]
    else:
        L += ["### SUB", "", "- 1996-97 no trae los puntajes de El Gráfico: no hay forma de saber quién entró desde el banco.", ""]
    mip = []
    for r in E:
        a = filas.get((s - 1, r["clave"]))
        if a and a["pj"] >= MIN_PJ:
            mip.append(dict(r, sube=r["ovr"] - a["ovr"], antes=a["ovr"]))
    L += ["### MIP", ""] + ranking(mip, lambda r: r["sube"], margen=1, mas=lambda r: f"de {r['antes']} a {r['ovr']} (+{r['sube']})") + [""]

Path(SALIDA).write_text("\n".join(L), encoding="utf8")
print(f"{SALIDA}: {len(ANIOS)} temporadas; {sum(1 for r in filas.values() if 'puntaje' in r)} temporadas de jugadores; "
      f"{len(prom)} con promedio de El Gráfico; {len(RANK)} con ranking de la revista; {len(NOM)} de la lista mundial; {len(AST)} con asistencias")
