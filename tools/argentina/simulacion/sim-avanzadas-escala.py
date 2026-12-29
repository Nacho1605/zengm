# Uso: python3 -I tools/argentina/simulacion/sim-avanzadas-escala.py LIGA.json data/argentina/conversion/motor-temporadas.json.gz  # escala de las avanzadas: motor viejo, historia y simulación
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
# Escala de las estadísticas avanzadas: el motor viejo (ligas de la v2.34.12), la historia que cargamos (1990-1998) y la simulada nueva (2027-2039)
import json, gzip, sys, collections, statistics as st
K = ['per', 'ewa', 'astp', 'blkp', 'drbp', 'orbp', 'stlp', 'trbp', 'usgp', 'drtg', 'ortg', 'pm100', 'onOff100', 'dws', 'ows', 'obpm', 'dbpm', 'vorp']
d = json.load(gzip.open(sys.argv[2])); ix = {k: i for i, k in enumerate(d['columnas'])}
pool = collections.defaultdict(lambda: collections.defaultdict(list))
for f in d['filas']:
    g = f[ix['gp']]
    if g < 10 or f[ix['gs']] < 0.6 * g: continue
    for k in K: pool[f[0]][k].append(f[ix[k]] / (g if k in ('ewa', 'dws', 'ows', 'vorp') else 1))
L = json.load(open(sys.argv[1]))
hist = collections.defaultdict(lambda: collections.defaultdict(list)); sim = collections.defaultdict(lambda: collections.defaultdict(list))
for p in L['players']:
    rs = {r['season']: r['pos'] for r in p['ratings']}
    for s in p.get('stats', []):
        if s['playoffs'] or s['gp'] < 10 or s['tid'] < 0 or s.get('gs', 0) < 0.6 * s['gp']: continue
        y = s['season']; dst = hist if 1990 <= y <= 1998 else sim if y >= 2027 else None
        if dst is None: continue
        for k in K:
            v = s.get(k)
            if v is not None: dst[rs.get(y)][k].append(v / (s['gp'] if k in ('ewa', 'dws', 'ows', 'vorp') else 1))
print('titulares; ewa, dws, ows y vorp por partido. Cada celda: motor viejo / historia 1990-98 / simulada desde 2027')
for k in K:
    print(k.ljust(9) + ' '.join(f"{pos}:{st.mean(pool[pos][k]):.2f}/{st.mean(hist[pos][k]):.2f}/{st.mean(sim[pos][k]):.2f}" for pos in ('C', 'FC', 'GF', 'G', 'PG', 'F')))
