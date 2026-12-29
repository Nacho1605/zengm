# Uso: python3 -I tools/argentina/simulacion/sim-salon-estrellas.py LIGA.json  # Salón de la Fama del juego y partidos de las Estrellas de la simulación
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
# Salón de la Fama del juego y Estrellas en la simulación (2027-2039)
import json, sys, collections
L = json.load(open(sys.argv[1]))
P = {p['pid']: p for p in L['players']}
T = {t['tid']: t['abbrev'] for t in L['teams']}
ev = [e for e in L['events'] if e['type'] == 'hallOfFame' and e['season'] >= 2027]
print('Entraron al Salón de la Fama (eventos desde 2027):', len(ev))
for e in ev:
    for pid in e.get('pids', []):
        p = P.get(pid)
        if not p: continue
        ovr = max(r['ovr'] for r in p['ratings'])
        print(f"  {e['season']}: {p['firstName']} {p['lastName']} (nació {p['born']['year']}, se retiró {p.get('retiredYear')}, mejor OVR {ovr})")
ret = [p for p in L['players'] if p['tid'] == -3 and (p.get('retiredYear') or 0) >= 2027]
print('Retirados en la simulación:', len(ret), 'edad media de retiro', round(sum(p['retiredYear'] - p['born']['year'] for p in ret) / len(ret), 1))
for n in ('Ángel Di María', 'Leandro Paredes', 'Gonzalo Montiel', 'Ángel Correa', 'Nacho Fernández', 'Thiago Almada'):
    p = next((p for p in L['players'] if f"{p['firstName']} {p['lastName']}" == n), None)
    if p: print(f"  {n}: {'retirado en ' + str(p.get('retiredYear')) + ' a los ' + str(p['retiredYear'] - p['born']['year']) if p['tid'] == -3 else 'sigue (tid ' + str(p['tid']) + ')'}; Salón: {'sí' if p.get('hof') else 'no'}")
print('\nEstrellas desde 2027 (tienda allStars):')
for a in sorted((a for a in L['allStars'] if a['season'] >= 2027), key=lambda a: a['season']):
    ps = [x for eq in a['teams'] for x in eq]
    pos = collections.Counter()
    for x in ps:
        p = P[x['pid']]; r = [r for r in p['ratings'] if r['season'] == a['season']]
        pos[r[-1]['pos'] if r else '?'] += 1
    mvp = a.get('mvp'); m = P.get(mvp['pid']) if mvp else None
    print(f"  {a['season']}: {len(ps)} jugadores; capitanes {', '.join(P[x['pid']]['lastName'] for x in [eq[0] for eq in a['teams']])}; resultado {a.get('score')}; MVP {m['firstName'] + ' ' + m['lastName'] if m else '—'}; puestos {dict(sorted(pos.items()))}")
