# Desde los pesos de 3 cifras: pasar cada uno a 2 cifras (o a 1) mientras el margen no baje de un piso
import pickle, sys, json, numpy as np
cfg = json.loads(sys.argv[1])
M = pickle.load(open(cfg['pkl'], 'rb')); F = M['F']; filas = M['filas']
X = np.array([r['v'] for r in filas], dtype=float); X[~np.isfinite(X)] = 0
nom = [r['nom'] for r in filas]; nombres = [f[0] for f in F]
w = json.load(open(cfg['w'])); ks = list(w); C = np.array([nombres.index(k) for k in ks]); W = np.array([w[k] for k in ks])
def idx(nn):
    c = [i for i, r in enumerate(filas) if r['nom'] == nn]; return max(c, key=lambda i: X[i].sum())
O = [idx(x) for x in cfg['orden']]
s0 = X[:, C] @ W; R = sorted(set(np.argsort(-s0)[:600]) - set(O))
Xo = X[O][:, C]; Xr = X[R][:, C]
intra = 0.25; dentro = np.array([k == 1 or k >= 6 for k in range(11)])
def margen(Wv):
    so = Xo @ Wv; d = so[:-1] - so[1:]
    return min(np.where(dentro, d / intra, d).min(), so[-1] - (Xr @ Wv).max())
fac = {"mvpRate": 10, "idealRate": 10, "gloveRate": 10, "puestoDRate": 10, "gs": 0.01}
def red(x, f, cif):
    v = x * f; e = 10 ** (np.floor(np.log10(v)) - (cif - 1)); return round(v / e) * e / f
piso = cfg['piso']; print('inicio', round(margen(W), 3))
mejoro = True
while mejoro:
    mejoro = False
    for cif in (1, 2):
        for j in range(len(ks)):
            for cand in sorted({red(W[j], fac.get(ks[j], 1), cif), red(W[j] * 0.97, fac.get(ks[j], 1), cif), red(W[j] * 1.03, fac.get(ks[j], 1), cif)}):
                if abs(cand - W[j]) < 1e-12 or cand <= 0: continue
                W2 = W.copy(); W2[j] = cand
                # cifras significativas del valor nuevo < las del actual
                def nc(x, f):
                    s = ('%.6g' % (x * f)).replace('.', '').lstrip('0').rstrip('0'); return len(s)
                if nc(cand, fac.get(ks[j], 1)) >= nc(W[j], fac.get(ks[j], 1)): continue
                if margen(W2) >= piso: W = W2; mejoro = True; break
print('final', round(margen(W), 3))
wr = {ks[j]: float('%.6g' % W[j]) for j in range(len(ks))}
print(wr); json.dump(wr, open(cfg['salida'], 'w'))
s = X[:, C] @ W
for k, i in enumerate(np.argsort(-s)[:cfg.get('N', 24)], 1): print(f"{k:3} {s[i]:7.1f} {nom[i]}")
