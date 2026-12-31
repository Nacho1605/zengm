# Candidatos a los premios de 1999 (Apertura 1998 + Clausura 1999) con los
# números reales del anuario de El Gráfico, partido por partido (31/12/2026; el
# usuario: "Devolveme... Los posibles premios de 1999"): minutos, goles (de
# penal aparte), diferencia de gol con él en cancha, promedio de puntajes,
# partidos con 8 o más y vallas invictas. El orden de cada tabla es la medida
# de premios-coherencia.py (MEDIDA) y los candidatos de ROY, SUB y MIP, los de
# premios-elegibles.py (ELEGIBLES). No toca el archivo. Uso:
#
#   python3 -I tools/argentina/premios-candidatos-1999.py ARCHIVO.json MEDIDA.json ELEGIBLES.json SALIDA.md [DATOS.json]
import json
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import openpyxl

ARCHIVO, MEDIDA, ELEGIBLES, SALIDA = sys.argv[1:5]
R = str(Path(__file__).resolve().parents[2] / "data/argentina") + "/"
wb=openpyxl.load_workbook(R+"tablas-historicas/fuente/el_grafico_desde_apertura_1998.xlsx",read_only=True,data_only=True)
def hoja(h):
    f=list(wb[h].iter_rows(values_only=True)); return [dict(zip(f[0],r)) for r in f[1:] if r and any(v is not None for v in r)]
clubes=json.load(open(R+"clubes-anuarios.json"))["clubes"]
FO,GO,PA,PE=hoja("Formaciones"),hoja("Goles"),hoja("Partidos"),hoja("Puntajes por equipo")
filas=json.load(open(R+"historicos/eg-1999-filas.json"))["filas"]
enl=json.load(open(R+"historicos/eg-enlaces.json"))["enlaces"]
quien={i:x["jugador"] for x in filas for i in x["ids"]}
E={}
for t in range(1,7):
    for e in json.load(open(R+f"historicos/tanda-{t}.json"))["jugadores"]:
        if any(c["temporada"]==1999 for c in e["carrera"]): E[e["anuario"]]=e
L=json.load(open(ARCHIVO)); tid={t["abbrev"]:t["tid"] for t in L["teams"]}; ab={v:k for k,v in tid.items()}
arch={}
n=lambda x:"".join(c for c in unicodedata.normalize("NFD",x) if unicodedata.category(c)!="Mn").lower().strip()
for p in L["players"]:
    st=[r for r in p["stats"] if r["season"]==1999 and not r["playoffs"] and r.get("gp")]
    if st: arch.setdefault((n(p["firstName"]+" "+p["lastName"]),ab[max(st,key=lambda r:r["gp"])["tid"]]),[]).append(p)
gm=defaultdict(list)
for g in GO: gm[g["ID partido"]].append((g["Minuto"] or 0,clubes[g["Club que hizo el gol"]]))
fig={p["ID partido"]:p for p in PA}
J=defaultdict(lambda:Counter()); clubs=defaultdict(Counter)
for r in FO:
    if r["Rol"] not in("Titular","Entró"): continue
    k=quien[r["ID jugador"]]; x=J[k]; c=clubes[r["Club"]]; clubs[k][c]+=1
    a=0 if r["Rol"]=="Titular" else (r["Minuto de entrada"] or 75)
    b=r["Minuto de salida"] or (r["Minuto de expulsión"] if r["Expulsado"]=="Sí" else None) or 90
    b=max(min(b,90),a); m="1" if r["Torneo"].startswith("Ap") else "2"
    x["pj"]+=1; x["pj"+m]+=1; x["tit"]+=r["Rol"]=="Titular"; x["min"]+=b-a; x["gol"]+=r["Goles"] or 0; x["gol"+m]+=r["Goles"] or 0; x["pen"]+=r["De penal"] or 0
    x["exp"]+=r["Expulsado"]=="Sí"
    if r["Puntaje El Gráfico"] is not None: x["sum"]+=r["Puntaje El Gráfico"]; x["cal"]+=1; x["sum"+m]+=r["Puntaje El Gráfico"]; x["cal"+m]+=1; x["p8"]+=r["Puntaje El Gráfico"]>=8
    gf=sum(1 for t,q in gm[r["ID partido"]] if q==c and a<min(t,90)<=b or (q==c and b==90 and t>90)); gc=sum(1 for t,q in gm[r["ID partido"]] if q!=c and (a<min(t,90)<=b))
    x["gf"]+=gf; x["gc"]+=gc
    p=fig[r["ID partido"]]; loc=clubes[p["Local"]]==c; g1,g2=(p["Goles local"],p["Goles visitante"]) if loc else (p["Goles visitante"],p["Goles local"])
    x["pts"]+=3 if g1>g2 else 1 if g1==g2 else 0
    if r["Rol"]=="Titular" and r["Orden"]==1 and g2==0 and b==90: x["inv"]+=1
out=[]
for k,x in J.items():
    e=E.get(k) or E.get(enl.get(k,{}).get("anuario")); c=clubs[k].most_common(1)[0][0]
    t=next(t for t in e["temporadas"] if t["temporada"]==1999)
    ps=arch.get((n(e["nombre"]+" "+e["apellido"]),c),[]); nom=(e["nombre"]+" "+e["apellido"]).strip(); p=ps[0] if len(ps)==1 else None
    if p is None:
        # nombre corregido en el juego
        cs=[q for (nn,cc),v in arch.items() if cc==c for q in v if n(e["apellido"] or e["nombre"]).split()[-1] in nn and sum(r["gp"] for r in q["stats"] if r["season"]==1999 and not r["playoffs"])==x["pj"]]
        p=cs[0] if len(cs)==1 else None
    o=next((r for r in p["ratings"] if r["season"]==1999),None) if p else None
    ast=sum(r["ast"] for r in p["stats"] if r["season"]==1999 and not r["playoffs"]) if p else None
    out.append(dict(anuario=k,pid=p and p["pid"],nombre=p and (p["firstName"]+" "+p["lastName"]).strip() or nom,club=c,clubes=dict(clubs[k]),pos=o and o["pos"] or t["posEG"],ovr=o and o["ovr"] or t["ovr"],ast=ast,primera=min(r["season"] for r in p["stats"]) if p and p["stats"] else None,nac=p and p["born"]["year"],prom=round(x["sum"]/x["cal"],2) if x["cal"] else None,**{q:x[q] for q in("pj","pj1","pj2","tit","min","gol","gol1","gol2","pen","exp","cal","p8","gf","gc","pts","inv")},mm=x["gf"]-x["gc"],prom1=round(x["sum1"]/x["cal1"],2) if x["cal1"] else None,prom2=round(x["sum2"]/x["cal2"],2) if x["cal2"] else None))
if len(sys.argv) > 5:
    json.dump(out, open(sys.argv[5], "w"), ensure_ascii=False)
sinpid = [o["nombre"] for o in out if not o["pid"]]
if sinpid:
    raise SystemExit(f"sin su jugador en el archivo: {sinpid[:10]}")

C = {o["pid"]: o for o in out}
M = {int(k): v for k, v in json.load(open(MEDIDA))["temporadas"]["1999"].items()}
E = json.load(open(ELEGIBLES))["temporadas"]["1999"]
H = {p["pid"]: p for p in L["players"] if p["pid"] in C}
ZONA = {}
for t in L["teams"]:
    for x in t["seasons"]:
        if x["season"] == 1999:
            ZONA[t["abbrev"]] = x["cid"]


def antes(o):
    """OVR de sus últimas temporadas (hasta 3, con 5 partidos o más)."""
    p = H[o["pid"]]
    r = {x["season"]: x["ovr"] for x in p["ratings"]}
    g = Counter()
    for x in p["stats"]:
        if not x["playoffs"]:
            g[x["season"]] += x["gp"]
    return [(y, r[y]) for y in sorted(g) if y < 1999 and g[y] >= 5][-3:]


coma = lambda x: "–" if x is None else f"{x:.2f}".replace(".", ",")  # noqa: E731
T = ["# Posibles premios de 1999 (Apertura 1998 y Clausura 1999)", "",
     "Con los números reales del anuario 1998/99, partido por partido (`tools/argentina/premios-candidatos-1999.py`, 31/12/2026). No toca el archivo.", "",
     "- **PJ (tit.)**: partidos y titularidades de los 38 del año; **Goles (p)**: goles y, entre paréntesis, los de penal; **Asist.**: estimadas (los anuarios de estos años no traen pases de gol);",
     "- **+/−**: goles a favor menos en contra con él en cancha; **EG**: promedio de puntajes de El Gráfico; **8+**: partidos con 8 o más; **GC** e **invictas**: arqueros;",
     "- el orden es la medida de los otros años (fórmula del juego y lectura de los partidos).", ""]


def tabla(titulo, cond, k=8, clave=None, extra=None):
    T.extend([f"## {titulo}", "", "| # | Jugador | Club | Puesto | OVR | PJ (tit.) | Goles (p) | Asist. | +/− | EG | 8+ |" + (f" {extra[0]} |" if extra else ""), "|---|---|---|---|---|---|---|---|---|---|---|" + ("---|" if extra else "")])
    xs = sorted((o for o in out if cond(o)), key=clave or (lambda o: -M.get(o["pid"], -9)))[:k]
    for i, o in enumerate(xs, 1):
        T.append(f"| {i} | {o['nombre']} | {'/'.join(o['clubes'])} | {o['pos']} | {o['ovr']} | {o['pj']} ({o['tit']}) | {o['gol']}" + (f" ({o['pen']})" if o["pen"] else "") + f" | {o['ast']} | {o['mm']:+d} | {coma(o['prom'])} | {o['p8']} |" + (f" {extra[1](o)} |" if extra else ""))
    T.append("")


tabla("MVP", lambda o: True, 10)
sav = next(o for o in out if o["nombre"] == "Javier Saviola")
T += [f"Javier Saviola (RIV), tu MVP por el Olimpia de Plata y el Rey de América de 1999: {sav['pj']} PJ ({sav['tit']} de titular), {sav['gol']} goles, {sav['mm']:+d}, EG {coma(sav['prom'])}, OVR {sav['ovr']}.", ""]
for cid, nz in ((0, "Metropolitano"), (1, "Federal")):
    tabla(f"ZPOY {nz}", lambda o: ZONA[o["club"]] == cid)
tabla("FMVP (del campeón, Boca)", lambda o: o["club"] == "BOC", 6)
tabla("DPOY", lambda o: o["pos"] in ("FC", "PF", "GF", "G"))
tabla("Golden Glove", lambda o: o["pos"] == "C" and o["pj"] >= 19, 9, None, ("GC por partido / invictas", lambda o: f"{o['gc'] / (o['min'] / 90):.2f} / {o['inv']}".replace(".", ",")))
tabla("Golden Boot", lambda o: True, 8, lambda o: (-o["gol"], o["pj"]))
tabla("Playmaker (asistencias estimadas)", lambda o: o["ast"], 8, lambda o: -o["ast"])
for k_, t_, ps in (("STR", "delanteros", ("F",)), ("WNG", "extremos", ("SF",)), ("N10", "enganches", ("PG",)), ("MID", "volantes", ("G", "SG")), ("FB", "laterales", ("GF",)), ("CB", "centrales", ("FC", "PF"))):
    tabla(f"{k_} ({t_})", lambda o: o["pos"] in ps)
tabla("ROY y All-Rookie (primera temporada en la liga)", lambda o: o["pid"] in E["ROY"] and o["pj"] >= 10, 16, None, ("Nacido en", lambda o: o["nac"]))
tabla("SUB (la regla del suplente)", lambda o: o["pid"] in E["SUB"], 12)
mejora = lambda o: o["ovr"] - (sum(v for _, v in antes(o)) / len(antes(o)) if antes(o) else o["ovr"])  # noqa: E731
tabla("MIP (los que más mejoraron, con 19 partidos o más)", lambda o: o["pid"] in E["MIP"] and o["pj"] >= 19 and antes(o), 14, lambda o: -mejora(o), ("OVR antes", lambda o: ", ".join(f"{y}: {v}" for y, v in antes(o))))
eg = lambda o: -(o["prom"] or 0)  # noqa: E731
tabla("TOTS-D (por el promedio de El Gráfico, 19 partidos o más)", lambda o: o["pos"] in ("FC", "PF", "GF") and o["pj"] >= 19, 16, eg)
tabla("TOTS-M (por el promedio de El Gráfico, 19 partidos o más)", lambda o: o["pos"] in ("G", "SG", "PG") and o["pj"] >= 19, 16, eg)
tabla("TOTS-A (por el promedio de El Gráfico, 19 partidos o más)", lambda o: o["pos"] in ("SF", "F") and o["pj"] >= 19, 16, eg)
Path(SALIDA).write_text("\n".join(T).rstrip() + "\n")
print(f"{len(out)} jugadores; {SALIDA}")
