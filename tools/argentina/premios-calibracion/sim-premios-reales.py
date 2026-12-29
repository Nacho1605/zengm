# Uso: python3 -I tools/argentina/premios-calibracion/sim-premios-reales.py LIGA.json SALIDA.json  # ganadores de la gala que dio el juego en la liga simulada (temporada → premio → pids), para sim-gala.ts
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 con la liga 2027 → 2068.
import json, sys
L = json.load(open(sys.argv[1]))
out = {}
for a in L['awards']:
    if a['season'] < 2027: continue
    d = out.setdefault(str(a['season']), {})
    for x in a.get('awards', []):
        w = x.get('winner') or []
        if w and isinstance(w[0], list): w = [v for eq in w for v in eq]
        d[x['shortName']] = [v['pid'] for v in w]
json.dump(out, open(sys.argv[2], 'w'))
print(len(out), 'temporadas')
