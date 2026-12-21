# Búsqueda local con pesos redondos: maximiza el margen mínimo del orden del usuario (escala Labruna = 300)
import pickle, sys, json, numpy as np, random
cfg = json.loads(sys.argv[1])
M = pickle.load(open(cfg.get('pkl', 'm390c.pkl'), 'rb')); F = M['F']; filas = M['filas']
X = np.array([r['v'] for r in filas]); nom = [r['nom'] for r in filas]
nombres = [f[0] for f in F]
w = cfg['w']; usar = list(w); cols = [nombres.index(u) for u in usar]; Xc = X[:, cols]
paso = {u: cfg.get('paso', {}).get(u, 0.5) for u in usar}
mins = cfg.get('min', {})
def idx(nn):
    c = [i for i, r in enumerate(filas) if r['nom'] == nn]; return max(c, key=lambda i: X[i].sum())
L, Mo, Bo, Er, Ma, S6 = [idx(x) for x in ['Ángel Labruna','José Manuel Moreno','Ricardo Bochini','Arsenio Erico','Diego Maradona','José Sanfilippo']]
G = [idx(x) for x in ['Norberto Alonso','Enzo Francescoli','Daniel Alberto Passarella','Amadeo Carrizo','Ubaldo Fillol','Adolfo Pedernera']]
H = [idx(x) for x in ['Antonio Sastre','Félix Loustau','Miguel Ángel Brindisi','Bernabé Ferreyra','Norberto Méndez']]
top = [L, Mo, Bo, Er, Ma, S6, *G]
def evalua(wv):
    s = Xc @ wv; esc = 300 / s[L]; s = s * esc
    otros = np.delete(s, top)
    mx = otros.max()
    m = min(s[L] - max(s[Mo], s[Bo]), min(s[Mo], s[Bo]) - s[Er], s[Er] - s[Ma], s[Ma] - s[S6], s[S6] - max(s[g] for g in G), min(s[g] for g in G) - mx)
    orden = np.argsort(-s); rank = np.empty(len(s), int); rank[orden] = np.arange(1, len(s) + 1)
    menc = sum(1 for h in H if rank[h] <= 20)
    return m, menc, s, rank
wv = np.array([w[u] for u in usar], float)
best = evalua(wv); bw = wv.copy()
obj = lambda r: r[0] + cfg.get('pesoMenc', 0.3) * r[1]
random.seed(1)
for it in range(cfg.get('iter', 4000)):
    c = bw.copy()
    for _ in range(random.choice([1, 1, 2])):
        j = random.randrange(len(usar)); c[j] = max(mins.get(usar[j], 0), c[j] + random.choice([-1, 1]) * paso[usar[j]])
    r = evalua(c)
    if obj(r) > obj(best): best, bw = r, c
m, menc, s, rank = best
print('margen', round(m, 2), 'menciones en el top 20', menc)
print(json.dumps({u: round(float(bw[j]), 3) for j, u in enumerate(usar)}))
for i in np.argsort(-s)[:cfg.get('N', 22)]: print(f"{rank[i]:3} {s[i]:7.1f} {nom[i]}")
json.dump({u: float(bw[j]) for j, u in enumerate(usar)}, open(cfg.get('salida', 'wr.json'), 'w'))
