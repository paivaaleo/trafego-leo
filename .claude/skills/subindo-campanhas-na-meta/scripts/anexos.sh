#!/usr/bin/env bash
# Lista e baixa os anexos (imagem, vídeo, documento, áudio) mandados num grupo de WhatsApp que o Pituco acompanha.
# Somente leitura. Usa o gcloud logado no Mac (mesmo acesso da skill consultando-pituco) e nunca imprime segredo.
#   bash anexos.sh listar "<pedaço do nome do grupo>" [desde AAAA-MM-DD]
#   bash anexos.sh baixar "<pedaço do nome do grupo>" <pasta de destino> [desde AAAA-MM-DD]
set -euo pipefail
acao="${1:?listar ou baixar}"; grupo="${2:?nome do grupo}"
if [ "$acao" = "baixar" ]; then destino="${3:?pasta de destino}"; desde="${4:-2000-01-01}"; else destino="-"; desde="${3:-2000-01-01}"; fi
P=SEU-PROJETO-GCP
TOKEN=$(gcloud auth print-access-token 2>/dev/null) || { echo "gcloud sem login: veja a skill consultando-pituco"; exit 1; }
# Lê todas as páginas do registro (1000 por página) e junta antes de filtrar.
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT; pag=""; i=0
while :; do
  url="https://firestore.googleapis.com/v1/projects/$P/databases/(default)/documents/webhook_debug?pageSize=1000${pag:+&pageToken=$pag}"
  curl -s -H "Authorization: Bearer $TOKEN" -H "x-goog-user-project: $P" "$url" > "$TMP/p$i.json"
  pag=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('nextPageToken',''))" "$TMP/p$i.json")
  i=$((i+1)); [ -z "$pag" ] || [ $i -ge 50 ] && break
done
python3 -c "import json,glob,sys;print(json.dumps({'documents':[d for f in sorted(glob.glob(sys.argv[1]+'/p*.json')) for d in json.load(open(f)).get('documents',[])]}))" "$TMP" \
| python3 "$(dirname "$0")/anexos.py" "$acao" "$grupo" "$destino" "$desde"
