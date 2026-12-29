# Uso: python3 -I tools/argentina/simulacion/sim-picos.py LIGA.json VERSION.json data/argentina/planteles  # picos de OVR: los más altos, juveniles reales y draft generado por camada
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md); desde la liga 2027 → 2068, con la última temporada jugada de la liga (ULT), no 2039.
# Picos de OVR en la simulación: los más altos, los juveniles reales y el draft generado por camada
import json, sys, glob, collections, statistics as st
sim = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2])); planteles = sys.argv[3]
ULT = max(s['season'] for t in sim['teams'] for s in t.get('seasons', []) if s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) > 0)  # última temporada jugada
MUESTRA = sorted(set(list(range(2027, ULT + 1, max(1, (ULT - 2027) // 6))) + [ULT]))
juv = set()
for f in glob.glob(planteles + '/*.json'):
    for j in json.load(open(f)).get('jugadores', []):
        if j.get('prospecto'): juv.add((j.get('nombre') or '', j.get('apellido') or ''))
bp = {p['pid']: p for p in B['players']}
def origen(p):
    b = bp.get(p['pid'])
    if not b: return 'relleno'
    if b['tid'] >= 0 or b['tid'] == -1: return 'real'
    if b['tid'] == -2: return 'juvenil real' if (b['firstName'], b['lastName']) in juv else 'generado'
    return 'histórico'
T = {t['tid']: t['abbrev'] for t in sim['teams']}
def club(p, y):
    s = [s for s in p.get('stats', []) if s['season'] == y and not s['playoffs'] and s['tid'] >= 0]
    return T.get(max(s, key=lambda s: s['gp'])['tid'], '?') if s else ('libre' if p['tid'] == -1 else '')
xs = []
for p in sim['players']:
    o = origen(p)
    if o == 'histórico': continue
    rs = [r for r in p['ratings'] if r['season'] >= 2027]
    if not rs: continue
    pico = max(rs, key=lambda r: r['ovr'])
    r27 = next((r for r in p['ratings'] if r['season'] == 2027), None)
    xs.append(dict(n=f"{p['firstName']} {p['lastName']}", o=o, pico=pico['ovr'], y=pico['season'], edad=pico['season'] - p['born']['year'], pos=pico['pos'], r27=r27['ovr'] if r27 else None, e27=2027 - p['born']['year'], draft=p['draft'], club=club(p, pico['season']), tid=p['tid'], ret=p.get('retiredYear')))
xs.sort(key=lambda x: -x['pico'])
print(f'Los 30 picos más altos (2027-{ULT}):')
for x in xs[:30]: print(f"  {x['pico']} {x['n']} ({x['o']}, {x['pos']}, {x['club']}) en {x['y']} a los {x['edad']}; en 2027: {x['r27']} a los {x['e27']}; draft {x['draft']['year']} #{x['draft'].get('pick')}")
jr = [x for x in xs if x['o'] == 'juvenil real']
print(f"\nJuveniles reales ({len(jr)}): pico medio {st.mean(x['pico'] for x in jr):.1f}, suba media desde 2027 {st.mean(x['pico'] - x['r27'] for x in jr):.1f}; 80+: {sum(x['pico'] >= 80 for x in jr)}, 70-79: {sum(70 <= x['pico'] < 80 for x in jr)}, 60-69: {sum(60 <= x['pico'] < 70 for x in jr)}, <60: {sum(x['pico'] < 60 for x in jr)}")
for x in jr[:12]: print(f"  {x['n']}: 2027 {x['r27']} ({x['e27']} años) → pico {x['pico']} en {x['y']} ({x['club']})")
jv = [x for x in xs if x['o'] == 'real' and x['e27'] <= 21 and x['r27']]
print(f"\nJóvenes reales de los planteles (21 o menos en 2027, {len(jv)}): pico medio {st.mean(x['pico'] for x in jv):.1f}, suba media {st.mean(x['pico'] - x['r27'] for x in jv):.1f}")
for x in jv[:12]: print(f"  {x['n']}: 2027 {x['r27']} ({x['e27']} años) → pico {x['pico']} en {x['y']} ({x['club']})")
print('\nDraft generado por camada: los 10 primeros elegidos (pico medio), el mejor pico de la camada y la media de los 30 mejores picos')
gen = collections.defaultdict(list)
for x in xs:
    if x['o'] in ('generado', 'relleno') and x['draft']['year'] <= ULT - 3: gen[x['draft']['year']].append(x)
for y in sorted(gen):
    g = gen[y]; top10 = [x for x in g if x['draft'].get('round') == 1 and 1 <= x['draft'].get('pick', 99) <= 10]
    mejores = sorted(g, key=lambda x: -x['pico'])
    print(f"  {y}: {len(g)} con ratings; 10 primeros elegidos {st.mean(x['pico'] for x in top10) if top10 else float('nan'):.1f}; el mejor {mejores[0]['pico']} ({mejores[0]['n']}); 30 mejores {st.mean(x['pico'] for x in mejores[:30]):.1f}")
