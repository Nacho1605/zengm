# Control de los ganadores de premios/a-mano.json contra un archivo armado
# (21/12/2026; el usuario: "tener cuidado con los nombres de los jugadores en la
# última lista... se modifica el nombre de un jugador en la planilla pero no se
# actualiza en la lista, particularmente con los casos de parentesco"): lleva
# cada nombre al jugador como premios-a-mano.ts y avisa si ese jugador no jugó
# esa temporada (premios-a-mano.ts no frena en ese caso: un nombre viejo puede
# llevar a un pariente) o jugó en otro club; con el aviso, los del mismo
# apellido que sí jugaron en ese club. No toca nada.
#
#   python3 tools/argentina/premios-nombres-control.py ARCHIVO.json data/argentina/premios/a-mano.json
import json, sys, unicodedata, re, collections
arch, amano = sys.argv[1], sys.argv[2]
def norm(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', s.lower()).strip()
L = json.load(open(arch))
tid = {t['abbrev']: t['tid'] for t in L['teams']}
ab = {t['tid']: t['abbrev'] for t in L['teams']}
por = collections.defaultdict(list)
for p in L['players']:
    por[norm(' '.join(x for x in [p.get('firstName'), p.get('lastName')] if x))].append(p)
def clubes(p, s):
    return sorted({r['tid'] for r in p.get('stats', []) if r['season'] == s and not r.get('playoffs') and r.get('gp', 0) > 0})
# jugadores por (temporada, club)
en = collections.defaultdict(list)
for p in L['players']:
    for r in p.get('stats', []):
        if not r.get('playoffs') and r.get('gp', 0) > 0 and r['season'] < 2027:  # (desde el 29/12/2026, también 2026)
            en[(r['season'], r['tid'])].append(p)
A = json.load(open(amano))['temporadas']
avisos = []
n = 0
for s in sorted(A, key=int):
    S = int(s)
    for e in A[s]:
        for g in e['ganadores']:
            n += 1
            ps = por.get(norm(g['nombre']), [])
            if g.get('nac'):
                ps = [p for p in ps if p['born']['year'] == g['nac']]
            if len(ps) > 1 and g.get('club'):
                ahi = [p for p in ps if tid[g['club']] in clubes(p, S)]
                if ahi: ps = ahi
            if len(ps) > 1:
                j = [p for p in ps if clubes(p, S)]
                if j: ps = j
            txt = f"{S} {e['premio']}: {g['nombre']}{' (%s)' % g['nac'] if g.get('nac') else ''} ({g.get('club')})"
            if len(ps) != 1:
                avisos.append(f"{txt}: {len(ps)} candidatos"); continue
            p = ps[0]
            c = clubes(p, S)
            ape = norm(p.get('lastName', '')).split(' ')[-1] if p.get('lastName') else norm(p['firstName'])
            if not c:
                otros = [q for q in en.get((S, tid.get(g.get('club'), -9)), []) if q is not p and ape in norm(q.get('lastName', '') or q['firstName']).split(' ')]
                avisos.append(f"{txt}: lleva a {p['firstName']} {p.get('lastName','')} ({p['born']['year']}, pid {p['pid']}), que NO jugó en {S}" + (f"; en el club jugó: {', '.join(q['firstName']+' '+q.get('lastName','')+' ('+str(q['born']['year'])+')' for q in otros)}" if otros else ''))
            elif g.get('club') and tid[g['club']] not in c:
                avisos.append(f"{txt}: jugó en {[ab[t] for t in c]}")
print(f"{n} ganadores revisados; {len(avisos)} avisos")
for a in avisos: print(' -', a)
