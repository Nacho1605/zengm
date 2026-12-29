# Uso: python3 -I tools/argentina/simulacion/sim-empates-lesiones.py LIGA.json  # empates y lesiones de la simulación
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
import json, sys, collections, statistics as st
L = json.load(open(sys.argv[1]))
ULT = max(s['season'] for t in L['teams'] for s in t.get('seasons', []) if s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) > 0)  # última temporada jugada
MUESTRA = sorted(set(list(range(2027, ULT + 1, max(1, (ULT - 2027) // 6))) + [ULT]))
w = l = t = 0
for tm in L['teams']:
    for s in tm.get('seasons', []):
        if 2027 <= s['season'] <= ULT: w += s.get('won', 0); l += s.get('lost', 0); t += s.get('tied', 0)
print(f'2027-{ULT}: partidos {(w + l + t) // 2}, empates {t // 2} ({100 * t / (w + l + t):.1f} %)')
inj = collections.Counter(); dur = collections.defaultdict(list); tipos = collections.Counter()
for e in L['events']:
    if e['type'] == 'injured' and 2027 <= e['season'] <= ULT:
        inj[e['season']] += 1
        m = e.get('text', '')
        tipos[m.split('suffered a')[-1].split(' and')[0].strip()[:40] if 'suffered' in m else '?'] += 1
print('lesiones por temporada (eventos):', sorted(inj.items()))
print('las más comunes:', tipos.most_common(8))
# partidos perdidos por lesión: desde p.injuries (historial)
gm = collections.defaultdict(list)
for p in L['players']:
    for i in p.get('injuries', []):
        if 2027 <= i.get('season', 0) <= ULT: gm[i['season']].append(i.get('games', i.get('gamesRemaining', 0)))
for y in MUESTRA:
    xs = gm[y]
    if xs: print(f'{y}: {len(xs)} lesiones, partidos perdidos de media {st.mean(xs):.1f}, mediana {st.median(xs)}, total {sum(xs)} (por equipo {sum(xs)/30:.0f}, por fecha y equipo {sum(xs)/30/32:.2f} jugadores afuera)')
