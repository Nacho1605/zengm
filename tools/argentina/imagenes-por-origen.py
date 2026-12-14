#!/usr/bin/env python3
# Recuento de todas las imágenes del archivo, ordenadas por origen (el sitio que
# las guarda), para pasarlas a Imgur (el usuario, 14/12/2026: "Hacé un recuento
# de todas las imágenes que hay en el archivo y organizamelas según origen para
# que pueda subirlas todas a IMGUR").
#
#   python3 tools/argentina/imagenes-por-origen.py ARCHIVO.json SALIDA.xlsx [CARPETA] [--retirados]
#
# Orígenes válidos, que no hace falta subir (el usuario, 14/12/2026: "Wikimedia
# y Transfermarkt son aceptadas como válidas para las imágenes junto a Imgur"):
# VALIDOS; van al final, en gris.
#
# --retirados (14/12/2026; el usuario: "haceme la devolución nuevamente, pero
# solo las imágenes de los jugadores clásicos"): solo las fotos de los
# jugadores retirados (históricos y leyendas), sin escudos ni banderas.
#
# Mira las fotos de los jugadores, los escudos de hoy y de cada temporada, los
# de los eventos programados (ascensos) y las banderas propias. Una fila por
# link distinto, con quién lo usa; columna amarilla para el link nuevo de
# Imgur. La foto metida en el archivo (data:image), si hay, se guarda en
# CARPETA como archivo, para subirla. No toca el archivo.
import base64
import json
import re
import sys
from collections import Counter, defaultdict

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

RETIRADOS = "--retirados" in sys.argv
args = [a for a in sys.argv[1:] if a != "--retirados"]
archivo, salida = args[0], args[1]
carpeta = args[2] if len(args) > 2 else None
d = json.load(open(archivo))

ORIGEN = {
    "img.a.transfermarkt.technology": "Transfermarkt",
    "i.imgur.com": "Imgur",
    "thumb.wikimedia.org": "Wikimedia (Wikipedia)",
    "upload.wikimedia.org": "Wikimedia (Wikipedia)",
    "imagecache.365scores.com": "365Scores",
    "blogger.googleusercontent.com": "Blogger",
    "2.bp.blogspot.com": "Blogger",
    "www.museodesanlorenzo.com.ar": "Museo de San Lorenzo",
    "museodesanlorenzo.com.ar": "Museo de San Lorenzo",
    "www.footballdatabase.eu": "footballdatabase.eu",
    "m.footballdatabase.eu": "footballdatabase.eu",
    "seeklogo.com": "seeklogo.com",
    "images.seeklogo.com": "seeklogo.com",
    "assets.footylogos.com": "footylogos.com",
    "www.footylogos.com": "footylogos.com",
    "s3.amazonaws.com": "Amazon S3",
    "www.zerozero.com.ar": "zerozero",
    "www.zerozero.com.mx": "zerozero",
    "encrypted-tbn0.gstatic.com": "Google (miniatura de búsqueda)",
    "pbs.twimg.com": "Twitter / X",
    "i.pinimg.com": "Pinterest",
    "static.wikia.nocookie.net": "Fandom",
    "a.espncdn.com": "ESPN",
    "media.tycsports.com": "TyC Sports",
    "images.fotmob.com": "FotMob",
    "cdn.soccerwiki.org": "soccerwiki.org",
    "cdn3.futbin.com": "futbin.com",
    "assets-es.imgfoot.com": "imgfoot.com",
    "substackcdn.com": "Substack",
    "i.ibb.co": "ImgBB",
    "terceirotempo.uol.com.br": "Terceiro Tempo (UOL)",
}
DENTRO = "Dentro del archivo"
IMGUR = "Imgur"
VALIDOS = {IMGUR, "Wikimedia (Wikipedia)", "Transfermarkt"}


def origen(u):
    if u.startswith("data:"):
        return DENTRO
    m = re.match(r"^\w+://([^/?#]+)", u)
    h = (m.group(1) if m else u[:40]).lower()
    if h.endswith(".s3.amazonaws.com"):
        return "Amazon S3"
    return ORIGEN.get(h, re.sub(r"^(www|m)\.", "", h))


abbrev = {t["tid"]: t["abbrev"] for t in d["teams"]}
equipo = {t["tid"]: t for t in d["teams"]}


def rangos(anios):
    anios = sorted(set(anios))
    out, i = [], 0
    while i < len(anios):
        j = i
        while j + 1 < len(anios) and anios[j + 1] == anios[j] + 1:
            j += 1
        out.append(str(anios[i]) if i == j else f"{anios[i]}-{anios[j]}")
        i = j + 1
    return ", ".join(out)


# link → usos
fotos = defaultdict(list)  # jugadores
escudos = defaultdict(lambda: defaultdict(lambda: {"hoy": False, "temporadas": [], "evento": False}))
tamanio = defaultdict(set)  # link de escudo → grande (imgURL) / chico (imgURLSmall)
TAM = {"imgURL": "grande", "imgURLSmall": "chico"}
banderas = defaultdict(list)
for p in d["players"]:
    if p.get("imgURL") and (not RETIRADOS or p["tid"] == -3):
        fotos[p["imgURL"]].append(p)
for t in [] if RETIRADOS else d["teams"]:
    for k in ("imgURL", "imgURLSmall"):
        if t.get(k):
            escudos[t[k]][t["abbrev"]]["hoy"] = True
            tamanio[t[k]].add(TAM[k])
    for s in t.get("seasons", []):
        for k in ("imgURL", "imgURLSmall"):
            if s.get(k):
                escudos[s[k]][t["abbrev"]]["temporadas"].append(s["season"])
                tamanio[s[k]].add(TAM[k])
for e in [] if RETIRADOS else d.get("scheduledEvents", []):
    for t in (e.get("info") or {}).get("teams", []) or []:
        for k in ("imgURL", "imgURLSmall"):
            if t.get(k):
                escudos[t[k]][t.get("abbrev", "?")]["evento"] = True
                tamanio[t[k]].add(TAM[k])
for pais, v in ({} if RETIRADOS else d["gameAttributes"].get("playerBioInfo", {}).get("countries", {})).items():
    if v.get("flag"):
        banderas[v["flag"]].append(pais)


def situacion(p):
    tid = p["tid"]
    if tid >= 0:
        return f"Juega en {abbrev.get(tid, tid)}"
    if tid == -1:
        return "Libre"
    if tid == -2:
        return f"Prospecto (draft {p.get('draft', {}).get('year', '?')})"
    clubes = []
    for s in p.get("stats", []):
        if not s.get("playoffs") and s.get("tid", -1) >= 0:
            a = abbrev.get(s["tid"], str(s["tid"]))
            if a not in clubes:
                clubes.append(a)
    c = "-".join(clubes[:5]) + ("…" if len(clubes) > 5 else "")
    return f"Retirado en {p.get('retiredYear', '?')}" + (f" ({c})" if c else "")


filas = []  # (origen, tipo, quien, detalle, ident, link)
interna = None
for u, ps in fotos.items():
    nombres = [f"{(p['firstName'] + ' ' + p['lastName']).strip()} ({p['born']['year']})" for p in ps]
    quien = " y ".join(nombres)
    detalle = " / ".join(situacion(p) for p in ps)
    if len(ps) > 1:
        detalle += " · la misma foto en dos jugadores"
    ident = ", ".join(f"pid {p['pid']}" for p in ps)
    link = u
    if u.startswith("data:"):
        p = ps[0]
        ext = "png" if "image/png" in u[:30] else "jpg"
        nombre_arch = re.sub(r"[^a-z0-9]+", "-", f"{p['firstName']} {p['lastName']}".lower().translate(str.maketrans("áéíóúñü", "aeiounu"))).strip("-") + f"-{p['pid']}.{ext}"
        if carpeta:
            open(f"{carpeta}/{nombre_arch}", "wb").write(base64.b64decode(u.split(",", 1)[1]))
        interna = nombre_arch
        link = f"(imagen guardada dentro del archivo, no es un link: va aparte como {nombre_arch})"
    filas.append((origen(u), "Foto de jugador", quien, detalle, ident, link))
for u, usos in escudos.items():
    partes, quien = [], []
    for ab, x in sorted(usos.items()):
        t = next((t for t in d["teams"] if t["abbrev"] == ab), None)
        quien.append(f"{ab} {t['region']} {t['name']}".strip() if t else ab)
        q = []
        if x["hoy"]:
            q.append("escudo de hoy")
        if x["temporadas"]:
            q.append("temporadas " + rangos(x["temporadas"]))
        if x["evento"]:
            q.append("ascenso programado")
        partes.append(f"{ab}: " + "; ".join(q))
    tam = "grande y chico" if len(tamanio[u]) == 2 else next(iter(tamanio[u]), "")
    filas.append((origen(u), "Escudo", " / ".join(quien), f"({tam}) " + " · ".join(partes), ", ".join(sorted(usos)), u))
for u, paises in banderas.items():
    filas.append((origen(u), "Bandera", "Bandera: " + ", ".join(paises), "bandera propia del archivo", "", u))

cuenta = Counter(f[0] for f in filas)
orden = sorted(cuenta, key=lambda o: (o in VALIDOS, -cuenta[o], o.lower()))
TIPOS = ["Foto de jugador", "Escudo", "Bandera"]
filas.sort(key=lambda f: (orden.index(f[0]), TIPOS.index(f[1]), f[2].lower()))

# --- planilla ---
ARIAL = "Arial"
f_normal = Font(name=ARIAL, size=10)
f_negrita = Font(name=ARIAL, size=10, bold=True)
f_titulo = Font(name=ARIAL, size=14, bold=True)
f_blanca = Font(name=ARIAL, size=10, bold=True, color="FFFFFF")
f_link = Font(name=ARIAL, size=10, color="0563C1", underline="single")
f_gris = Font(name=ARIAL, size=10, color="808080", italic=True)
relleno_cab = PatternFill("solid", fgColor="1F3864")
relleno_grupo = PatternFill("solid", fgColor="D9E2F3")
amarillo = PatternFill("solid", fgColor="FFFF00")
gris = PatternFill("solid", fgColor="EDEDED")
fina = Side(style="thin", color="BFBFBF")
borde = Border(left=fina, right=fina, top=fina, bottom=fina)

wb = Workbook()
res = wb.active
res.title = "Resumen"
lst = wb.create_sheet("Imágenes")
HOJA = "'Imágenes'"

cab = ["N.º", "Origen", "Tipo", "Jugador o club", "Detalle", "pid / club", "Link actual", "Link de Imgur (completar)"]
for c, v in enumerate(cab, 1):
    x = lst.cell(row=1, column=c, value=v)
    x.font, x.fill, x.border = f_blanca, relleno_cab, borde
    x.alignment = Alignment(vertical="center", wrap_text=True)
lst.cell(row=1, column=8).fill = PatternFill("solid", fgColor="BF8F00")
fila, inicio, n_en = 2, {}, 0
actual = None
for o, tipo, quien, detalle, ident, link in filas:
    if o != actual:
        actual, n_en = o, 0
        g = lst.cell(row=fila, column=1, value=f"{o.upper()} — {cuenta[o]} " + ("imagen" if cuenta[o] == 1 else "imágenes"))
        for c in range(1, 9):
            lst.cell(row=fila, column=c).fill = relleno_grupo
            lst.cell(row=fila, column=c).border = borde
        g.font = f_negrita
        inicio[o] = fila
        fila += 1
    n_en += 1
    vals = [n_en, o, tipo, quien, detalle, ident, link]
    for c, v in enumerate(vals, 1):
        x = lst.cell(row=fila, column=c, value=v)
        x.font, x.border = f_normal, borde
        x.alignment = Alignment(vertical="top", wrap_text=c in (4, 5))
    if link.startswith("http"):
        x = lst.cell(row=fila, column=7)
        x.hyperlink, x.font = link, f_link
    h = lst.cell(row=fila, column=8)
    h.border = borde
    if o in VALIDOS:
        h.value, h.font, h.fill = "(válida: no hace falta)", f_gris, gris
    else:
        h.font, h.fill = f_normal, amarillo
    fila += 1
ultima = fila - 1
for c, w in enumerate([6, 22, 15, 38, 48, 14, 60, 42], 1):
    lst.column_dimensions[get_column_letter(c)].width = w
lst.freeze_panes = "A2"
lst.auto_filter.ref = f"A1:H{ultima}"

# Resumen
res["A1"] = "Fotos de los jugadores clásicos (retirados), por origen" if RETIRADOS else "Imágenes del archivo, por origen"
res["A1"].font = f_titulo
res["A2"] = (f"Archivo: {archivo.split('/')[-1]}. Solo las fotos de los jugadores retirados (históricos y leyendas); sin los jugadores de hoy, los escudos ni las banderas. Una fila por link."
             if RETIRADOS else f"Archivo: {archivo.split('/')[-1]}. Una fila por link distinto (un mismo escudo sirve para muchas temporadas).")
res["A2"].font = f_normal
res["A4"] = "Cómo usarla"
res["A4"].font = f_negrita
ayuda = [
    "1. En la hoja «Imágenes», cada origen empieza con una fila celeste; «Ver» (abajo) lleva a esa fila.",
    "2. Subí cada imagen a Imgur y pegá su link nuevo en la columna H (amarilla) de su fila. Solo se completa esa columna.",
    "3. Las de Imgur, Wikimedia y Transfermarkt (al final, en gris) son válidas: no hace falta subirlas.",
    "4. Mandame la planilla (completa o de a partes) y cambio los links en el archivo.",
]
for i, t in enumerate(ayuda):
    res.cell(row=5 + i, column=1, value=t).font = f_normal
res["A10"] = "Ejemplo de una fila completada (inventado; no está en la lista)"
res["A10"].font = f_negrita
ej = [("Origen", "Tipo", "Jugador o club", "Link actual", "Link de Imgur (completar)"),
      (("Wikimedia (Wikipedia)", "Foto de jugador", "Nombre Apellido (1930)", "https://upload.wikimedia.org/wikipedia/commons/a/ab/Jugador_1950.jpg", "https://i.imgur.com/AbC1234.jpg") if RETIRADOS
       else ("Transfermarkt", "Foto de jugador", "Nombre Apellido (1990)", "https://img.a.transfermarkt.technology/portrait/big/123456.jpg", "https://i.imgur.com/AbC1234.jpg"))]
for r, filae in enumerate(ej):
    for c, v in enumerate(filae, 1):
        x = res.cell(row=11 + r, column=c, value=v)
        x.font, x.border = (f_negrita if r == 0 else f_normal), borde
    if r == 1:
        res.cell(row=12, column=5).fill = amarillo

t0 = 14
TIPOS_R = [("Fotos", "Foto de jugador")] if RETIRADOS else [("Fotos de jugadores", "Foto de jugador"), ("Escudos", "Escudo"), ("Banderas", "Bandera")]
nt = len(TIPOS_R)
c_tot = nt + 2 if nt > 1 else 2  # columna del total (con un solo tipo, el mismo)
c_sub, c_ver = c_tot + 1, c_tot + 2
cabr = ["Origen"] + [t for t, _ in TIPOS_R] + (["Total"] if nt > 1 else []) + ["¿Hay que subirlas?", "Lista"]
for c, v in enumerate(cabr, 1):
    x = res.cell(row=t0, column=c, value=v)
    x.font, x.fill, x.border = f_blanca, relleno_cab, borde
    x.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
L_tot = get_column_letter(c_tot)
r = t0 + 1
for o in orden:
    res.cell(row=r, column=1, value=o)
    for c, (_, tipo) in enumerate(TIPOS_R, 2):
        res.cell(row=r, column=c, value=f'=COUNTIFS({HOJA}!$B$2:$B${ultima},$A{r},{HOJA}!$C$2:$C${ultima},"{tipo}")')
    if nt > 1:
        res.cell(row=r, column=c_tot, value=f"=SUM(B{r}:{get_column_letter(nt + 1)}{r})")
    res.cell(row=r, column=c_sub, value="No (válida)" if o in VALIDOS else ("Sí (va aparte como archivo)" if o == DENTRO else "Sí"))
    res.cell(row=r, column=c_ver, value=f'=HYPERLINK("#{HOJA}!A{inicio[o]}","Ver")')
    for c in range(1, c_ver + 1):
        x = res.cell(row=r, column=c)
        x.border = borde
        x.font = f_link if c == c_ver else f_normal
        if 2 <= c <= c_tot:
            x.number_format = "#,##0;-#,##0;-"
    r += 1
tot = r
res.cell(row=tot, column=1, value="Total")
for c in range(2, c_tot + 1):
    L = get_column_letter(c)
    res.cell(row=tot, column=c, value=f"=SUM({L}{t0 + 1}:{L}{tot - 1})").number_format = "#,##0"
for c in range(1, c_ver + 1):
    res.cell(row=tot, column=c).font = f_negrita
    res.cell(row=tot, column=c).border = borde
res.cell(row=tot + 1, column=1, value="Para subir a Imgur").font = f_negrita
# el total menos las de los orígenes válidos
filas_val = [orden.index(o) + t0 + 1 for o in orden if o in VALIDOS]
x = res.cell(row=tot + 1, column=c_tot, value=f"={L_tot}{tot}" + "".join(f"-{L_tot}{fv}" for fv in filas_val))
x.font, x.number_format = f_negrita, "#,##0"

# notas al pie (de dónde salen los números)
quienes = "jugadores retirados" if RETIRADOS else "jugadores"
notas = [
    f"Fotos: {sum(len(v) for v in fotos.values()):,} {quienes} con foto en el archivo y {len(fotos):,} links distintos"
    + (" (una foto la comparten dos jugadores: está marcada en su fila)." if any(len(v) > 1 for v in fotos.values()) else "."),
]
if not RETIRADOS:
    notas += [
        f"Escudos: {len(escudos):,} links distintos, que el archivo usa en el escudo de hoy de cada club, en cada temporada guardada y en los ascensos programados.",
        "Banderas: las dos banderas propias del archivo (países que el juego no trae con bandera).",
    ]
if interna:
    notas.append(f"La foto que está dentro del archivo no tiene link: se manda aparte como {interna}.")
for i, t in enumerate(notas):
    res.cell(row=tot + 3 + i, column=1, value=t).font = f_gris
anchos = [34] + [18] * nt + ([16] if nt > 1 else []) + [26, 8]
for c, w in enumerate(anchos, 1):
    res.column_dimensions[get_column_letter(c)].width = w

wb.save(salida)
print(f"{len(filas)} links distintos en {len(orden)} orígenes; hoja Imágenes hasta la fila {ultima}")
for o in orden:
    print(f"  {cuenta[o]:5d}  {o}")
if interna:
    print("imagen interna:", interna)
