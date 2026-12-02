#!/usr/bin/env python3
"""Monta o deck HTML único (fonte Montserrat embutida) a partir de um arquivo só com <section class="slide ...">.

Uso: python3 build.py slides.html saida.html [--title "Proposta Cliente"] [--css extra.css] [--js face.js]
Avisa (sem travar) sobre: travessão, slide sem data-notes, ícone inexistente.
Sai com código 2 se houver travessão ou ícone inexistente.
"""
import re, sys, argparse, pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
A = HERE / 'assets'

SKELETON = """<div id="deck">
  <div id="stage">
{slides}
    <div class="progress" id="progress"></div>
    <div class="counter" id="counter"></div>
  </div>
  <div class="rot">Gire o aparelho para ver melhor</div>
  <div class="notes" id="notes"></div>
  <div class="ctrl" id="ctrl">
    <button class="cbtn" id="bprev" aria-label="Slide anterior">&#8592;</button>
    <div class="dots" id="dots"></div>
    <button class="cbtn" id="bnext" aria-label="Próximo slide">&#8594;</button>
    <button class="cbtn" id="bfull" aria-label="Tela cheia">&#9974;</button>
  </div>
</div>"""

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('slides'); ap.add_argument('out')
    ap.add_argument('--title', default='Proposta Match IA')
    ap.add_argument('--css', default=None, help='CSS extra do cliente (opcional)')
    ap.add_argument('--js', default=None, help='JS do cliente, roda antes do engine (ex.: window.AGENT_FACE)')
    a = ap.parse_args()

    slides = pathlib.Path(a.slides).read_text(encoding='utf-8')
    engine = (A / 'engine.js').read_text(encoding='utf-8')
    icons = set(re.findall(r"^\s{4}(\w+):\[", engine, re.M))
    problems = 0

    for ch in ('—', '–'):
        n = slides.count(ch)
        if n:
            print(f'ERRO: {n} travessão(ões) ({ch!r}) nos slides. Troque por vírgula, dois-pontos ou ponto.'); problems += 1
    used = set(re.findall(r'data-icon="(\w+)"', slides))
    for u in sorted(used - icons):
        print(f'ERRO: ícone "{u}" não existe no engine.js (ICONS). Existentes: {", ".join(sorted(icons))}'); problems += 1
    secs = re.findall(r'<section\b[^>]*>', slides)
    if not secs: print('ERRO: nenhum <section class="slide"> encontrado.'); sys.exit(2)
    for i, s in enumerate(secs, 1):
        if 'data-notes=' not in s: print(f'AVISO: slide {i} sem data-notes (notas do apresentador).')
        if 'class="slide' not in s: print(f'AVISO: slide {i} sem class="slide".')
    visible = re.sub(r'<[^>]+>', ' ', slides) + ' ' + ' '.join(re.findall(r'data-notes="([^"]*)"', slides))
    for w in re.findall(r'\b(de verdade|real|reais)\b', visible):
        print(f'AVISO: palavra "{w}" no texto (identidade Match evita "real" e "de verdade").')

    known = set(re.findall(r'\.([A-Za-z][\w-]*)', (A/'base.css').read_text(encoding='utf-8') + (A/'extra.css').read_text(encoding='utf-8') + (pathlib.Path(a.css).read_text(encoding='utf-8') if a.css else '')))
    known |= {'slide','run','active','on','w','ico','dp','lp','drawn','lumi','abs','num','print','count','frag'}
    used_cls = set(c for m in re.findall(r'class="([^"]*)"', re.sub(r'<section\b[^>]*>', '', slides)) for c in m.split())
    unk = sorted(c for c in used_cls - known if not re.fullmatch(r'st\d', c))
    if unk: print('AVISO: classes sem CSS (confira erro de digitação): ' + ', '.join(unk))

    css = (A / 'font-face.css').read_text(encoding='utf-8') + '\n' + (A / 'base.css').read_text(encoding='utf-8') + '\n' + (A / 'extra.css').read_text(encoding='utf-8')
    if a.css: css += '\n' + pathlib.Path(a.css).read_text(encoding='utf-8')
    js_pre = (pathlib.Path(a.js).read_text(encoding='utf-8') + '\n') if a.js else ''
    html = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
            f'<title>{a.title}</title>\n<style>\n{css}\n</style>\n</head>\n<body>\n'
            + SKELETON.format(slides=slides) + f'\n<script>\n{js_pre}{engine}\n</script>\n</body>\n</html>\n')
    pathlib.Path(a.out).write_text(html, encoding='utf-8')
    print(f'OK: {len(secs)} slides, {len(html)//1024} KB -> {a.out}')
    sys.exit(2 if problems else 0)

if __name__ == '__main__':
    main()
