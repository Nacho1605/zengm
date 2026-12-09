"""Posibles Playmakers de 1967-1989: los cinco candidatos y las menciones de
la propuesta por algoritmo (premios/propuesta-1967-1989-2026-12-07.md, sección
"Playmaker (pases de gol, estimados)" de cada año), con su anuario y club, a
premios/playmaker-candidatos-1967-1989.json. Lo usa historicos.ts para ordenar
las asistencias de esos años (el usuario, 09/12/2026: "revisa ... los posibles
'playmakers' y menciones honoríficas de cada año y dale asistencias acordes
salvo en los casos en los que difiera con el Playmaker Award asignado a mano,
cuyo año tendrá que ser, efectivamente, el del jugador con más asistencias del
año").

Uso: python3 tools/argentina/playmaker-candidatos.py
"""
import json
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
D = RAIZ / "data/argentina"
md = (D / "premios/propuesta-1967-1989-2026-12-07.md").read_text(encoding="utf-8")


def norm(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z ]", " ", s.lower()).split()


tandas = []
for f in sorted((D / "historicos").glob("tanda-*.json")):
    tandas += json.loads(f.read_text(encoding="utf-8"))["jugadores"]


def buscar(nombre, club, anio):
    tok = set(norm(nombre))
    cand = []
    for e in tandas:
        if not any(c["temporada"] == anio and c["club"] == club and c["pj"] > 0 for c in e["carrera"]):
            continue
        suyos = set(norm(e["anuario"])) | set(norm(e["nombre"] + " " + e["apellido"])) | set(norm(e.get("semilla", "")))
        if tok <= suyos:
            cand.append(e)
    if len(cand) != 1:
        raise SystemExit(f"{anio} {nombre} ({club}): {len(cand)} en las tandas")
    return cand[0]


salida = {}
for bloque in re.split(r"^## (?=\d{4}\n)", md, flags=re.M)[1:]:
    anio = int(bloque[:4])
    sec = bloque.split("**Playmaker (pases de gol, estimados)**", 1)[1].split("\n**", 1)[0]
    lista = []
    for m in re.finditer(r"^\d\. \*\*(.+?) \(([A-Z0-9]+)\)\*\*: ([\d,]+) pases estimados", sec, flags=re.M):
        lista.append(("candidato", m.group(1), m.group(2), float(m.group(3).replace(",", "."))))
    men = re.search(r"^- Menciones: (.+)$", sec, flags=re.M)
    if men:
        for m in re.finditer(r"([^;]+?) \(([A-Z0-9]+)\) \(([\d,]+) pases estimados\)", men.group(1)):
            lista.append(("mencion", m.group(1).strip(), m.group(2), float(m.group(3).replace(",", "."))))
    filas = []
    for tipo, nombre, club, pases in lista:
        e = buscar(nombre, club, anio)
        filas.append({"tipo": tipo, "nombre": nombre, "club": club, "pases": pases, "anuario": e["anuario"], "nacimiento": e["nacimiento"]})
    salida[str(anio)] = filas

nota = (
    "Posibles Playmakers de 1967-1989 (candidatos en orden y menciones) de premios/propuesta-1967-1989-2026-12-07.md; "
    "los arma tools/argentina/playmaker-candidatos.py. 'nombre' es el de la propuesta (07/12/2026); 'anuario' y "
    "'nacimiento', los de la tanda. historicos.ts los pone arriba en asistencias, en este orden, con el Playmaker "
    "Award a mano primero (el usuario, 09/12/2026)."
)
(D / "premios/playmaker-candidatos-1967-1989.json").write_text(json.dumps({"_nota": nota, "temporadas": salida}, ensure_ascii=False, indent="\t") + "\n", encoding="utf-8")
print(f"{len(salida)} temporadas; {sum(len(v) for v in salida.values())} jugadores ({sum(1 for v in salida.values() for x in v if x['tipo'] == 'mencion')} menciones)")
for a, v in salida.items():
    print(a, "; ".join(f"{x['nombre']} {x['club']} {x['pases']}" for x in v))
