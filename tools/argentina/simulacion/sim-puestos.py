# Uso: python3 -I tools/argentina/simulacion/sim-puestos.py LIGA.json  # estadísticas por puesto de los titulares y líderes por época
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
# Estadísticas por puesto de los titulares: la historia que cargamos contra lo que hace el motor en 2027-2039
import json, sys, collections, statistics as st
L = json.load(open(sys.argv[1]))
ULT = max(s['season'] for t in L['teams'] for s in t.get('seasons', []) if s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) > 0)  # última temporada jugada
MUESTRA = sorted(set(list(range(2027, ULT + 1, max(1, (ULT - 2027) // 6))) + [ULT]))
SIM = [(a, min(a + 13, ULT)) for a in range(2027, ULT + 1, 14)]  # la simulación de a 14 temporadas
def epoca(y): return '1931-66' if y <= 1966 else '1967-89' if y <= 1989 else '1990-98' if y <= 1998 else '2026' if y == 2026 else next((f'sim {a % 100:02d}-{b % 100:02d}' for a, b in SIM if a <= y <= b), None)
EP = ['1931-66', '1967-89', '1990-98', '2026'] + [f'sim {a % 100:02d}-{b % 100:02d}' for a, b in SIM]
POS = ['C', 'FC', 'PF', 'GF', 'G', 'SG', 'PG', 'SF', 'F']
acc = collections.defaultdict(lambda: collections.defaultdict(list))
lid = collections.defaultdict(lambda: collections.defaultdict(list))
for p in L['players']:
    rs = {r['season']: r['pos'] for r in p['ratings']}
    for s in p.get('stats', []):
        if s['playoffs'] or s['gp'] < 10 or s['tid'] < 0: continue
        ep = epoca(s['season'])
        if not ep: continue
        pos = rs.get(s['season'])
        gp = s['gp']
        for k, v in (('pts', s.get('pts', 0) / gp), ('ast', s.get('ast', 0) / gp), ('orb', s.get('orb', 0) / gp), ('drb', s.get('drb', 0) / gp), ('blk', s.get('blk', 0) / gp), ('stl', s.get('stl', 0) / gp), ('min', s.get('min', 0) / gp), ('dws90', 90 * (s.get('dws') or 0) / max(s.get('min', 1), 1) * 30), ('per', s.get('per') or 0)):
            if s.get('gs', 0) >= 0.6 * gp: acc[(ep, pos)][k].append(v)
            lid[(ep, s['season'])][k].append((v, pos))
print('Titulares (60 % de los partidos o más), promedio por partido. Columnas: ' + ' | '.join(EP))
for k in ('pts', 'ast', 'orb', 'drb', 'blk', 'stl', 'min', 'dws90', 'per'):
    print(f'\n{k}' + (' (DWS por 30 partidos de 90 minutos)' if k == 'dws90' else ''))
    for pos in POS:
        print(f'  {pos:3s} ' + ' | '.join(f"{st.mean(acc[(ep, pos)][k]):6.2f}" if acc[(ep, pos)][k] else '     -' for ep in EP) + '   (n ' + '/'.join(str(len(acc[(ep, pos)][k])) for ep in EP) + ')')
print('\nLíder de cada temporada (promedio por partido, 10+ partidos): mediana del líder por época y puestos de los 10 primeros')
for k in ('pts', 'ast', 'orb', 'drb', 'blk', 'stl'):
    out = []
    for ep in EP:
        ls = []; top = collections.Counter()
        for (e, y), d in lid.items():
            if e != ep: continue
            xs = sorted(d[k], key=lambda x: -x[0]); ls.append(xs[0][0])
            for v, pos in xs[:10]: top[pos] += 1
        n = sum(top.values())
        out.append(f"{ep}: {st.median(ls):.2f} [" + ' '.join(f"{p} {100*c/n:.0f}%" for p, c in top.most_common(3)) + ']')
    print(f'  {k}: ' + ' | '.join(out))
