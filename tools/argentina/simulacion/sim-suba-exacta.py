# Uso: python3 -I tools/argentina/simulacion/sim-suba-exacta.py LIGA.json VERSION.json data/argentina/planteles  # nivel con más suba al draft generado, con la cuenta del OVR del juego (no lineal)
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 con la liga 2027 → 2068.
# Como sim-suba.py, pero la suba se pone como la pone cargar-plantel.ts: +1 a todos los ratings
# (menos la altura; los arqueros sin tiro) hasta llegar al OVR pedido. Esos mismos puntos de
# rating se suman en cada temporada simulada del jugador y se recalcula su OVR con la fórmula
# del juego: el OVR no es lineal (un punto de rating vale 2,1 de OVR entre 37 y 54 y 1,2 entre
# 54 y 76), así que la suba que se ve en el draft no es la que llega a la mejor edad.
# Aproximación: no cambia quién juega ni cuántos minutos (reordena a los que jugaron).
import json, sys, glob, collections, math, statistics as st
sim = json.load(open(sys.argv[1])); B = json.load(open(sys.argv[2])); planteles = sys.argv[3]
ULT = max(s['season'] for t in sim['teams'] for s in t.get('seasons', []) if s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) > 0)
MUESTRA = sorted(set(list(range(2027, ULT + 1, max(1, (ULT - 2027) // 6))) + [ULT]))
W = dict(hgt=(0.159, 47.5), stre=(0.0777, 50.2), spd=(0.123, 50.8), jmp=(0.051, 48.7), endu=(0.0632, 39.9), ins=(0.0126, 42.4), dnk=(0.0286, 49.5), ft=(0.0202, 47.0), tp=(0.0726, 47.1), oiq=(0.133, 46.8), diq=(0.159, 46.7), drb=(0.059, 54.8), pss=(0.062, 51.3), fg=(0.01, 47.0), reb=(0.01, 51.4))
def ovr(r):
    x = sum(w * (r[k] - m) for k, (w, m) in W.items()) + 48.5
    f = 8 if x >= 68 else 4 + (x - 50) * 4 / 18 if x >= 50 else -5 + (x - 42) * 9 / 8 if x >= 42 else -5 - (42 - x) * 5 / 11 if x >= 31 else -10
    return max(0, min(100, round(x + f)))
SIN_TIRO = ('ins', 'dnk', 'fg', 'tp')
def claves(pos): return [k for k in W if k != 'hgt' and not (pos == 'C' and k in SIN_TIRO)]
def sumar(r, k, techo):
    q = dict(r)
    for c in claves(r.get('pos')): q[c] = min(techo, r[c] + k)
    return q
juv = set()
for f in glob.glob(planteles + '/*.json'):
    for j in json.load(open(f)).get('jugadores', []):
        if j.get('prospecto'): juv.add((j.get('nombre') or '', j.get('apellido') or ''))
gen = {p['pid']: p['ratings'][-1] for p in B['players'] if p['tid'] == -2 and (p['firstName'], p['lastName']) not in juv}
SUBAS = (0, 4, 6, 8, 10, 12, 14, 16)
dR = {}
for pid, r0 in gen.items():
    o0 = ovr(r0); fila = []
    for X in SUBAS:
        k = 0
        while ovr(sumar(r0, k, 95)) < o0 + X and k < 60: k += 1
        fila.append(k)
    dR[pid] = fila
print('puntos de rating que pide cada suba en el draft (media de los generados): ' + ', '.join(f'+{X}: {st.mean(v[i] for v in dR.values()):.1f}' for i, X in enumerate(SUBAS)))
porEq = collections.defaultdict(list)
for p in sim['players']:
    for y in range(2027, ULT + 1):
        stt = [s for s in p.get('stats', []) if s['season'] == y and not s['playoffs'] and s['gp'] > 0 and s['tid'] >= 0]
        r = [r for r in p['ratings'] if r['season'] == y]
        if not stt or not r: continue
        r = r[-1]; tid = max(stt, key=lambda s: s['gp'])['tid']
        if p['pid'] in dR: porEq[(y, tid)].append([ovr(sumar(r, k, 100)) for k in dR[p['pid']]])
        else: porEq[(y, tid)].append([r['ovr']] * len(SUBAS))
print('\nPromedio de los 11 mejores de cada equipo (2026: 61,5)')
print('suba en el draft | ' + ' | '.join(str(y) for y in MUESTRA) + ' | media desde 2045')
for i, X in enumerate(SUBAS):
    out = []; tarde = []
    for y in range(2027, ULT + 1):
        ms = [st.mean(sorted((v[i] for v in vs), reverse=True)[:11]) for (yy, t), vs in porEq.items() if yy == y and len(vs) >= 11]
        if y in MUESTRA: out.append(f'{st.mean(ms):.1f}')
        if y >= 2045: tarde.append(st.mean(ms))
    print(f'+{12 + X} (hoy +12, {"+" if X >= 0 else ""}{X}) | ' + ' | '.join(out) + f' | {st.mean(tarde):.1f}' if tarde else '')
# la escala de arriba a abajo: 1.º, 10.º, 30.º, 100.º, mediana (de los que jugaron) en la media desde 2045
print('\nDesde 2045, por temporada: 1.º, 10.º, 30.º, 100.º, 200.º y mediana de los que jugaron (2026: 79, 71, 68, 65, 61, 52)')
for i, X in enumerate(SUBAS):
    cols = collections.defaultdict(list)
    for y in range(max(2045, 2027), ULT + 1):
        xs = sorted((v[i] for (yy, t), vs in porEq.items() if yy == y for v in vs), reverse=True)
        if len(xs) < 200: continue
        for nombre, val in (('1.º', xs[0]), ('10.º', xs[9]), ('30.º', xs[29]), ('100.º', xs[99]), ('200.º', xs[199]), ('mediana', st.median(xs))): cols[nombre].append(val)
    if cols: print(f'+{12 + X}: ' + ', '.join(f'{k} {st.mean(v):.1f}' for k, v in cols.items()))

# Suba escalonada (con un cuarto argumento, --escalonada): más suba a los prospectos más
# flojos y menos a los mejores, suba = entre 12 y A, A − B × OVR sin suba. Con la suba pareja,
# la del medio de la tabla (el 30.º y el 100.º) llega con +22, pero el mejor de cada año pasa
# a 85 (la escala abierta del usuario llega a 81: "arriba de 81... solo casos excepcionales")
# y el 200.º y la mediana quedan cortos. Muestra, para cada A y B, lo mismo que arriba.
if len(sys.argv) > 4 and sys.argv[4] == '--escalonada':
    OBJ = {'1.º': 79, '10.º': 71, '30.º': 68, '100.º': 65, '200.º': 61, 'mediana': 52, 'top11': 61.5}
    PESO = {'1.º': 1, '10.º': 1, '30.º': 1, '100.º': 1, '200.º': 1, 'mediana': 0.5, 'top11': 2}
    cands = [(A, B) for A in (24, 26, 28, 30, 32, 34, 36, 38, 40, 44) for B in (0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 1.0)]
    def extra(r0, A, B):
        o0 = ovr(r0); base = o0 - 12
        X = max(12, min(A, math.floor(A - B * base + 0.5))) - 12  # redondeo como cargar-plantel.ts
        k = 0
        while ovr(sumar(r0, k, 95)) < o0 + X and k < 60: k += 1
        return k, X + 12
    kE = {pid: [extra(r0, A, B) for A, B in cands] for pid, r0 in gen.items()}
    porEq2 = collections.defaultdict(list)
    for p in sim['players']:
        for y in range(2027, ULT + 1):
            stt = [s for s in p.get('stats', []) if s['season'] == y and not s['playoffs'] and s['gp'] > 0 and s['tid'] >= 0]
            r = [r for r in p['ratings'] if r['season'] == y]
            if not stt or not r: continue
            r = r[-1]; tid = max(stt, key=lambda s: s['gp'])['tid']
            if p['pid'] in kE: porEq2[(y, tid)].append([ovr(sumar(r, k, 100)) for k, _ in kE[p['pid']]])
            else: porEq2[(y, tid)].append([r['ovr']] * len(cands))
    res = []
    for i, (A, B) in enumerate(cands):
        top11 = {y: st.mean(st.mean(sorted((v[i] for v in vs), reverse=True)[:11]) for (yy, t), vs in porEq2.items() if yy == y and len(vs) >= 11) for y in range(2027, ULT + 1)}
        cols = collections.defaultdict(list)
        for y in range(2045, ULT + 1):
            xs = sorted((v[i] for (yy, t), vs in porEq2.items() if yy == y for v in vs), reverse=True)
            if len(xs) < 200: continue
            for nombre, val in (('1.º', xs[0]), ('10.º', xs[9]), ('30.º', xs[29]), ('100.º', xs[99]), ('200.º', xs[199]), ('mediana', st.median(xs))): cols[nombre].append(val)
        m = {k: st.mean(v) for k, v in cols.items()}
        m['top11'] = st.mean(v for y, v in top11.items() if y >= 2045)
        err = sum(PESO[k] * (m[k] - OBJ[k]) ** 2 for k in OBJ)
        subas = [s for k, s in (kE[pid][i] for pid in kE)]
        res.append((err, A, B, m, top11, st.mean(subas)))
    res.sort(key=lambda x: x[0])
    print('\nSuba escalonada (entre 12 y A, A − B × OVR sin suba), las 8 de menos error contra 2026 (1.º 79, 10.º 71, 30.º 68, 100.º 65, 200.º 61, mediana 52, 11 mejores 61,5):')
    for err, A, B, m, top11, sm in res[:8]:
        print(f'  A {A}, B {B}: suba media +{sm:.1f}; 11 mejores 2033 {top11[2033]:.1f}, 2039 {top11[2039]:.1f}, desde 2045 {m["top11"]:.1f}; ' + ', '.join(f'{k} {m[k]:.1f}' for k in ('1.º', '10.º', '30.º', '100.º', '200.º', 'mediana')) + f' (error {err:.1f})')
