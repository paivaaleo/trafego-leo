#!/usr/bin/env bash
# Tira uma imagem de cada slide no estado final (modo #sNp), para conferir encaixe de texto.
# Uso: bash shots.sh deck.html pasta_saida
# Atenção: o Chrome sem janela NÃO roda as animações. Para ver o movimento, use um navegador de verdade.
set -euo pipefail
deck="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"; out="${2:-shots}"; mkdir -p "$out"
chrome="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
[ -x "$chrome" ] || { echo "Chrome não encontrado em $chrome. Instale o Chrome ou ajuste o caminho."; exit 1; }
n=$(grep -c 'class="slide' "$deck" || true)
for i in $(seq 1 "$n"); do
  "$chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=4000 \
    --screenshot="$out/s$(printf %02d "$i").png" "file://$deck#s${i}p" >/dev/null 2>&1
done
echo "$n imagens em $out"
