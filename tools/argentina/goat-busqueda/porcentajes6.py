# Porcentajes enteros de los 6 deslizadores del visualizador (suma 100) con el mayor margen por escalones, buscando alrededor de una base: python3 porcentajes6.py VOLCADO.json "[29,15,3,24,5,24]" RADIO
# Porcentajes enteros (suma 100) con el mayor margen, búsqueda amplia alrededor del LP
import json, sys, itertools, numpy as np
d = json.load(open(sys.argv[1])); R = d['rows']; ids = [c['id'] for c in d['comps']]
usar = ["c0","c1","c2","c3","c4","c5"]; cols = [ids.index(u) for u in usar]
X = np.array([[r['v'][c] for c in cols] for r in R]); nom = [r['n'] for r in R]
el = np.array([bool(r['el']) for r in R])
def idx(n):
    c = [i for i, r in enumerate(R) if r['n'] == n]; return max(c, key=lambda i: X[i].sum())
G = [[idx('Ángel Labruna')], [idx('Ricardo Bochini'), idx('José Manuel Moreno')], [idx('Arsenio Erico')], [idx('Diego Maradona')], [idx('José Sanfilippo')],
     [idx(x) for x in ['Norberto Alonso','Enzo Francescoli','Daniel Alberto Passarella','Amadeo Carrizo','Ubaldo Fillol','Adolfo Pedernera']]]
top = {i for g in G for i in g}
cand = set(np.argsort(-X.sum(1))[:800])
for j in range(X.shape[1]): cand |= set(np.argsort(-X[:, j])[:150])
resto = sorted(i for i in cand if el[i] and i not in top)
Xg = [X[g] for g in G]; Xr = X[resto]
def margen(Wm):
    sg = [Wm @ x.T / 100 for x in Xg]; sr = Wm @ Xr.T / 100
    m = [sg[k].min(1) - sg[k + 1].max(1) for k in range(len(G) - 1)] + [sg[-1].min(1) - sr.max(1)]
    return np.min(np.array(m), 0)
base = np.array(json.loads(sys.argv[2]), dtype=float)
rad = int(sys.argv[3]) if len(sys.argv) > 3 else 4
deltas = np.array(list(itertools.product(*[range(-rad, rad + 1)] * 5)))
W = np.zeros((len(deltas), 6)); W[:, :5] = base[:5] + deltas; W[:, 5] = 100 - W[:, :5].sum(1)
W = W[(W >= 0).all(1)]
m = margen(W); k = m.argmax()
w = W[k]; print('enteros', dict(zip(usar, w.astype(int).tolist())), 'margen', round(float(m[k]), 4))
s = X @ w / 100
orden = [i for i in np.argsort(-s) if el[i]]
for kk, i in enumerate(orden[:20], 1): print(f"{kk:3} {s[i]:.4f} {nom[i]}")
print('12.º', round(float(min(s[i] for i in G[-1])), 4), 'margen relativo', round(float(m[k]) / float(min(s[i] for i in G[-1])) * 100, 2), '%')
