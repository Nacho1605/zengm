# Uso: python3 -I tools/argentina/simulacion/sim-premios.py LIGA.json  # ganadores de la gala del juego en las temporadas simuladas, con puesto, club, OVR y edad
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
# Ganadores de la gala del juego en 2027-2039, con puesto, club, OVR y edad
import json, sys, collections
sim = json.load(open(sys.argv[1]))
P = {p['pid']: p for p in sim['players']}
T = {t['tid']: t['abbrev'] for t in sim['teams']}
def info(pid, tid, y):
    p = P[pid]; r = [r for r in p['ratings'] if r['season'] == y]
    r = r[-1] if r else {}
    return f"{p['firstName']} {p['lastName']} ({T.get(tid, tid)}, {r.get('pos')}, {r.get('ovr')}, {y - p['born']['year']})"
camp = {}
for t in sim['teams']:
    for s in t.get('seasons', []):
        if s['season'] >= 2027 and s.get('playoffRoundsWon', -1) >= 4: camp[s['season']] = t['abbrev']
pos = collections.defaultdict(collections.Counter)
for a in sorted((a for a in sim['awards'] if a['season'] >= 2027), key=lambda a: a['season']):
    y = a['season']
    print(f"\n== {y} (campeón {camp.get(y)})")
    for x in a['awards']:
        w = x.get('winner') or []
        if w and isinstance(w[0], list): w = [v for eq in w for v in eq]
        if not w: print(f"  {x['shortName']}: —"); continue
        if x['shortName'] in ('TOTSD', 'TOTSM', 'TOTSA', 'AllRookie', 'TOTSR'):
            print(f"  {x['shortName']}: " + '; '.join(info(v['pid'], v['tid'], y) for v in w))
            for v in w: pos[x['shortName']][[r for r in P[v['pid']]['ratings'] if r['season'] == y][-1]['pos']] += 1
        else:
            print(f"  {x['shortName']}: {info(w[0]['pid'], w[0]['tid'], y)}" + (f"  | 2.º {info(w[1]['pid'], w[1]['tid'], y)}" if len(w) > 1 and x['shortName'] in ('MVP', 'DPOY') else ''))
            pos[x['shortName']][[r for r in P[w[0]['pid']]['ratings'] if r['season'] == y][-1]['pos']] += 1
print(f'\nPuestos de los ganadores 2027-{max(camp)}:')
for k, c in pos.items(): print(f"  {k}: {dict(c.most_common())}")
