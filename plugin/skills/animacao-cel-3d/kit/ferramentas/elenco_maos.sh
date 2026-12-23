#!/bin/bash
# Uso: bash elenco_maos.sh nome modelo_rig.glb [saia]
set -euo pipefail
F="$(cd "$(dirname "$0")" && pwd)"
B="${DESENHO_BLENDER:-$F/../blender}"
BL="${BLENDER:-blender}"
N=${1:?nome}
ARQ="$(realpath -- "${2:?arquivo GLB local}")"
cd "$B"
python3 "$F/importar_glb.py" "$N" rig "$ARQ"
"$BL" --factory-startup --disable-autoexec -b --python-exit-code 3 -P rig_base.py -- folha "tripo_recebidos/${N}_rig.glb" base_anim "$N"
python3 "$F/marcar_maos.py" "$N" "${3:-}"
