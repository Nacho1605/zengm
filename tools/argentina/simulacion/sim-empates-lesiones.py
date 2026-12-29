# Uso: python3 -I tools/argentina/simulacion/sim-empates-lesiones.py LIGA.json  # empates y lesiones de la simulación
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md).
import json, sys, collections, statistics as st
L = json.load(open(sys.argv[1]))
w = l = t = 0
for tm in L['teams']:
    for s in tm.get('seasons', []):
        if 2027 <= s['season'] <= 2039: w += s.get('won', 0); l += s.get('lost', 0); t += s.get('tied', 0)
print(f'2027-2039: partidos {(w + l + t) // 2}, empates {t // 2} ({100 * t / (w + l + t):.1f} %)')
inj = collections.Counter(); dur = collections.defaultdict(list); tipos = collections.Counter()
for e in L['events']:
    if e['type'] == 'injured' and 2027 <= e['season'] <= 2039:
        inj[e['season']] += 1
        m = e.get('text', '')
        tipos[m.split('suffered a')[-1].split(' and')[0].strip()[:40] if 'suffered' in m else '?'] += 1
print('lesiones por temporada (eventos):', sorted(inj.items()))
print('las más comunes:', tipos.most_common(8))
# partidos perdidos por lesión: desde p.injuries (historial)
gm = collections.defaultdict(list)
for p in L['players']:
    for i in p.get('injuries', []):
        if 2027 <= i.get('season', 0) <= 2039: gm[i['season']].append(i.get('games', i.get('gamesRemaining', 0)))
for y in (2027, 2033, 2039):
    xs = gm[y]
    if xs: print(f'{y}: {len(xs)} lesiones, partidos perdidos de media {st.mean(xs):.1f}, mediana {st.median(xs)}, total {sum(xs)} (por equipo {sum(xs)/30:.0f}, por fecha y equipo {sum(xs)/30/32:.2f} jugadores afuera)')
