# Búsqueda de pesos del GOAT del 10/12/2026 (premios/goat-2026-12-10-b.md):
#   python3 goat-busca.py ARCHIVO.json FORMULA_BASE.txt
# (FORMULA_BASE = la del borrador v.3.6.5.11, GOAT=v3.6.5.2)
import sys, json, itertools, importlib.util, collections
spec = importlib.util.spec_from_file_location('gr', '/home/user/zengm/tools/argentina/goat-ranking.py')
gr = importlib.util.module_from_spec(spec); spec.loader.exec_module(gr)
base = open(sys.argv[2]).read().strip()
d = json.load(open(sys.argv[1]))
objs=[]
for p in d['players']:
    o=gr.objeto(p)
    if o is None: continue
    nom=(p.get('firstName','')+' '+p.get('lastName','')).strip()
    objs.append((nom, p['ratings'][-1].get('pos'), o))
USU=['Ángel Labruna','Arsenio Erico','José Manuel Moreno','Ricardo Bochini','Amadeo Carrizo','José Sanfilippo','Diego Maradona','Norberto Alonso','Adolfo Pedernera','Ubaldo Fillol']
def rank(formula):
    c=gr.compilar(formula)
    return sorted(((gr.evaluar(c,o),n,pos) for n,pos,o in objs), key=lambda t:-t[0])
def variante(play, pico, champ, gb, ast, gs):
    f=base.replace('3*awards.PlaymakerAward', f'{play}*awards.PlaymakerAward')
    f=f.replace('2*(0.35*max(min(perPeak', f'{pico}*(0.35*max(min(perPeak')
    f=f.replace('1.3*champ*(2 +', f'{champ}*champ*(2 +')
    f=f.replace('2.5*awards.GoldenBoot', f'{gb}*awards.GoldenBoot')
    f=f.replace('0.8*ast/1000', f'{ast}*ast/1000')
    if gs: f+=f' + {gs}*min(gs, 700)'
    return f
B=dict(play=3,pico=2,champ=1.3,gb=2.5,ast=0.8,gs=0)
res=[]
for play,pico,champ,gb,ast,gs in itertools.product([3,6,10],[2,1.5,1],[1.3,2,2.5],[2.5,1,0],[0.8,4],[0,0.04]):
    r=rank(variante(play,pico,champ,gb,ast,gs))
    pos={n:i+1 for i,(v,n,_) in enumerate(r)}; val={n:v for v,n,_ in r}
    if not (pos['Ángel Labruna']==1 and pos['Ricardo Bochini']==2): continue
    em=sorted([pos['Arsenio Erico'],pos['José Manuel Moreno']])
    top10=sum(1 for n in USU if pos[n]<=10)
    c=collections.Counter(p for v,n,p in r[:100])
    cambios=sum([play!=3,pico!=2,champ!=1.3,gb!=2.5,ast!=0.8,gs!=0])
    margen=val['Ricardo Bochini']-r[2][0]
    res.append((em==[3,4], top10, -cambios, round(margen,1), dict(play=play,pico=pico,champ=champ,gb=gb,ast=ast,gs=gs), c['FC']+c['PF']+c['GF']+c['G'], [n.split()[-1] for v,n,_ in r[:10]], pos['Ubaldo Fillol'], pos['Adolfo Pedernera']))
res.sort(key=lambda x:(-x[0],-x[1],-x[2],-x[3]))
for x in res[:20]: print(x)
print(len(res))
