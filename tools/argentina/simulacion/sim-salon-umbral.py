# Uso: python3 -I tools/argentina/simulacion/sim-salon-umbral.py LIGA.json [hofFactor...] [--per-viejo]  # Salón de la Fama del juego: puntaje de cada retirado de la simulación y quiénes entran con cada hofFactor
# Liga simulada exportada por el usuario: solo se lee (no se importa). Hecha el 29/12/2026 con la liga 2027 → 2068.
# La cuenta del juego (madeHof): por cada fila (temporada y playoffs aparte) (WS + EWA) / 2; total de la carrera
# + los 5 mejores − 50 > 120 × factor de largo de temporada × hofFactor. El factor de largo: partidos / 82 ×
# raíz de (minutos del partido / 48) (32 partidos de 90' desde 2026: 0,534; con 43, 0,718).
import json, sys, collections, statistics as st
L = json.load(open(sys.argv[1]))
VIEJO = '--per-viejo' in sys.argv  # el EWA con el PER de antes del cambio del juego (dividido por 5 jugadores: 2,2 veces menos)
factores = [float(x) for x in sys.argv[2:] if not x.startswith('--')] or [0.46, 0.62, 0.7, 0.8, 0.9, 1.0, 1.2, 1.4]
PRL = {'PG': 11, 'G': 10.75, 'SG': 10.5, 'GF': 10.5, 'SF': 10.5, 'F': 11, 'PF': 11.5, 'FC': 11.05, 'C': 10.6}
ga = L['gameAttributes']; ga = {g['key']: g['value'] for g in ga} if isinstance(ga, list) else ga
def actual(v): return v[-1]['value'] if isinstance(v, list) else v
escala = actual(ga['numGames']) / 82 * (actual(ga['numPeriods']) * actual(ga['quarterLength']) / 48) ** 0.5  # quarterLengthFactor del juego: raíz del largo del partido
print(f"factor de largo de temporada {escala:.3f}; hofFactor del archivo {actual(ga.get('hofFactor'))}; umbral con él {120 * escala * actual(ga.get('hofFactor')):.1f}")
inicio = actual(ga.get('startingSeason'))
ULT = max(s['season'] for t in L['teams'] for s in t.get('seasons', []) if s.get('won', 0) + s.get('lost', 0) + s.get('tied', 0) > 0)
filas = []
for p in L['players']:
    if p['tid'] != -3 or (p.get('retiredYear') or 0) < 2027: continue
    sts = p.get('stats', [])
    if not any(s['season'] >= 2027 for s in sts): continue
    pos = {r['season']: r['pos'] for r in p['ratings']}
    def ewa(s):
        if not VIEJO or s['season'] < 2027: return s.get('ewa') or 0
        return (s.get('min') or 0) * ((s.get('per') or 0) / 2.2 - PRL.get(pos.get(s['season']), 10.75)) / 67 / 1.875 / 30 * 0.8
    w = sorted((((s.get('dws') or 0) + (s.get('ows') or 0) + ewa(s)) / 2 for s in sts), reverse=True)
    total = sum(w); df = -50 + sum(w[:5])
    temprana = min([s['season'] for s in sts] + [10 ** 9])
    fudge = min(temprana, inicio) - p['draft']['year'] - 5
    if fudge > 0 and w: total += w[0] * fudge
    pico = max(r['ovr'] for r in p['ratings'])
    temporadas = len({s['season'] for s in sts if not s['playoffs'] and s['gp'] > 0})
    filas.append((total + df, f"{p['firstName']} {p['lastName']}", pico, temporadas, p['retiredYear'], bool(p.get('hof')), sum(1 for a in p.get('awards', []) if (a.get('type') or a.get('name')) == 'All-Star')))
filas.sort(reverse=True)
print(f'retirados con temporadas simuladas: {len(filas)}; con Salón del juego: {sum(f[5] for f in filas)}' + ('; EWA con el PER viejo' if VIEJO else ''))
anios = ULT - 2027 + 1
for hf in factores:
    u = 120 * escala * hf
    dentro = [f for f in filas if f[0] > u]
    picos = sorted(f[2] for f in dentro)
    print(f'hofFactor {hf:.2f} (umbral {u:.1f}): entran {len(dentro)} ({len(dentro) / anios:.2f} por temporada); mejor OVR de su carrera: mediana {st.median(picos) if picos else 0}, el más bajo {picos[0] if picos else "-"}; con 60 o menos: {sum(x <= 60 for x in picos)}')
print('\nLos 40 puntajes más altos (puntaje, jugador, mejor OVR, temporadas, retiro, Salón del juego, Estrellas):')
for f in filas[:40]: print(f'  {f[0]:6.1f} {f[1]} | OVR {f[2]} | {f[3]} temp. | {f[4]} | {"sí" if f[5] else "no"} | {f[6]} Estrellas')
