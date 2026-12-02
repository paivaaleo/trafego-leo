#!/usr/bin/env python3
"""Confere o encaixe de cada slide: texto que passa da margem, sai do cartão ou se sobrepõe.

Uso: python3 check.py deck.html [--slides 3,5,9]
Roda o Chrome sem janela em cada slide (modo #sNpc). Sai com código 1 se achar problema.
Nem todo aviso é erro (ex.: sobreposição de texto de propósito); olhe a captura do slide apontado.
"""
import sys, re, json, subprocess, pathlib, argparse
from concurrent.futures import ThreadPoolExecutor

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

def one(deck, n):
    cmd = [CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--window-size=1920,1080',
           '--virtual-time-budget=4000', '--dump-dom', 'file://%s#s%dpc' % (deck, n)]
    r = None
    for _ in range(2):
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=120); break
        except subprocess.TimeoutExpired:
            r = None
    if r is None: return n, None
    import html
    ms = re.findall(r'<pre id="__chk">(\[.*?\])</pre>', r.stdout, re.S)
    if not ms: return n, None
    return n, json.loads(html.unescape(ms[-1]))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('deck'); ap.add_argument('--slides')
    a = ap.parse_args()
    if not pathlib.Path(CHROME).exists(): sys.exit('Chrome não encontrado em ' + CHROME)
    deck = str(pathlib.Path(a.deck).resolve())
    total = len(re.findall(r'<section class="slide', pathlib.Path(deck).read_text(encoding='utf8')))
    ns = [int(x) for x in a.slides.split(',')] if a.slides else list(range(1, total + 1))
    bad = 0
    with ThreadPoolExecutor(max_workers=3) as ex:
        for n, issues in sorted(ex.map(lambda i: one(deck, i), ns)):
            if issues is None: print('slide %d: não consegui medir' % n); bad += 1
            else:
                for it in issues: print('slide %d: %s' % (n, it)); bad += 1
    print('OK: %d slides sem problema de encaixe' % len(ns) if not bad else '%d problema(s) de encaixe em %d slides conferidos' % (bad, len(ns)))
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
