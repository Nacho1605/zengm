import json,gzip,collections,sys
import numpy as np
S='/tmp/claude-0/s/272383259533/scratchpad'
B=json.load(open(sys.argv[1] if len(sys.argv)>1 else f'{S}/BBGM_Argentina_2026_v.3.6.5.11_futbol.json'))
P=json.load(gzip.open('/home/user/zengm/data/argentina/conversion/motor-temporadas.json.gz'))
C=P['columnas']; M=[dict(zip(C,f)) for f in P['filas']]
PRL={'PG':11,'G':10.75,'SG':10.5,'GF':10.5,'SF':10.5,'F':11,'PF':11.5,'FC':11.05,'C':10.6}
A=[]
for p in B['players']:
    if p['tid']!=-3: continue
    pos={r['season']:r['pos'] for r in p['ratings']}
    for s in p['stats']:
        if s.get('playoffs') or s['season']>1989 or s.get('gp',0)<=0 or 'per' not in s: continue
        f=dict(s); f['pos']=pos.get(s['season'],p['ratings'][-1]['pos']); A.append(f)
def resumen(nombre,xs,key):
    v=np.array([key(f) for f in xs]); return f"{nombre}: media {v.mean():.2f}, mediana {np.median(v):.2f}"
print(resumen('pm100 motor',M,lambda f:f['pm100']), '|', resumen('pm100 archivo',A,lambda f:f['pm100']))
print(resumen('pm/partido motor',M,lambda f:f['pm']/f['gp']), '|', resumen('pm/partido archivo',A,lambda f:f['pm']/f['gp']))
# por década
dec=collections.defaultdict(list)
for f in A: dec[f['season']//10*10].append(f)
for d in sorted(dec):
    xs=dec[d]; print(d, len(xs), 'pm100 %.1f'%np.mean([f['pm100'] for f in xs]), 'ortg %.1f'%np.mean([f['ortg'] for f in xs]), 'drtg %.1f'%np.mean([f['drtg'] for f in xs]),'per %.1f'%np.mean([f['per'] for f in xs]),'bpm %.2f'%np.mean([f['obpm']+f['dbpm'] for f in xs]), 'ws/pj %.3f'%np.mean([(f['ows']+f['dws'])/f['gp'] for f in xs]),'onoff %.1f'%np.mean([f['onOff100'] for f in xs]))
# signos
def sig(x): return (x>0)-(x<0)
n=len(A)
e1=sum(1 for f in A if f['min']>=100 and sig(f['ewa'])!=sig(f['per']-PRL[f['pos']]) and abs(f['ewa'])>=0.2)
e2=sum(1 for f in A if f['min']>=100 and sig(f['vorp'])!=sig(f['obpm']+f['dbpm']+2) and abs(f['vorp'])>=0.1)
e3=sum(1 for f in A if f['min']>=100 and sig(f['pm'])!=sig(f['pm100']) and abs(f['pm100'])>=1)
m100=[f for f in A if f['min']>=100]
print('filas con 100+ min',len(m100))
print('EWA con el signo contrario al de PER - reemplazo',e1)
print('VORP con el signo contrario al de BPM + 2',e2)
print('+/- total con el signo contrario al de +/- por 100',e3)
# lo mismo en el motor
mm=[f for f in M if f['min']>=100]
print('motor:',len(mm), sum(1 for f in mm if sig(f['ewa'])!=sig(f['per']-PRL[f['pos']]) and abs(f['ewa'])>=0.2), sum(1 for f in mm if sig(f['vorp'])!=sig(f['obpm']+f['dbpm']+2) and abs(f['vorp'])>=0.1), sum(1 for f in mm if sig(f['pm'])!=sig(f['pm100']) and abs(f['pm100'])>=1))
# sumas por temporada: +/- total y WS
tot=collections.defaultdict(lambda:[0,0,0,0])
for f in A:
    t=tot[f['season']]; t[0]+=f['pm']; t[1]+=f['ows']+f['dws']; t[2]+=f['gp']; t[3]+=f['vorp']
for s in [1931,1940,1950,1960,1970,1980,1985,1989]:
    print(s,'suma +/-',tot[s][0],'suma WS %.0f'%tot[s][1],'suma VORP %.0f'%tot[s][3])
