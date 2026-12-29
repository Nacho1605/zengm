# Como lp4.py, pero por escalones: dentro de un escalón (Bochini y Moreno; el bloque del 7 al 12)
# el orden es libre. Cada uno de un escalón >= cada uno del siguiente + t; el último escalón >= todos
# los demás + t. Paso 1: el mayor t. Paso 2: con t >= frac*t*, los pesos más parecidos a la fórmula
# anterior (distancia en puntos típicos del top 50).
import pickle, sys, json, numpy as np
sys.path.insert(0, '/tmp/claude-0/s/100142947184/scratchpad/py')
from scipy.optimize import linprog
cfg = json.loads(sys.argv[1])
M = pickle.load(open(cfg['pkl'], 'rb')); F = M['F']; filas = M['filas']
X = np.array([r['v'] for r in filas], dtype=float); X[~np.isfinite(X)] = 0
nom = [r['nom'] for r in filas]; nombres = [f[0] for f in F]
usar = cfg['usar']; cols = [nombres.index(u) for u in usar]; Xc = X[:, cols]; n = len(cols)
def idx(nn):
    c = [i for i, r in enumerate(filas) if r['nom'] == nn]; return max(c, key=lambda i: X[i].sum())
G = [[idx(x) for x in g] for g in cfg['grupos']]
O = [i for g in G for i in g]
cand = set()
for j in range(Xc.shape[1]): cand |= set(np.argsort(-Xc[:, j])[:cfg.get('cand', 150)])
resto = sorted(i for i in cand if i not in O)
pares = [(a, b) for g, h in zip(G, G[1:]) for a in g for b in h] + [(a, r) for a in G[-1] for r in resto]
vieja = cfg.get('vieja', {})
s_v = Xc @ np.array([vieja.get(u, 0) for u in usar])
esc = 150 / s_v[O].mean() if vieja else 1
wv = np.array([vieja.get(u, 0) * esc for u in usar])
top50 = np.argsort(-(Xc @ wv if vieja else Xc.sum(1)))[:50]
tip = np.maximum(np.abs(Xc[top50]).mean(0), 1e-6)
bounds = [(cfg.get('min', {}).get(u, 0), cfg.get('max', {}).get(u, None)) for u in usar]
D = np.array([Xc[a] - Xc[b] for a, b in pares])
c = np.zeros(n + 1); c[n] = -1
A = np.hstack([-D, np.ones((len(pares), 1))])
r1 = linprog(c, A_ub=A, b_ub=np.zeros(len(pares)), A_eq=np.array([np.concatenate([Xc[O].mean(0), [0]])]), b_eq=[150], bounds=bounds + [(None, None)], method='highs')
t1 = r1.x[n]; tm = cfg.get('frac', 0.95) * t1
N3 = 3 * n
c2 = np.concatenate([np.zeros(n), tip, tip])
A2 = np.hstack([-D, np.zeros((len(pares), 2 * n))]); b2 = -tm * np.ones(len(pares))
Aeq = [np.concatenate([Xc[O].mean(0), np.zeros(2 * n)])]; beq = [150]
for j in range(n):
    row = np.zeros(N3); row[j] = 1; row[n + j] = -1; row[2 * n + j] = 1; Aeq.append(row); beq.append(wv[j])
r = linprog(c2, A_ub=A2, b_ub=b2, A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=bounds + [(0, None)] * (2 * n), method='highs')
if r.status != 0: print('status', r.status); sys.exit()
w = r.x[:n]; s = Xc @ w
lab = s[G[0][0]]
print('t* =', round(t1, 3), 'usado', round(tm, 3), f'= {tm * 300 / lab:.2f} puntos con Labruna en 300 (12.º: {min(s[G[-1]]):.1f}); distancia a la vieja', round(r.fun, 1))
print(json.dumps({usar[j]: round(w[j], 4) for j in range(n) if w[j] > 1e-6}, ensure_ascii=False))
for k, i in enumerate(np.argsort(-s)[:cfg.get('N', 25)], 1): print(f"{k:3} {s[i] * 300 / lab:7.1f} {nom[i]}")
json.dump({usar[j]: w[j] for j in range(n) if w[j] > 1e-9}, open(cfg['salida'], 'w'))
