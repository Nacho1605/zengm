import json,gzip,collections,sys
import numpy as np
S='/tmp/claude-0/s/272383259533/scratchpad'
P=json.load(gzip.open('/home/user/zengm/data/argentina/conversion/motor-temporadas.json.gz'))
C=P['columnas']; M=[dict(zip(C,f)) for f in P['filas']]
B=json.load(open(sys.argv[1] if len(sys.argv)>1 else f'{S}/BBGM_Argentina_2026_v.3.6.5.11_futbol.json'))
PRL={'PG':11,'G':10.75,'SG':10.5,'GF':10.5,'SF':10.5,'F':11,'PF':11.5,'FC':11.05,'C':10.6}
BOX=['pts','ast','orb','drb','stl','blk','tov','fga','fta','tpa','fg','ft','tp','pf']
ADV=['per','ewa_pg','ows_pg','dws_pg','ws_pg','obpm','dbpm','bpm','vorp_pg','ortg','drtg','usgp','astp','trbp','stlp','blkp','pm100','onOff100']
def feats(f):
    m=max(f['min'],1)
    return [f[k]/m*36 for k in BOX]+[f['min']/f['gp'],f['gs']/f['gp']]
def adv(f):
    g=f['gp']
    d=dict(per=f['per'],ewa_pg=f['ewa']/g,ows_pg=f['ows']/g,dws_pg=f['dws']/g,ws_pg=(f['ows']+f['dws'])/g,obpm=f['obpm'],dbpm=f['dbpm'],bpm=f['obpm']+f['dbpm'],vorp_pg=f['vorp']/g)
    for k in ['ortg','drtg','usgp','astp','trbp','stlp','blkp','pm100','onOff100']: d[k]=f[k]
    return d
# archivo: filas de retirados <=1989, temporada regular
ab={t['tid']:t['abbrev'] for t in B['teams']}
A=[]
for p in B['players']:
    if p['tid']!=-3: continue
    pos={r['season']:r['pos'] for r in p['ratings']}
    ovr={r['season']:r['ovr'] for r in p['ratings']}
    for s in p['stats']:
        if s.get('playoffs') or s['season']>1989 or s.get('gp',0)<=0 or 'per' not in s: continue
        f=dict(s); f['pos']=pos.get(s['season'],p['ratings'][-1]['pos']); f['ovr']=ovr.get(s['season']); f['pid']=p['pid']; f['nom']=(p['firstName']+' '+p['lastName']).strip(); f['tid']=s['tid']
        A.append(f)
print('motor',len(M),'archivo filas',len(A))
json.dump({'n':len(A)},open(f'{S}/avanzadas/n.json','w'))
# 1) R² de cada avanzada con la caja, en el motor, por puesto; y desvío en el archivo
res={}
for pos in PRL:
    mm=[f for f in M if f['pos']==pos and f['min']>=100]
    aa=[f for f in A if f['pos']==pos and f['min']>=100]
    X=np.array([feats(f)+[1] for f in mm]); Xa=np.array([feats(f)+[1] for f in aa])
    for k in ADV:
        y=np.array([adv(f)[k] for f in mm]); ya=np.array([adv(f)[k] for f in aa])
        b,*_=np.linalg.lstsq(X,y,rcond=None)
        pr=X@b; r2=1-((y-pr)**2).sum()/((y-y.mean())**2).sum()
        pa=Xa@b; ra=1-((ya-pa)**2).sum()/((ya-ya.mean())**2).sum()
        res.setdefault(k,{})[pos]=dict(r2motor=r2,r2arch=ra,sesgo=float((ya-pa).mean()),sd_motor=float(y.std()),media_motor=float(y.mean()),media_arch=float(ya.mean()),corr=float(np.corrcoef(ya,pa)[0,1]))
json.dump(res,open(f'{S}/avanzadas/r2.json','w'),ensure_ascii=False,indent=1)
for k in ADV:
    w=res[k]
    print(f"{k:9s} R² motor {np.mean([w[p]['r2motor'] for p in w]):.2f} | archivo {np.mean([w[p]['r2arch'] for p in w]):.2f} | corr {np.mean([w[p]['corr'] for p in w]):.2f} | media motor {np.mean([w[p]['media_motor'] for p in w]):7.2f} archivo {np.mean([w[p]['media_arch'] for p in w]):7.2f} | sesgo {np.mean([w[p]['sesgo'] for p in w]):6.2f}")
