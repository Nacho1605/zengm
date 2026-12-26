# Redondeo a 2 cifras (arriba o abajo cada peso) que conserva el orden con el mayor margen; Labruna ~300
import pickle, sys, json, itertools, numpy as np
cfg = json.loads(sys.argv[1])
M = pickle.load(open(cfg['pkl'], 'rb')); F = M['F']; filas = M['filas']
X = np.array([r['v'] for r in filas], dtype=float); X[~np.isfinite(X)] = 0
nom = [r['nom'] for r in filas]; nombres = [f[0] for f in F]
w = {k: v for k, v in json.load(open(cfg['w'])).items() if v > 1e-6}
ks = list(w); C = np.array([nombres.index(k) for k in ks]); W = np.array([w[k] for k in ks])
def idx(nn):
    c = [i for i, r in enumerate(filas) if r['nom'] == nn]; return max(c, key=lambda i: X[i].sum())
O = [idx(x) for x in cfg['orden']]
s0 = X[:, C] @ W; esc = 300 / s0[O[0]]; W = W * esc
fac = {"mvpRate": 10, "idealRate": 10, "gloveRate": 10, "puestoDRate": 10, "gs": 0.01}
cand = set(np.argsort(-s0)[:400]) - set(O); R = sorted(cand)
Xo = X[O][:, C]; Xr = X[R][:, C]
intra = cfg.get('intra', 0.25); dentro = [False] * 11
dentro[1] = True
for k in range(6, 11): dentro[k] = True
dentro = np.array(dentro)
def opciones(v, f):
    x = v * f; e = 10 ** (np.floor(np.log10(x)) - (cfg.get('cifras', 2) - 1)); a = np.floor(x / e) * e; b = a + e
    return [a / f, b / f]
ops = [opciones(W[j], fac.get(ks[j], 1)) for j in range(len(ks))]
mejor = (-1e9, None)
combos = np.array(list(itertools.product(*[[0, 1]] * len(ks))), dtype=np.int8)
for i0 in range(0, len(combos), 20000):
    cb = combos[i0:i0 + 20000]
    Wc = np.array([[ops[j][c] for j, c in enumerate(row)] for row in cb])  # (B, n)
    so = Wc @ Xo.T; sr = Wc @ Xr.T   # (B, 12), (B, R)
    d = so[:, :-1] - so[:, 1:]
    m = np.where(dentro, d / intra, d).min(1)
    m = np.minimum(m, so[:, -1] - sr.max(1))
    k = m.argmax()
    if m[k] > mejor[0]: mejor = (m[k], Wc[k])
m, Wb = mejor
print('margen (entre escalones; dentro, ×%.2f)' % intra, round(m, 2))
wr = {ks[j]: round(float(Wb[j]), 6) for j in range(len(ks))}
json.dump(wr, open(cfg.get('salida', 'wr.json'), 'w'))
s = X[:, C] @ Wb
for k, i in enumerate(np.argsort(-s)[:cfg.get('N', 24)], 1): print(f"{k:3} {s[i]:7.1f} {nom[i]}")
print(wr)
