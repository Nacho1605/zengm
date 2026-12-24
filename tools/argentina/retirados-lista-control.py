#!/usr/bin/env python3
"""Control de una lista de la página de retirados (desde la v3.5.18): cada cambio
que pidió el usuario, contra el archivo armado y los datos de la página.

Uso: python3 tools/argentina/retirados-lista-control.py LISTA.txt ARCHIVO.json RETIRADOS.json [SALIDA.md]

Para cada línea ("RET Nombre (nacimiento): campo viejo → nuevo; ...") busca al
jugador en el archivo (por su pid si es una leyenda de la base; si no, por su
nombre de hoy, el de la tanda, que puede ser el corregido, y su nacimiento
nuevo) y mira cada campo donde lo guarda el juego:
- foto: imgURL; nacimiento: born.year; muerte: diedYear;
- altura: el rating de altura de todas sus temporadas (sale de los cm exactos;
  nunca menos de 0)
  y la altura del juego (pulgadas enteras: la más cercana);
- peso: weight (libras); College: college; draft: draft.tid y draft.year;
- personalidad: moodTraits; jerarquía: historicos/jerarquia.json;
- rasgos: los de la página (los que usa el armado);
- desde la v3.5.19: dorsal (jerseyNumber del jugador y de todas sus
  temporadas), parientes (relatives, de los dos lados), nombre y apellido
  (firstName y lastName) y la personalidad al azar de los que no tenían.
Las notas se listan aparte: se resuelven a mano.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

if len(sys.argv) < 4:
    raise SystemExit(__doc__)
LISTA, ARCHIVO, PAGINA = sys.argv[1:4]
SALIDA = sys.argv[4] if len(sys.argv) > 4 else None
DATOS = Path(__file__).resolve().parent.parent.parent / "data" / "argentina"


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower().strip()


L = json.load(open(ARCHIVO))
pag = json.load(open(PAGINA))
abrev = {t["tid"]: t["abbrev"] for t in L["teams"]}
jer = json.load(open(DATOS / "historicos/jerarquia.json"))["jugadores"]
tandas = []
for f in sorted((DATOS / "historicos").glob("tanda-*.json")):
    tandas += json.load(open(f))["jugadores"]
dj = json.load(open(DATOS / "historicos/desde-juego.json"))["jugadores"]
NOMBRES = json.load(open(DATOS / "historicos/nombres.json"))["jugadores"]
# Los que se juntaron con otro (unir.json, "huecos": el id que tenían en la
# página y con quién se juntaron; desde el 19/12/2026, Juan Carlos (h) Heredia)
UNIDOS = json.load(open(DATOS / "historicos/unir.json")).get("huecos", [])


def nombre_tanda(e):
    return " ".join(x for x in (e["nombre"], e["apellido"]) if x)


def clave(e):
    # "mismoNombre" desde el 14/12/2026 (como claveHistorico en historicos-usuario.ts)
    return f"{nombre_tanda(e)} ({e['nacimiento']})" if e.get("homonimo") or e.get("mismoNombre") else nombre_tanda(e)


por_pid = {p["pid"]: p for p in L["players"]}
retirados = {}
for p in L["players"]:
    if p["tid"] == -3:
        retirados.setdefault((norm(f"{p['firstName']} {p['lastName']}"), p["born"]["year"]), []).append(p)

filas = []
problemas = 0
notas = []
for linea in open(LISTA, encoding="utf-8"):
    linea = linea.strip()
    if not linea.startswith("RET "):
        continue
    m = re.match(r"^RET (.+?) \((\d{4})\): (.*)$", linea)
    nombre, nac, resto = m.group(1), int(m.group(2)), m.group(3)
    # En las tandas: por el nombre de la lista (el de antes o el de hoy)
    cand = [e for e in tandas if norm(nombre) in (norm(nombre_tanda(e)), norm(e.get("semilla", "")))]
    if not cand:
        # El nombre de antes de historicos/nombres.json ("antes"; desde el
        # 10/12/2026, Vicente (h) de la Mata: ahora Vicente de la Mata II,
        # junto con el de 1967-1970)
        for k, v in NOMBRES.items():
            if norm(v.get("antes", "")) == norm(nombre):
                an, _, h = k.partition("#")
                cand += [e for e in tandas if e["anuario"] == an and (e.get("homonimo") or 1) == (int(h) if h else 1)]
    if not cand:
        for h in UNIDOS:
            if norm(h.get("idPagina", "")) == norm(nombre) and h.get("unidoCon"):
                an, _, hh = h["unidoCon"].partition("#")
                cand += [e for e in tandas if e["anuario"] == an and (e.get("homonimo") or 1) == (int(hh) if hh else 1)]
    if len(cand) > 1 and len([e for e in cand if clave(e) in dj]) == 1:
        # El único de los homónimos con lo anotado (Juan José López, 10/12/2026:
        # al separarlo del de Banfield, su nacimiento estimado pasó a 1950)
        cand = [e for e in cand if clave(e) in dj]
    if len(cand) > 1:
        cand = [e for e in cand if dj.get(clave(e), {}).get("nacimiento") == nac or e["nacimiento"] == nac or e.get("pid") is not None]
    if len(cand) != 1:
        cand = [e for e in cand if not e.get("homonimo") or e["homonimo"] == 1]
    assert len(cand) == 1, (nombre, nac, len(cand))
    e = cand[0]
    partes = re.split(r";\s*(?=(?:nombre|apellido|foto|puesto|dorsal|parientes:|jerarquía|país|nacimiento|muerte|altura|peso|college|draft \(club\)|draft \(año\)|personalidad|nota:|[+−] ))", resto)
    # El nacimiento de hoy: el de la lista o, si otra lista lo cambió, el de
    # desde-juego.json
    # (sin nacimiento anotado, el de la tanda: el del archivo)
    nac_nuevo = dj.get(clave(e), {}).get("nacimiento") or e["nacimiento"]
    for x in partes:
        mm = re.match(r"^nacimiento .*? → (\d{4})$", x.strip())
        if mm:
            nac_nuevo = int(mm.group(1))
    if e.get("pid") is not None:
        p = por_pid[e["pid"]]
    else:
        ps = retirados.get((norm(nombre_tanda(e)), nac_nuevo), [])
        if len(ps) > 1:
            # Dos con el mismo nombre y nacimiento (desde el 24/12/2026: Jorge
            # Alberto Comas, el de GIM y el de 1980-1989): el de sus temporadas
            anios = {t["temporada"] for t in e.get("temporadas", [])}
            ps = [x for x in ps if {st["season"] for st in x.get("stats", []) if not st.get("playoffs")} == anios]
        assert len(ps) == 1, (nombre, nombre_tanda(e), nac_nuevo, len(ps))
        p = ps[0]
    nombre_hoy = f"{p['firstName']} {p['lastName']}".strip()
    j = [x for x in pag["jugadores"] if norm(x.get("nom", x["id"])) == norm(nombre_hoy) and x["nac"] == p["born"]["year"]]
    if len(j) != 1:
        # La página que vio el usuario, con el nombre y el nacimiento de antes
        # (la misma lista los cambia: Catalano 1966 → 1951, 14/12/2026)
        j = [x for x in pag["jugadores"] if norm(x.get("nom", x["id"])) in (norm(nombre_hoy), norm(nombre)) and x["nac"] == nac]
    if len(j) != 1:
        # Dos con el mismo nombre y nacimiento (Jorge Alberto Comas): el id de
        # la página, con el año que escribió la lista
        j = [x for x in pag["jugadores"] if x["id"] == f"{nombre} ({nac})"]
    assert len(j) == 1, (nombre_hoy, len(j))
    j = j[0]

    def fila(campo, pedido, hay, ok):
        global problemas
        if not ok:
            problemas += 1
        filas.append((f"{nombre} ({nac})", campo, pedido, hay, "sí" if ok else "**NO**"))

    if norm(nombre_hoy) != norm(nombre):
        fila("nombre", "(nota)", nombre_hoy, True)
    o = dj.get(clave(e), {})
    if o.get("personalidadAzar"):
        hay = " ".join(sorted(p.get("moodTraits", [])))
        fila("personalidad (al azar)", " ".join(sorted(o["personalidad"])), hay or "–", hay == " ".join(sorted(o["personalidad"])))
    for x in partes:
        x = x.strip()
        if x.startswith("nota:"):
            notas.append((f"{nombre} ({nac})", x[5:].strip()))
            continue
        if x.startswith("foto → "):
            url = x[len("foto → "):].strip()
            fila("foto", "link nuevo", "igual" if p.get("imgURL") == url else p.get("imgURL", ""), p.get("imgURL") == url)
            continue
        if x[:2] in ("+ ", "− "):
            mas = [r.strip()[2:] for r in x.split(",") if r.strip().startswith("+ ")]
            menos = [r.strip()[2:] for r in x.split(",") if r.strip().startswith("− ")]
            rs = j.get("r", [])
            ok = all(r in rs for r in mas) and not any(r in rs for r in menos)
            fila("rasgos", x, ", ".join(rs), ok)
            continue
        if x.startswith("parientes:"):
            tipos = {"hermano": "brother", "padre": "father", "hijo": "son"}
            for signo, tipo, nom_par, nac_par in re.findall(r"([+−]) (hermano|padre|hijo) (.+?) \((\d{4})\)(?=,\s*[+−] |\s*$)", x[len("parientes:"):]):
                # Un pariente al que la misma lista le cambia el nombre (Carlos
                # Patricio → Patricio Mac Allister, 14/12/2026): el de hoy
                nom_par = next((f"{v['nombre']} {v['apellido']}".strip() for v in NOMBRES.values() if norm(v.get("antes", "")) == norm(nom_par)), nom_par)
                b = [q for q in L["players"] if q["tid"] == -3 and norm(f"{q['firstName']} {q['lastName']}") == norm(nom_par) and q["born"]["year"] == int(nac_par)]
                if len(b) != 1:
                    b = [q for q in L["players"] if q["tid"] == -3 and norm(f"{q['firstName']} {q['lastName']}") == norm(nom_par)]
                    b = [q for q in b if any(r["pid"] == q["pid"] for r in p.get("relatives", []))] or b
                ok = len(b) == 1
                if ok:
                    ida = any(r["type"] == tipos[tipo] and r["pid"] == b[0]["pid"] for r in p.get("relatives", []))
                    vuelta = any(r["pid"] == p["pid"] for r in b[0].get("relatives", []))
                    ok = (ida and vuelta) if signo == "+" else (not ida and not vuelta)
                hay = "; ".join(f"{r['type']} {r['name']} (pid {r['pid']})" for r in p.get("relatives", [])) or "ninguno"
                fila("parientes", f"{signo} {tipo} {nom_par} ({nac_par})", hay, ok)
            continue
        mm = re.match(r"^(nombre|apellido|dorsal|puesto|jerarquía|país|nacimiento|muerte|altura|peso|college|draft \(club\)|draft \(año\)|personalidad) (.*?) → (.*)$", x)
        campo, nuevo = mm.group(1), mm.group(3).strip()
        if campo in ("nombre", "apellido"):
            hay = p["firstName"] if campo == "nombre" else p["lastName"]
            fila(campo, nuevo, hay or "–", hay == ("" if nuevo == "–" else nuevo))
        elif campo == "dorsal":
            nums = {r.get("jerseyNumber") for r in p.get("stats", [])}
            fila(campo, nuevo, f"{p.get('jerseyNumber', '–')} (temporadas: {', '.join(sorted(str(n) for n in nums)) or 'ninguna'})", p.get("jerseyNumber") == nuevo and nums <= {nuevo})
        elif campo == "nacimiento":
            fila(campo, nuevo, p["born"]["year"], p["born"]["year"] == int(nuevo))
        elif campo == "muerte":
            if nuevo.strip() in ("?", "¿?"):
                # "?" = no se sabe (desde el 10/12/2026): el año sorteado de
                # desde-juego.json ("muerteSorteo"; null = sigue vivo)
                sorteo = o.get("muerte") if o.get("muerteSorteo") else "sin sortear"
                fila(campo, f"? (sorteo: {sorteo if sorteo is not None else 'sigue vivo'})", p.get("diedYear", "–"), o.get("muerteSorteo") is not None and p.get("diedYear") == sorteo)
            else:
                fila(campo, nuevo, p.get("diedYear", "–"), str(p.get("diedYear", "–")) == nuevo)
        elif campo == "altura":
            cm = int(nuevo)
            # el rating no baja de 0 (Martino, 150 cm: "con un valor de Hgt igual a 0
            # alcanza", el usuario, 10/12)
            hgt = max(0, round((cm - 156) * 100 / 44))
            rat = {r["hgt"] for r in p["ratings"]}
            pulg = round(cm / 2.54)
            ok = rat == {hgt} and p["hgt"] == pulg and j.get("cm") == cm
            fila(campo, f"{cm} cm", f"rating de altura {sorted(rat)} (con {cm} cm: {hgt}), en el juego {p['hgt']} pulgadas ({p['hgt'] * 2.54:.1f} cm), página {j.get('cm')}", ok)
        elif campo == "peso":
            kg = int(nuevo)
            fila(campo, f"{kg} kg", f"{p['weight']} libras ({p['weight'] * 0.45359237:.1f} kg)", round(p["weight"] * 0.45359237) == kg)
        elif campo == "college":
            fila(campo, nuevo, p.get("college", ""), p.get("college", "") == ("" if nuevo == "–" else nuevo))
        elif campo == "draft (club)":
            hay = abrev.get(p["draft"]["tid"], "sin draft")
            fila(campo, nuevo, hay, hay == nuevo or (nuevo == "–" and hay == "sin draft"))
        elif campo == "draft (año)":
            fila(campo, nuevo, p["draft"]["year"], p["draft"]["year"] == int(nuevo))
        elif campo == "personalidad":
            hay = " ".join(sorted(p.get("moodTraits", [])))
            fila(campo, nuevo, hay or "–", hay == " ".join(sorted(nuevo.split())) or (nuevo == "–" and not hay))
        elif campo == "jerarquía":
            v = int(nuevo.replace("−", "-").replace("+", ""))
            k_jer = f"{e['anuario']}#{e['homonimo']}" if (e.get("homonimo") or 1) > 1 else e["anuario"]
            hay = jer.get(k_jer, {}).get("jerarquia", 0)
            fila(campo, nuevo, f"{hay:+d} ({k_jer}); página {j.get('jer', 0):+d}", hay == v and j.get("jer", 0) == v)
        elif campo == "puesto":
            fila(campo, nuevo, p["pos"], p["pos"] == nuevo)
        elif campo == "país":
            fila(campo, nuevo, p["born"].get("loc", ""), p["born"].get("loc", "") == nuevo)

out = [
    f"# Control de la lista de retirados {Path(LISTA).name}",
    "",
    f"Contra `{Path(ARCHIVO).name}` y los datos de la página. {len(filas)} cambios mirados; {problemas} sin aplicar.",
    "",
    "| Jugador (como en la lista) | Campo | Pedido | En el archivo | ¿Quedó? |",
    "|---|---|---|---|---|",
]
for f in filas:
    out.append("| " + " | ".join(str(x).replace("|", "/") for x in f) + " |")
out += ["", f"## Notas ({len(notas)}), resueltas a mano", ""]
for n, t in notas:
    out.append(f"- **{n}:** {t}")
texto = "\n".join(out) + "\n"
if SALIDA:
    open(SALIDA, "w", encoding="utf-8").write(texto)
print(f"{len(filas)} cambios mirados; {problemas} sin aplicar; {len(notas)} notas")
if problemas:
    for f in filas:
        if f[4] != "sí":
            print("  NO:", f)
