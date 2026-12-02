---
name: subindo-campanha-meta-app
description: Use when o Arthur pedir para criar, montar, subir, publicar ou analisar campanha, conjunto ou anúncio na Meta (Facebook/Instagram) pelo app HUB MATCH PERFORMANCE, pelo token META_ACCESS_TOKEN ou pelo usuário do sistema Match Hub Sync, ou quando aparecer erro de permissão (#100, #200, "Permissão para Páginas insuficiente"), conta que não aparece ou "tudo certo mas não sobe".
---

# Subindo campanha na Meta pelo app da Match

## Visão geral

O app **HUB MATCH PERFORMANCE** (ID `<ID>`, publicado) fala com a API de Marketing da Meta por um token de **usuário do sistema** ("Match Hub Sync", Administrador, sem validade) no BM **Match inteligencia** (`<ID>`). O token fica no Secret Manager (`META_ACCESS_TOKEN`, projeto `SEU-PROJETO-GCP`).

**Duas travas valem juntas, e a falta de qualquer uma barra a criação:**
2. **Ativo atribuído ao usuário do sistema**: a conta de anúncios e a página precisam estar atribuídas ao Match Hub Sync no BM. Permissão sem ativo atribuído não cria nada.

Todo comando abaixo usa o ajudante `scripts/meta.js`, que lê o token do Secret Manager e nunca o imprime. O estado do shell não persiste entre chamadas: **comece cada comando Bash com esta linha** (funciona em bash e zsh):

```bash
m() { node "$HOME/.claude/skills/subindo-campanha-meta-app/scripts/meta.js" "$@"; }
```

Requisito: `gcloud` logado na conta do Arthur (o script lê o segredo com `gcloud secrets versions access`). Sem isso, peça a ele para rodar `gcloud auth login`.

## A primeira gravação pelo app ainda não foi feita

Tudo aqui foi validado em **simulação**. A primeira vez que algo for gravado com `--apply` é o primeiro teste real: grave **só campanha, conjunto, criativo e anúncio em `PAUSED`**, leia de volta cada ID, mostre ao Arthur e deixe ele conferir no Gerenciador (mensagem do WhatsApp, perfil do Instagram, prévia do anúncio) antes de qualquer ativação. Se algo se comportar diferente do que esta skill diz, **pare, conte ao Arthur e corrija a skill** com o que aprendeu.

## Regras do Arthur (valem sempre)

- **Simular antes de gravar.** `post` sem `--apply` só valida (a Meta responde `success` e não cria nada). Com `--apply` grava.
- **Tudo nasce `PAUSED`.** Nunca crie com `ACTIVE`.
- **Ativar (publicar) só com ordem explícita do Arthur**, dada depois de ele ver o que foi montado. Publicar põe no ar e gasta na hora.
- **Apagar ou arquivar dado só com OK dele.** Para desfazer algo, volte para `PAUSED`.
- **Nunca imprima, cole ou salve o token.** Não rode `curl` com ele na mão. Use só o script.
- Mensagem a cliente continua sendo de uma pessoa. O app nunca fala com o cliente.
- Os IDs criados vão na resposta ao Arthur e, com a skill `match-drive`, no Doc "Registro de IDs" da pasta do cliente (ver `curado/DRIVE.md` no match-cerebro).
- Textos de anúncio: sem travessão, sem "real/de verdade" como reforço, sem "não só X, mas Y".

## Passo 0: pré-checagem (sempre, antes de montar qualquer coisa)

```bash
m whoami
```

`whoami` lista **só o que está atribuído** ao Match Hub Sync. Conta ou página que o BM enxerga mas não está atribuída não aparece. **Atalho que confere o essencial de uma vez** (imprime `OK` ou `FALTA` por item e sai com erro se algo faltar):

```bash
m check act_<ID_DA_CONTA> <ID_DA_PAGINA>
```

Ele cobre token, as 6 permissões, conta atribuída e ativa, pagamento, página atribuída com `ADVERTISE` e Instagram ligado. Qualquer `FALTA` para o Passo 0: resolva ou avise o Arthur. Sem o ID da página, rode só com a conta e descubra a página como descrito mais abaixo. A tabela a seguir explica cada item.

Confira na saída do `whoami`, **uma por uma**:

| Pergunta | Onde olhar | Se falhar |
|---|---|---|
| Tem `ads_management`, `ads_read`, `business_management`, `pages_manage_ads`, `pages_read_engagement`, `pages_show_list`? | `permissoes` | Sem isso não cria. Ampliar o token |
| A conta de anúncios do cliente está em `contas_atribuidas`? | `contas_atribuidas` | BM da Match: Configurações > Usuários do sistema > Match Hub Sync > Atribuir ativos > Contas de anúncios. Controle total |
| A **página** do cliente está em `paginas_atribuidas`, com tarefa `ADVERTISE`? | `paginas_atribuidas` | Mesma tela, aba Páginas. Se a página é de outro BM, o cliente compartilha com o BM `<ID>` antes. **Sem isso o criativo e o conjunto falham** |
| A conta está ativa e tem pagamento? | `get "act_ID?fields=account_status,disable_reason,currency,funding_source_details{display_string,type}"` | `account_status` 1 = ativa. 2 = desativada, 3 = pendente de pagamento. Sem `funding_source_details`, ou com saldo R$ 0,00 em conta pré-paga, **dá para criar, mas a campanha não roda**: não bloqueia a montagem, mas avise o Arthur antes de pedir a ativação |

Depois colete os IDs do cliente (todos por `get`, sem gravar):

```bash
m get "<PAGE_ID>?fields=name,instagram_business_account,leadgen_tos_accepted"   # Instagram ligado à página; ToS de formulário
m get "act_<ID>/adspixels?fields=name,id"                                       # pixel
m get "act_<ID>/customaudiences?fields=name&limit=100" --all                    # públicos salvos
m get "act_<ID>/campaigns?fields=name,objective,effective_status&limit=100" --all   # o que já existe (molde e duplicidade)
```

**Se a conta já tem campanhas ou conjuntos de rascunho** (nomes como "[RASCUNHO CLAUDE]", feitos em outra sessão): não reaproveite, não edite e não apague. Liste para o Arthur e pergunte se reaproveita ou se cria do zero.

Para copiar o formato de algo que já funciona na conta, leia um conjunto existente: `get "act_<ID>/adsets?fields=name,destination_type,optimization_goal,promoted_object,targeting&limit=2"`.

**Se a página do cliente não está atribuída, pare aqui** e diga ao Arthur o que falta. Foi exatamente o erro que apareceu em uma conta de cliente: `Permissão para Páginas insuficiente para veicular anúncios`.

Para dizer ao Arthur **qual** página atribuir, descubra o ID sem precisar ler a página: `get "act_<ID>/adsets?fields=promoted_object&limit=5"` e use o `page_id` de `promoted_object`; ou `get "act_<ID>/promote_pages?fields=name,id"`. Se a conta não tem nenhum conjunto nem página promovida, peça o nome ou o link da página ao Arthur.

**`get <PAGE_ID>` com erro `(#10) ... requires the 'pages_read_engagement' permission` quer dizer página não atribuída**, não falta de escopo: o token já tem `pages_read_engagement`. A mensagem engana.

## Passo 1: campanha

```bash
m post "act_<ID>/campaigns" '{"name":"[Cliente][Objetivo] nome","objective":"OUTCOME_TRAFFIC","status":"PAUSED","special_ad_categories":[],"is_adset_budget_sharing_enabled":false}'
```

- **Nome:** leia os nomes das campanhas da conta (`get "act_<ID>/campaigns?fields=name"`) e siga o padrão que o cliente já usa. Se não há padrão, use `[Cliente][Objetivo] descrição` e diga ao Arthur o que escolheu.
- **Objetivos aceitos (testados em simulação):** `OUTCOME_TRAFFIC`, `OUTCOME_ENGAGEMENT` (conversa no WhatsApp/Direct), `OUTCOME_LEADS`, `OUTCOME_SALES`, `OUTCOME_AWARENESS`, `OUTCOME_APP_PROMOTION`.
- `special_ad_categories` é obrigatório. `[]` quando não se aplica. Imóvel, financiamento/crédito, emprego e política exigem a categoria certa (`HOUSING`, `CREDIT`, `EMPLOYMENT`, `ISSUES_ELECTIONS_POLITICS`) e limitam a segmentação. Clientes imobiliários e financeiros entram nesse cuidado: simule com a categoria e leia o erro.
- **Orçamento:** sem orçamento na campanha, `is_adset_budget_sharing_enabled` é obrigatório (`false` ou `true`). O erro sem ele é: "É necessário especificar True ou False no campo is_adset_budget_sharing_enabled". Orçamento na campanha (CBO): acrescente `"daily_budget":5000,"bid_strategy":"LOWEST_COST_WITHOUT_CAP"` e tire o orçamento dos conjuntos.
- Valores em **centavos** da moeda da conta (BRL): `2000` = R$ 20,00. O mínimo diário hoje é `549` (R$ 5,49).

Com a simulação `ok`, rode de novo com `--apply`. A resposta traz `{"id":"..."}`: guarde o `id` da campanha.

## Passo 2: conjunto de anúncios

**Tráfego para o site** (formato testado em simulação):

```bash
m post "act_<ID>/adsets" '{"name":"nome","campaign_id":"<CAMPANHA>","status":"PAUSED","daily_budget":2000,"billing_event":"IMPRESSIONS","optimization_goal":"LANDING_PAGE_VIEWS","bid_strategy":"LOWEST_COST_WITHOUT_CAP","destination_type":"WEBSITE","targeting":{"geo_locations":{"countries":["BR"]},"age_min":23,"age_max":50,"targeting_automation":{"advantage_audience":0}},"start_time":"2026-11-10T00:00:00-0300"}'
```

**Conversa no WhatsApp** (formato copiado de conjuntos existentes de uma conta de cliente; a simulação falhou lá só porque a página não estava atribuída, então valide na conta do cliente antes de confiar):

```bash
m post "act_<ID>/adsets" '{"name":"nome","campaign_id":"<CAMPANHA_OUTCOME_ENGAGEMENT>","status":"PAUSED","daily_budget":3000,"billing_event":"IMPRESSIONS","optimization_goal":"CONVERSATIONS","bid_strategy":"LOWEST_COST_WITHOUT_CAP","destination_type":"WHATSAPP","promoted_object":{"page_id":"<PAGE_ID>"},"targeting":{"geo_locations":{"custom_locations":[{"latitude":-16.68,"longitude":-49.25,"radius":5,"distance_unit":"kilometer"}]},"age_min":25,"age_max":55,"targeting_automation":{"advantage_audience":0}}}'
```
Para otimizar por evento (lead qualificado), acrescente em `promoted_object`: `"pixel_id":"<PIXEL>","custom_event_type":"LEAD"`. A campanha precisa ser `OUTCOME_ENGAGEMENT` (ou `OUTCOME_LEADS` quando o conjunto otimiza por evento do pixel). O número de WhatsApp precisa estar ligado à página.

**Geografia por raio** (padrão da Match, em vez de bairro por nome):

```json
"geo_locations":{"custom_locations":[{"latitude":-16.68,"longitude":-49.25,"radius":5,"distance_unit":"kilometer"}]}
```
Vários pontos entram como vários itens em `custom_locations`.

**Posicionamentos:** sem nada, a Meta escolhe (Advantage+). Para fixar: `"publisher_platforms":["instagram"],"instagram_positions":["stream","story","reels"]` dentro de `targeting`.

**Data e horário:** quando o Arthur dá só o dia ("começa dia 10/11"), use `00:00:00-0300` daquele dia e diga isso no resumo. Se ele não pediu data de fim, o conjunto fica **sem `end_time` e roda até alguém pausar**: avise. O `start_time` segura o início, então não é preciso ativar de véspera.

**Simular conjunto e anúncio sem ter criado a campanha:** use IDs que já existem na conta (campanha de objetivo compatível, conjunto e criativo existentes, lidos com `get`). A simulação não cria nada e passou até com anúncio de referência em `WITH_ISSUES`. Na gravação real, use os IDs que o passo anterior devolveu.

Regras que a Meta cobra (todas viraram erro nos testes):
- `daily_budget` precisa ser maior que zero se a campanha não tem orçamento.
- `bid_strategy` é obrigatório no conjunto. Sem ele a Meta cobra `bid_amount` ou ROAS. Use `LOWEST_COST_WITHOUT_CAP` (menor custo, sem teto).
- `status` fica `PAUSED`. `start_time` é opcional (sem ele começa quando ativar); com ele, use fuso `-0300`.
- `targeting` precisa de pelo menos uma localização (`geo_locations`) ou um público personalizado.
- `targeting_automation.advantage_audience` é obrigatório (`0` desliga o público Advantage, `1` liga).

## Passo 3: criativo

Imagem única, para o site (testado em simulação):

```bash
m post "act_<ID>/adcreatives" '{"name":"nome","object_story_spec":{"page_id":"<PAGE_ID>","instagram_user_id":"<IG_ID>","link_data":{"link":"https://site.com.br","message":"Texto do anúncio","name":"Título","picture":"<URL_PUBLICA_DA_IMAGEM>","call_to_action":{"type":"SHOP_NOW","value":{"link":"https://site.com.br"}}}}}'
```

Botão de WhatsApp (testado em simulação com uma página de teste):

```json
"call_to_action":{"type":"WHATSAPP_MESSAGE","value":{"app_destination":"WHATSAPP"}}
```
com `"link":"https://api.whatsapp.com/send"`. **A mensagem pré-preenchida do WhatsApp não foi validada por este caminho**: confira e ajuste no Gerenciador, anúncio por anúncio, antes de ativar.

Mapeamento dos textos: `message` é o texto principal do anúncio (acima da imagem), `name` é o título (abaixo da imagem), `description` é a linha de apoio opcional.

Imagem:
- **A simulação não confere o conteúdo da imagem** (proporção, texto sobre a arte, transparência). Passou até com PNG transparente fora de 1:1 e 4:5. Confira você mesmo antes de gravar: baixe, veja o tamanho e a proporção, e avise o Arthur se a arte não parece ser do cliente.
- `picture` precisa ser URL **pública que a Meta consiga baixar**. O link de download do Drive (`drive.google.com/uc?export=download`) é recusado. O link `https://lh3.googleusercontent.com/d/<ID_DO_ARQUIVO>=s0` funciona e entrega em tamanho original.
- Formato: 4:5 ou 1:1 para feed, 9:16 para story e reels. Imagem única 4:5 foi a que o editor do Gerenciador exibiu sem problema. O formato "feed mais story" na mesma peça não aparece no editor e exige `link_url`.
- `instagram_user_id` é o ID da conta do Instagram ligada à página (`get "<PAGE_ID>?fields=instagram_business_account"`). Sem ele a simulação passa, mas o perfil do Instagram não fica definido no anúncio: confira no Gerenciador (o editor já mostrou "Perfil do Instagram" vazio).

Não testado nesta skill: subir vídeo novo (`advideos`; reaproveitar vídeo existente foi testado em simulação), carrossel (`child_attachments`), upload de imagem por `adimages`, catálogo dinâmico. Se for preciso, simule primeiro e documente o que aprendeu aqui.

## Passo 4: anúncio

```bash
m post "act_<ID>/ads" '{"name":"nome","adset_id":"<CONJUNTO>","creative":{"creative_id":"<CRIATIVO>"},"status":"PAUSED"}'
```

Um conjunto pode ter vários anúncios, e um criativo pode servir a vários anúncios.

## Passo 5: conferir antes de qualquer ativação

1. Leia de volta tudo o que foi criado: `get "<ID_DA_CAMPANHA>?fields=name,status,objective"`, idem conjunto e anúncio.
2. Confira que **nada ficou ativo por engano**: `get "act_<ID>/campaigns?fields=name,effective_status&effective_status=%5B%22ACTIVE%22%5D"` e compare com o que já rodava.
3. Apresente ao Arthur: nomes, orçamento por dia e total, geografia, público, criativos, datas, e a lista do que falta ajustar no Gerenciador (mensagem do WhatsApp, perfil do Instagram, número de WhatsApp habilitado).
4. Entregue os IDs criados na resposta ao Arthur. Para guardá-los no Doc "Registro de IDs" da pasta do cliente no Drive, use a skill `match-drive`; sem acesso ao Drive, deixe os IDs na resposta.

## Passo 6: ativar (somente com ordem explícita do Arthur)

De baixo para cima, para nada gastar antes de estar completo: anúncio, conjunto, campanha.

```bash
m post "<ID_DO_ANUNCIO>" '{"status":"ACTIVE"}' --apply
m post "<ID_DO_CONJUNTO>" '{"status":"ACTIVE"}' --apply
m post "<ID_DA_CAMPANHA>" '{"status":"ACTIVE"}' --apply
```

Depois leia o `effective_status`. `ACTIVE` é no ar. `PENDING_REVIEW` é em análise da Meta (normal por algumas horas). `DISAPPROVED` traz o motivo em `ad_review_feedback`.
Desfazer: o mesmo comando com `"status":"PAUSED"`.

## Análise (só leitura)

```bash
m get "act_<ID>/insights?date_preset=last_7d&fields=spend,impressions,clicks,cpc,ctr,actions,cost_per_action_type"
m get "act_<ID>/insights?date_preset=last_30d&level=campaign&fields=campaign_name,spend,actions"
m get "<CAMPAIGN_ID>/insights?breakdowns=age,gender&fields=spend,actions"
```
`date_preset` aceita `today`, `yesterday`, `last_7d`, `last_30d`, `this_month`, `last_month`. Gasto vem em unidade da moeda (reais), diferente do orçamento, que é em centavos.

## Erros que já apareceram

| Erro | Causa | Saída |
|---|---|---|
| `Permissão para Páginas insuficiente para veicular anúncios` | Página não atribuída ao Match Hub Sync | Atribuir a página no BM (Passo 0) |
| `Permissão para Páginas ausente ... função de Anunciante` (criativo) | Idem | Idem |
| `É necessário especificar True ou False no campo is_adset_budget_sharing_enabled` | Campanha sem orçamento e sem o campo | Acrescentar `"is_adset_budget_sharing_enabled":false` |
| `Seu orçamento diário precisa ser maior do que US$ 0` | Conjunto sem `daily_budget` e campanha sem orçamento | Informar `daily_budget` em centavos |
| `Param adset_id must be a number` | ID vazio ou com espaço (variável de shell mal separada) | Conferir o ID antes |
| `(#10) ... requires the 'pages_read_engagement' permission` ao ler a página | Página não atribuída (o escopo existe) | Atribuir a página |
| Conta some do `whoami` | Não atribuída ao usuário do sistema | Atribuir no BM |
| Conta com `account_status` 2 ou 3 | Desativada ou pagamento pendente | Só o Arthur resolve no Gerenciador |
| "Ads MCP is gradually being rolled out" | Vale só para o **conector da Meta no Claude**, não para este app | Usar este caminho (app) |

## Erros comuns de quem executa

- **Pular a pré-checagem** e descobrir a trava da página só no criativo. Rode o Passo 0.
- **Usar `--apply` na primeira tentativa.** Simule sempre.
- **Criar `ACTIVE`.** Nunca.
- **Confiar que "o app tem permissão".** Sem ativo atribuído, não tem.
- **Valores em reais no orçamento.** O orçamento é em centavos.

## Limites desta skill

Testado em simulação em 03/11/2026, em uma conta de teste: campanha (todos os objetivos), conjunto de tráfego, criativo de imagem com botão de loja e com botão de WhatsApp, anúncio. **Não gravou nada.** Não testado: gravação real (`--apply`), conjunto de WhatsApp com página atribuída, subir vídeo novo, carrossel, vendas com catálogo, Conversions API.
