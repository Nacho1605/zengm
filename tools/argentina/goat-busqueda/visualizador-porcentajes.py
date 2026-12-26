# Porcentajes enteros de los 6 grupos (y de fábrica si se piden) con el orden del usuario, cerca de la fórmula del juego
import json, sys, numpy as np, itertools
sys.path.insert(0, '/tmp/claude-0/s/100142947184/scratchpad/py')
from scipy.optimize import linprog
cfg = json.loads(sys.argv[1]); d = json.load(open(cfg.get('volcado', 'volcado-390-g.json'))); R = d['rows']; ids = [c['id'] for c in d['comps']]
cfg = json.loads(sys.argv[1])
usar = cfg['usar']; cols = [ids.index(u) for u in usar]
X = np.array([[r['v'][c] for c in cols] for r in R]); nom = [r['n'] for r in R]; pid = np.array([r['pid'] for r in R])
el = np.array([bool(r['el']) for r in R])
def idx(n):
    c = [i for i, r in enumerate(R) if r['n'] == n]; return max(c, key=lambda i: X[i].sum())
L, Mo, Bo, Er, Ma, S6 = [idx(x) for x in ['Ángel Labruna','José Manuel Moreno','Ricardo Bochini','Arsenio Erico','Diego Maradona','José Sanfilippo']]
G = [idx(x) for x in ['Norberto Alonso','Enzo Francescoli','Daniel Alberto Passarella','Amadeo Carrizo','Ubaldo Fillol','Adolfo Pedernera']]
H = [idx(x) for x in ['Antonio Sastre','Félix Loustau','Miguel Ángel Brindisi','Bernabé Ferreyra','Norberto Méndez']]
top = [L, Mo, Bo, Er, Ma, S6, *G]
resto = [i for i in range(len(R)) if el[i] and i not in top]
def margen(w):
    s = X @ w / 100
    otros = s[resto].max()
    return min(s[L] - max(s[Mo], s[Bo]), min(s[Mo], s[Bo]) - s[Er], s[Er] - s[Ma], s[Ma] - s[S6], s[S6] - max(s[g] for g in G), min(s[g] for g in G) - otros), s
# LP continuo
cand = set(np.argsort(-X.sum(1))[:600])
for j in range(X.shape[1]): cand |= set(np.argsort(-X[:, j])[:100])
rr = [i for i in cand if i in set(resto)]
pares = [(L, Mo), (L, Bo), (Mo, Er), (Bo, Er), (Er, Ma), (Ma, S6)] + [(S6, g) for g in G] + [(g, r) for g in G for r in rr]
n = len(usar); c = np.zeros(n + 1); c[n] = -1
A = []; b = []
for a, z in pares:
    row = np.zeros(n + 1); row[:n] = -(X[a] - X[z]); row[n] = 1; A.append(row); b.append(0)
bounds = [(cfg.get('min', {}).get(u, 0), cfg.get('max', {}).get(u, None)) for u in usar] + [(None, None)]
r = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=[np.concatenate([np.ones(n), [0]])], b_eq=[100], bounds=bounds, method='highs')
print('LP margen', round(r.x[n] / 100, 4), {usar[j]: round(r.x[j], 1) for j in range(n)})
w0 = r.x[:n]
# enteros cerca del LP (paso de 1; o de 5 con cfg paso)
paso = cfg.get('paso', 1)
base = np.round(w0 / paso) * paso
best = None
rng = [range(-2, 3)] * (n - 1)
for dlt in itertools.product(*rng):
    w = base.copy(); w[:-1] += np.array(dlt) * paso; w[-1] = 100 - w[:-1].sum()
    if (w < 0).any(): continue
    m, s = margen(w)
    if best is None or m > best[0]: best = (m, w, s)
m, w, s = best
print('enteros margen', round(m, 4), {usar[j]: int(w[j]) for j in range(n)})
orden = [i for i in np.argsort(-s) if el[i]]
for k, i in enumerate(orden[:cfg.get('N', 22)], 1): print(f"{k:3} {s[i]:.4f} {nom[i]}")
