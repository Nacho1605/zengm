# Uso: python3 -I tools/argentina/simulacion/sim-relleno.py LIGA.json VERSION.json  # jugadores que creó el juego durante la simulación (agentes libres de relleno)
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md).
# Los jugadores que creó el juego durante la simulación (no estaban en la v3.11.7)
import json, sys, collections
sim = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2]))
bp = {p['pid'] for p in B['players']}
nuevos = [p for p in sim['players'] if p['pid'] not in bp]
print('nuevos', len(nuevos), 'pid', min(p['pid'] for p in nuevos), max(p['pid'] for p in nuevos))
pos = collections.Counter(p['ratings'][0]['pos'] for p in nuevos)
print('puesto al crearse', pos.most_common())
# cuándo aparecen: primera temporada de ratings
prim = collections.Counter(p['ratings'][0]['season'] for p in nuevos); print('primera fila de ratings', sorted(prim.items()))
# partidos jugados
gp = collections.Counter(); minutos = 0; tot_min = 0
for p in sim['players']:
    for s in p.get('stats', []):
        if s['season'] >= 2027 and not s['playoffs']:
            tot_min += s['min']
            if p['pid'] not in bp: minutos += s['min']; gp[s['season']] += s['gp']
print('partidos jugados por los nuevos, por año', sorted(gp.items()))
print(f'minutos de los nuevos: {minutos:.0f} de {tot_min:.0f} ({100*minutos/tot_min:.2f} %)')
# ejemplos
for p in sorted(nuevos, key=lambda p: -sum(s['min'] for s in p.get('stats', [])))[:12]:
    r = p['ratings']
    print(p['pid'], p['firstName'], p['lastName'], p['born'], p.get('college'), p['draft'], 'pos', r[0]['pos'], 'ovr', [x['ovr'] for x in r], 'min', round(sum(s['min'] for s in p.get('stats', []))), 'tid', p['tid'])
# eventos que hablen de ellos
ev = collections.Counter()
nset = {p['pid'] for p in nuevos}
for e in sim['events']:
    if any(pid in nset for pid in e.get('pids', [])): ev[e['type']] += 1
print('eventos', ev.most_common())
