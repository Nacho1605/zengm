import json,gzip,collections,sys
import numpy as np
S='/tmp/claude-0/s/272383259533/scratchpad'
B=json.load(open(sys.argv[1] if len(sys.argv)>1 else f'{S}/BBGM_Argentina_2026_v.3.6.5.11_futbol.json'))
P=json.load(gzip.open('/home/user/zengm/data/argentina/conversion/motor-temporadas.json.gz'))
C=P['columnas']; M=[dict(zip(C,f)) for f in P['filas']]
print('OVR medio motor %.1f, titulares %.1f'%(np.mean([f['ovr'] for f in M]),np.mean([f['ovr'] for f in M if f['gs']/f['gp']>=.5])))
car=collections.defaultdict(lambda:collections.Counter()); nom={}; ovrs=[];ovrt=[]
for p in B['players']:
    if p['tid']!=-3: continue
    nom[p['pid']]=(p['firstName']+' '+p['lastName']).strip()
    ov={r['season']:r['ovr'] for r in p['ratings']}
    for s in p['stats']:
        if s.get('playoffs') or s['season']>1989 or s.get('gp',0)<=0 or 'per' not in s: continue
        c=car[p['pid']]
        for k in ['gp','min','ows','dws','vorp','ewa','pm','pts']: c[k]+=s[k]
        c['perxmin']+=s['per']*s['min']; c['bpmxmin']+=(s['obpm']+s['dbpm'])*s['min']
        if s['season'] in ov: ovrs.append(ov[s['season']]); 
        if s['season'] in ov and s['gs']/s['gp']>=.5: ovrt.append(ov[s['season']])
print('OVR medio históricos %.1f, titulares %.1f'%(np.mean(ovrs),np.mean(ovrt)))
def top(key,n=12,filt=lambda c:True):
    xs=sorted(((key(c),pid) for pid,c in car.items() if filt(c)),reverse=True)[:n]
    return ', '.join(f"{nom[p]} {v:.1f}" for v,p in xs)
print('WS:',top(lambda c:c['ows']+c['dws']))
print('VORP:',top(lambda c:c['vorp']))
print('EWA:',top(lambda c:c['ewa']))
print('PER (5000+ min):',top(lambda c:c['perxmin']/c['min'],filt=lambda c:c['min']>=5000))
print('BPM (5000+ min):',top(lambda c:c['bpmxmin']/c['min'],filt=lambda c:c['min']>=5000))
print('+/-:',top(lambda c:c['pm']))
print('+/- peor:',', '.join(f"{nom[p]} {v:.0f}" for v,p in sorted((c['pm'],pid) for pid,c in car.items())[:6]))
for n in ['Ángel Labruna','Ricardo Bochini','Arsenio Erico','José Manuel Moreno','Amadeo Carrizo','Ubaldo Fillol','Roberto Perfumo','Daniel Alberto Passarella','Diego Maradona','José Sanfilippo']:
    pid=[p for p in nom if nom[p]==n][0]; c=car[pid]
    rk=sorted(car, key=lambda q:-(car[q]['ows']+car[q]['dws'])).index(pid)+1
    rv=sorted(car, key=lambda q:-car[q]['vorp']).index(pid)+1
    print(f"{n}: PJ {c['gp']}, WS {c['ows']+c['dws']:.1f} ({rk}.º), VORP {c['vorp']:.1f} ({rv}.º), EWA {c['ewa']:.1f}, PER {c['perxmin']/c['min']:.1f}, BPM {c['bpmxmin']/c['min']:.2f}, +/- {c['pm']}")
