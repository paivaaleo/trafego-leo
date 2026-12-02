"""Confere os textos dos anúncios antes de subir.
Uso: python3 checar_textos.py textos.json --exige "termo 1" --exige "termo 2" --fim "Consulte as condições em ..." --condicao "condição 1"
textos.json = {"<chave>": {"titulo": "...", "texto": "..."}}. Sai com código 1 se algum texto falhar."""
import argparse, json, re, sys

OPERADORAS = re.compile(r'\b(concorrente_a|concorrente_b)\b', re.I)
ap = argparse.ArgumentParser()
ap.add_argument('arquivo'); ap.add_argument('--exige', action='append', default=[])
ap.add_argument('--condicao', action='append', default=[]); ap.add_argument('--fim', default=None)
ap.add_argument('--max-titulo', type=int, default=40)
a = ap.parse_args()
ruins = 0
for chave, t in json.load(open(a.arquivo)).items():
    texto, titulo, erros = t.get('texto', ''), t.get('titulo', ''), []
    erros += [f'sem "{x}"' for x in a.exige if x not in texto]
    erros += [f'sem a condição "{x}"' for x in a.condicao if x not in texto]
    if re.search('[—–]', texto + titulo): erros.append('tem travessão')
    if OPERADORAS.search(texto + ' ' + titulo): erros.append('cita operadora')
    if a.fim and not texto.rstrip().endswith(a.fim): erros.append('não termina com o texto de fim')
    if not titulo or len(titulo) > a.max_titulo: erros.append(f'título vazio ou com {len(titulo)} caracteres')
    if erros: ruins += 1; print('FALHA', chave, '; '.join(erros))
print('ok' if not ruins else f'{ruins} com problema'); sys.exit(1 if ruins else 0)
