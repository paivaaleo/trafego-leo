# Módulo 2 — Mineração de Palavras-chave Local

Objetivo: lista de keywords com VOLUME REAL (não estimativa) + negativas, pronta pra colar.

## Passo a passo

### Fase 1 — Descoberta grátis (Google SERP)
Fazer 4-6 buscas reais no Google com os termos-núcleo do cliente ("serviço X cidade"). De CADA busca, extrair via `get_page_text` os blocos:
- "As pessoas também perguntam"
- "Outras pessoas pesquisaram"
Esses blocos são demanda real registrada. Anotar termos novos (ex: "preço", "valor", "diária", "perto de mim", litragem, peso).

### Fase 2 — Volume real (Keyword Planner)
Se o Arthur der o link do plano no Keyword Planner (`ads.google.com/aw/keywordplanner/...`), extrair a tabela via JS: keyword, média de pesquisas mensais, concorrência, CPC baixo–alto.
Se a tabela usar virtualização (só renderiza linhas visíveis), pedir ao Arthur pra rolar/expandir e extrair de novo, ou pedir o CSV exportado.

### Fase 3 — Classificação por tier
- **Tier 1 (gigantes):** >3.000 buscas/mês. Comem a verba, são o núcleo.
- **Tier 2 (quentes):** 300-3.000, incluindo "preço"/"valor" (intenção de compra).
- **Tier 3 (nicho):** <300, mas convertem por especificidade.
- **Marca:** nome do cliente/franquia — CPC baixíssimo, CTR altíssimo, prioridade.

## Aprendizados de campo
- **Não criar keyword com cidade** — volume baixo, Google não ativa. Termo puro + geo da campanha.
- **Marca própria pode ter volume alto.** Se a marca é de rede nacional, negativar outras cidades.
- **"preço" e "valor"** têm volume real e são quentíssimas pra ligação.
- Numa campanha de ligação que otimiza rápido, usar **correspondência de frase** (aspas) predominante.

## Negativas (sempre incluir)
Base: grátis, usado, comprar, venda, peça, conserto, curso, como usar, manual, diy.
Setoriais: levantar as variantes que não são do negócio do cliente.
Ajustar: se o cliente vende um item que estaria na negativa, negativar só a variante indesejada, não o termo todo.

## Formato de entrega
UM bloco de código único (copiar/colar) com todas as keywords em correspondência de frase, agrupadas por tier em comentário. Bloco separado de negativas. Sempre explicar o critério de pesquisa usado (quais buscas, de onde veio cada termo) — o Arthur cobra transparência do método.
