# Design do report (padrão Match)

Origem: deck de proposta da Match no Canva. Formato 16:9, base 1920x1080 px.

- **Fundo**: degradê linear cinza `#A8A8A8` → quase branco `#FEFEFE` (esquerda para direita). Encerramento: painel azul à esquerda.
- **Cores**: azul Match `#004AAD` (acentos, valores "depois", barras), tinta `#0E0F11` (títulos), cinza `#4F555E` e `#737882` (apoio), cartões `#C6D0E4` / `#A5B4D0`, logo `#1B6AC0`.
- **Tipografia**: Montserrat. Títulos ExtraBold/Bold grandes; textos Regular/Medium; rótulos em caixa alta pequena.
- **Moldura** em todo slide interno: seção (esq. topo), "RELATÓRIO DE RESULTADOS" (dir. topo), logo "M" (esq. base), fonte+período (rodapé), número da página (dir. base).
- **Slides**: capa · resultados do período (4 cartões) · antes e depois (tabela até 5 linhas) · evolução (barras até 10) · campanhas (ranking até 3) · criativos (3 imagens) · aprendizados (até 4) · próximos passos (linha do tempo até 4) · encerramento.
- **Delta**: ▲ azul = melhorou; ▼ = piorou (o número real sempre aparece); "= estável" cinza quando a variação é menor que 1%; "novo" quando não havia valor antes.

## Como o modelo funciona

`scripts/build_template_pptx.py` desenha o modelo com python-pptx. Cada elemento tem um nome no texto alternativo (alt text, vira `description` no Slides) e placeholders `{{ASSIM}}`. O `.pptx` é enviado ao Drive e convertido para Slides; `map_template.py` lê os IDs reais e grava `template_ids.json`. `fill_report.py` troca placeholders (replaceAllText), redimensiona as barras (updatePageElementTransform), coloca imagens (replaceAllShapesWithImage) e apaga grupos/slides sem dados.

Armadilhas já resolvidas:
- Objetos convertidos têm tamanho-base 3.000.000 x 3.000.000 EMU com transformação de escala: sempre use `ABSOLUTE` calculando a escala a partir do tamanho-base (já feito em `fill_report.py`).
- O Slides rejeita IDs com menos de 5 caracteres ao criar objetos novos.
- Degradê feito com várias tiras no Slides gera faixas visíveis; o degradê nativo vem do pptx.
- Imagem de Story (vertical) é cortada no centro (CENTER_CROP); prefira criativos de feed.
