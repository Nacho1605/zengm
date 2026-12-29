# Uso: python3 -I tools/argentina/simulacion/sim-suba.py LIGA.json VERSION.json data/argentina/planteles  # estimado del nivel con más suba al draft generado (reordena a los que jugaron)
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md).
# Qué pasaría con más suba al draft generado: cada generado +d de OVR en cada temporada,
# reordenando a los que jugaron en cada equipo (aproximación: no cambia quién juega)
import json, sys, glob, collections, statistics as st
sim = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2])); planteles = sys.argv[3]
juv = set()
for f in glob.glob(planteles + '/*.json'):
    for j in json.load(open(f)).get('jugadores', []):
        if j.get('prospecto'): juv.add((j.get('nombre') or '', j.get('apellido') or ''))
gen = {p['pid'] for p in B['players'] if p['tid'] == -2 and (p['firstName'], p['lastName']) not in juv}
porEq = collections.defaultdict(list)
for p in sim['players']:
    for y in range(2027, 2040):
        stt = [s for s in p.get('stats', []) if s['season'] == y and not s['playoffs'] and s['gp'] > 0 and s['tid'] >= 0]
        r = [r for r in p['ratings'] if r['season'] == y]
        if not stt or not r: continue
        porEq[(y, max(stt, key=lambda s: s['gp'])['tid'])].append((r[-1]['ovr'], p['pid'] in gen))
print('suba extra | ' + ' | '.join(str(y) for y in (2027, 2030, 2033, 2036, 2039)))
for d in (0, 2, 4, 6, 8, 10):
    out = []
    for y in (2027, 2030, 2033, 2036, 2039):
        ms = [st.mean(sorted((o + (d if g else 0) for o, g in v), reverse=True)[:11]) for (yy, t), v in porEq.items() if yy == y and len(v) >= 11]
        out.append(f'{st.mean(ms):.1f}')
    print(f'+{d} (draft +{12 + d}) | ' + ' | '.join(out))
