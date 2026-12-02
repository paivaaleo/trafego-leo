---
name: subindo-campanhas-na-meta
description: Use when o Arthur pedir para subir criativos ou campanhas na Meta (Facebook/Instagram) a partir de artes mandadas por um cliente no grupo de WhatsApp, ou disser algo como "a cliente pediu para subirmos criativos", "pega as artes no grupo e sobe", "Subindo campanhas na meta". Também quando o pedido envolver baixar anexos do grupo pelo Pituco, analisar artes e copy, olhar concorrentes na Biblioteca de Anúncios, ajustar à verba da conta e avisar pelo Pituco com prints.
---

# Subindo campanhas na meta

Passo a passo do Arthur para transformar artes que o cliente mandou no grupo em anúncios no ar, sem gastar errado e sem expor a Match. Cada etapa tem um resultado que precisa existir antes da próxima.

## Antes de tudo
- Leia `~/.claude/skills/subindo-campanha-meta-app/atualizacoes-plataformas.md`. Só use o que a Meta oferece hoje.
- Leia a ficha do cliente na memória. O índice `MEMORY.md` da pasta de memória do projeto aponta para o arquivo `cliente-<nome>.md`. A ficha traz IDs da conta, página, Instagram certo e regras de texto.
- Mensagem ao cliente ou ao grupo só com OK do Arthur. O Pituco nunca fala em grupo de cliente.
- **Quando pode publicar:** depois que o Arthur aprovar o design curto da etapa 2 ("aprovado", "pode subir"). Antes disso, nada é criado. Verba nova precisa de um OK à parte.
- **Registro:** crie `ledger.md` na pasta do pedido. Uma linha por etapa concluída e uma linha `Ruling:` para cada decisão que você tomou sozinho.

## As 7 etapas

### 1. Achar e baixar as artes (Pituco)
- `bash ~/.claude/bin/pituco grupo "<cliente>" 80`: ache quem pediu, o que pediu e quando.
- O comando mostra anexo só como `[image]`/`[document]`, mas o registro guarda o link. Baixe assim:
  - `bash ~/.claude/skills/subindo-campanhas-na-meta/scripts/anexos.sh listar "<cliente>" <AAAA-MM-DD>`
  - `bash ~/.claude/skills/subindo-campanhas-na-meta/scripts/anexos.sh baixar "<cliente>" <pasta nova> <AAAA-MM-DD>`
- Use uma pasta nova por pedido. Zip: `unzip`. Gere uma prévia em JPEG (`sips -Z 900`) para olhar.
- **Resultado:** arquivos na pasta e lista de peças com tamanho e proporção.

### 2. Analisar artes e copy (superpowers:brainstorming)
- Olhe cada peça e anote:
  - oferta e preço;
  - botão;
  - formato (1:1, 4:5, 9:16);
  - promessas, urgência e erros.
- Ache a regra da promoção (site ou regulamento linkado na arte) e compare. Arte que promete mais que a regra (prazo inexistente, desconto imediato) fica de fora ou volta para o cliente.
- Veja se essas peças já subiram (anúncios criados nos últimos dias) e como está a campanha atual desse tema (resultado, frequência, número de anúncios).
- **Resultado:** caminhos propostos ao Arthur, um escolhido e um design curto em `docs/superpowers/specs/`.

### 3. Concorrentes (Biblioteca de Anúncios pelo MCP)
- `ads_library_search` com o tema + segmento, país BR, ativos, limite 50.
- Anote os padrões de oferta, botão e título. Use só como referência: não muda a arte do cliente sem o Arthur.
- **Resultado:** 3 a 5 padrões e como a oferta do cliente se compara.

### 4. Objetivo e plano (superpowers:writing-plans)
- O objetivo segue o botão da arte. WhatsApp ("Fale conosco") leva a Engajamento com conversas no WhatsApp. Formulário leva a Cadastros. Site leva a Tráfego ou Vendas.
- Arte sem botão ou com botões misturados: use o destino da campanha atual do mesmo tema e registre como `Ruling:`.
- Formatos misturados: suba cada peça no formato em que veio (1:1 e 4:5 no feed, 9:16 em stories e reels). Não estique nem corte arte.
- O público segue quem pode agir. Exemplo: "indique e ganhe" só vale para clientes atuais.
- O plano fica em `docs/superpowers/plans/`, com:
  - IDs;
  - textos;
  - regras de subida;
  - avaliação: data e régua de pausa. Padrão, se o Arthur não der outra: em 7 dias, pausar a peça cujo custo por resultado passar de 1,5 vez a mediana das peças novas, depois de pelo menos R$ 40 gastos nela.
- **Resultado:** plano salvo.

### 5. Verba
- Leia o saldo **e o limite de gastos**: `node ~/.claude/skills/subindo-campanha-meta-app/scripts/meta.js get "act_<ID>?fields=balance,amount_spent,spend_cap,funding_source_details"`. Sobra do limite = `spend_cap - amount_spent`.
- Se a sobra for menor que o saldo, ela é o teto real. Calcule em que dia a conta para no ritmo atual e diga isso ao Arthur.
- Verba nova só com OK do Arthur. Sem OK, a peça entra remanejando verba ou dentro de um conjunto existente.
- **Resultado:** verba decidida, ou uma linha "sem verba nova" com o motivo.

### 6. Subir (superpowers:executing-plans)
- **Imagens:** pelo app da Match (não depende da página):
  - converta para JPEG no tamanho certo (4:5 = 1080x1350);
  - `meta.js post "act_<ID>/adimages" @corpo.json --apply`, com corpo `{"bytes": "<base64>", "name": "..."}`;
  - confira com `get "act_<ID>/adimages?hashes=[...]&fields=hash,width,height,status"`.
- **Textos:** escreva em `textos.json` (`{"<peça>": {"titulo": "...", "texto": "..."}}`) e rode o checador antes de subir:
  `python3 ~/.claude/skills/subindo-campanhas-na-meta/scripts/checar_textos.py textos.json --exige "<termo do cliente>" --condicao "<palavra da condição>" --fim "<texto de fim>"`
  - Teste primeiro com um texto ruim e veja falhar.
  - Ele barra termos ausentes, travessão, nome de operadora, promessa sem a condição e título acima de 40 caracteres.
- **Antes de criar:** guarde o conjunto: `targeting`, `daily_budget`, `optimization_goal`, `destination_type` e `effective_status`.
- **Anúncios:** pelo conector (`ads_create_ad`), porque o app pode não ter a página atribuída. Criativo dentro do pedido:
  - `object_story_spec` com `page_id` e `instagram_user_id` certo;
  - `link_data` com `image_hash`, `message`, `name` e `call_to_action`;
  - `degrees_of_freedom_spec.creative_features_spec` com tudo em `OPT_OUT`;
  - `contextual_multi_ads.enroll_status` em `OPT_OUT`.
  - Crie um, confira `active_errors` vazio e depois crie o resto.
- **Rascunho:** se a conta estiver em modo rascunho, o anúncio volta `DRAFT`.
  - Liste o rascunho da campanha (`ads_get_ad_entities object_state=draft object_ids=[campanha]`) e confira que só há os seus anúncios.
  - Publique com `ads_activate_entity`, com `object_ids` = só os IDs dos seus anúncios. Nunca publique a campanha inteira.
- **Depois:**
  - leia cada anúncio de volta: `status` ACTIVE, `effective_status` (IN_PROCESS é normal), Instagram certo e aprimoramentos todos `OPT_OUT`;
  - pegue `/<ad>/previews?ad_format=INSTAGRAM_STANDARD`, baixe o HTML e confira o @ certo do cliente;
  - compare o conjunto com o que foi guardado: tem que estar igual.
- **Resultado:** IDs dos anúncios registrados na ficha do cliente e no ledger.

### 7. Avisar o Arthur (Pituco)
- **Prints:**
  - abra cada link de prévia em Chrome sem tela: `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --window-size=340,760 --virtual-time-budget=8000 --screenshot=<arquivo>.png "<url>"`;
  - corte com `sips -c 620 340`;
  - junte numa grade (HTML simples e outro screenshot).
- **Envio:** `PITUCO_ENVIAR=ok-arthur bash ~/.claude/skills/consultando-pituco/scripts/pituco enviar <número do Arthur> "<texto>"`.
  - Só para o número pessoal do Arthur. O número está na memória (pituco-aviso-arthur). Se não estiver, peça. Não chute.
  - O comando manda só texto. Mande o resumo e diga o caminho da grade de prints no Mac. Não improvise envio de imagem pela Z-API sem o Arthur pedir.
- **O texto do aviso traz:**
  - o que subiu e onde;
  - os IDs;
  - o que ficou de fora e por quê;
  - o status;
  - a data de avaliação;
  - alertas de verba.

## Erros que já aconteceram
| Erro | Como evitar |
|---|---|
| Achar que o Pituco não baixa anexo e parar | Use `anexos.sh`: o link está no registro |
| Olhar só o saldo e a conta parar antes por limite de gastos | Sempre ler `spend_cap - amount_spent` |
| Subir arte com urgência ("última chamada") numa promoção sem prazo | Comparar a arte com o regulamento antes |
| Publicar a campanha inteira e soltar rascunhos de outras pessoas | `object_ids` só com os seus anúncios |
| Anúncio sair no Instagram errado | Conferir o @ na prévia de cada anúncio |
| `ids=` em leitura em lote dá erro na API v26 | Ler anúncio por anúncio |
| Aprimoramentos ligados por padrão | `creative_features_spec` completo em `OPT_OUT` |
