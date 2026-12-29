# Revisión general de OVR (paso 1): junta los datos de todos los jugadores de los
# planteles cargados, con el año completo (salidas sumadas). Uso:
#   python3 tools/argentina/revision-datos.py ARCHIVO.json SALIDA.json
# Después: python3 tools/argentina/revision-modelo.py SALIDA.json MODELO.json
import json, os, re, unicodedata, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../data/argentina/")
def norm(s): return unicodedata.normalize("NFD", s or "").encode("ascii","ignore").decode().lower().strip()
liga = json.load(open(sys.argv[1], encoding="utf8"))
T = {t["tid"]: t["abbrev"] for t in liga["teams"]}
pos = {}
libres = {}
for p in liga["players"]:
    if p["tid"] >= 0: pos[(T[p["tid"]], norm(p["firstName"]+" "+p["lastName"]))] = (p["ratings"][-1]["pos"], p["ratings"][-1]["ovr"], p.get("moodTraits", []))
    # desde la v3.10.0, los de ALD y ERC son libres (sus planteles llevan "agenciaLibre"): se buscan por nombre y nacimiento
    if p["tid"] == -1: libres.setdefault((norm(p["firstName"]+" "+p["lastName"]), p["born"]["year"]), (p["ratings"][-1]["pos"], p["ratings"][-1]["ovr"], p.get("moodTraits", [])))
sal = json.load(open(R+"salidas-2026.json", encoding="utf8"))["jugadores"]
tab = json.load(open(R+"tablas-2026.json", encoding="utf8"))
anual = {r["equipo"]: r for r in tab["anual"]}
# desde el 29/12/2026, GOD y MAD (Primera Nacional 2026, ascendidos): su tabla de la fase de grupos, con la marca "ascenso"
for z in json.load(open(R+"tablas-primera-nacional-2026.json", encoding="utf8"))["zonas"]:
    for r in z["filas"]:
        if r["abbrev"] not in anual: anual[r["abbrev"]] = {"equipo": r["abbrev"], "pts": r["pts"], "j": r["pj"], "gf": r["gf"], "gc": r["gc"], "ascenso": True}
COPA = {"BOC":3,"EST":3,"PLA":2.5,"INR":1.5,"ROS":1.2,"BEL":1,"LAN":0.8,"RIV":0.8,"TIG":0.7,"BAN":0.6,"RAC":0.5,"RIE":0.5,"ARG":0.3,"SLO":0.3,"BAR":0.3,"GIM":0.2,"IND":0.2,"INS":0.2,"VEL":0.2,"ATU":0.6,"ALD":0.2}
G = {"C":"ARQ","FC":"CEN","PF":"CEN","GF":"LAT","G":"MED","SG":"MED","PG":"OFE","SF":"OFE","F":"DEL"}
# valores fijados por el usuario: listas de la escalera + decisiones anotadas
fijos = set()
for f in os.listdir(R+"escalera/listas"):
    for l in open(R+"escalera/listas/"+f, encoding="utf8"):
        m = re.match(r"^([A-Z]{3}) (.+?): (\d+) → (\d+)", l.strip())
        if m: fijos.add((m.group(1), norm(m.group(2))))
MANUAL = [("BOC","Santiago Ascacíbar"),("BOC","Miguel Merentiel"),("BOC","Lautaro Blanco"),("BOC","Leandro Lozano"),("RAC","Adrián Martínez"),
 ("SLO","Facundo Farías"),("IND","Ezequiel Ávila"),("TAL","Franco Fattori"),("IND","Santiago Mele"),("RAC","Valentín Carboni"),("VEL","Facundo Sanguinetti"),
 ("RAC","Facundo Cambeses"),("UNI","Cristian Tarragona"),("RIV","Sebastián Driussi"),("PLA","Juan Carlos Gauto"),("PLA","Bautista Merlini"),("PLA","Franco Zapiola"),
 ("BOC","Sebastián Villa"),("INR","Matías Fernández"),("BEL","Thiago Cardozo"),("INR","Sheyko Studer"),("INR","Álex Arce"),
 # OVR que el usuario cambió en el juego (v2.27.7), juveniles que sostuvo (v2.27.5), propuestas denegadas y el top
 ("DYJ","Valentín Loza"),("DYJ","Tiziano Perrotta"),("GIM","Nicolás Barros Schelotto"),("NOB","Facundo Guch"),("RIV","Tobías Andrada"),
 ("ROS","Ignacio Ovando"),("TAL","Giovanni Baroni"),("TIG","Alan Barrionuevo"),("TIG","Gonzalo Martínez"),("TIG","Santiago López"),
 ("TIG","Jerónimo Dómina"),("VEL","Luca Feler"),("BOC","Leonel Flores"),("BOC","Tomás Aranda"),("BOC","Facundo Herrera"),
 ("EST","Edwuin Cetré"),("IND","Rodrigo Rey"),("ARG","Hernán López Muñoz"),("RIE","Braian Sánchez"),("ALD","Joaquín Pombo"),
 ("BOC","Leandro Paredes"),("ROS","Ángel Di María"),("RIV","Gonzalo Montiel"),("RIV","Thiago Almada"),("RIV","Ángel Correa"),
 ("GEM","César Rigamonti"),("ARG","Facundo Jainikoski"),
 ("GEM","Facundo Lencioni")]  # Jainikoski: valor del usuario (propuestas del 25 y 27/11 sin cambios). Lencioni: −1 del usuario (01/12, v2.34.1)
for e,n in MANUAL: fijos.add((e, norm(n)))
FIJOS_EQUIPO = {"GOD", "MAD"}  # planteles con los OVR que aprobó el usuario (24/12/2026, v3.10.0)
out = []
for f in sorted(os.listdir(R+"planteles")):
    if not f.endswith(".json"): continue
    d = json.load(open(R+"planteles/"+f, encoding="utf8")); eq = d["equipo"]
    agencia = bool(d.get("agenciaLibre"))
    for j in d["jugadores"]:
        if j.get("prospecto"): continue
        nom = (j["nombre"]+" "+j["apellido"]).strip()
        edad = 2026 - int(j["nac"][-4:])
        otros = [s for s in sal if s["club"] != eq and norm(s["nombre"]+" "+s["apellido"]) == norm(nom) and abs(s.get("edad", edad) - edad) <= 1 and not (eq == "DYJ" and j["apellido"] == "Sosa")]
        suma = lambda k: (j.get(k) or 0) + sum((s.get(k) or 0) for s in otros)
        fich = j.get("fichado")
        medio = bool(fich) and int(fich[3:5]) >= 7 and int(fich[-4:]) == 2026 and not any((s.get("min") or 0) > 0 for s in otros) and (j.get("pj") or 0) <= 20  # el otro club sin minutos (Marcos Ledesma, DYJ → INS) no cuenta
        pz = libres.get((norm(nom), int(j["nac"][-4:]))) if agencia else pos.get((eq, norm(nom)))
        if not pz: print("sin posición", eq, nom, file=sys.stderr); continue
        out.append(dict(eq=eq, nombre=nom, ap=j["apellido"], g=G[pz[0]], pos=pz[0], ovr=pz[1], edad=edad, pj=suma("pj"), min=suma("min"),
            entro=suma("entro"), goles=suma("goles"), asist=suma("asist"), sofa=j.get("sofascore"), valor=j.get("valor") or 10000,
            capitan=bool(j.get("capitan") or j.get("capitanias")), leal=("L" in pz[2]), mano=bool(j.get("ratings")), medio=medio,
            otros=",".join(s["club"] for s in otros), fijo=(eq, norm(nom)) in fijos or bool(j.get("ratings")) or eq in FIJOS_EQUIPO,
            ppg=anual[eq]["pts"]/anual[eq]["j"], copa=COPA.get(eq,0), lesion=(j.get("lesion") or {}).get("partidos",0),
            ascenso=bool(anual[eq].get("ascenso")), libre=agencia, n=j.get("n")))
json.dump(out, open(sys.argv[2], "w", encoding="utf8"), ensure_ascii=False)
print(len(out), "jugadores;", sum(1 for x in out if x["fijo"]), "con valor fijado por el usuario o ratings a mano")
