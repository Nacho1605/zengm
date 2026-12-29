# Uso: python3 -I tools/argentina/simulacion/sim-historia-intacta.py LIGA.json VERSION.json  # qué cambió el juego en las estadísticas hasta 2026 (el 29/12/2026: solo agrega yearsWithTeam)
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md).
import json, sys, collections
sim = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2]))
sp = {p['pid']: p for p in sim['players']}
campos = collections.Counter(); ejemplos = []
for p in B['players']:
    q = sp[p['pid']]
    a = [x for x in p.get('stats', []) if x['season'] <= 2026]
    b = [x for x in q.get('stats', []) if x['season'] <= 2026]
    if json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True): continue
    if len(a) != len(b): campos['#filas'] += 1; continue
    for x, y in zip(a, b):
        for k in set(x) | set(y):
            if x.get(k) != y.get(k):
                campos[k] += 1
                if len(ejemplos) < 12 and k not in [e[3] for e in ejemplos]: ejemplos.append((p['firstName'] + ' ' + p['lastName'], x['season'], x.get('playoffs'), k, x.get(k), y.get(k)))
print(campos.most_common(30)); print(*ejemplos, sep='\n')
