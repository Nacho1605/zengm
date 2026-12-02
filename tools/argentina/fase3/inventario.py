# Inventario de lo que tiene un archivo de liga, para la fase 3 (desde el
# 02/12/2026): qué variables históricas están cargadas y cuáles vacías. Uso:
#
#   python3 tools/argentina/fase3/inventario.py ARCHIVO.json
import json
import sys
from collections import Counter, defaultdict

L = json.load(open(sys.argv[1]))
ga = L["gameAttributes"]
S = ga["season"]
print(f"# Inventario de {sys.argv[1].split('/')[-1]} (temporada {S})\n")
print("## Partes del archivo\n")
for k, v in L.items():
    print(f"- {k}: {len(v) if isinstance(v, (list, dict)) else v}")

T = L["teams"]
print("\n## Equipos\n")
print(f"- {len(T)} clubes: {sum(not t.get('disabled') for t in T)} activos, {sum(bool(t.get('disabled')) for t in T)} inactivos.")
filas = [(t, s) for t in T for s in t.get("seasons", [])]
hist = [(t, s) for t, s in filas if s["season"] < S]
print(f"- Filas de temporada: {len(filas)} ({len(hist)} antes de {S}), de {min(s['season'] for _, s in filas)} a {max(s['season'] for _, s in filas)}.")
uso = Counter()
for _, s in hist:
    for k, v in s.items():
        if v not in (0, None, "", [], {}) and not (k == "ownerMood"):
            uso[k] += 1
print(f"- Campos con datos en las filas históricas: " + ", ".join(f"{k} ({n})" for k, n in sorted(uso.items())))
clubes = Counter(t["abbrev"] for t, _ in hist)
print(f"- Clubes con temporadas históricas: {len(clubes)}; más filas: " + ", ".join(f"{a} {n}" for a, n in clubes.most_common(8)))
st = [(t, x) for t in T for x in t.get("stats", [])]
print(f"- Estadísticas de equipo (teams[].stats): {len(st)} filas, temporadas {sorted({x['season'] for _, x in st})}.")
ret = [(t["abbrev"], r) for t in T for r in t.get("retiredJerseyNumbers", [])]
print(f"- Camisetas retiradas: {len(ret)}.")

P = L["players"]
print("\n## Jugadores\n")
tipos = Counter("equipo" if p["tid"] >= 0 else {-1: "libre", -2: "prospecto", -3: "retirado"}.get(p["tid"], str(p["tid"])) for p in P)
print(f"- {len(P)} jugadores: " + ", ".join(f"{k} {n}" for k, n in tipos.items()) + ".")
con_stats = [p for p in P if p.get("stats")]
hist_stats = [p for p in P if any(x["season"] < S for x in p.get("stats", []))]
print(f"- Con filas de estadísticas: {len(con_stats)}; con temporadas anteriores a {S}: {len(hist_stats)} "
      f"({', '.join(sorted(p['firstName'] + ' ' + p['lastName'] for p in hist_stats)[:15])}).")
campos_st = Counter(k for p in P for x in p.get("stats", []) if x["season"] < S for k, v in x.items() if v not in (0, None))
print(f"- Campos de esas filas: " + ", ".join(f"{k} ({n})" for k, n in sorted(campos_st.items())))
rat = Counter(len(p.get("ratings", [])) for p in P)
print(f"- Filas de ratings por jugador: " + ", ".join(f"{k}: {n}" for k, n in sorted(rat.items())))
aw = Counter(a["type"] for p in P for a in p.get("awards", []))
print(f"- Premios en las fichas: " + (", ".join(f"{k} ({n})" for k, n in aw.most_common()) or "ninguno"))
for campo in ("injuries", "salaries", "transactions", "relatives"):
    n = sum(bool(p.get(campo)) for p in P)
    print(f"- {campo}: {n} jugadores con datos")
print(f"- Con lugar de nacimiento: {sum(bool(p.get('born', {}).get('loc')) for p in P)}; con College: {sum(bool(p.get('college')) for p in P)}; "
      f"con foto: {sum(bool(p.get('imgURL')) for p in P)}; Salón de la Fama: {sum(bool(p.get('hof')) for p in P)}; con año de muerte: {sum(bool(p.get('diedYear')) for p in P)}; con nota: {sum(bool(p.get('note')) for p in P)}.")
naci = Counter(p.get("born", {}).get("loc") for p in P if p["tid"] >= 0)
print(f"- Nacionalidades en los planteles: " + ", ".join(f"{k} {n}" for k, n in naci.most_common(8)))
print(f"- Retirados: {tipos['retirado']}; con retiro anterior a {S}: {sum(1 for p in P if p.get('retiredYear') and p['retiredYear'] < S)}.")
draft = Counter(p["draft"]["year"] for p in P if p["draft"].get("year") is not None and p["draft"]["year"] < 2000)
print(f"- Draft antes de 2000: {sum(draft.values())} jugadores (el más viejo, {min(draft) if draft else '-'}).")

print("\n## Liga\n")
aws = L.get("awards", [])
print(f"- Premios por temporada: {len(aws)} entradas ({aws[0]['season']}-{aws[-1]['season']}); con premios cargados: {sum(bool(a.get('awards')) for a in aws)}.")
ev = Counter(e.get("type") for e in L.get("events", []))
print(f"- Eventos (historial de noticias): {sum(ev.values())}: " + ", ".join(f"{k} {n}" for k, n in ev.most_common()))
print(f"- Llaves de playoffs: {len(L.get('playoffSeries', []))}; cara a cara: {len(L.get('headToHeads', []))} temporadas; "
      f"partidos con box score: {len(L.get('games', []))}; hazañas: {len(L.get('playerFeats', []))}; líderes por temporada: {len(L.get('seasonLeaders', []))}; "
      f"Juegos de las Estrellas: {len(L.get('allStars', []))}; sorteos del draft: {len(L.get('draftLotteryResults', []))}; eventos programados: {len(L.get('scheduledEvents', []))}.")
hist_ga = [k for k, v in ga.items() if isinstance(v, list) and v and isinstance(v[0], dict) and "start" in v[0]]
print(f"- Configuración con historia (cambia por temporada): " + ", ".join(f"{k} ({len(ga[k])})" for k in hist_ga))
