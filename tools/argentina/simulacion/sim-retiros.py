# Uso: python3 -I tools/argentina/simulacion/sim-retiros.py LIGA.json  # edades de retiro y jugadores de 40 o más
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
# Edades de retiro y jugadores de 40 o más en cancha, en la simulación
import json, sys, collections
L = json.load(open(sys.argv[1]))
ULT = max(s['season'] for t in L['teams'] for s in t.get('seasons', []) if s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) > 0)  # última temporada jugada
MUESTRA = sorted(set(list(range(2027, ULT + 1, max(1, (ULT - 2027) // 6))) + [ULT]))
ret = collections.Counter(); ret_pos = collections.defaultdict(list)
for p in L['players']:
    if p['tid'] != -3 or (p.get('retiredYear') or 0) < 2027: continue
    st = [s for s in p.get('stats', []) if not s['playoffs'] and s['gp'] > 0 and s['season'] >= 2027]
    if not st: continue
    e = p['retiredYear'] - p['born']['year']; ret[e] += 1
    ret_pos['arquero' if p['ratings'][-1]['pos'] == 'C' else 'de campo'].append(e)
print('edad de retiro (los que jugaron en la simulación):', sorted(ret.items()))
for k, v in ret_pos.items(): v.sort(); print(f'  {k}: {len(v)}, mediana {v[len(v)//2]}, 40 o más: {sum(x >= 40 for x in v)}, 42 o más: {sum(x >= 42 for x in v)}')
print('jugadores de 40 o más con partidos, por temporada (de campo / arqueros) y sus minutos:')
for y in range(2027, ULT + 1):
    c = [0, 0]; mins = 0; tot = 0
    for p in L['players']:
        st = [s for s in p.get('stats', []) if s['season'] == y and not s['playoffs'] and s['gp'] > 0]
        if not st: continue
        m = sum(s['min'] for s in st); tot += m
        if y - p['born']['year'] >= 40:
            r = [r for r in p['ratings'] if r['season'] == y]
            c[1 if r and r[-1]['pos'] == 'C' else 0] += 1; mins += m
    print(f'  {y}: {c[0]} de campo, {c[1]} arqueros; {100*mins/tot:.1f} % de los minutos')
