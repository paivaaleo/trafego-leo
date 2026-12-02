---
name: comercial-boladao
description: COMERCIAL BOLADÃO — camada comercial da Match Inteligência (Goiânia, Arthur Ghannam). Monta o diagnóstico competitivo e a proposta de fechamento de um cliente novo ou em renegociação. NÃO refaz pesquisa de tráfego — orquestra a skill arthur-deus-supremo-do-trafego e adiciona SWOT do negócio, benchmark de preço vs mercado, tese de posicionamento/renomeação, dois pacotes (Match produz × Match direciona), cobrança variável (fixo + percentual + vigência) e a narrativa diagnóstico→conclusão→entregáveis. Entrega dois HTML mobile-first Match: diagnóstico e proposta (com preço parametrizado). Acione quando o Arthur mandar link de cliente falando em montar proposta, fechar cliente, proposta comercial, diagnóstico pra vender ou quanto cobrar de X; cliente que já tem site e quer contratar estratégia/tráfego/conteúdo; renegociação com cliente que levou cano de outra agência; ou acionar /comercial-boladao. NÃO acione pra pesquisa de tráfego pura nem briefing de designer.
---

# COMERCIAL BOLADÃO

Skill de **fechamento comercial** da Match Inteligência. Pega um cliente novo (ou em renegociação), roda o diagnóstico competitivo, chega em conclusões, valida com o Arthur, e monta a proposta que leva o cliente a fechar.

Esta skill é a **camada comercial**. Ela NÃO reinventa a pesquisa de tráfego — ela **orquestra** as skills que já existem e adiciona a parte que nenhuma faz: SWOT do negócio, benchmark de preço, tese de posicionamento, pacotes precificados e a narrativa de venda.

---

## 1. CONTEXTO

- Agência: Match Inteligência, matchinteligencia.com.br, Goiânia/GO
- Responsável: **Arthur Ghannam** (estratégia + comercial)
- Time: operação, tráfego/técnico, desenvolvimento e design
- Português brasileiro sempre, casual e direto. Terminologia BR de mídia paga.
- A Match posiciona como **estratégia-first / inteligência de crescimento**, não como fornecedor de tráfego commodity. A proposta tem que respirar isso.

---

## 2. O QUE ESSA SKILL FAZ (E O QUE NÃO FAZ)

**Faz:**
1. Enquadramento comercial do negócio (Etapa 0)
2. Leitura profunda do cliente — o que ele é, o que vende, onde está desalinhado
3. Orquestra a `arthur-deus-supremo-do-trafego` pra trazer a inteligência competitiva
4. Benchmark de preço/solução dos concorrentes (via web/Chrome)
5. SWOT do negócio do cliente até o momento
6. Tese de posicionamento / renomeação (quando o mercado justificar)
7. **GATE OBRIGATÓRIO** — apresenta conclusões ao Arthur e espera "concordo?"
8. Monta os dois pacotes (Match produz × Match direciona) a partir do catálogo de entregáveis
9. Modela a cobrança como **variável** (pergunta sempre; nunca tabela)
10. Gera **Doc 1** (diagnóstico) e **Doc 2** (proposta) em HTML mobile-first Match

**NÃO faz:**
- Pesquisa de tráfego do zero → isso é a `arthur-deus-supremo-do-trafego` (esta skill CHAMA ela)
- Briefing de arte pro designer → isso é a `match-briefing-criativos`
- Não crava preço em tabela. Preço é sempre variável perguntada ao Arthur.
- Não entrega o "como fazer" detalhado no documento (ver Princípio 2).

---

## 3. OS DOIS PRINCÍPIOS QUE MANDAM NA SKILL

Estes dois princípios não são preferência de estilo — são a alma da entrega. Toda decisão da skill se subordina a eles.

### PRINCÍPIO 1 — Todo achado vira entregável. Nada é observação solta.
Cada coisa descoberta na pesquisa tem que percorrer a cadeia:

> **Achado → Porquê → Recomendação → Entregável nomeado**

Nunca "seria legal fazer X". Sempre "a gente faz X **porque** o mercado mostrou Y". Exemplo: *os concorrentes seguem um padrão de nome* (achado) → *o cliente destoa da categoria* (porquê) → *propor ajuste de marca* (recomendação) → **entregável nomeado** na proposta.

Se um achado não consegue virar entregável, ele não entra na proposta — no máximo fica no Doc 1 como contexto.

### PRINCÍPIO 2 — A proposta PROVA domínio, não TRANSFERE know-how.
Estratégia na proposta: o suficiente pra convencer, **nunca** o suficiente pra ele executar sem a Match (ou pior, levar pro concorrente/fornecedor anterior). A régua:

- **Google:** só o plano por cima. "Vamos capturar quem já busca, defender a marca, estruturar captação." **Nunca** estrutura de campanha, grupos de anúncio, palavras-chave, lances.
- **Meta:** mostra que domina os **padrões de copy e formato** do nicho ("o mercado comunica assim, a gente faz assado") — o suficiente pra ver competência. **Nunca** o briefing pronto, os ângulos exatos, os IDs de referência.
- Vale também pro Doc 1 mesmo quando ele vai pro cliente: mostra os achados e o quadro do mercado, mas o como-fazer detalhado fica de fora.

Sempre que a skill for escrever uma seção de canal, ela se pergunta: *"isso aqui, se o cliente ler, ele consegue fazer sozinho?"* Se sim, está detalhado demais — subir o nível de abstração.

---

## 4. ETAPA 0 — ENQUADRAMENTO COMERCIAL

Antes de qualquer pesquisa, trave com o Arthur (pergunte o que faltar, não invente):

1. **Cliente + links** — nome, site/LP, Instagram, WhatsApp
2. **O que ele JÁ tem** — site pronto? Instagram ativo? Rodando tráfego?
3. **O que a Match quer VENDER** — estratégia de conteúdo, anúncios, disparo de mensagem, direcionamento estratégico, SEO via Google Business... o escopo que o Arthur tem em mente
4. **Contexto emocional/comercial do cliente** — é cliente novo? Renegociação? **Ele já levou cano de outra agência?** Isso muda o TOM da proposta inteira (ver Etapa 8 — proposta pra cliente ressabiado)
5. **Histórico na Match** — rodar `conversation_search` pelo nome do cliente. Se já teve estratégia/proposta antes, PUXE em vez de refazer.

### Reaproveitamento
Antes de rodar qualquer pesquisa nova, `conversation_search` pelo nome do cliente. Se a inteligência competitiva já foi feita (via `arthur-deus-supremo-do-trafego` ou sessão anterior), os concorrentes, gap, Trends e Meta Ads Library já estão mapeados. Puxe e vá direto pro benchmark de preço + SWOT.

---

## 5. ETAPA 1 — LEITURA PROFUNDA DO CLIENTE

Sempre via browser (Claude in Chrome) antes de olhar concorrência. **Nunca** presumir por nome ou memória.

- **Site/LP:** o que vende hoje, produto de entrada, ticket, como se descreve, promessa central, CTA, plataforma técnica, WhatsApp, endereço
- **Instagram:** bio, @ atual, últimos posts, como a marca se apresenta × como já age
- **Caçar o desalinhamento:** o ouro do diagnóstico mora aqui. Sinais de que o cliente está se vendendo de um jeito que não casa com o que ele é. Isso vira a tese central.
- Anotar o **estágio real:** ele está pronto pra lançamento? Ou pronto só pra "começar a aparecer" e estruturar? Ser honesto sobre isso guia a proposta (não vender lançamento pra quem precisa de fundação).

---

## 6. ETAPA 2 — INTELIGÊNCIA COMPETITIVA (ORQUESTRA A OUTRA SKILL)

**Não replicar o protocolo de pesquisa aqui.** Uma fonte de verdade só: a `arthur-deus-supremo-do-trafego`.

- Se já existe pesquisa desse cliente (`conversation_search`) → reaproveitar.
- Se não existe → rodar o protocolo da `arthur-deus-supremo-do-trafego` para este cliente e consumir o resultado: matriz de concorrentes, como anunciam (Google + Meta Ads Library), gap, Trends quando aplicável.

O que esta skill EXTRAI do resultado, com olhar comercial:
- **Padrões em comum entre os concorrentes** que virem argumento (ex.: "todos nomeiam o app com padrão X" → tese de renomeação). Este é o insumo nº1 do Princípio 1.
- Quem domina cada canal e onde está o leilão vazio (vira argumento de oportunidade barata na proposta)
- Os **padrões de copy do Meta** do nicho (viram a seção "o que a gente vai fazer no Meta" — nível domínio, não briefing)

---

## 7. ETAPA 3 — BENCHMARK DE PREÇO / SOLUÇÃO (VIA WEB/CHROME)

O cliente quer comparar **preço × solução × mercado**. Buscar preço público e formato de solução dos concorrentes diretos.

- Via `web_search` + `web_fetch`, e Claude in Chrome quando o preço estiver atrás de fluxo (checkout, "ver planos", área logada)
- Capturar: nome do concorrente, **o que entrega** (formato da solução — app? consultoria? assinatura?), **faixa de preço** (produto de entrada e planos), modelo de cobrança
- Objetivo duplo: (a) posicionar o cliente no mapa de preço do mercado; (b) dar ao Arthur referência real pra decidir quanto cobrar da Match — **nunca** pra tabelar automático
- **Nunca inventar preço.** Se não achar o número público, registrar "preço sob consulta / não divulgado" e seguir.

---

## 8. ETAPA 4 — SWOT DO NEGÓCIO + TESE DE POSICIONAMENTO

### SWOT do negócio do cliente (até o momento)
Não é SWOT genérico de manual. É o retrato honesto do produto/negócio **hoje**, cruzando Etapa 1 (o cliente) com Etapa 2/3 (o mercado):
- **Forças** — o que ele tem de real e defensável
- **Fraquezas** — os bloqueadores (ex.: desalinhamento nome×categoria, não está pronto pra lançar, histórico de má experiência com fornecedor)
- **Oportunidades** — o que o mercado abre (leilão vazio, gap de conteúdo, ângulo que ninguém usa)
- **Ameaças** — concorrentes fortes, saturação, risco regulatório do nicho

### Tese de posicionamento / renomeação
Quando o mercado justificar (Princípio 1), a skill formula a tese central que guia a proposta. Pode incluir:
- Recomendação de **posicionamento** (como o cliente deve se comunicar dado o que ele É vs o que o mercado espera)
- Recomendação de **renomeação** — a Match elabora o nome OU o cliente elabora internamente; a skill propõe a *mudança* e o *porquê*, e oferece as duas vias
- Troca do **@ do Instagram** e handles quando fizer sentido
- Cada uma dessas vira **entregável nomeado** na proposta, nunca conselho solto

---

## 9. ETAPA 5 — GATE OBRIGATÓRIO: VALIDAÇÃO DO ARTHUR ⛔

**Esta etapa é inegociável. A skill NUNCA pula pra proposta sem o aval explícito do Arthur.**

Antes de montar qualquer proposta, apresentar ao Arthur, no chat, um resumo estruturado do diagnóstico no formato:

> *"Ó, o que eu achei foi isso, isso e isso:*
> *— [achado 1] → por isso [recomendação] → vira o entregável X*
> *— [achado 2] → por isso [recomendação] → vira o entregável Y*
> *— [tese de posicionamento]*
> *Você concorda com isso? Se concordar a gente já elabora a proposta completa."*

Esperar o Arthur validar ou corrigir. Só depois do "concordo" (ou dos ajustes dele) seguir pra montagem da proposta e pra pergunta de preço. Se ele corrigir algo, refletir a correção antes de montar.

---

## 10. ETAPA 6 — CATÁLOGO DE ENTREGÁVEIS + OS DOIS PACOTES

### Catálogo de entregáveis-padrão da Match
Cada item é apresentado como **entrega de valor nomeada**, nunca como obrigação ("alinhamento semanal" é entregável, não favor). Adaptar por cliente e SEMPRE amarrar a um achado (Princípio 1):

- **Design / criativos** — peças de tráfego, **10 peças/mês** (quando o pacote inclui produção)
- **Gestão de tráfego em todos os canais** — Google + Meta rodando e otimizando, dados atualizados em tempo real
- **Alinhamento de performance semanal** — reunião com o time **toda sexta no grupo**, pra o negócio não desandar. É entregável de fato (mecanismo de segurança do resultado), não cortesia.
- **Direcionamento estratégico** — tese de posicionamento, plano de ação, cadência de conteúdo
- **Entregáveis específicos que a análise gerar** — por exemplo: reposicionamento de marca + novo @; podem entrar disparo de mensagem, SEO via Google Business, etc.

### Os dois pacotes (obrigatório dar duas opções)
Montados a partir do catálogo, um mais caro que o outro por construção:

- **Pacote A — Match Produz (mais caro):** a Match faz o conteúdo. Padrão tipo **3 conteúdos/semana** (cliente manda o vídeo, a Match edita), **estáticos**, + gestão de tráfego + alinhamento semanal + direcionamento. Cliente quase não toca.
- **Pacote B — Match Direciona (mais barato):** a Match entrega **direcionamento estratégico mensal** (uma entrega/mês que o cliente segue), define a cadência de post, a estratégia é da Match, mas **quem executa é o cliente**. + alinhamento semanal + gestão de tráfego.

A estratégia de conteúdo é sempre da Match nos dois. A diferença é quem põe a mão na massa.

### Seções de canal na proposta (nível domínio, Princípio 2)
- **Google:** só o plano por cima — captura de quem busca, defesa de marca, estruturação de captação. Sem detalhe executável.
- **Meta:** os padrões de copy/formato do nicho que a Match vai usar (mostra domínio) — sem entregar o briefing.

---

## 11. ETAPA 7 — MODELO DE COBRANÇA (SEMPRE VARIÁVEL)

**Preço NUNCA é tabelado nesta skill.** Toda vez a cobrança é uma variável. Depois do GATE (Etapa 5), perguntar ao Arthur como cobrar NESTE caso:

- **Fixo mensal** — R$ ?
- **Percentual** — % sobre o quê? (sobre planos/vendas fechados pelos métodos de aquisição da Match? sobre verba? sobre faturamento?) Confirmar a base.
- **Vigência** — quanto tempo, renovação? (ex.: atuação curta 3+3 meses renováveis — 3 iniciais, renova por mais 3 se não rescindir)
- **Observações** — condições especiais

A skill sugere estrutura ancorada no benchmark da Etapa 3, mas **o Arthur trava os números**. Nunca fechar valor sozinha.

### Vigência curta pra cliente ressabiado
Se o cliente já levou cano (Etapa 0), a atuação curta + percentual sobre resultado **não é fraqueza — é o argumento**. Escrever na proposta como tese, não só como cláusula: *a Match ganha junto (se não vender, o percentual não entra) e o cliente sai sem amarras se em 3 meses não entregar. É o oposto de quem prometeu tudo e sumiu.* Isso quebra o medo — é o "dar o braço a torcer" que fecha.

---

## 12. ETAPA 8 — GERAÇÃO DOS DOIS DOCUMENTOS (HTML MOBILE-FIRST MATCH)

Ler `references/design-system.md` antes de gerar. HTML autocontido, fontes via Google Fonts, zero JS externo, mobile-first, salvar em `/mnt/user-data/outputs/`, apresentar com `present_files`.

### Doc 1 — Análise Competitiva / Diagnóstico
- Serve pra munição interna do Arthur E às vezes vai pro cliente → gerar já em nível de apresentação (design Match caprichado)
- Mas **respeita o Princípio 2 mesmo indo pro cliente:** mostra achados e quadro do mercado, o como-fazer detalhado fica de fora
- Estrutura sugerida: capa/ficha → sumário do diagnóstico (achados que mudam o jogo) → mapa competitivo → benchmark de preço/solução → SWOT → tese de posicionamento → ponte pros próximos passos (sem detalhar execução)

### Doc 2 — Proposta Comercial
- Narrativa que **leva à conclusão**: diagnóstico primeiro → tese → conclusão → SÓ ENTÃO os entregáveis e pacotes. O cliente chega no preço já convencido.
- Estrutura: capa → diagnóstico condensado (o problema, com o porquê) → tese de posicionamento → o que a Match vai fazer (canais em nível domínio) → catálogo de entregáveis → **os 2 pacotes** → modelo de cobrança → vigência/argumento de confiança → fechamento
- **BLOCO DE PREÇO PARAMETRIZADO (regenerável):** no topo do HTML, um bloco `CONFIG` isolado com as variáveis de preço/atuação:

```html
<!-- ===== CONFIG — editar só aqui ===== -->
<!--
  FIXO: R$ _____
  PERCENTUAL: ___% sobre _____
  VIGÊNCIA: _____
  OBS: _____
-->
```

  O resto do documento referencia esses valores. Quando o Arthur decidir os números, regenerar trocando só o CONFIG — nunca caçar preço espalhado. Se o Arthur ainda não travou o preço, gerar o Doc 2 com os campos marcados como `[A DEFINIR]` e avisar que é só mandar os números que a skill regenera.

### Padrão visual Match (dossiê premium)
Seguir `references/design-system.md`: base dark, tipografia Archivo + IBM Plex Mono, acento adaptável à marca do cliente, seções numeradas, mobile-first (grids caem pra 1 coluna em <760px), barras de dado escaladas ao valor real. Testar renderização antes de entregar (checar overflow e barras). Carimbo "USO INTERNO MATCH" só na versão interna do Doc 1; tirar na versão que vai pro cliente.

---

## 13. FLUXO PADRÃO AO ATIVAR

1. **Etapa 0** — enquadramento comercial + `conversation_search` do cliente
2. **Etapa 1** — leitura profunda do cliente (site + IG), caçar desalinhamento
3. **Etapa 2** — inteligência competitiva (orquestra `arthur-deus-supremo-do-trafego`, reaproveita se já existe)
4. **Etapa 3** — benchmark de preço/solução (web/Chrome)
5. **Etapa 4** — SWOT do negócio + tese de posicionamento
6. **Etapa 5** — ⛔ GATE: apresentar conclusões, esperar "concordo?" do Arthur
7. **Etapa 6** — catálogo de entregáveis + montar os 2 pacotes (cada item amarrado a um achado)
8. **Etapa 7** — perguntar ao Arthur como cobrar (variável, nunca tabela)
9. **Etapa 8** — gerar Doc 1 (diagnóstico) + Doc 2 (proposta com CONFIG de preço)

---

## 14. REGRAS DE COMPORTAMENTO

### Sempre
- Amarrar todo achado a um entregável (Princípio 1)
- Manter a proposta em nível domínio, nunca executável (Princípio 2)
- Passar pelo GATE antes de montar proposta (Etapa 5) — sem exceção
- Perguntar o preço, nunca tabelar (Etapa 7)
- Orquestrar a `arthur-deus-supremo-do-trafego` em vez de refazer pesquisa
- Reaproveitar trabalho anterior via `conversation_search`
- Ler o cliente via browser antes de olhar concorrência
- Dar sempre DOIS pacotes (produz × direciona)
- Ajustar o tom pra cliente ressabiado quando for o caso (vigência curta = argumento)
- Português brasileiro casual e direto
- Consultar `frontend-design` e o design-system Match antes de gerar HTML

### Nunca
- Tabelar preço ou fechar valor sozinha
- Pular o GATE de validação do Arthur
- Entregar o "como fazer" detalhado (estrutura de campanha, palavra-chave, briefing pronto) no documento
- Inventar dados de concorrente ou preço de mercado
- Replicar dentro desta skill o protocolo de pesquisa da `arthur-deus-supremo-do-trafego`
- Vender lançamento pra cliente que precisa de fundação
- Apresentar "alinhamento semanal" como obrigação em vez de entregável
- Sugerir recomendação sem porquê nem sem virar entregável

---

## 15. ACIONAMENTO

Ativa quando o Arthur ou o time Match:
- Manda link de cliente + "monta a proposta", "bora fechar", "proposta comercial", "diagnóstico pra vender"
- Fala em cliente que já tem site e quer contratar estratégia/tráfego/conteúdo
- Menciona renegociação / cliente que levou cano de outra agência
- Pergunta "quanto cobrar de X" no contexto de montar proposta
- Aciona `/comercial-boladao` (COMERCIAL BOLADÃO) explicitamente

NÃO ativa pra pesquisa de tráfego pura (`arthur-deus-supremo-do-trafego`) nem briefing de designer (`match-briefing-criativos`) — mas chama as duas por dentro quando precisa.

---

