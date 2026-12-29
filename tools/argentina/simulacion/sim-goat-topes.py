# Uso: python3 -I tools/argentina/simulacion/sim-goat-topes.py LIGA.json tools/argentina/goat-ranking.py VERSION.json FORMULA.txt  # máximos de la historia y el GOAT sin LMVP y con topes (TOPE_PO, TOPE_PM, TOPE_VPO)
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md).
# Máximos de la historia (hasta 2026) de cada variable del GOAT, y el ranking de la simulada con topes en esos máximos
import json, sys, importlib.util
spec = importlib.util.spec_from_file_location('gr', sys.argv[2]); gr = importlib.util.module_from_spec(spec); spec.loader.exec_module(gr)
H = json.load(open(sys.argv[3]))  # la v3.11.7
L = json.load(open(sys.argv[1]))  # la simulada
F = open(sys.argv[4]).read().strip()
def objs(D, hasta=None):
    out = []
    for p in D['players']:
        q = dict(p)
        if hasta: q['stats'] = [s for s in p.get('stats', []) if s['season'] <= hasta]; q['awards'] = [a for a in p.get('awards', []) if a['season'] <= hasta]
        o = gr.objeto(q)
        if o: out.append((f"{p['firstName']} {p['lastName']}", p['born']['year'], o))
    return out
hist = objs(H)
mx = {}
for k in ('pm', 'pmPlayoffs', 'vorpPlayoffs', 'ast', 'gs', 'gpPlayoffs', 'champ'):
    n, b, o = max(hist, key=lambda x: x[2][k]); mx[k] = o[k]; print(f"máximo de la historia, {k}: {o[k]:.0f} ({n})")
for k in ('MVP', 'GoldenGlove', 'FMVP', 'GoldenBoot'):
    n, b, o = max(hist, key=lambda x: x[2]['awards'].get(k, 0)); print(f"máximo de la historia, {k}: {o['awards'].get(k, 0)} ({n})")
import os; tope_po = float(os.environ.get("TOPE_PO", 570)); tope_pm = float(os.environ.get("TOPE_PM", 4200)); tope_vpo = os.environ.get("TOPE_VPO")
G = F.replace('awards.FMVP + awards.LMVP', 'awards.FMVP').replace('35.7*pmPlayoffs/250', f'35.7*min(pmPlayoffs, {tope_po:g})/250').replace('1.86*pm/500', f'1.86*min(pm, {tope_pm:g})/500')
if tope_vpo: G = G.replace('1.6*max(vorpPlayoffs, 0)', f'1.6*min(max(vorpPlayoffs, 0), {tope_vpo})')
print('\nVariante:', G)
c0, c1 = gr.compilar(F), gr.compilar(G)
# la historia no cambia
d = [(n, gr.evaluar(c0, o), gr.evaluar(c1, o)) for n, b, o in hist]
print('historia: jugadores con puntaje distinto con la variante:', sum(1 for n, a, b in d if abs(a - b) > 1e-9))
sim = objs(L)
for etiqueta, c in (('fórmula v3.11.7', c0), ('variante (sin LMVP, topes en la historia)', c1)):
    r = sorted(((gr.evaluar(c, o), n, b) for n, b, o in sim), reverse=True)[:24]
    print(f'\nSimulada, {etiqueta}:')
    for i, (v, n, b) in enumerate(r, 1): print(f'  {i:2d} {v:6.1f} {n} ({b})')
