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
tmp="$(mktemp -d)"
trap 'rm -r "$tmp"' EXIT

node "$dir/tools/argentina/equipos-interior.ts" \
	"$dir/data/argentina/BBGM_Argentina_2026_v.2.0_futbol.json" "$tmp/base.json"

# Camadas de draft 2056-2076 (desde la v2.32.5): sin pid hasta el final
node "$dir/tools/argentina/camadas-futuras.ts" agregar "$tmp/base.json" \
	"$dir/data/argentina/prospectos-2056-2076.json" "$tmp/base2.json"

archivos=()
for p in RIE BOC RIV RAC SLO IND ROS EST ARG VEL INR GIM LAN HUR TAL BEL INS NOB ERC UNI BAR PLA DYJ BAN TIG SAR ALD ATU CCO GEM; do
	archivos+=("$dir/data/argentina/planteles/$p.json")
done
node "$dir/tools/argentina/cargar-plantel.ts" "$tmp/base2.json" "$tmp/planteles.json" "${archivos[@]}"

# Camadas del draft al mínimo del juego (70; desde la v2.32.7): a la de 2026
# le salen los inventados más flojos, nunca los juveniles reales
node "$dir/tools/argentina/recortar-camadas.ts" "$tmp/planteles.json" "$tmp/camadas.json"

# Libres con números de 2026: OVR, puesto y forma (desde la v2.32.6)
node "$dir/tools/argentina/libres.ts" "$tmp/camadas.json" "$tmp/libres.json"

# Jugadores históricos de los anuarios, como retirados con su carrera
# (historicos/tanda-*.json; desde la v3.3)
node "$dir/tools/argentina/historicos.ts" "$tmp/libres.json" "$tmp/historicos.json"

# Títulos históricos (campeones y subcampeones de la lista del usuario) y
# anillos de los que tienen carrera cargada (desde la v2.34.3)
node "$dir/tools/argentina/titulos.ts" "$tmp/historicos.json" "$tmp/titulos.json"

# Cara a cara histórico: los partidos de los anuarios 1932-1966 y las finales
# (desde la v2.34.12)
node "$dir/tools/argentina/cara-a-cara.ts" "$tmp/titulos.json" "$tmp/caracara.json"

# College con los nombres de equipos.csv, para todos (colleges.json; desde la
# v3.5.3)
node "$dir/tools/argentina/colleges.ts" "$tmp/caracara.json" "$tmp/colleges.json"

# Puesto oficial de los retirados: el juego muestra el de las temporadas que
# más EWA suman; acá gana el de su carrera (desde la v3.5.17)
node "$dir/tools/argentina/puesto-oficial.ts" "$tmp/colleges.json" "$tmp/puesto.json"

# Ascensos y descensos programados (eventos del juego; desde la v2.30.10)
node "$dir/tools/argentina/eventos-programados.ts" "$tmp/puesto.json" "$tmp/eventos.json"

# pid para las camadas futuras (y los históricos), después de todos los demás
# jugadores
node "$dir/tools/argentina/camadas-futuras.ts" pid "$tmp/eventos.json" "$tmp/pid.json"

# Premios de los jugadores, a mano (premios/a-mano.json); borra los que traía
# la base (desde la v3.5.2). Al final desde la v3.5.4: la página de cada
# temporada guarda el pid de los ganadores, y los históricos lo reciben en el
# paso anterior
node "$dir/tools/argentina/premios-a-mano.ts" "$tmp/pid.json" "$tmp/premios.json"

# Salón de la Fama propio (salon-de-la-fama/miembros.json): borra el de la
# base y pone el nuevo (desde la v3.5.17)
node "$dir/tools/argentina/salon-de-la-fama.ts" "$tmp/premios.json" "$salida"
