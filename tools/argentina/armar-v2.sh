#!/usr/bin/env bash
# Arma el archivo de la fase 2 desde la v2.0, con todos los cambios en orden.
# Uso:
#
#   tools/argentina/armar-v2.sh SALIDA.json
#
# Los planteles se cargan en este orden (de él depende el orden de los picks).
set -euo pipefail

salida="${1:?Uso: armar-v2.sh SALIDA.json}"
dir="$(cd "$(dirname "$0")/../.." && pwd)"

# Control previo (desde la v3.5.19): unos segundos, antes de los 9 minutos del
# armado; si encuentra un problema, el armado no arranca
node "$dir/tools/argentina/control-previo.ts"

# Archivos intermedios (desde la v3.5.19; el usuario, 07/12/2026: "¿Por qué con
# cada error tiene que rehacerse la carga?"): quedan en una carpeta fija por
# archivo de salida (ARMADO_CACHE para otra). Si un paso falla, se arregla y se
# sigue desde ese paso, sin repetir los de antes:
#
#   DESDE=premios tools/argentina/armar-v2.sh SALIDA.json
#
# Sirve solo si lo que se arregló no lo usa ningún paso anterior (si no, armar
# desde el principio). Quedan los dos últimos intermedios (los demás se borran,
# para no llenar el disco).
PASOS=(base camadas planteles ascensos recortar libres historicos paso2027 titulos caracara actuales colleges eventos pid premios pausa lideres avanzadas estrellas lugares puesto salon escudos trayectoria cierre)
tmp="${ARMADO_CACHE:-/tmp/armado-argentina/$(basename "$salida" .json)}"
mkdir -p "$tmp"
desde="${DESDE:-}"
if [ -n "$desde" ] && [[ ! " ${PASOS[*]} " =~ " $desde " ]]; then
	echo "DESDE=$desde no es un paso: ${PASOS[*]}" >&2
	exit 1
fi
if [ -z "$desde" ]; then
	rm -f "$tmp"/*.json
fi
# HASTA_PASO=estrellas (31/12/2026): para después de ese paso y deja lo de ese
# paso en SALIDA (el archivo sin terminar que usa premios-elegibles.py)
hasta="${HASTA_PASO:-}"
ultimo=""
corre() {
	if [ -n "$hasta" ] && [ "$ultimo" = "$hasta" ]; then
		cp "$tmp/$hasta.json" "$salida"
		echo "Hasta el paso $hasta: $salida"
		exit 0
	fi
	ultimo="$1"
	if [ -n "$desde" ]; then
		if [ "$1" != "$desde" ]; then
			return 1
		fi
		desde=""
		echo "Sigue desde el paso $1 (los de antes, del armado anterior: $tmp)"
	fi
	ls -1t "$tmp"/*.json 2>/dev/null | tail -n +3 | xargs -r rm -f
	echo "== Paso $1 ($(date +%H:%M:%S))"
}

corre base && node "$dir/tools/argentina/equipos-interior.ts" \
	"$dir/data/argentina/BBGM_Argentina_2026_v.2.0_futbol.json" "$tmp/base.json"

# Camadas de draft 2056-2076 (desde la v2.32.5): sin pid hasta el final
corre camadas && node "$dir/tools/argentina/camadas-futuras.ts" agregar "$tmp/base.json" \
	"$dir/data/argentina/prospectos-2056-2076.json" "$tmp/base2.json"

archivos=()
for p in RIE BOC RIV RAC SLO IND ROS EST ARG VEL INR GIM LAN HUR TAL BEL INS NOB ERC UNI BAR PLA DYJ BAN TIG SAR ALD ATU CCO GEM GOD MAD; do
	archivos+=("$dir/data/argentina/planteles/$p.json")
done
corre planteles && node "$dir/tools/argentina/cargar-plantel.ts" "$tmp/base2.json" "$tmp/planteles.json" "${archivos[@]}"

# Camadas del draft al mínimo del juego (70; desde la v2.32.7): a la de 2026
# le salen los inventados más flojos, nunca los juveniles reales
# Suben GOD y MAD, bajan ALD y ERC (desde el 24/12/2026; sus jugadores, libres)
corre ascensos && node "$dir/tools/argentina/ascensos.ts" "$tmp/planteles.json" "$tmp/ascensos.json"

corre recortar && node "$dir/tools/argentina/recortar-camadas.ts" "$tmp/ascensos.json" "$tmp/camadas.json"

# Libres con números de 2026: OVR, puesto y forma (desde la v2.32.6)
corre libres && node "$dir/tools/argentina/libres.ts" "$tmp/camadas.json" "$tmp/libres.json"

# Jugadores históricos de los anuarios, como retirados con su carrera
# (historicos/tanda-*.json; desde la v3.3)
corre historicos && node "$dir/tools/argentina/historicos.ts" "$tmp/libres.json" "$tmp/historicos.json"

# Títulos históricos (campeones y subcampeones de la lista del usuario) y
# anillos de los que tienen carrera cargada (desde la v2.34.3)
# Pretemporada 2027 (desde la v3.10.1, 24/12/2026): 2026 pasa a la historia
# (tabla, partidos, llave y campeón, como 2025, en los pasos que siguen)
corre paso2027 && node "$dir/tools/argentina/paso-2027.ts" "$tmp/historicos.json" "$tmp/paso2027.json"

corre titulos && node "$dir/tools/argentina/titulos.ts" "$tmp/paso2027.json" "$tmp/titulos.json"

# Cara a cara histórico: los partidos de los anuarios 1932-1966 y las finales
# (desde la v2.34.12)
corre caracara && node "$dir/tools/argentina/cara-a-cara.ts" "$tmp/titulos.json" "$tmp/caracara.json"

# College con los nombres de equipos.csv, para todos (colleges.json; desde la
# v3.5.3)
# Liga 2026 de los jugadores de hoy, sin las copas (desde la v3.10.2,
# 24/12/2026): ACTUALES_INFORME=ARCHIVO.md escribe el detalle por club
corre actuales && node "$dir/tools/argentina/actuales-2026.ts" "$tmp/caracara.json" "$tmp/actuales.json" ${ACTUALES_INFORME:+"$ACTUALES_INFORME"}

corre colleges && node "$dir/tools/argentina/colleges.ts" "$tmp/actuales.json" "$tmp/colleges.json"

# Ascensos y descensos programados (eventos del juego; desde la v2.30.10)
corre eventos && node "$dir/tools/argentina/eventos-programados.ts" "$tmp/colleges.json" "$tmp/eventos.json"

# pid para las camadas futuras (y los históricos), después de todos los demás
# jugadores
corre pid && node "$dir/tools/argentina/camadas-futuras.ts" pid "$tmp/eventos.json" "$tmp/pid.json"

# Premios de los jugadores, a mano (premios/a-mano.json); borra los que traía
# la base (desde la v3.5.2). Al final desde la v3.5.4: la página de cada
# temporada guarda el pid de los ganadores, y los históricos lo reciben en el
# paso anterior
corre premios && node "$dir/tools/argentina/premios-a-mano.ts" "$tmp/pid.json" "$tmp/premios.json"

# Jugadores en pausa (desde el 11/12/2026, retirados/en-pausa.json): salen del
# archivo las 30 leyendas de la base que jugaron después de los anuarios y los
# 12 retirados de la planilla de libres (el usuario: "borralos (guardándolos en
# alguna parte del repositorio...)"; copia en retirados/en-pausa-2026-12-11.json).
# Después de los pid y de los premios: los demás conservan su pid
corre pausa && node "$dir/tools/argentina/en-pausa.ts" "$tmp/premios.json" "$tmp/pausa.json"

# Títulos de líder de rebotes, quites y tapones de 1931-1989 (desde el
# 12/12/2026; el usuario: "No tenemos nada para el Rebounding title, Steals
# title y Blocks title... Busco variedad"): con la regla del juego (el que
# pone en negrita) y nadie con dos el mismo año. Antes de las avanzadas, que
# se calculan con los rebotes y tapones que quedan
corre lideres && node "$dir/tools/argentina/lideres.ts" "$tmp/pausa.json" "$tmp/lideres.json"

# Estrellas (All-Star) de 1931-1989 (desde el 08/12/2026): los ganadores de
# BDO, FMVP, equipos ideales, Golden Boot, Golden Glove y Playmaker, y el
# resto hasta 36 con la cuenta del juego (2,5 × EWA + WS). Antes del puesto
# oficial, que retoca el EWA
# Estadísticas avanzadas de 1931-1989 calculadas como las calcula el juego
# (desde el 10/12/2026: PER, EWA, WS, BPM, VORP, ORtg, DRtg, porcentajes,
# +/- y On/Off, con el club entero y sus rivales del cara a cara); antes de
# las Estrellas, que usan el EWA y las WS
corre avanzadas && node "$dir/tools/argentina/conversion/avanzadas.ts" "$tmp/lideres.json" "$tmp/avanzadas.json"

corre estrellas && node "$dir/tools/argentina/estrellas.ts" "$tmp/avanzadas.json" "$tmp/estrellas.json" ${ESTRELLAS_INFORME:+"$ESTRELLAS_INFORME"}

# Lugares 2 a 5 de cada premio individual de 1931-1989 (desde el 12/12/2026,
# propuesta #1 aceptada por el usuario: "MVP-3", "DPOY-2"...). Después de las
# Estrellas, que cuentan los premios ganados
# (LUGARES_INFORME=ARCHIVO.md escribe además el informe de los premios con
# sus menciones; desde el 12/12/2026 también como mucho 2 del mismo club)
corre lugares && node "$dir/tools/argentina/premios-lugares.ts" "$tmp/estrellas.json" "$tmp/lugares.json" ${LUGARES_INFORME:+"$LUGARES_INFORME"}

# Puesto oficial de los retirados: el juego muestra el de las temporadas que
# más EWA suman; acá gana el de su carrera (desde la v3.5.17; después de las
# Estrellas desde el 08/12/2026: antes iba después de colleges, y ningún paso
# del medio usa el EWA ni el puesto de la carrera)
corre puesto && node "$dir/tools/argentina/puesto-oficial.ts" "$tmp/lugares.json" "$tmp/puesto.json"

# Salón de la Fama propio (salon-de-la-fama/miembros.json): borra el de la
# base y pone el nuevo (desde la v3.5.17)
corre salon && node "$dir/tools/argentina/salon-de-la-fama.ts" "$tmp/puesto.json" "$tmp/salon.json"

# Escudos por época (escudos/escudos.json, desde la v3.6.5): el escudo de cada
# temporada guardada del club; al final, después de todos los pasos que crean
# temporadas de los equipos
corre escudos && node "$dir/tools/argentina/escudos.ts" "$tmp/salon.json" "$tmp/escudos.json"

# Trayectoria real de los retirados (desde la v3.7.3.6; el usuario, 14/12/2026):
# draft, pases como "firmó como libre", retiro y Salón de la Fama, como
# eventos del juego y transacciones de cada jugador. Al final: lee el Salón
# de la Fama y los pid definitivos
corre trayectoria && node "$dir/tools/argentina/trayectoria.ts" "$tmp/escudos.json" "$tmp/trayectoria.json"

# Cierre (desde el 28/12/2026, revisión general): equipo del usuario sin
# historia falsa (sin equipo hasta 2026), año de muerte sorteado a los
# retirados de 100 años o más que no lo tienen (el juego los mataba a todos en
# 2027) y fuera las filas vacías de 2026 que la base de 2023 les dejó a los
# libres. CIERRE_INFORME=ARCHIVO.md escribe el resumen
corre cierre && node "$dir/tools/argentina/cierre.ts" "$tmp/trayectoria.json" "$salida" ${CIERRE_INFORME:+"$CIERRE_INFORME"}
