#!/bin/bash
# Testes de 10 s: conferência completa (com revisão) dos três grupos, render a 100% em pedaços, máscaras do
# desfoque (Workbench) e a montagem (legenda, desfoque, brilho, grão, chicote, som).
set -eu
S="$(mktemp -d "${SCRATCH:-${TMPDIR:-/tmp}}/render.XXXXXXXX")"
mkdir -p "$S/logs"
BL="${BLENDER:-blender}"
export CONTRALUZ=1          # faixa pêssego na borda acesa dos personagens (régua E4)
cd "${DESENHO_BLENDER:-$(dirname "$0")/../blender}"
for g in picole_noite picole_manha micro; do
  "$BL" --factory-startup --disable-autoexec -b -P testes_filme.py -- $g preparar 100 > "$S/logs"/tfull_prep_$g.log 2>&1 &
done
wait
echo "preparados $(date +%H:%M)"
for r in "picole_noite 0:50" "picole_noite 50:100" "picole_noite 100:150" "picole_manha 0:45" "picole_manha 45:90" "micro 0:60" "micro 60:120" "micro 120:180" "micro 180:240"; do
  set -- $r
  "$BL" --factory-startup --disable-autoexec -b -P testes_filme.py -- $1 render $2 100 > "$S/logs"/tfull_render_${1}_${2/:/_}.log 2>&1 &
done
wait
echo "renderizados $(date +%H:%M)"
for g in picole_noite picole_manha micro; do
  pasta="render_tripo/testes/$g"
  mkdir -p "$pasta"
  anterior=$(mktemp -d "$pasta/anterior.XXXXXXXX")
  for tipo in mascara luz; do
    if [[ -e "$pasta/$tipo" ]]; then mv -- "$pasta/$tipo" "$anterior/"; fi
  done
  "$BL" --factory-startup --disable-autoexec -b -P testes_filme.py -- $g mascara 0:240 100 > "$S/logs"/tfull_mascara_$g.log 2>&1 &
  "$BL" --factory-startup --disable-autoexec -b -P testes_filme.py -- $g luz 0:240 100 > "$S/logs"/tfull_luz_$g.log 2>&1 &
done
wait
for g in picole_noite picole_manha micro; do echo "$g: $(ls render_tripo/testes/$g/q*.png | wc -l) quadros, $(ls render_tripo/testes/$g/mascara/m*.png 2>/dev/null | wc -l) máscaras, $(ls render_tripo/testes/$g/luz/l*.png 2>/dev/null | wc -l) de luz"; done
python3 testes_montar.py 2>&1 | grep -v Warning
echo "FIM $(date +%H:%M)"
