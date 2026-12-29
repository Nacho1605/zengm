# Pares que limitan el margen (los de valor dual más alto) con los escalones de lp6.py: python3 pares-justos.py CONFIG.json
import pickle, sys, json, numpy as np
sys.path.insert(0, '/tmp/claude-0/s/100142947184/scratchpad/py')
from scipy.optimize import linprog
cfg = json.loads(open(sys.argv[1]).read())
M = pickle.load(open(cfg['pkl'], 'rb')); F = M['F']; filas = M['filas']
X = np.array([r['v'] for r in filas], dtype=float); X[~np.isfinite(X)] = 0
nom = [r['nom'] for r in filas]; nombres = [f[0] for f in F]
usar = cfg['usar']; cols = [nombres.index(u) for u in usar]; Xc = X[:, cols]; n = len(cols)
def idx(nn):
    c = [i for i, r in enumerate(filas) if r['nom'] == nn]; return max(c, key=lambda i: X[i].sum())
G = [[idx(x) for x in g] for g in cfg['grupos']]; O = [i for g in G for i in g]
cand = set()
for j in range(Xc.shape[1]): cand |= set(np.argsort(-Xc[:, j])[:150])
resto = sorted(i for i in cand if i not in O)
pares = [(a, b) for g, h in zip(G, G[1:]) for a in g for b in h] + [(a, r) for a in G[-1] for r in resto]
bounds = [(cfg.get('min', {}).get(u, 0), cfg.get('max', {}).get(u, None)) for u in usar]
D = np.array([Xc[a] - Xc[b] for a, b in pares])
c = np.zeros(n + 1); c[n] = -1
A = np.hstack([-D, np.ones((len(pares), 1))])
r1 = linprog(c, A_ub=A, b_ub=np.zeros(len(pares)), A_eq=np.array([np.concatenate([Xc[O].mean(0), [0]])]), b_eq=[150], bounds=bounds + [(None, None)], method='highs')
du = -r1.ineqlin.marginals
print('t*', r1.x[n])
for k in np.argsort(-du)[:15]:
    if du[k] > 1e-6: a, b = pares[k]; print(f"{du[k]:.3f}  {nom[a]} > {nom[b]}")
w = r1.x[:n]
print({usar[j]: round(w[j], 3) for j in range(n) if w[j] > 1e-6})
