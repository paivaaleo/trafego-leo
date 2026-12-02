"""Lê o JSON do webhook_debug (stdin) e lista ou baixa os anexos de um grupo. Chamado por anexos.sh."""
import json, os, re, subprocess, sys


def valor(f):
    if 'mapValue' in f: return {k: valor(x) for k, x in f['mapValue'].get('fields', {}).items()}
    if 'arrayValue' in f: return [valor(x) for x in f['arrayValue'].get('values', [])]
    return next(iter(f.values()))


acao, grupo, destino, desde = sys.argv[1], sys.argv[2].upper(), sys.argv[3], sys.argv[4]
docs = json.load(sys.stdin).get('documents', [])
n = 0
for d in sorted(docs, key=lambda x: x['createTime']):
    b = valor(d['fields']['body'])
    if b.get('type') != 'ReceivedCallback' or grupo not in str(b.get('chatName', '')).upper() or d['createTime'][:10] < desde:
        continue
    for tipo, campo in (('image', 'imageUrl'), ('video', 'videoUrl'), ('document', 'documentUrl'), ('audio', 'audioUrl')):
        m = b.get(tipo)
        if not isinstance(m, dict) or not m.get(campo):
            continue
        n += 1
        quando = d['createTime'][:16]
        nome = m.get('fileName') or '%s-%s' % (tipo, quando.replace(':', ''))
        nome = re.sub(r'[^\w.\- ]', '_', nome)
        print('%s | %s | %s | %s | legenda: %s' % (quando, b.get('senderName'), tipo, nome, (m.get('caption') or '')[:80].replace('\n', ' ')))
        if acao == 'baixar':
            os.makedirs(destino, exist_ok=True)
            subprocess.run(['curl', '-sSL', '--max-time', '180', '-o', os.path.join(destino, '%02d-%s' % (n, nome)), m[campo]], check=True)
print('--- %d anexo(s)%s' % (n, ' baixados em ' + destino if acao == 'baixar' else ''))
