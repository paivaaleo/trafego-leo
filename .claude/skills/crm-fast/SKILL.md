---
name: crm-fast
description: Constrói um CRM visual completo (kanban, scoring, Conversions API, relatório) para clientes da Match Inteligência que rodam campanhas de formulário instantâneo no Meta (Instant Forms / Lead Ads). Acione SEMPRE que o Arthur mencionar "CRM FAST" (nome comercial do produto), pedir um CRM, painel de leads, kanban de leads, organizar os leads de um cliente, conectar leads do Meta a um app, gerar relatório de leads com score, mandar eventos de volta pro pixel ou Conversions API, ou quando mencionar leads chegando numa planilha do Google Sheets que precisam virar ferramenta de trabalho pros vendedores. Também acione quando ele mandar uma planilha de leads do Meta (colunas full_name, phone_number, created_time) e pedir pra montar o sistema, fazer o app de leads ou replicar o CRM em outro cliente. Cobre o fluxo inteiro — estudar a planilha, montar o Apps Script, gerar o app HTML no design da Match, calibrar o scoring pelas respostas reais e o deploy no Vercel com token protegido.
---

# CRM de Formulários Instantâneos — Match Inteligência

Monta um CRM visual pra qualquer cliente que capta leads via formulário instantâneo do Meta. O lead cai numa planilha do Google Sheets (uma aba por campanha/empreendimento/produto), e este skill transforma isso num app de trabalho: kanban, score automático, relatório e devolução de eventos pro Meta.

Nasceu de um primeiro projeto real. O design, a arquitetura e as armadilhas abaixo saíram desse primeiro projeto — siga-os para não repetir os mesmos erros.

## Como conduzir (o Arthur quer pouco atrito)

O Arthur pediu que o skill peça só o essencial e faça o resto sozinho. O roteiro:

1. **Pergunte só duas coisas de largada:** qual é o cliente e o link da planilha de leads (Google Sheets). Nada além disso por enquanto.
2. **Estude a planilha você mesmo** (via `web_fetch` no endpoint gviz ou lendo pelo Apps Script depois de publicado). Descubra: nomes exatos das abas, colunas de contato (`full_name`, `phone_number`, `email`, `created_time`), e — o mais importante — as **perguntas do formulário** e os **valores de resposta reais**, que alimentam o score.
3. **Entregue o resto:** Apps Script pronto pra colar, app HTML pronto pra abrir, e o passo a passo de deploy. Só volte a perguntar se algo for genuinamente ambíguo (ex.: qual coluna representa "renda" quando há várias candidatas).

Entregue no chat por padrão (preferência do Arthur). Só gere doc/arquivo quando ele pedir, mas o app e o Apps Script SÃO arquivos por natureza — entregue-os como arquivos e apresente com `present_files`.

## Arquitetura (decidida e testada)

```
Meta Lead Ads  →  Google Sheets (1 aba por campanha)  →  Apps Script (lê+grava)  →  App HTML (kanban)  →  Conversions API (via função de servidor no Vercel)
```

- **Planilha:** uma aba por empreendimento/produto/campanha. O Meta escreve ali via integração nativa (CRM integration do Gerenciador de Anúncios). Nunca adicione colunas nas abas do Meta — ele realinha tudo e quebra.
- **Apps Script:** é a ponte. Lê as abas e grava o status do kanban numa aba separada `CRM_STATUS`. Roda dentro da conta Google, então **não sofre CORS** (ver armadilha #1).
- **App HTML:** um único arquivo, React via CDN, abre com duplo clique OU publica no Vercel. Design system da Match (ver `references/design-system.md`).
- **Conversions API:** devolve eventos pro Meta a cada mudança de etapa. Em produção, o token vive numa função de servidor no Vercel (`/api/capi.js`), nunca no navegador.

## Passo a passo de execução

### 1. Capte cliente + planilha
Pergunte o nome do cliente e o link do Sheets. Extraia o `SHEET_ID` da URL (o trecho entre `/d/` e `/edit`).

### 2. Estude a planilha
Antes de qualquer código, descubra os nomes reais das abas e as respostas reais. Pelo endpoint gviz (funciona via `web_fetch`/`curl`, fora do navegador não há CORS):

```
https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:json&headers=1&sheet={NOME_DA_ABA}
```

⚠️ **Sempre inclua `headers=1`** senão as colunas voltam como "A","B","C" em vez de `full_name` etc. (armadilha #2). Se não souber os nomes das abas ainda, peça ao Arthur um print da barra de abas, ou liste via Apps Script depois de publicado (o `doGet` sem parâmetro `abas` devolve todas).

Anote: nomes EXATOS das abas (maiúsculas, acentos, espaços contam), e para cada pergunta de qualificação, os valores de resposta literais — porque o Meta grava com **underscore no lugar de espaço** (`"em_até_3_meses."`), e o score tem que casar com isso (armadilha #3).

### 3. Monte o Apps Script
Copie `assets/apps-script.gs`. O conteúdo é fixo — não precisa personalizar por cliente (ele lê todas as abas que o app pedir). Entregue o código **direto no chat** (o Arthur não abre arquivos `.gs` no PC — armadilha #6). Guie o deploy:

1. Planilha → Extensões → Apps Script
2. Apaga tudo em `Código.gs`, cola o código, salva (disquete)
3. Implantar → Nova implantação → engrenagem → **App da Web**
4. Executar como: **Eu** · Quem pode acessar: **Qualquer pessoa** (não "Somente eu" — o app não conseguiria chamar — armadilha #4)
5. Implantar → Autorizar (Avançado → Acessar projeto, é normal, é a conta dele mesmo)
6. Copia a URL `/exec` e manda pro Arthur

Se for atualizar o Apps Script depois (v2, etc.): **Implantar → Gerenciar implantações → lápis → Nova versão → Implantar**. Isso mantém a MESMA URL. Criar implantação nova gera URL nova e quebra o app.

### 4. Gere o app HTML
Parta de `assets/app-template.html`. Personalize no topo do `<script>`:
- `APPS_SCRIPT_URL` — a URL `/exec` do passo 3
- `PIXEL_ID` — o pixel do cliente (peça ao Arthur; qualquer pixel da conta de anúncios serve)
- `ABAS_PADRAO` — os nomes EXATOS das abas do passo 2
- `USUARIOS` — 3 papéis: `adm`, `marketing`, `corretor` (ou o que o cliente pedir). Use senha forte e única por usuário
- A função `calcularScore` — calibre os regex pelas respostas reais do passo 2. Ver `references/scoring.md`

O template já traz: normalização de underscore, leitura via Apps Script (sem CORS), persistência, kanban drag-and-drop, painel do lead, relatório, exportação CSV/PDF, e a chamada à `/api/capi`.

**Sempre valide antes de entregar** (armadilha #5 — nunca entregue sem testar):
```bash
node -e "const babel=require('@babel/core'),fs=require('fs');const h=fs.readFileSync('app.html','utf8');const m=h.match(/<script type=\"text\/babel\"[^>]*>([\s\S]*?)<\/script>/);babel.transformSync(m[1],{presets:[['@babel/preset-react']],filename:'a.jsx'});console.log('ok')"
```
Se tiver Playwright, teste login + carga dos leads + score + mover card + persistência (ver `references/testing.md`).

Entregue **duas versões**: a que abre com duplo clique (React via CDN, `<!DOCTYPE html>` completo) e a pasta pro Vercel (`index.html` + `api/capi.js`). O Arthur não roda `.jsx` nem sabe usar VS Code — sempre entregue HTML standalone (armadilha #7).

### 5. Deploy no Vercel (passo a passo pro Arthur)
Ver `references/deploy-vercel.md` — passo a passo completo com a parte da variável de ambiente do token (que só o Arthur faz, é a conta dele).

## Armadilhas (todas aconteceram no primeiro projeto — evite)

1. **CORS no gviz.** Ler o Sheets direto do navegador com `fetch()` no endpoint gviz é **bloqueado por CORS** — o navegador barra antes de ler. Solução: leitura via Apps Script publicado (roda no servidor Google, sem CORS). O `fetch` do gviz até funciona via `curl`/`web_fetch` (sem navegador), mas NÃO no app. Não perca tempo com JSONP/script-tag: vá direto de Apps Script.
2. **`headers=1` no gviz.** Sem esse parâmetro, os nomes das colunas voltam vazios ("A","B","C"). Sempre inclua ao estudar a planilha.
3. **Underscore nas respostas.** O Meta grava respostas com `_` no lugar de espaço e ponto final (`"sim,_já_sei_o_saldo."`). O `calcularScore` DEVE normalizar (`.replace(/_/g," ")`) antes de comparar, senão todo mundo cai como "Frio". Sintoma: "Quentes: 0" com dezenas de leads.
4. **"Somente eu" no deploy do Apps Script.** Tem que ser "Qualquer pessoa", senão o app recebe 403/redirect de login.
5. **Nunca entregar sem testar.** No primeiro projeto entregamos 3 vezes um app quebrado. Sempre valide a sintaxe e, se possível, rode headless antes de mandar.
6. **Arquivos `.gs` e `.jsx` não abrem no PC do Arthur.** Código de Apps Script vai colado no chat. App vai como `.html` standalone.
7. **`.jsx` puro dá tela branca.** Arquivo React sem bundler não roda. Sempre gere HTML com React via CDN (`unpkg.com/react`, `react-dom`, `@babel/standalone`).
8. **Ler o lead depois do `setState`.** No React, o updater do `setState` roda depois — não dá pra decidir dentro dele o que gravar. Leia `leads.find(...)` ANTES de chamar `setLeads`.
9. **Alerta de SLA pintando tudo.** O aviso "aguardando há X" (vermelho após 5 min) tem que ter teto (só até 24h), senão lead de 12 dias fica vermelho e o alerta perde sentido.

## O que sempre confirmar com o Arthur (não invente)
- **Valores comerciais** (parcela, entrada, ticket pro evento Purchase): peça. Se ele mandar simular, deixe claro que é fictício e ponha asterisco.
- **Pixel ID e token da Conversions API:** peça. Não reaproveite de outro cliente.
- **Nomes/papéis de usuário:** confirme se os 3 padrão (adm/marketing/corretor) servem.

## Referências (leia conforme a fase)
- `references/scoring.md` — como calibrar o score pelas respostas reais
- `references/deploy-vercel.md` — passo a passo do deploy + variável de ambiente do token
- `references/testing.md` — como validar o app antes de entregar
- `references/design-system.md` — cores, logo e componentes da Match
- `assets/apps-script.gs` — Apps Script pronto (lê + grava status)
- `assets/app-template.html` — app HTML base pra personalizar
- `assets/api/capi.js` — função de servidor do Vercel (token protegido)

## Segurança / LGPD (sempre lembrar o Arthur)
- Lida com nome, telefone, e-mail reais → LGPD se aplica.
- Senha no HTML **não protege** de verdade (qualquer um lê o código-fonte). Em produção, usar Deployment Protection do Vercel ou login server-side.
- Token do Meta **nunca** no navegador em produção → variável de ambiente no Vercel + função `/api/capi`.
- Se o Arthur colar um token no chat, lembre-o de gerar um novo e aposentar o exposto quando terminar.
