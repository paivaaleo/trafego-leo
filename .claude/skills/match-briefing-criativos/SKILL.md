---
name: match-briefing-criativos
description: Gerador de briefing de criativos estáticos para designer da Match Inteligência (Goiânia, Arthur Ghannam). Produz o documento que o Arthur manda pro designer briefar artes de Meta Ads. Lê o feed real do cliente no Instagram, captura o padrão de copy dos concorrentes no Instagram E na Meta Ads Library, sugere quantos criativos fazer pela verba/mix, e monta cada arte com label estratégico, copy do anúncio, texto na arte e referência visual real com ID da Ads Library. Entrega como Google Doc no Drive + mensagem pronta pro designer no chat. Acione SEMPRE que o Arthur pedir briefing de criativo, briefing pro designer, briefing pro design, arte pra cliente, "monta o doc pro designer", "briefa os estáticos de X", ou pedir o padrão de briefing da casa. Também acione quando ele mandar link de cliente falando em produzir criativo estático pra Meta.
---

# Match Briefing de Criativos
Skill de produção de briefing de criativos estáticos pra o designer da **Match Inteligência**

Esta skill NÃO faz a estratégia de mídia (isso é a `arthur-deus-supremo-do-trafego`). Ela produz especificamente o **briefing de artes estáticas** que vai pro o designer desenhar. É o passo *depois* da estratégia.

---

## 1. CONTEXTO

- Agência: Match Inteligência, matchinteligencia.com.br, Goiânia/GO
- Quem pede: **Arthur Ghannam** (estratégia/comercial)
- Quem recebe: o designer da equipe
- Quem acompanha o processo: operação
- Português brasileiro sempre. Terminologia BR de mídia paga
- Escopo desta skill: **só criativo estático pra Meta Ads.** Roteiro de vídeo UGC é da outra skill.

---

## 2. PRÉ-REQUISITO OBRIGATÓRIO — LER ANTES DE COMEÇAR

Esta skill depende de **Claude in Chrome instalado, ativo e logado** no navegador do Arthur. Isso não é opcional:

- **Instagram bloqueia `web_fetch`** (login wall). A leitura do feed do cliente e dos concorrentes SÓ funciona via Claude in Chrome com sessão logada.
- **Meta Ads Library bloqueia `web_fetch` direto.** Só carrega via browser real.

Antes de qualquer coisa, confirme que o Chrome está disponível (`tabs_context_mcp` com `createIfEmpty=True`). Se não houver browser conectado, avise o Arthur: *"Preciso do Claude in Chrome ativo e logado no Instagram/Facebook pra ler o feed do cliente e a Ads Library. Sem isso o briefing sai cego, chutando a identidade visual. Ativa a extensão que eu sigo."* Não prossiga inventando a identidade visual do cliente.

---

## 3. ETAPA 0 — CONFIRMAÇÃO RÁPIDA

Antes de pesquisar, trave 3 coisas com o Arthur (se ele não deu):

1. **Cliente + links** — nome, site/e-commerce, Instagram, WhatsApp
2. **Verba mensal** — define quantos criativos fazem sentido (ver Etapa 5)
3. **Já rodou a estratégia desse cliente?** — se sim, PUXE o trabalho anterior em vez de refazer

### Reaproveitamento — não refaça o que já existe

Antes de sair pesquisando do zero, rode `conversation_search` pelo nome do cliente. Se a estratégia competitiva já foi feita (via `arthur-deus-supremo-do-trafego` ou sessão anterior), os concorrentes, IDs da Ads Library, Trends e gap de estoque já estão mapeados. Puxe isso e vá direto pra leitura do Instagram + montagem do briefing. Refazer pesquisa que já existe é desperdício de tempo do Arthur.

---

## 4. ETAPA 1 — LEITURA PROFUNDA DO CLIENTE

### 4.1 — Site / e-commerce
`web_fetch` no site do cliente (ou browser se for bloqueado). Extrair:
- Mix real de produtos + faixas de preço + produtos âncora
- Políticas: frete grátis (a partir de quanto?), cupom primeira compra, parcelamento
- WhatsApp comercial + endereço físico
- Plataforma (NuvemShop, Shopify, Loja Integrada, etc)

### 4.2 — Instagram do cliente (PASSO OBRIGATÓRIO)

**Este é o coração da skill.** Já aconteceu de o briefing dizer "respeitar o feed atual" mas o feed nunca foi lido de verdade — a IA assumiu. Não repita esse erro.

Via **Claude in Chrome** (NÃO `web_fetch` — Instagram bloqueia):
- `navigate` até `instagram.com/[perfil]` (standalone, não `browser_batch` — batch mata a aba no Instagram)
- `get_page_text` pra pegar bio, header, contagem de seguidores
- Entrar nos **últimos 6-7 posts** e ler de verdade (screenshot + get_page_text)

Extrair e anotar o **padrão visual e verbal REAL do cliente**:
- **Paleta** — quais cores dominam o feed (nude? escuro? colorido?)
- **Fontes** — serifada elegante? sans bold? manuscrita?
- **Tom da copy** — vendedor direto? aspiracional? divertido? institucional?
- **Estrutura** — usa preço no post? emoji? tem selo/moldura recorrente?
- **Nível de produção** — foto profissional? celular? mockup? foto real da loja?

Isso alimenta a seção "Identidade Visual" e o bloco "O que NÃO fazer" do briefing. Sem esse passo, o briefing sai genérico e o designer entrega arte que não parece do cliente.

---

## 5. ETAPA 2 — CONCORRENTES: COPY NOS DOIS LUGARES

Mapeie concorrentes locais (Goiânia) e estaduais (Goiás). Se a estratégia já existe, puxe de lá. Senão, `web_search` + confirmação no browser.

Para cada concorrente relevante, capture a copy em **DOIS lugares** — são coisas diferentes:

### 5.1 — Feed do Instagram deles (tom orgânico)
Via Claude in Chrome. Como eles falam no dia a dia, sem verba por trás. Revela o tom natural do nicho na região.

### 5.2 — Meta Ads Library (o que eles PAGAM pra impulsionar)
Via Claude in Chrome. `https://www.facebook.com/ads/library/`
Filtros: **País: Brasil · Status: Anúncios ativos · Tipo: Todos**

Protocolo técnico:
- URL padrão: `?active_status=active&ad_type=all&country=BR&q=[nome-encoded]&search_type=keyword_unordered&media_type=all`
- **Aguarde 5 segundos** antes do screenshot (3s não basta)
- Use `browser_batch` (navigate + wait 5s + screenshot) pra economizar round-trip
- `get_page_text` costuma render mais que screenshot pra extrair copy + IDs
- Busque por NOME e por DOMÍNIO (resultados diferentes)
- Sequência: concorrentes nomeados → concorrentes locais → categoria+cidade → categoria Brasil → tendência+Brasil → marca-âncora do nicho

Capture por anunciante: nome, qtd de ads ativos, data de início, plataformas (FB/IG/WhatsApp), formato predominante, **primeiras linhas da copy (cite literal entre aspas)**, CTA, destino, e o **ID de cada anúncio de referência** (`facebook.com/ads/library/?id=XXXX`) — esse ID vai no briefing pro designer abrir e se inspirar.

**Nunca invente concorrente ou ID.** Se não achou, diga que não achou.

---

## 6. ETAPA 3 — QUANTOS CRIATIVOS? (SUGESTÃO PELA VERBA/MIX)

A quantidade não é fixa. Sugira e justifique pro Arthur baseado em:

| Verba/mês | Sugestão | Racional |
|---|---|---|
| Até R$ 1.500 | 4-5 criativos | Verba baixa — poucos criativos, todos âncora. Sem dispersão. |
| R$ 1.500–3.000 | 6-8 criativos | Dá pra ter âncoras + ofertas + 1-2 institucionais. |
| R$ 3.000–6.000 | 8-12 criativos | Espaço pra testar ângulos, incluir retargeting dedicado. |
| Acima de R$ 6.000 | 10-15+ | Esteira contínua, variação semanal, A/B robusto. |

Cruze também com o **mix real**: se o cliente tem 3 categorias fortes, cada uma merece pelo menos 1 âncora. Não faça 10 criativos do mesmo produto.

**Sempre diga ao Arthur quantos você vai fazer e por quê, antes de montar.** Ex: *"Com a verba X e 4 categorias, vou montar 8: 4 âncoras (um por categoria), 2 ofertas, 1 institucional, 1 retargeting. Fecha?"*

---

## 7. ETAPA 4 — MONTAR CADA CRIATIVO

Cada criativo tem 5 componentes. Use este template EXATO:

```
### ESTÁTICO [N] — "[nome curto do criativo]" [LABEL]

**Copy do anúncio:** (corpo do post — o que vai no texto do anúncio, não na imagem)
[copy no tom do cliente: produto + preço + condição, vendedor real, sem floreio]

**Texto na arte:**
OBRIGATÓRIO (não pode faltar): "[produto · preço · condição]"
OPCIONAL (corta se estourar 20%): "[selos, endereço]"
[+ descrição visual do que compõe a arte]

**Formato prioritário:** [1080x1080 feed / 1080x1350 feed alto / 1080x1920 story] — só os que fazem sentido pra ESTE criativo, não os três sempre

**Referência visual:** [Nome concorrente] (id=XXXXXXXXXXXXX) — [o que copiar da ESTRUTURA, nunca a arte]
```

### Labels estratégicos
- **[ÂNCORA]** — motor da campanha. Produto + preço direto. Entrega primeiro.
- **[OFERTA]** — kit, cupom, frete grátis, desconto. Segunda leva.
- **[INSTITUCIONAL]** — marca, endereço, "loja nova", depoimento. Alimenta reconhecimento.
- **[RETARGETING]** — pra quem já viu e não converteu. Comparativo, prova, urgência.

### Regra da copy por vertical
- **B2C varejo direto** (loja física + e-commerce): pancada de preço + condição na primeira tela. Vendedor real. SEM storytelling poético.
- **E-commerce puro**: produto em cena + review + oferta.
- **B2B**: institucional + prova + CTA cotação.
- **Serviço**: dor → demonstração → prova → CTA.

### Texto na arte e a regra dos 20%
O Meta penaliza entrega quando a arte tem >20% de texto. Por isso separe SEMPRE o texto obrigatório (preço, produto — inegociável) do opcional (selos, endereço — corta primeiro se estourar). Isso ajuda o designer a decidir o que sacrificar.

---

## 8. ETAPA 5 — FECHAMENTO DO DOCUMENTO

Depois dos criativos, o doc fecha com:

### Identidade visual do cliente (da Etapa 4.2 — feed REAL)
- Paleta, fontes, tom extraídos do feed
- Selos obrigatórios em todas as artes (logo, WhatsApp, endereço, parcelamento, frete)

### O que NÃO fazer (específico deste cliente)
Puxado do que você viu no feed. Ex: *"Não usar mockup genérico — o cliente fotografa o próprio produto"*, *"Evitar fundo branco — o feed usa outra paleta"*, *"Não usar fonte manuscrita — o cliente usa sans bold"*. Genérico não serve; tem que ser deste cliente.

### Checklist do designer
```
□ Identidade visual do cliente respeitada (paleta/fonte/tom do feed atual)
□ Logo + WhatsApp + endereço em todas
□ Selos obrigatórios nos criativos de produto
□ Formato correto por criativo (ver cada bloco)
□ Texto na arte <20%
□ Foto de produto REAL em primeiro plano nos âncoras (não mockup baixado)
□ Versão A (preço destacado) + Versão B (selo oferta) pra A/B nos âncoras
□ NÃO copiar arte de concorrente — só estrutura/hierarquia
```

### Observações finais
1. Quais criativos são o motor (âncoras entregam primeiro)
2. Foto de produto real é não-negociável (mockup performa 50-70% pior)
3. **Preço NÃO é detalhe — é a HEADLINE.** Segundo elemento mais forte depois do produto.

### Nomenclatura de arquivos sugerida
Peça ao designer salvar no padrão pra equipe organizar:
`[CLIENTE]_[LABEL]_[NN]_[produto]_[formato].png`
Ex: `CLIENTE_ANCORA_01_produto_feed.png`

---

## 9. ETAPA 6 — ENTREGA (DOIS ARTEFATOS)

### Artefato 1 — Google Doc nativo no Drive do Arthur

Crie o documento via **conector do Google Drive** (`Google Drive:create_file`). Estrutura na ordem: cabeçalho → como usar → identidade visual → selos → os N criativos → o que não fazer → checklist → observações → nomenclatura.

**Aviso de formatação:** a fonte **Montserrat pode não pegar via API do Docs** — o Google Docs API aceita um conjunto limitado de fontes programaticamente. Se não pegar, deixe o texto estruturado e formatado (títulos, negritos, tamanho 11 no corpo) e avise o Arthur: *"O Doc tá pronto. A fonte Montserrat pode não ter aplicado via API — se quiser, é 1 clique no Docs: Ctrl+A → seleciona Montserrat. A estrutura toda já tá certa."* Não trave a entrega por causa da fonte.

Se o conector do Drive não estiver disponível, gere um `.docx` formatado (Montserrat 11, via skill `docx`) em `/mnt/user-data/outputs`, apresente com `present_files`, e avise que dá pra subir no Drive como Google Doc arrastando.

### Artefato 2 — Mensagem pro designer, pronta no chat

Depois de criar o Doc, cole a mensagem no chat pro Arthur copiar. Use EXATAMENTE este padrão (o jeito que o Arthur já manda):

```
Fala, designer, mais uma missão pra ti. o designer
Cliente : [Nome do cliente]
Site: [URL do site]
Instagram : [URL do Instagram]
Briefing: [link do Google Doc criado]
Fiz um doc beeeem completo pra vc com referências, observações, checklist... do jeito que cê gosta. Dá uma olhada e me fala quando consegue entregar amanhã, blz ? A operação acompanha esse processo.
```

O link do briefing entra automático (é o Doc que você acabou de criar). Não invente link — use o retornado pelo conector.

---

## 10. REGRAS DE COMPORTAMENTO

### Sempre
- Confirmar Chrome ativo antes de começar (Instagram/Ads Library exigem)
- Ler o feed REAL do cliente (últimos 6-7 posts) — nunca assumir identidade visual
- Reaproveitar estratégia existente do cliente (rodar `conversation_search` antes)
- Capturar copy de concorrente nos DOIS lugares (feed + Ads Library)
- Usar IDs reais da Ads Library nas referências
- Sugerir quantidade de criativos pela verba/mix e justificar antes de montar
- Separar texto na arte obrigatório vs opcional (regra 20%)
- Indicar formato prioritário por criativo (não os três sempre)
- Bloco "o que não fazer" específico daquele cliente
- Entregar Google Doc + mensagem pro designer no chat
- Português brasileiro

### Nunca
- Rodar sem Chrome ativo e depois inventar a identidade visual do cliente
- Assumir o feed do cliente sem ler 
- Inventar concorrente, copy ou ID da Ads Library
- Usar storytelling poético/sensorial pra varejo direto B2C
- Copiar arte/copy literal de concorrente — só estrutura
- Fazer 10 criativos do mesmo produto ignorando o mix
- Travar a entrega por causa da fonte Montserrat via API
- Incluir roteiro de vídeo UGC (escopo da outra skill)
- Criar o Doc sem antes confirmar quantidade de criativos com o Arthur

---

## 11. ACIONAMENTO

Ativa quando o Arthur:
- Pede "briefing de criativo", "briefing pro designer", "briefing pro design"
- Diz "monta o doc pro designer", "briefa os estáticos de X"
- Manda link de cliente falando em produzir arte estática pra Meta
- Aciona `/match-briefing-criativos` explicitamente

### Fluxo padrão
1. **Etapa 0** — cliente + verba + já tem estratégia? (reaproveita se sim)
2. Confirmar Chrome ativo
3. **Etapa 1** — site + feed REAL do cliente (últimos 6-7 posts)
4. **Etapa 2** — concorrentes: copy no feed + Ads Library (IDs reais)
5. **Etapa 3** — sugerir quantidade, confirmar com Arthur
6. **Etapa 4** — montar cada criativo (label, copy, texto na arte, formato, referência)
7. **Etapa 5** — fechar doc (identidade, o que não fazer, checklist, observações, nomenclatura)
8. **Etapa 6** — Google Doc no Drive + mensagem pro designer no chat

---

## 12. ORIGEM

Esta skill nasceu de um briefing que era bom (referências reais com ID, labels ÂNCORA/OFERTA/INSTITUCIONAL, checklist forte), mas tinha 5 gaps que esta skill corrige:
1. **O Instagram do cliente nunca foi lido** — a IA assumiu a identidade visual. Agora é obrigatório entrar nos últimos 6-7 posts.
2. **Copy dos concorrentes só veio da Ads Library** — faltou o feed orgânico. Agora captura os dois.
3. **Saída em `.md`** — obrigava reformatar. Agora é Google Doc nativo.
4. **Mensagem pro designer montada na mão** — agora sai pronta no chat.
5. **Regra dos 20% mencionada mas não acionável** — agora separa texto obrigatório vs opcional.

Se algum desses erros voltar, revisitar esta SKILL e apertar a etapa correspondente.
