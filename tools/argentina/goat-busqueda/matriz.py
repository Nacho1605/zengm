# Matriz de rasgos (cada término de la fórmula por separado) para los jugadores con partidos
import json, sys, importlib.util, re, pickle
spec = importlib.util.spec_from_file_location("gr", "/home/user/zengm/tools/argentina/goat-ranking.py")
gr = importlib.util.module_from_spec(spec); spec.loader.exec_module(gr)
s = open('/home/user/zengm/tools/argentina/cargar-plantel.ts').read()
NIVEL = re.search(r'const NIVEL =\s*"([^"]+)"', s).group(1)
F = json.load(open(sys.argv[2]))  # [[nombre, expr, peso_v366]]
d = json.load(open(sys.argv[1]))
cs = [(k, gr.compilar(e.replace('${NIVEL}', NIVEL)), w) for k, e, w in F]
filas = []
for p in d['players']:
    o = gr.objeto(p)
    if o is None: continue
    nom = (p.get('firstName', '') + ' ' + p.get('lastName', '')).strip()
    pos = p['ratings'][-1].get('pos')
    v = [gr.evaluar(c, o) for k, c, w in cs]
    filas.append({'pid': p['pid'], 'nom': nom, 'pos': pos, 'tid': p['tid'], 'v': v})
pickle.dump({'F': F, 'filas': filas}, open(sys.argv[3], 'wb'))
print(len(filas))
