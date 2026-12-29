# Redondeo por escalones (como redondo2.py + simplificar.py, con el orden libre dentro de cada escalón):
# Labruna en 300; cada peso a 3 cifras (arriba o abajo, el mayor margen); después, a menos cifras
# mientras el margen no baje del piso. Margen = lo menos que separa un escalón del siguiente
# (y el último de todos los demás), en puntos.
import pickle, sys, json, itertools, numpy as np
cfg = json.loads(sys.argv[1])
M = pickle.load(open(cfg['pkl'], 'rb')); F = M['F']; filas = M['filas']
X = np.array([r['v'] for r in filas], dtype=float); X[~np.isfinite(X)] = 0
nom = [r['nom'] for r in filas]; nombres = [f[0] for f in F]
w = {k: v for k, v in json.load(open(cfg['w'])).items() if v > 1e-6}
ks = list(w); C = np.array([nombres.index(k) for k in ks]); W = np.array([w[k] for k in ks])
def idx(nn):
    c = [i for i, r in enumerate(filas) if r['nom'] == nn]; return max(c, key=lambda i: X[i].sum())
G = [[idx(x) for x in g] for g in cfg['grupos']]; O = [i for g in G for i in g]
s0 = X[:, C] @ W; W = W * 300 / s0[G[0][0]]
R = sorted(set(np.argsort(-s0)[:800]) - set(O))
Xg = [X[g][:, C] for g in G]; Xr = X[R][:, C]
def margenes(Wm):  # Wm: (B, n)
    sg = [Wm @ x.T for x in Xg]; sr = Wm @ Xr.T
    m = [sg[k].min(1) - sg[k + 1].max(1) for k in range(len(G) - 1)] + [sg[-1].min(1) - sr.max(1)]
    return np.min(np.array(m), 0)
fac = {"mvpRate": 10, "idealRate": 10, "gloveRate": 10, "puestoDRate": 10, "gs": 0.01, "idealRate5": 10, "mvpRate5": 10, "fmvpRate": 10, "champRate": 10, "allstarRate": 10, "puestoARate": 10, "gbootRate": 10, "playmRate": 10, "premRate": 10}
def opciones(v, f, cif):
    x = v * f; e = 10 ** (np.floor(np.log10(x)) - (cif - 1)); a = np.floor(x / e) * e
    return [a / f, (a + e) / f]
ops = [opciones(W[j], fac.get(ks[j], 1), cfg.get('cifras', 3)) for j in range(len(ks))]
mejor = (-1e9, None)
combos = np.array(list(itertools.product(*[[0, 1]] * len(ks))), dtype=np.int8)
for i0 in range(0, len(combos), 20000):
    cb = combos[i0:i0 + 20000]
    Wc = np.array([[ops[j][c] for j, c in enumerate(row)] for row in cb])
    m = margenes(Wc); k = m.argmax()
    if m[k] > mejor[0]: mejor = (m[k], Wc[k])
print('margen antes de redondear', round(float(margenes(W[None])[0]), 3), '| con 3 cifras', round(float(mejor[0]), 3))
W = mejor[1].copy()
def nc(x, f):
    s = ('%.6g' % (x * f)).replace('.', '').lstrip('0').rstrip('0'); return len(s)
def red(x, f, cif):
    v = x * f; e = 10 ** (np.floor(np.log10(v)) - (cif - 1)); return round(v / e) * e / f
piso = cfg['piso']; mejoro = True
while mejoro:
    mejoro = False
    for cif in (1, 2):
        for j in range(len(ks)):
            f = fac.get(ks[j], 1)
            for cand in sorted({red(W[j], f, cif), red(W[j] * 0.97, f, cif), red(W[j] * 1.03, f, cif)}):
                if abs(cand - W[j]) < 1e-12 or cand <= 0 or nc(cand, f) >= nc(W[j], f): continue
                W2 = W.copy(); W2[j] = cand
                if margenes(W2[None])[0] >= piso: W = W2; mejoro = True; break
print('final', round(float(margenes(W[None])[0]), 3))
wr = {ks[j]: float('%.6g' % W[j]) for j in range(len(ks))}
print({k: float('%.6g' % (v * fac.get(k, 1))) for k, v in wr.items()}, '(coeficientes como en la fórmula)')
json.dump(wr, open(cfg['salida'], 'w'))
s = X[:, C] @ W
for k, i in enumerate(np.argsort(-s)[:cfg.get('N', 24)], 1): print(f"{k:3} {s[i]:7.1f} {nom[i]}")
