# Pares de cada jugador para la revisión de OVR (29/12/2026).
#
# Uso: python3 tools/argentina/revision-pares.py M.json SALIDA.json [--informe]
#   M.json: la salida de revision-modelo.py (D.json → M.json).
#   SALIDA.json: lo mismo, con "pares" (mediana del OVR de los 10 jugadores más
#   parecidos de su línea, de 21 años o más) y "paresN" (los 6 primeros, con su OVR).
#   --informe: lista los que tienen el modelo y los pares del mismo lado, a 2 o
#   más del OVR (los que miró la revisión del 29/12, `revision-ovr-2026-12-29.md`).
# Parecido: minutos (los de medio año, ×2), titularidades, goles y asistencias
# cada 90' (más peso en los de ataque), puntos por partido del equipo,
# Sofascore, valor, edad y si jugó en la Primera Nacional (GOD, MAD).
# Los arqueros no tienen pares (se comparan con la lista del usuario).
import json, math, statistics as st, sys
M = json.load(open(sys.argv[1]))
def vec(x):
    m = x['min'] * (2 if x['medio'] else 1)
    tit = max(x['pj'] - x['entro'], 0) * (2 if x['medio'] else 1)
    ga = (x['goles'] + x['asist']) / max(x['min'], 270) * 90
    peso = 3 if x['g'] in ('OFE', 'DEL') else 1.5 if x['g'] == 'MED' else 0.8
    return [math.log(max(m, 30)) / 1.2, tit / 12, ga * peso, x['ppg'] * 2.2,
            ((x['sofa'] or 6.75) - 6.75) * 6, math.log10(max(x['valor'], 1e4)) * 1.6,
            (x['edad'] - 27) / 6, 1.5 if x.get('ascenso') else 0]
for x in M:
    x['v'] = vec(x)
def dist(a, b):
    return math.sqrt(sum((p - q) ** 2 for p, q in zip(a, b)))
for x in M:
    if x['edad'] < 21 or x['g'] == 'ARQ':
        continue
    ps = sorted([y for y in M if y is not x and y['g'] == x['g'] and y['edad'] >= 21],
                key=lambda y: dist(x['v'], y['v']))[:10]
    x['pares'] = st.median([y['ovr'] for y in ps])
    x['paresN'] = [f"{y['eq']} {y['ap'][:10]} {y['ovr']}" for y in ps[:6]]
for x in M:
    x.pop('v', None)
json.dump(M, open(sys.argv[2], 'w'), ensure_ascii=False)
if '--informe' in sys.argv:
    fl = [x for x in M if 'pares' in x and x['min'] >= 300 and
          ((x['esperado'] - x['ovr']) * (x['pares'] - x['ovr']) > 0) and
          abs((x['esperado'] + x['pares']) / 2 - x['ovr']) >= 2]
    for x in sorted(fl, key=lambda x: (x['fijo'], (x['esperado'] + x['pares']) / 2 - x['ovr'])):
        print(f"{'F ' if x['fijo'] else '  '}{x['eq']} {x['nombre'][:22]:22} {x['pos']:2} {x['ovr']}"
              f" modelo {x['esperado']:.0f} pares {x['pares']:.0f} | {'; '.join(x['paresN'])}")
