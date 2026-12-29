# Uso: python3 -I tools/argentina/simulacion/sim-origen.py LIGA.json VERSION.json [OTRA.json...]  # de qué versión salió: jugadores por pid, ratings de 2027, historia hasta 2026
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md).
# De qué versión salió la liga simulada: jugadores por pid, ratings de 2027 e historia hasta 2026
import json, sys, collections
sim = json.load(open(sys.argv[1]))
for base in sys.argv[2:]:
    B = json.load(open(base))
    bp = {p['pid']: p for p in B['players']}
    sp = {p['pid']: p for p in sim['players']}
    falta = [pid for pid in bp if pid not in sp]
    nombre = sum(1 for pid in bp if pid in sp and (bp[pid]['firstName'], bp[pid]['lastName'], bp[pid]['born']['year']) != (sp[pid]['firstName'], sp[pid]['lastName'], sp[pid]['born']['year']))
    def r27(p):
        r = [x for x in p['ratings'] if x['season'] == 2027]
        return json.dumps({k: v for k, v in r[0].items() if k not in ('pot', 'skills', 'fuzz')}, sort_keys=True) if r else None
    igual27 = dif27 = 0; difs = []
    for pid, p in bp.items():
        if pid not in sp: continue
        a, b = r27(p), r27(sp[pid])
        if a is None: continue
        if a == b: igual27 += 1
        else:
            dif27 += 1
            if len(difs) < 8: difs.append((pid, p['firstName'], p['lastName'], p['tid']))
    def hist(p):
        return json.dumps([x for x in p.get('stats', []) if x['season'] <= 2026], sort_keys=True)
    histdif = sum(1 for pid, p in bp.items() if pid in sp and hist(p) != hist(sp[pid]))
    aw = sum(1 for pid, p in bp.items() if pid in sp and json.dumps([a for a in p.get('awards', []) if a['season'] <= 2026], sort_keys=True) != json.dumps([a for a in sp[pid].get('awards', []) if a['season'] <= 2026], sort_keys=True))
    print(f"{base.split('/')[-1]}: jugadores {len(bp)}; faltan en la simulada {len(falta)}; nombre/nacimiento distinto {nombre}; ratings 2027 iguales {igual27}, distintos {dif27} {difs}; estadísticas hasta 2026 distintas {histdif}; premios hasta 2026 distintos {aw}")
    nuevos = [p for p in sim['players'] if p['pid'] not in bp]
    print('  nuevos en la simulada:', len(nuevos), collections.Counter((p['draft']['year'], p['tid'] if p['tid'] < 0 else 'activo') for p in nuevos).most_common(12))
