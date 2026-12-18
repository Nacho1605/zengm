# Control propio de la planilla de los anuarios de El Gráfico 1989-90 a 1996-97 (18/12/2026; sin 1991-92):
# por temporada, torneo y club, contra nuestras tablas (tablas-historicas/AÑO.json, de RSSSF): ningún jugador con más
# partidos que el club, goles de los jugadores iguales o hasta 3 menos que los del club (goles en contra) y goles
# recibidos de los arqueros iguales a los del club. Uso:
#   python3 -I tools/argentina/anuarios-eg-verificar.py data/argentina/tablas-historicas/fuente/anuarios_el_grafico_1989_1997.xlsx .
import sys, json, collections
import pandas as pd
f, repo = sys.argv[1], sys.argv[2]
fi = pd.read_excel(f, sheet_name='Fichas')
clubes = json.load(open(f'{repo}/data/argentina/clubes-anuarios.json'))['clubes']
temp = {'1989-90':1990,'1990-91':1991,'1992-93':1993,'1993-94':1994,'1994-95':1995,'1995-96':1996,'1996-97':1997}
sin_club = sorted(set(fi['Club']) - set(clubes))
print('clubes sin abreviatura:', sin_club)
res = collections.Counter(); malos=[]
for t, anio in temp.items():
    tab = json.load(open(f'{repo}/data/argentina/tablas-historicas/{anio}.json'))
    torneos = tab['torneos']
    sub = fi[fi['Temporada']==t]
    partes = [('temporada', None)] if t in ('1989-90','1990-91') else [('Apertura','Apertura'),('Clausura','Clausura')]
    for nombre, col in partes:
        if col is None:
            ts = torneos
        else:
            ts = [x for x in torneos if x['nombre'].startswith(col)]
        club_tab = collections.defaultdict(lambda: {'pj':0,'gf':0,'gc':0})
        for x in ts:
            for r in x['filas']:
                g = r['general']
                c = club_tab[r['abbrev']]; c['pj']+=g['pj']; c['gf']+=g['gf']; c['gc']+=g['gc']
        pjc = 'PJ temporada' if col is None else f'PJ {col}'
        glc = 'Goles temporada' if col is None else f'Goles {col}'
        grc = 'Goles recibidos temporada (arqueros)' if col is None else f'Goles recibidos {col}'
        for club, g in sub.groupby('Club'):
            ab = clubes.get(club)
            if ab not in club_tab:
                malos.append(f'{t} {nombre} {club}: no está en la tabla'); continue
            ct = club_tab[ab]
            pjmax = g[pjc].fillna(0).max(); goles = g[glc].fillna(0).sum(); rec = g[grc].fillna(0).abs().sum()
            ok_pj = pjmax <= ct['pj']; ok_g = 0 <= ct['gf']-goles <= 3; ok_r = rec == ct['gc']
            res['casos']+=1; res['pj ok']+=ok_pj; res['goles ok']+=ok_g; res['recibidos ok']+=ok_r
            if not (ok_pj and ok_g and ok_r):
                malos.append(f"{t} {nombre} {ab}: PJ máx {pjmax:.0f}/{ct['pj']}, goles {goles:.0f}/{ct['gf']}, recibidos {rec:.0f}/{ct['gc']}")
print(dict(res)); print(len(malos), 'con diferencias'); print('\n'.join(malos))
