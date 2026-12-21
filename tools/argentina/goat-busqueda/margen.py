# Máximo margen: Labruna = 300, pesos >= 0; algunos pesos fijos en proporción (opcional)
import pickle, sys, json, numpy as np
sys.path.insert(0, '/tmp/claude-0/s/100142947184/scratchpad/py')
from scipy.optimize import linprog
cfg = json.loads(sys.argv[1])
M = pickle.load(open(cfg.get('pkl', 'm390c.pkl'), 'rb')); F = M['F']; filas = M['filas']
X = np.array([r['v'] for r in filas]); nom = [r['nom'] for r in filas]
nombres = [f[0] for f in F]; w0 = np.array([f[2] for f in F])
usar = cfg['usar']; cols = [nombres.index(u) for u in usar]; Xc = X[:, cols]; n = len(cols)
def idx(nn):
    c = [i for i, r in enumerate(filas) if r['nom'] == nn]; return max(c, key=lambda i: X[i].sum())
seis = cfg.get('seis', 'José Sanfilippo'); otro = 'José Sanfilippo' if seis == 'Adolfo Pedernera' else 'Adolfo Pedernera'
L, Mo, Bo, Er, Ma, S6 = [idx(x) for x in ['Ángel Labruna','José Manuel Moreno','Ricardo Bochini','Arsenio Erico','Diego Maradona', seis]]
G = [idx(x) for x in ['Norberto Alonso','Enzo Francescoli','Daniel Alberto Passarella','Amadeo Carrizo','Ubaldo Fillol', otro]]
H = [idx(x) for x in ['Antonio Sastre','Félix Loustau','Miguel Ángel Brindisi','Bernabé Ferreyra','Norberto Méndez']]
top = {L, Mo, Bo, Er, Ma, S6, *G}
s0 = X @ w0
cand = set(np.argsort(-s0)[:800])
for j in range(X.shape[1]): cand |= set(np.argsort(-X[:, j])[:60])
resto = [i for i in cand if i not in top]
pares = [(L, Mo), (L, Bo), (Mo, Er), (Bo, Er), (Er, Ma), (Ma, S6)] + [(S6, g) for g in G] + [(g, r) for g in G for r in resto]
# menciones: entre los 20 -> blando: cada mención por encima de todos los demás fuera del top 12, con peso
pm = cfg.get('menc', 0.0)
blandos = [(h, r) for h in H for r in resto if r not in H] if pm else []
nb = len(blandos)
# variables: w (n), t, s (nb)
c = np.zeros(n + 1 + nb); c[n] = -1; c[n + 1:] = pm
A = []; b = []
for (a, z) in pares:
    row = np.zeros(n + 1 + nb); row[:n] = -(Xc[a] - Xc[z]); row[n] = 1; A.append(row); b.append(0)
for k, (a, z) in enumerate(blandos):
    row = np.zeros(n + 1 + nb); row[:n] = -(Xc[a] - Xc[z]); row[n + 1 + k] = -1; A.append(row); b.append(-cfg.get('mmenc', 1.0))
if 'fijo' in cfg:
    Aeq = []; beq = []
    for u, val in cfg['fijo'].items():
        row = np.zeros(n + 1 + nb); row[usar.index(u)] = 1; Aeq.append(row); beq.append(val)
else:
    Aeq = [np.concatenate([Xc[L], [0], np.zeros(nb)])]; beq = [300]
if 'labMax' in cfg:
    row = np.zeros(n + 1 + nb); row[:n] = Xc[L]; A.append(row); b.append(cfg['labMax'])
# costo chico por peso (preferir pocos términos)
for u, cst in cfg.get('costo', {}).items(): c[usar.index(u)] = cst
# proporciones fijas: grupos de rasgos que mantienen la relación de v3.6.6
for g in cfg.get('juntos', []):
    j0 = usar.index(g[0])
    for x in g[1:]:
        j = usar.index(x); row = np.zeros(n + 1 + nb); row[j] = w0[cols[j0]]; row[j0] = -w0[cols[j]]; Aeq.append(row); beq.append(0)
bounds = [(cfg.get('min', {}).get(u, 0), cfg.get('max', {}).get(u, None)) for u in usar] + [(None, None)] + [(0, None)] * nb
r = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=bounds, method='highs')
print(r.status, 'margen', round(r.x[n], 2) if r.status == 0 else None)
if r.status != 0: sys.exit()
w = r.x[:n]
print({usar[j]: round(w[j], 3) for j in range(n) if w[j] > 1e-6})
s = Xc @ w
for k, i in enumerate(np.argsort(-s)[:cfg.get('N', 25)], 1): print(f"{k:3} {s[i]:7.1f} {nom[i]}")
json.dump({usar[j]: w[j] for j in range(n)}, open(cfg.get('salida', 'wm.json'), 'w'))
