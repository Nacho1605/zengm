# Dos pasos: (1) el mayor margen t* con el orden y el escalonado; (2) con margen >= frac*t*, la fórmula más
# parecida a la anterior (distancia en puntos: |w - w_vieja| por el valor típico de cada parte en el top 50)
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
O = [idx(x) for x in cfg['orden']]
cand = set()
for j in range(Xc.shape[1]): cand |= set(np.argsort(-Xc[:, j])[:150])
resto = [i for i in cand if i not in O]
intra = cfg.get('intra', 0.25); dentro = {(O[1], O[2])} | set(zip(O[6:12], O[7:12]))
pares = [(x, y, intra if (x, y) in dentro else 1.0) for x, y in zip(O, O[1:])] + [(O[-1], r, 1.0) for r in resto]
vieja = cfg.get('vieja', {})
s_v = Xc @ np.array([vieja.get(u, 0) for u in usar])
esc = 150 / s_v[O].mean() if vieja else 1
wv = np.array([vieja.get(u, 0) * esc for u in usar])
top50 = np.argsort(-(Xc @ wv if vieja else Xc.sum(1)))[:50]
tip = np.maximum(np.abs(Xc[top50]).mean(0), 1e-6)
bounds = [(cfg.get('min', {}).get(u, 0), cfg.get('max', {}).get(u, None)) for u in usar]
def paso1():
    c = np.zeros(n + 1); c[n] = -1; A = []; b = []
    for x, y, f in pares:
        row = np.zeros(n + 1); row[:n] = -(Xc[x] - Xc[y]); row[n] = f; A.append(row); b.append(0)
    Aeq = [np.concatenate([Xc[O].mean(0), [0]])]
    r = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=np.array(Aeq), b_eq=[150], bounds=bounds + [(None, None)], method='highs')
    return r.x[n]
t1 = paso1()
tm = cfg.get('frac', 0.9) * t1
# paso 2: variables w (n), dp (n), dm (n)
N3 = 3 * n
c = np.concatenate([np.zeros(n), tip, tip])
A = []; b = []
for x, y, f in pares:
    row = np.zeros(N3); row[:n] = -(Xc[x] - Xc[y]); A.append(row); b.append(-f * tm)
Aeq = []; beq = []
row = np.zeros(N3); row[:n] = Xc[O].mean(0); Aeq.append(row); beq.append(150)
for j in range(n):
    row = np.zeros(N3); row[j] = 1; row[n + j] = -1; row[2 * n + j] = 1; Aeq.append(row); beq.append(wv[j])
r = linprog(c, A_ub=np.array(A), b_ub=np.array(b), A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=bounds + [(0, None)] * (2 * n), method='highs')
if r.status != 0: print('status', r.status); sys.exit()
w = r.x[:n]; s = Xc @ w
print('t* =', round(t1, 3), 'usado', round(tm, 3), f'({tm/150*100:.2f} % de 150); distancia a la vieja', round(r.fun, 1))
print(json.dumps({usar[j]: round(w[j], 4) for j in range(n) if w[j] > 1e-6}, ensure_ascii=False))
print('vieja (escalada):', json.dumps({usar[j]: round(wv[j], 3) for j in range(n) if wv[j] > 0}, ensure_ascii=False))
for k, i in enumerate(np.argsort(-s)[:cfg.get('N', 25)], 1): print(f"{k:3} {s[i]:7.1f} {nom[i]}")
json.dump({usar[j]: w[j] for j in range(n)}, open(cfg.get('salida', '/tmp/claude-0/s/100142947184/scratchpad/goat/w4.json'), 'w'))
