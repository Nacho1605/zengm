import json, sys, itertools
import numpy as np
d=json.load(open(sys.argv[1])); R=d["rows"]; ids=[c["id"] for c in d["comps"]]
M=np.array([r["v"] for r in R]); names=[r["n"] for r in R]; pos=np.array([r["pos"] for r in R])
USR=["Ángel Labruna","Arsenio Erico","José Manuel Moreno","Diego Maradona","Adolfo Pedernera","Ricardo Bochini","Norberto Alonso","Amadeo Carrizo","José Sanfilippo","Ubaldo Fillol"]
ix={}
for i,n in enumerate(names): ix.setdefault(n,i)
U=np.array([ix[n] for n in USR])
topes=json.loads(sys.argv[2])   # {"comp": [min, max]} en múltiplos de 5
usar=list(topes); cols=[ids.index(c) for c in usar]; X=M[:,cols]
isdef=np.isin(pos,["C","FC","PF","GF","G"])
rangos=[range(topes[c][0],topes[c][1]+1,5) for c in usar]
res=[]
for w in itertools.product(*rangos[:-1]):
    last=100-sum(w)
    if not (topes[usar[-1]][0]<=last<=topes[usar[-1]][1]): continue
    w=np.array(list(w)+[last])
    s=X@(w/100)
    order=np.argsort(-s,kind="stable"); rank=np.empty(len(s),int); rank[order]=np.arange(1,len(s)+1)
    ru=rank[U]; ok=ru[0]==1 and ru[5]<ru[1]
    res.append((not ok,-int((ru<=10).sum()),int(np.minimum(ru,60).sum()),tuple(int(x) for x in w),tuple(int(x) for x in ru),int(isdef[order[:100]].sum())))
res.sort(key=lambda x:(x[0],x[1],x[2]))
print("combinaciones:",len(res))
for b in res[:10]:
    print("ok" if not b[0] else "NO","en10",-b[1],"suma",b[2],dict(zip(usar,b[3])),"puestos",b[4],"def100",b[5])
