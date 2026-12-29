# Uso: python3 -I tools/argentina/simulacion/sim-nivel.py LIGA.json VERSION.json data/argentina/planteles  # nivel por temporada según el origen de cada jugador y promedio de los 11 mejores por equipo
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md).
# Nivel de la liga simulada por temporada, con cada jugador clasificado por su origen en la v3.11.7
import json, sys, glob, collections, statistics as st
sim = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2])); planteles = sys.argv[3]
juv = set()
for f in glob.glob(planteles + '/*.json'):
    for j in json.load(open(f)).get('jugadores', []):
        if j.get('prospecto'): juv.add((j.get('nombre') or '', j.get('apellido') or ''))
origen = {}
for p in B['players']:
    if p['tid'] >= 0 or p['tid'] == -1: origen[p['pid']] = 'real'
    elif p['tid'] == -2: origen[p['pid']] = 'juvenil real' if (p['firstName'], p['lastName']) in juv else 'draft generado'
    else: origen[p['pid']] = 'histórico'
print('origen en la v3.11.7:', collections.Counter(origen.values()))
T = {t['tid']: t['abbrev'] for t in sim['teams']}
ultima = max(s['season'] for p in sim['players'] for s in p.get('stats', []) if s['gp'] > 0)
filas = []; equipos = []
for y in range(2026, ultima + 1):
    xs = []; eq = collections.defaultdict(list)
    for p in sim['players']:
        stt = [s for s in p.get('stats', []) if s['season'] == y and not s['playoffs'] and s['gp'] > 0 and s['tid'] >= 0]
        if not stt: continue
        r = [r for r in p['ratings'] if r['season'] == y]
        if not r: continue
        o = r[-1]['ovr']; tid = max(stt, key=lambda s: s['gp'])['tid']
        xs.append((o, origen.get(p['pid'], 'relleno del juego'), y - p['born']['year'], sum(s['min'] for s in stt)))
        eq[tid].append(o)
    xs.sort(key=lambda x: -x[0])
    top = xs[:100]; c = collections.Counter(x[1] for x in top)
    minutos = collections.Counter(); tot = sum(x[3] for x in xs)
    for x in xs: minutos[x[1]] += x[3]
    filas.append((y, len(xs), xs[0][0], xs[9][0], xs[29][0], xs[99][0], xs[199][0], st.median(x[0] for x in xs), c.get('real', 0), c.get('juvenil real', 0), c.get('draft generado', 0), c.get('relleno del juego', 0), sum(x[2] for x in top) / 100,
                  {k: round(100 * v / tot, 1) for k, v in minutos.items()}))
    t11 = sorted((st.mean(sorted(v, reverse=True)[:11]), T[k]) for k, v in eq.items() if len(v) >= 11)
    equipos.append((y, len(t11), st.mean(x[0] for x in t11), t11[-1], t11[0]))
print('temporada | jugadores | 1.º | 10.º | 30.º | 100.º | 200.º | mediana | top100: reales, juveniles reales, draft generado, relleno | edad media top100 | % de minutos')
for f in filas: print(' | '.join(str(round(x, 1)) if isinstance(x, float) else str(x) for x in f))
print('\ntemporada | equipos | promedio de los 11 mejores | el más fuerte | el más flojo')
for y, n, m, a, b in equipos: print(f'{y} | {n} | {m:.1f} | {a[1]} {a[0]:.1f} | {b[1]} {b[0]:.1f}')
