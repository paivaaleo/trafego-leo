# Checklist de atualização: Meta e Google (vale para toda campanha subida pelo Claude)

Pedido do Arthur em 17/11/2026: tudo o que o Claude sobe precisa estar dentro do que a Meta e o Google oferecem hoje em objetivo, público e criativo. A API aceita configurações que a interface já não mostra, então a API aceitar não basta.

## Antes de subir
1. Para cada recurso que vai usar (objetivo, localização, público, posicionamento, formato de criativo), confira se ele ainda existe:
   - Na Meta, use `ads_get_help_article` ou `ads_get_field_context` no conector.
   - No Google, consulte https://developers.google.com/google-ads/api/docs/deprecations e a central de ajuda.
2. Se o recurso não aparece na interface atual, não use, mesmo que a API aceite.

## Meta (conferido em 17/11/2026)
- **Objetivos:** só os atuais (Reconhecimento, Tráfego, Engajamento, Cadastros, Promoção do app, Vendas). Nunca usar objetivo antigo.
- **Localização:**
  - A Meta só oferece "pessoas que moram ou estiveram recentemente no local". Não mandar `location_types` (nem "home", nem "recent", nem "travel_in"). Até 16/11 o Claude mandava "home"; isso não pode mais acontecer.
  - Em cidade ou região, a opção "alcançar mais pessoas com probabilidade de responder" pode vir ligada. Para negócio com área de cobertura, deixar desligada e conferir no Gerenciador.
- **Público:**
  - O padrão é o público Advantage+. Público original só com motivo registrado.
  - A exclusão por segmentação detalhada foi retirada. Interesses retirados não voltam.
- **Criativo:**
  - Todo criativo novo nasce com todos os aprimoramentos Advantage+ desligados (OPT_OUT) e com "Anúncios com vários anunciantes" desligado. Pedido do Arthur.
- **Sorteio ou impulsionamento de post do Instagram:** posicionamento só no Instagram quando a regra do sorteio for do Instagram.
- **Depois de criar:** ler de volta o conjunto e o anúncio, e conferir que nada antigo ou fora da interface foi gravado.

## Google (conferido em 17/11/2026)
- **Tipos de campanha:**
  - Nunca criar campanha Smart. Ela virou legado, e a API parou de criar campanhas novas desse tipo em 03/08/2026.
  - Usar Pesquisa, Performance Max ou Demand Gen.
- **Localização:** para negócio local, usar "Presença" (pessoas que estão ou costumam estar no local). Não usar "Presença ou interesse".
- **Idioma:** o direcionamento manual de idioma em Pesquisa e PMax deixa de valer em setembro de 2026. Não depender dele.
- **Antes de subir:** conferir tipo de correspondência, AI Max e recomendações aplicadas automaticamente, e desligar o que o Arthur não pediu.
