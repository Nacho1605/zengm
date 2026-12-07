#!/usr/bin/env python3
"""Control de una lista de la página de retirados (desde la v3.5.18): cada cambio
que pidió el usuario, contra el archivo armado y los datos de la página.

Uso: python3 tools/argentina/retirados-lista-control.py LISTA.txt ARCHIVO.json RETIRADOS.json [SALIDA.md]

Para cada línea ("RET Nombre (nacimiento): campo viejo → nuevo; ...") busca al
jugador en el archivo (por su pid si es una leyenda de la base; si no, por su
nombre de hoy, el de la tanda, que puede ser el corregido, y su nacimiento
nuevo) y mira cada campo donde lo guarda el juego:
- foto: imgURL; nacimiento: born.year; muerte: diedYear;
- altura: el rating de altura de todas sus temporadas (sale de los cm exactos)
  y la altura del juego (pulgadas enteras: la más cercana);
- peso: weight (libras); College: college; draft: draft.tid y draft.year;
- personalidad: moodTraits; jerarquía: historicos/jerarquia.json;
- rasgos: los de la página (los que usa el armado).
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


def nombre_tanda(e):
    return " ".join(x for x in (e["nombre"], e["apellido"]) if x)


def clave(e):
    return f"{nombre_tanda(e)} ({e['nacimiento']})" if e.get("homonimo") else nombre_tanda(e)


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
    if len(cand) > 1:
        cand = [e for e in cand if (dj.get(clave(e), {}).get("nacimiento") is not None and e["nacimiento"] == nac) or e["nacimiento"] == nac or e.get("pid") is not None]
    if len(cand) != 1:
        cand = [e for e in cand if not e.get("homonimo") or e["homonimo"] == 1]
    assert len(cand) == 1, (nombre, nac, len(cand))
    e = cand[0]
    partes = re.split(r";\s*(?=(?:foto|puesto|jerarquía|país|nacimiento|muerte|altura|peso|college|draft \(club\)|draft \(año\)|personalidad|nota:|[+−] ))", resto)
    nac_nuevo = nac
    for x in partes:
        mm = re.match(r"^nacimiento .*? → (\d{4})$", x.strip())
        if mm:
            nac_nuevo = int(mm.group(1))
    if e.get("pid") is not None:
        p = por_pid[e["pid"]]
    else:
        ps = retirados.get((norm(nombre_tanda(e)), nac_nuevo), [])
        assert len(ps) == 1, (nombre, nombre_tanda(e), nac_nuevo, len(ps))
        p = ps[0]
    nombre_hoy = f"{p['firstName']} {p['lastName']}".strip()
    j = [x for x in pag["jugadores"] if norm(x.get("nom", x["id"])) == norm(nombre_hoy) and x["nac"] == p["born"]["year"]]
    assert len(j) == 1, (nombre_hoy, len(j))
    j = j[0]

    def fila(campo, pedido, hay, ok):
        global problemas
        if not ok:
            problemas += 1
        filas.append((f"{nombre} ({nac})", campo, pedido, hay, "sí" if ok else "**NO**"))

    if norm(nombre_hoy) != norm(nombre):
        fila("nombre", "(nota)", nombre_hoy, True)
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
        mm = re.match(r"^(puesto|jerarquía|país|nacimiento|muerte|altura|peso|college|draft \(club\)|draft \(año\)|personalidad) (.*?) → (.*)$", x)
        campo, nuevo = mm.group(1), mm.group(3).strip()
        if campo == "nacimiento":
            fila(campo, nuevo, p["born"]["year"], p["born"]["year"] == int(nuevo))
        elif campo == "muerte":
            fila(campo, nuevo, p.get("diedYear", "–"), str(p.get("diedYear", "–")) == nuevo)
        elif campo == "altura":
            cm = int(nuevo)
            hgt = round((cm - 156) * 100 / 44)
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
            fila(campo, nuevo, hay, hay == nuevo)
        elif campo == "draft (año)":
            fila(campo, nuevo, p["draft"]["year"], p["draft"]["year"] == int(nuevo))
        elif campo == "personalidad":
            hay = " ".join(sorted(p.get("moodTraits", [])))
            fila(campo, nuevo, hay or "–", hay == " ".join(sorted(nuevo.split())) or (nuevo == "–" and not hay))
        elif campo == "jerarquía":
            v = int(nuevo.replace("−", "-").replace("+", ""))
            hay = jer.get(e["anuario"], {}).get("jerarquia", 0)
            fila(campo, nuevo, f"{hay:+d} ({e['anuario']}); página {j.get('jer', 0):+d}", hay == v and j.get("jer", 0) == v)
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
