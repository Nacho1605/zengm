# Uso: python3 -I tools/argentina/simulacion/sim-per.py LIGA.json  # PER medio por minuto y sumas de EWA, VORP y WS por temporada
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
import json, sys, collections
L = json.load(open(sys.argv[1]))
ULT = max(s['season'] for t in L['teams'] for s in t.get('seasons', []) if s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) > 0)  # última temporada jugada
MUESTRA = sorted(set(list(range(2027, ULT + 1, max(1, (ULT - 2027) // 6))) + [ULT]))
acc = collections.defaultdict(lambda: [0.0, 0.0, 0.0, 0.0, 0.0])
for p in L['players']:
    for s in p.get('stats', []):
        if s['playoffs'] or s['tid'] < 0 or not s.get('min'): continue
        a = acc[s['season']]; a[0] += (s.get('per') or 0) * s['min']; a[1] += s['min']; a[2] += (s.get('ewa') or 0); a[3] += (s.get('vorp') or 0); a[4] += (s.get('ows') or 0) + (s.get('dws') or 0)
for y in [1935, 1950, 1965, 1975, 1985, 1995, 1998, 2026] + MUESTRA:
    a = acc[y]
    print(f"{y}: PER medio por minuto {a[0]/a[1]:.2f}; suma EWA {a[2]:.0f}; suma VORP {a[3]:.0f}; suma WS {a[4]:.0f}; minutos {a[1]:.0f}")
