#!/bin/bash
# Uso: bash elenco_tripo.sh nome modelo.glb
set -euo pipefail
F="$(cd "$(dirname "$0")" && pwd)"
B="${DESENHO_BLENDER:-$F/../blender}"
BL="${BLENDER:-blender}"
N=${1:?nome}
ARQ="$(realpath -- "${2:?arquivo GLB local}")"
cd "$B"
python3 "$F/importar_glb.py" "$N" h31 "$ARQ"
leve="tripo_recebidos/${N}_leve.glb"
[[ ! -e "$leve" && ! -L "$leve" && ! -e "render_tripo/$N" ]] || exit 1
"$BL" --factory-startup --disable-autoexec -b --python-exit-code 3 -P reduzir_glb.py -- "tripo_recebidos/${N}_h31.glb" "$leve" 60000 -90
"$BL" --factory-startup --disable-autoexec -b --python-exit-code 3 -P tripo_toon.py -- "$leve" "render_tripo/$N" 80000 frente,tres_quartos,perfil
