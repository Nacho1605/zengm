import json,gzip,collections,sys
import numpy as np
S='/tmp/claude-0/s/272383259533/scratchpad'
B=json.load(open(sys.argv[1] if len(sys.argv)>1 else f'{S}/BBGM_Argentina_2026_v.3.6.5.11_futbol.json'))
P=json.load(gzip.open('/home/user/zengm/data/argentina/conversion/motor-temporadas.json.gz'))
C=P['columnas']; M=[dict(zip(C,f)) for f in P['filas']]
A=[]
for p in B['players']:
    if p['tid']!=-3: continue
    pos={r['season']:r['pos'] for r in p['ratings']}; ov={r['season']:r['ovr'] for r in p['ratings']}
    for s in p['stats']:
        if s.get('playoffs') or s['season']>1989 or s.get('gp',0)<=0 or 'per' not in s: continue
        f=dict(s); f['pos']=pos.get(s['season'],p['ratings'][-1]['pos']); f['ovr']=ov.get(s['season'],0); A.append(f)
tit=lambda f:f['gp']>=20 and f['gs']/f['gp']>=.7
print('puesto | PER motor/arch | BPM motor/arch | WS por 43 PJ motor/arch | VORP por 43 | ORtg | DRtg | +/- por PJ | OVR')
for pos in ['C','FC','PF','GF','G','SG','PG','SF','F']:
    m=[f for f in M if f['pos']==pos and tit(f)]; a=[f for f in A if f['pos']==pos and tit(f)]
    g=lambda xs,k:np.mean([k(f) for f in xs])
    print(pos, len(m),len(a),'| %.1f / %.1f'%(g(m,lambda f:f['per']),g(a,lambda f:f['per'])),'| %.1f / %.1f'%(g(m,lambda f:f['obpm']+f['dbpm']),g(a,lambda f:f['obpm']+f['dbpm'])),'| %.2f / %.2f'%(g(m,lambda f:43*(f['ows']+f['dws'])/f['gp']),g(a,lambda f:43*(f['ows']+f['dws'])/f['gp'])),'| %.2f / %.2f'%(g(m,lambda f:43*f['vorp']/f['gp']),g(a,lambda f:43*f['vorp']/f['gp'])),'| %.0f / %.0f'%(g(m,lambda f:f['ortg']),g(a,lambda f:f['ortg'])),'| %.0f / %.0f'%(g(m,lambda f:f['drtg']),g(a,lambda f:f['drtg'])),'| %.1f / %.1f'%(g(m,lambda f:f['pm']/f['gp']),g(a,lambda f:f['pm']/f['gp'])),'| %.0f / %.0f'%(g(m,lambda f:f['ovr']),g(a,lambda f:f['ovr'])))
