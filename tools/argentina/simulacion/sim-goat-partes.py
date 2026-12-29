# Uso: python3 -I tools/argentina/simulacion/sim-goat-partes.py LIGA.json tools/argentina/goat-ranking.py FORMULA.txt "Nombre;Nombre..."  # el GOAT parte por parte
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 para la liga 2027 → 2040 (simulacion-2040-analisis.md).
# El GOAT de la liga simulada, parte por parte (la cuenta del juego, de goat-ranking.py)
import json, sys, importlib.util, collections
spec = importlib.util.spec_from_file_location('gr', sys.argv[2]); gr = importlib.util.module_from_spec(spec); spec.loader.exec_module(gr)
L = json.load(open(sys.argv[1]))
partes = {
 'MVP': '1.34*awards.MVP**0.9 + 155*awards.MVP/max(numSeasons, 8)', 'ZPOY': '4*awards.ZPOY',
 'Guante/temp': '135*awards.GoldenGlove/max(numSeasons, 8)', 'Def/temp': '22*(awards.DPOY + awards.CB + awards.FB + awards.MID)/max(numSeasons, 8)',
 'Ideal/temp': '73.5*(awards.TOTSA + awards.TOTSM + awards.TOTSD)/max(numSeasons, 8)',
 'FMVP+LMVP': '7.85*(awards.FMVP + awards.LMVP) + 0.44*champ*(awards.FMVP + awards.LMVP)', 'ASMVP': '2*allStarMvp',
 'Botín/Guante/Playm': '6.04*awards.GoldenBoot + 3.16*awards.GoldenGlove**0.6 + 5.4*awards.PlaymakerAward**0.6',
 'Estrellas/menores': '0.7*allStar**0.5 + 1.2*(awards.ROY + awards.SUB + awards.MIP + 0.5*awards.AllRookie)',
 'Títulos': '0.26*champ*(2 + min(max(vorp, 0), 40)/20)', 'Tit+pases': '0.13*min(gs, 700) + 5*ast/1000',
 '+/-': '1.86*pm/500', 'Finales': '35.7*pmPlayoffs/250 + 1.6*max(vorpPlayoffs, 0)'}
cod = {k: gr.compilar(v) for k, v in partes.items()}
total = gr.compilar(open(sys.argv[3]).read().strip())
quien = sys.argv[4].split(';')
filas = []
for p in L['players']:
    n = f"{p['firstName']} {p['lastName']}"
    if n not in quien: continue
    o = gr.objeto(p)
    if not o: continue  # sin estadísticas (un homónimo)
    vs = {k: gr.evaluar(c, o) for k, c in cod.items()}
    t = gr.evaluar(total, o)
    a = o['awards']
    filas.append((t, n, vs, sum(vs.values()), {k: a.get(k, 0) for k in ('MVP', 'FMVP', 'LMVP', 'GoldenBoot', 'GoldenGlove', 'TOTSA', 'TOTSM', 'TOTSD')}, o['numSeasons'], o['champ'], round(o['pmPlayoffs']), o['gpPlayoffs'], round(o['pm'])))
filas.sort(key=lambda x: -x[0])
print('jugador | total | ' + ' | '.join(partes))
for t, n, vs, s, aw, ns, ch, pmp, gpp, pm in filas:
    print(f"{n} | {t:.1f} (suma {s:.1f}) | " + ' | '.join(f'{v:.1f}' for v in vs.values()))
    print(f"    premios {aw}; temporadas {ns}; títulos {ch}; partidos de playoffs {gpp:.0f}, +/- playoffs {pmp}, +/- carrera {pm}")
