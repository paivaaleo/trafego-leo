---
name: quiz-match
description: Gera o briefing de cadastro de um cliente novo na plataforma Qualifica (SaaS interno de quiz de qualificação de leads + CRM da Match Inteligência, em ~/qualifica). Estuda a LP/site real do cliente com o browser (cores via CSS computado, fontes, copy, prova social, preço, tom de voz), mapeia pros 8 tokens de cor e pro par de fonte curado do Qualifica, e propõe perguntas do quiz com pontuação e gates baseado no nicho. Primeiro entrega como texto na conversa pro Arthur validar/ajustar; depois de aprovado, gera e entrega o arquivo .json pronto pra subir no botão "Importar JSON" do wizard "Adicionar cliente" do painel Match. Acione SEMPRE que o Arthur mandar link de cliente pedindo "briefing do Qualifica", "cadastrar no Qualifica", "estudar a LP pra criar o quiz", "extrair paleta pro quiz", "bora criar o quiz do cliente X", ou "coloca ele no Qualifica".
---

# Quiz Match

Skill de **briefing de cadastro** pro **Qualifica**, a plataforma interna de quiz de qualificação de leads + CRM da Match Inteligência (Goiânia, Arthur Ghannam). O projeto fica em `~/qualifica`.

Esta skill NÃO cadastra o cliente sozinha, NÃO mexe no código do Qualifica e NÃO acessa o painel Match pelo Arthur. Ela produz o **briefing pronto** — Arthur lê a resposta aqui e digita no assistente "Adicionar cliente" do painel Match ele mesmo. É o passo que antecede o cadastro, não o cadastro em si.

---

## 1. CONTEXTO

- Agência: Match Inteligência, matchinteligencia.com.br, Goiânia/GO
- Quem pede: **Arthur Ghannam**
- O Qualifica é onde cada cliente da Match ganha um quiz de qualificação de leads com pontuação e gates, mais um CRM em kanban. Cada cliente é cadastrado pelo painel Match (`/match/`), num assistente com estas seções — a resposta desta skill precisa seguir a MESMA estrutura, nessa MESMA ordem:
  1. **Identificação** — nome do cliente, slug (vira a URL do quiz)
  2. **Aparência** — 8 cores (bg, surface, text, textMuted, primary, primaryText, accent, border), um dos 3 pares de fonte curados, tema claro/escuro
  3. **Textos do quiz** — headline, subheadline, 3 passos de intro, texto do botão de início, texto do botão final, títulos/textos de resultado qualificado (e por faixa de prioridade se fizer sentido) e não qualificado
  4. **Perguntas** — lista com id, tipo, texto da pergunta, opções (com pontos, se for escolha)
  5. **Pontuação e gates** — quais perguntas somam ponto, faixas de bônus (ex: por IMC), gates que desqualificam na hora, limiares de prioridade alta/média
  6. **WhatsApp e checkout** — sugestão de mensagem pré-preenchida
  7. **Integrações** — GTM e Pixel/token da Meta NUNCA saem da LP, são credenciais do próprio cliente. Não invente, so deixe marcado "Arthur preenche com o cliente"
  8. **LGPD** — CNPJ, razão social, tempo de retenção sugerido
  9. **Login do cliente** — pergunte o e-mail se o Arthur não tiver dado

Por que a ordem importa: o Arthur vai deixar essa resposta aberta numa aba e o painel Match aberto em outra, preenchendo campo por campo. Se a ordem da skill não bater com a ordem do formulário, ele perde tempo indo e voltando.

---

## 2. PRÉ-REQUISITO — LER ANTES DE COMEÇAR

Esta skill depende do **Browser** pra abrir a LP real do cliente (não chute a identidade visual a partir do nome ou do nicho). Confirme que consegue navegar antes de prosseguir. Se o site tiver bloqueio forte (login wall, bot detection), avise o Arthur e peça prints em vez de travar a skill inteira.

Antes de pesquisar, trave com o Arthur (se ele não tiver dado de cara):
1. **Link da LP/site** do cliente
2. **Nome do cliente** (se não estiver óbvio no site)
3. **Nicho/produto**, se o site sozinho não deixar claro em 5 segundos

Rode `conversation_search` pelo nome do cliente antes de começar — se a Match já pesquisou esse cliente via `arthur-deus-supremo-do-trafego` ou `comercial-boladao`, reaproveite o que já existe (nicho, ticket médio, público) em vez de redescobrir do zero.

---

## 3. ETAPA 1 — ESTUDAR A LP DE VERDADE

Não é opcional nenhum destes quatro:

### 3.1 — Cores: pegue o valor computado, não o "achismo visual"
Abra a LP no browser, espere carregar, e use `javascript_tool` pra ler `getComputedStyle` dos elementos que realmente carregam a identidade visual — não adivinhe olhando a tela:
- `background-color` do `<body>` e da seção principal → candidato a `bg`
- `background-color` de cards/seções elevadas → candidato a `surface`
- `color` do texto de parágrafo principal → candidato a `text`
- `color` de legendas/texto secundário → candidato a `textMuted`
- `background-color` do botão de CTA principal (o "Comprar", "Assinar", "Fale conosco") → candidato a `primary`
- `color` do texto DENTRO desse botão → candidato a `primaryText`
- alguma cor de destaque usada em badges, links, ícones → candidato a `accent`
- `border-color` de inputs/cards → candidato a `border`

Um script assim resolve rápido:
```js
[...document.querySelectorAll('body, .hero, button, .card')].slice(0,20).map(el => ({
  tag: el.tagName, cls: el.className,
  bg: getComputedStyle(el).backgroundColor,
  color: getComputedStyle(el).color,
}))
```
Ajuste os seletores pro site real. Se algum token não tiver um candidato óbvio (ex: `accent` separado de `primary`), tudo bem usar uma variação de luminosidade da própria `primary` — não precisa forçar 8 cores totalmente distintas se o site não tiver isso.

### 3.2 — Fontes: identifique e mapeie pro par mais próximo
O Qualifica só aceita 3 pares curados (decisão deliberada pra manter a qualidade visual entre clientes, não é limitação técnica burra):
- **editorial** — Fraunces (serifada com personalidade) + Public Sans → combina com marcas premium, saúde, bem-estar, produtos com apelo emocional/humano
- **moderna** — Space Grotesk (geométrica) + Work Sans → combina com tech, serviços digitais, marcas jovens/diretas
- **classica** — Newsreader (serifada tradicional) + Source Sans → combina com marcas institucionais, jurídico, educação, algo que precisa passar autoridade

Olhe a fonte real do site (inspecione ou reconheça visualmente: serifada vs sem serifa, geométrica vs humanista) e escolha o par mais parecido em ESPÍRITO, não pixel-a-pixel — o Qualifica não usa a fonte exata do cliente, usa a que mais comunica a mesma coisa.

### 3.3 — Produto, oferta e tom de voz
Leia a página de verdade (`get_page_text` ajuda). Extraia:
- O que o produto/serviço realmente resolve, em uma frase
- Preço/ticket, se estiver visível
- Prova social (depoimentos, número de clientes, selos)
- Tom de voz: formal/institucional, próximo/informal, técnico, aspiracional

Isso é o que alimenta as perguntas do quiz na Etapa 2 — sem isso, as perguntas saem genéricas.

### 3.4 — Dados de rodapé pra LGPD
Procure no rodapé ou na página de termos/privacidade: CNPJ e razão social. Muita LP já publica isso. Se não achar, deixe marcado como "não encontrado, perguntar ao cliente" — não invente CNPJ.

---

## 4. ETAPA 2 — MONTAR O RASCUNHO DE PERGUNTAS, PONTUAÇÃO E GATES

Com o que você aprendeu na Etapa 1, proponha um quiz de **5 a 7 perguntas**. Pense como um funil real de qualificação, não uma pesquisa de satisfação:

- As primeiras perguntas coletam informação objetiva sobre o perfil do lead (o que muda a pontuação ou decide um gate)
- Pelo menos **1 gate**: uma resposta que, sozinha, desqualifica o lead na hora (ex: fora da área de atendimento, contraindicação de saúde, orçamento claramente incompatível com o ticket do produto) — sem gate o motor deixa todo mundo passar, o que quase nunca é o que o cliente quer
- As perguntas de múltipla escolha que fazem sentido pontuar (sinalizam intenção/urgência de compra) ganham pontos; as puramente informativas (ex: "qual sua idade") podem não pontuar nada
- As 3 últimas perguntas são sempre as mesmas em espírito (adapte o texto, não a função): nome (`role: contact_name`), WhatsApp (`role: contact_phone`), consentimento LGPD (`role: consent`) — são obrigatórias no motor do Qualifica, não pule
- Se o produto tiver alguma métrica calculável a partir de outras respostas (o exemplo real do Qualifica hoje é IMC pra produtos de saúde/emagrecimento, mas pode ser outra coisa: economia estimada, prazo, etc.), proponha um campo calculado com fórmula e uma faixa de bônus — só se fizer sentido de verdade pro nicho, não force
- Proponha limiares de prioridade (alta/média) coerentes com a pontuação máxima possível que você mesmo desenhou — confira a soma antes de sugerir os números

Deixe claro que isso é um **rascunho pra revisão**, não a palavra final — o Arthur conhece o cliente melhor que qualquer LP.

---

## 5. FORMATO DE SAÍDA

Sempre como **texto direto na resposta**, nunca como artifact/documento/arquivo — o Arthur revisa aqui e digita direto no painel Match do outro lado. Siga esta estrutura, nessa ordem, com os nomes de seção batendo com o wizard:

```
## Identificação
Nome: ...
Slug sugerido: ...

## Aparência
Paleta:
  bg: #......   surface: #......
  text: #......  textMuted: #......
  primary: #......  primaryText: #......
  accent: #......  border: #......
Fonte: editorial | moderna | classica — (uma linha explicando por quê)
Tema: claro | escuro

## Textos do quiz
Headline: ...
Subheadline: ...
Passo 1 / 2 / 3: ...
Botão de início: ...
Botão de envio final: ...
Resultado qualificado — título / texto: ...
Resultado não qualificado — título / texto: ...

## Perguntas
1. [id] (tipo) "texto da pergunta"
   opções: valor → texto exibido → pontos (se aplicável)
   papel especial: contact_name / contact_phone / consent (se aplicável)
... (todas as perguntas, na ordem que devem aparecer no quiz)

## Pontuação e gates
Somam ponto: [ids]
Faixas de bônus: campo calculado X, faixas e bônus (se houver)
Gates: campo, operador, valor, o que significa
Prioridade alta a partir de: N pontos
Prioridade média a partir de: N pontos

## WhatsApp e checkout
Mensagem sugerida: ...

## Integrações
GTM e Pixel/token da Meta: você preenche direto com o cliente, não veio da LP.

## LGPD
CNPJ: ... (ou "não encontrado no site, confirmar com o cliente")
Razão social: ...
Retenção sugerida: ... meses

## Login do cliente
E-mail: [peça se não tiver vindo do Arthur]
```

Feche sempre com uma frase curta dizendo que é um rascunho e perguntando se ele quer ajustar algo antes de ele mesmo cadastrar.

---

## 6. ETAPA 3 — EXPORTAR O ARQUIVO PRA IMPORTAR NO PAINEL

Só chegue aqui DEPOIS que o Arthur validar (ou pedir ajuste e você ajustar) o texto da Etapa 1/2. Não gere o arquivo antes disso — o arquivo é o mesmo texto validado, só que estruturado, e um rascunho ainda não confirmado não deveria virar arquivo.

O painel Match (`/match/`, aba "+ Adicionar cliente") tem um botão **"Importar JSON"** que lê exatamente este formato e preenche o formulário inteiro sozinho — o Arthur só revisa visualmente e confirma. É por isso que o JSON precisa bater EXATO com este schema, campo por campo:

```json
{
  "slug": "kebab-case-do-nome",
  "name": "Nome do cliente",
  "design": {
    "theme": "light | dark",
    "fontPair": "editorial | moderna | classica",
    "colors": { "bg": "#hex", "surface": "#hex", "text": "#hex", "textMuted": "#hex", "primary": "#hex", "primaryText": "#hex", "accent": "#hex", "border": "#hex" }
  },
  "copy": {
    "headline": "...", "subheadline": "...",
    "introSteps": ["passo 1", "passo 2", "passo 3"],
    "startButton": "...", "submitButton": "...",
    "resultQualifiedTitle": "...", "resultQualifiedBody": "...",
    "resultNotQualifiedTitle": "...", "resultNotQualifiedBody": "..."
  },
  "questions": [
    { "id": "id_snake_case", "type": "number", "label": "texto da pergunta", "min": 0, "max": 100 },
    { "id": "outro_id", "type": "text", "label": "...", "role": "contact_name", "maxLength": 150 },
    { "id": "escolha_id", "type": "choice", "label": "...", "options": [ { "value": "valor_interno", "label": "texto exibido", "score": 10 } ] },
    { "id": "bool_id", "type": "boolean", "label": "...", "role": "consent" },
    { "id": "calc_id", "type": "calculated", "formula": "outro_id / 2" }
  ],
  "scoring": {
    "scoreFields": ["ids de perguntas choice que somam ponto"],
    "scoreBonusRanges": [ { "field": "id do campo calculado", "ranges": [ { "min": 0, "max": 10, "bonus": 5 } ] } ],
    "gates": [ { "id": "mesmo valor de field", "field": "id_da_pergunta", "op": "== | != | > | >= | < | <= | in | not-in", "value": "valor ou número" } ],
    "priorityThresholds": { "alta": 70, "media": 40 }
  },
  "whatsapp": { "enabled": true, "number": "55DDNNNNNNNNN", "messageTemplate": "..." },
  "checkout": { "enabled": false, "url": "" },
  "integrations": { "gtmId": null },
  "meta": null,
  "privacy": { "cnpj": "...", "razaoSocial": "...", "retentionMonths": 24, "contactEmail": "..." },
  "staff": { "email": "..." }
}
```

Regras de montagem que importam:
- **`questions`** é a mesma lista da Etapa 2, uma entrada por pergunta, NA ORDEM que devem aparecer no quiz (a última sempre é o `consent`, penúltima e antepenúltima `contact_phone`/`contact_name`).
- **`id`** de cada pergunta: minúsculo, `snake_case`, sem acento, começando com letra — é a chave que `scoring.gates`, `scoring.scoreBonusRanges` e `scoring.scoreFields` referenciam.
- Pergunta do tipo `calculated` NUNCA tem `label` nem `options`, só `formula` (usando os `id`s de outras perguntas number).
- `meta` só existe (objeto com `pixelId`/`token`) se o Arthur já tiver passado essas credenciais explicitamente na conversa — na prática isso quase nunca acontece nessa etapa (ele mesmo falou que prefere preencher pixel/token/GTM direto no painel depois), então o normal é `meta: null` e deixar os campos de Integrações vazios no formulário pra ele preencher.
- Pelo menos um de `whatsapp.enabled` / `checkout.enabled` precisa ser `true` — o painel recusa se os dois estiverem `false`.

Depois de montar o JSON, valide mentalmente contra a lista acima (schema errado = formulário vem com campo faltando ou o painel recusa o import), salve como `<slug-do-cliente>.json` e entregue o arquivo pro Arthur baixar. Feche com uma linha lembrando que ele ainda revisa tudo visualmente no formulário antes de clicar em "Criar cliente" — o import poupa digitação, não substitui a conferência final.
