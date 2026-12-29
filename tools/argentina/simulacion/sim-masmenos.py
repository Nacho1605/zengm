# Uso: python3 -I tools/argentina/simulacion/sim-masmenos.py LIGA.json  # diferencia por partido de los equipos (del +/-) por época: historia contra la simulación
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
# Escala del +/- y de los playoffs: historia (lo que cargamos) contra la simulación (el motor)
import json, sys, collections, statistics as st
L = json.load(open(sys.argv[1]))
ULT = max(s['season'] for t in L['teams'] for s in t.get('seasons', []) if s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) > 0)  # última temporada jugada
MUESTRA = sorted(set(list(range(2027, ULT + 1, max(1, (ULT - 2027) // 6))) + [ULT]))
SIM = [(a, min(a + 13, ULT)) for a in range(2027, ULT + 1, 14)]  # la simulación de a 14 temporadas
T = {t['tid']: t for t in L['teams']}
# por equipo y temporada: suma del +/- de sus jugadores / (11 × partidos del equipo) ≈ diferencia de puntos por partido
eq = collections.defaultdict(lambda: [0.0, 0, 0.0, 0])
for p in L['players']:
    for s in p.get('stats', []):
        if s['tid'] < 0: continue
        k = (s['season'], s['tid'], s['playoffs'])
        e = eq[k]; e[0] += s.get('pm') or 0; e[2] += s.get('min') or 0; e[3] += s.get('pts') or 0
gp = {}
for t in L['teams']:
    for s in t.get('seasons', []):
        gp[(s['season'], t['tid'])] = (s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) + s.get('otl', 0), s.get('playoffRoundsWon', -1))
def epoca(y): return '1931-1966' if y <= 1966 else '1967-1989' if y <= 1989 else '1990-1998' if y <= 1998 else '2026' if y == 2026 else next((f'{a}-{b}' for a, b in SIM if a <= y <= b), None)
res = collections.defaultdict(list); camp = collections.defaultdict(list); po = collections.defaultdict(list)
for (y, tid, pl), (pm, _, mn, pts) in eq.items():
    ep = epoca(y)
    if not ep or (y, tid) not in gp: continue
    g, rw = gp[(y, tid)]
    if pl:
        if mn >= 11 * 90: po[ep].append(pm / (mn / 90))
        continue
    if g < 10 or mn < 11 * 90 * g * 0.3: continue
    m = pm / (mn / 90); res[ep].append(m)
    if rw >= (4 if y >= 2027 else 3): camp[ep].append(m)
print('época | equipos (cobertura media de minutos) |  | dif. por partido del mejor (p90) | del campeón (mediana) | desvío entre equipos | playoffs: dif. por partido p90')
for ep in ['1931-1966', '1967-1989', '1990-1998', '2026'] + [f'{a}-{b}' for a, b in SIM]:
    xs = sorted(res[ep]); ps = sorted(po[ep])
    if not xs: continue
    print(f"{ep} | {len(xs)} | {xs[int(0.9*len(xs))]:.1f} | {st.median(camp[ep]) if camp[ep] else float('nan'):.1f} | {st.pstdev(xs):.1f} | {ps[int(0.9*len(ps))] if ps else float('nan'):.1f}")
# partidos de playoffs por temporada del campeón y equipos en playoffs
for y in [1950, 1980, 1995, 2026] + MUESTRA:
    n = sum(1 for (yy, tid), (g, rw) in gp.items() if yy == y and rw >= 0)
    print(y, 'equipos en playoffs', n)
