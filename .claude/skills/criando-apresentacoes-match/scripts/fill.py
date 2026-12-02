#!/usr/bin/env python3
"""Preenche os blocos com os textos do cliente e monta o deck.

  python3 fill.py --list                      lista os blocos
  python3 fill.py --vars <bloco>              mostra as variáveis de um bloco, com o exemplo
  python3 fill.py --skeleton padrao --areas 2 [--evidencia linha-tempo-3-kicker,dados-barras] > deck.json     esqueleto
    (--evidencia escolhe o bloco de prova de cada arco, na ordem: dados-barras, dados-barras-3, linha-tempo-3-kicker ou nenhum; ele substitui o que o formato já trazia)
  python3 fill.py deck.json --out ~/Downloads/x.html [--title "Proposta X"] [--allow-defaults]

deck.json: {"cliente": "...", "titulo": "...", "permitir": ["Termo"], "slides": [{"bloco": "capa", "vars": {...}}, ...]}
Chaves que começam com "_" são ignoradas. Sai com código 2 se houver erro.
"""
import sys, re, json, html, base64, pathlib, argparse, subprocess

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
REG = json.loads((ROOT/'blocks'/'registry.json').read_text(encoding='utf8'))['blocks']
LEAK = []  # liste aqui nomes de clientes anteriores
BAD_WORDS = re.compile(r'\b(reais|de verdade|real)\b', re.I)

def icons():
    t = (ROOT/'assets'/'engine.js').read_text(encoding='utf8')
    m = re.search(r'ICONS\s*=\s*\{(.*)\n\s*\};', t, re.S)
    return set(re.findall(r'(?m)^\s*([a-z0-9]+)\s*:\s*\[', m.group(1))) if m else set()

def clean(v):
    s = html.escape(str(v), quote=True)
    for tag in ('b', 'i', 'em'):
        s = s.replace('&lt;%s&gt;' % tag, '<%s>' % tag).replace('&lt;/%s&gt;' % tag, '</%s>' % tag)
    return s.replace('&lt;br&gt;', '<br>').replace('&lt;br/&gt;', '<br>')

def cmd_list():
    for k, v in REG.items():
        print('%-24s %2d vars  %s%s' % (k, len(v['vars']), v['desc'], '  [fixo]' if v['fixed'] else ''))
        print('%-24s          uso: %s' % ('', v['uso']))

def cmd_vars(b):
    if b not in REG: sys.exit('bloco desconhecido: ' + b)
    if REG[b].get('atencao'): print('ATENÇÃO:', REG[b]['atencao'])
    for n, v in REG[b]['vars'].items():
        d = v['default']
        extra = ('(junto de %s) ' % v['ctx']) if v.get('ctx') else ''
        print('%-18s %-7s %s%s%s' % (n, v['kind'], ('max %d  ' % v['max']) if 'max' in v else '', extra, ('= ' + d[:90].replace('\n', ' ')) if d != '' else ''))

def cmd_skeleton(fmt, areas, evid):
    seq = json.loads((ROOT/'blocks'/'sequences.json').read_text(encoding='utf8'))['formatos']
    if fmt not in seq: sys.exit('formato desconhecido: ' + fmt)
    s = seq[fmt]
    ids = list(s['antes'])
    if s['arco']:
        for i in range(areas):
            arco = list(s['arco'])
            if i < len(evid):
                arco = [x for x in arco if x not in ('dados-barras', 'dados-barras-3', 'linha-tempo-3-kicker')]
                if evid[i] not in ('', 'nenhum'):
                    pos = arco.index('lista-3-itens') + 1 if 'lista-3-itens' in arco else 1
                    arco.insert(pos, evid[i])
            ids += arco
            if i == areas - 1 and fmt != 'curto': ids += ['problema-solucao-3']
    ids += s['depois']
    slides, arc = [], 0
    for b in ids:
        vs = REG[b]['vars']
        if REG[b]['fixed']:
            req = {}
        else:
            req = {n: '' for n, v in vs.items() if not v.get('optional')}
            for n, v in vs.items():
                if v['kind'] == 'icon': req[n] = v['default']
        if b == 'divisor-problema':
            arc += 1
            req = {k: v for k, v in req.items() if not k.startswith('dvn')}
            req['atual'] = str(arc); req['total'] = str(max(areas, 2) if areas < 3 else 3)
        ex = {n: v['default'] for n, v in vs.items() if n in req}
        item = {'bloco': b, 'vars': req, '_exemplo': ex}
        if REG[b].get('atencao'): item['_atencao'] = REG[b]['atencao']
        slides.append(item)
    print(json.dumps({'cliente': '', 'titulo': 'Proposta ', 'permitir': [], 'slides': slides}, ensure_ascii=False, indent=1))

def render(deck, allow_defaults):
    errs, warns, outs = [], [], []
    valid_icons = icons()
    imgs = {}
    for i, sl in enumerate(deck['slides'], 1):
        b = sl.get('bloco')
        if b not in REG:
            errs.append('slide %d: bloco desconhecido "%s"' % (i, b)); continue
        reg = REG[b]; vals = {k: v for k, v in sl.get('vars', {}).items() if not k.startswith('_')}
        total_dots = 3
        if b == 'divisor-problema':
            atual = int(str(vals.pop('atual', 0) or 0)); total_dots = int(str(vals.pop('total', 3) or 3))
            if atual:
                for k2 in ('dvn_1', 'dvn_2', 'dvn_3'):
                    vals[k2] = 'on' if k2 == 'dvn_%d' % atual else ''
        tpl = (ROOT/'blocks'/(b + '.html')).read_text(encoding='utf8')
        for k in vals:
            if k not in reg['vars']: errs.append('slide %d (%s): variável desconhecida "%s"' % (i, b, k))
        missing = []
        for n, v in reg['vars'].items():
            val = vals.get(n)
            empty = val is None or (str(val).strip() == '' and v['kind'] != 'class')
            if empty:
                if reg['fixed'] or v.get('optional') or allow_defaults: val = v['default']
                else:
                    missing.append(n); continue
            val = str(val)
            kind = v['kind']
            if kind == 'icon' and valid_icons and val not in valid_icons: errs.append('slide %d (%s): ícone inexistente "%s" em %s' % (i, b, val, n))
            if kind == 'number' and not re.fullmatch(r'\d+', val): errs.append('slide %d (%s): %s deve ser número inteiro (recebi "%s")' % (i, b, n, val))
            if kind in ('text', 'html'):
                if re.search(r'[—–]', val): errs.append('slide %d (%s): travessão em %s' % (i, b, n))
                if BAD_WORDS.search(val) and n != 'alt_1': warns.append('slide %d (%s): palavra a evitar em %s' % (i, b, n))
                mx = v.get('max')
                plain = re.sub(r'<[^>]*>', '', val)
                if mx and len(plain) > mx * 1.6: errs.append('slide %d (%s): %s tem %d caracteres (limite %d)' % (i, b, n, len(plain), mx))
                elif mx and len(plain) > mx: warns.append('slide %d (%s): %s tem %d caracteres (ideal até %d); confira o encaixe' % (i, b, n, len(plain), mx))
            vals[n] = val
        if missing: errs.append('slide %d (%s): faltam %s' % (i, b, ', '.join(missing)))
        def sub(m):
            n = m.group(1)
            if n.startswith('@img:'):
                f = n[5:]
                if f not in imgs: imgs[f] = 'data:image/jpeg;base64,' + base64.b64encode((ROOT/'assets'/'intro'/f).read_bytes()).decode()
                return imgs[f]
            if n in vals:
                kind = reg['vars'][n]['kind']
                return vals[n] if kind in ('icon', 'number', 'class') else clean(vals[n])
            return m.group(0)
        out = re.sub(r'\{\{([^}]+)\}\}', sub, tpl)
        if b == 'divisor-problema' and total_dots == 2:
            out = re.sub(r'<div class="dvn [^"]*rise" style="left:320px[^>]*>3</div>', '', out)
        if '{{' in out and not missing: errs.append('slide %d (%s): marcador sem valor' % (i, b))
        outs.append('<!-- %d %s -->\n    %s' % (i, b.upper(), out.rstrip()))
    html_out = '\n\n    '.join(outs) + '\n'
    # vazamento de texto de outro cliente
    cliente = deck.get('cliente', '')
    perm = set(deck.get('permitir', []))
    if True:
        vis = re.sub(r'<!--.*?-->', '', re.sub(r'data:image[^"]*', '', html_out), flags=re.S)
        for term in LEAK:
            if term in perm: continue
            if re.search(r'(?<![A-Za-zÀ-ÿ])' + re.escape(term) + r'(?![A-Za-zÀ-ÿ])', vis):
                errs.append('texto de outro cliente sobrou no deck: "%s" (troque, ou liste em "permitir" se for de propósito)' % term)
    return html_out, errs, warns

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('deck', nargs='?')
    ap.add_argument('--out'); ap.add_argument('--title'); ap.add_argument('--allow-defaults', action='store_true')
    ap.add_argument('--list', action='store_true'); ap.add_argument('--vars'); ap.add_argument('--skeleton'); ap.add_argument('--areas', type=int, default=2); ap.add_argument('--evidencia', default='')
    ap.add_argument('--js', default=None)
    a = ap.parse_args()
    if a.list: return cmd_list()
    if a.vars: return cmd_vars(a.vars)
    if a.skeleton: return cmd_skeleton(a.skeleton, a.areas, [x.strip() for x in a.evidencia.split(',')] if a.evidencia else [])
    if not a.deck: ap.error('informe o deck.json')
    deck = json.loads(pathlib.Path(a.deck).read_text(encoding='utf8'))
    out, errs, warns = render(deck, a.allow_defaults)
    for w in warns: print('AVISO:', w)
    for e in errs: print('ERRO:', e)
    if errs: sys.exit(2)
    sl = pathlib.Path(a.deck).with_suffix('.slides.html')
    sl.write_text(out, encoding='utf8')
    print('OK: %d slides renderizados -> %s' % (len(deck['slides']), sl))
    if a.out:
        cmd = ['python3', str(HERE/'build.py'), str(sl), a.out, '--title', a.title or deck.get('titulo') or 'Proposta Match IA']
        if a.js: cmd += ['--js', a.js]
        r = subprocess.run(cmd)
        sys.exit(r.returncode)

if __name__ == '__main__':
    main()
