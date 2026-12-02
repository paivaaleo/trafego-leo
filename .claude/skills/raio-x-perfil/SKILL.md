---
name: raio-x-perfil
description: Gera o "Raio-X de Perfil" da Match Inteligência (Goiânia, Arthur Ghannam) — dossiê profundo de análise de um perfil do Instagram, a partir de um CSV do Viral Finder mais leitura direta dos posts via Claude in Chrome. Produz um documento HTML premium no design system da Match, em blocos (sumário executivo, retrato quantitativo, pilares de conteúdo, gancho, voz do público, ponto de inflexão, gaps e oportunidades). Acione SEMPRE que alguém pedir para analisar, diagnosticar ou "fazer um raio-x" de um perfil do Instagram; mandar um CSV do Viral Finder; falar em "análise de perfil", "dossiê de conteúdo", "auditoria de Instagram" ou "o que funciona no conteúdo desse perfil"; ou mandar @/link de um perfil para entender conteúdo orgânico, ganchos ou comentários do público. Acione MESMO sem CSV em mãos ou sem clareza do objetivo — a skill guia desde o zero, com entrevista de objetivos, coleta do @, exportação no Viral Finder e preparação da entrega. Serve para toda a Match.
---

# Raio-X de Perfil — Match Inteligência

Este skill produz um **diagnóstico profundo de um perfil do Instagram**: o que sustenta o alcance, quais padrões de conteúdo funcionam, como o público realmente enxerga a marca, e onde estão as oportunidades não exploradas. A saída é um documento HTML rico, no design system da Match, pronto para entregar ao cliente ou usar como base de estratégia.

O diferencial do Raio-X sobre qualquer ferramenta automática é a **leitura humana direta dos posts e comentários** — é isso que transforma número em decisão acionável. Nenhuma ferramenta grátis lê os comentários e devolve o léxico real do público; o Raio-X faz.

## Quando usar e o que o Arthur costuma esperar

Use para auditar um perfil que **já produz conteúdo** (o cliente já posta e quer diagnóstico). O entregável padrão é o documento completo. Para clientes menores, existe a opção de versão enxuta (ver "Modos de entrega").

O Arthur trabalha rápido, em português brasileiro casual e direto, e valoriza profundidade real ancorada em evidência — não invente dados, não encha linguiça. Cada afirmação do documento deve vir de um número real do CSV ou de algo lido diretamente nos posts. Entregue no chat um resumo do que foi feito e o link do arquivo; o documento é o produto.

## Insumos necessários

1. **CSV do Viral Finder** — exportação dos posts do perfil ordenados por engajamento. Colunas típicas: `url, likes, comments, views, type, video_download, display_url, thumbnail, post_date, caption`. A pessoa sobe o arquivo no chat (fica em `/mnt/user-data/uploads/`). **Se a pessoa não tiver o CSV ainda, o passo 0 ensina a gerar.**
2. **O @ do perfil** a ser analisado (perfil público).
3. **Acesso ao Claude in Chrome** — para ler os posts e comentários reais. Se estiver conectado, use. Se não houver Chrome disponível, o Raio-X ainda pode ser feito só com o CSV, mas avise que a seção "Voz do Público" fica limitada (é o coração do diferencial).

**Importante:** a pessoa que aciona a skill nem sempre é o Arthur e nem sempre chega pronta. A skill deve **guiar do zero** — entrevistar sobre objetivos, coletar o @, ensinar a exportar no Viral Finder e preparar para a entrega. Comece sempre pelo passo 0 quando faltar algum insumo.

## Fluxo de trabalho

Siga esta ordem. Não pule a leitura via Chrome — é ela que separa o Raio-X de um relatório automático.

### 0. Onboarding: preparar a pessoa e coletar os insumos

**Nem sempre a pessoa chega com o CSV e com os objetivos claros.** Se faltar qualquer coisa (o arquivo, o @ do perfil, ou o entendimento do que ela quer), conduza este passo primeiro, de forma leve e rápida — é uma conversa, não um formulário chato. Se a pessoa já mandou tudo e já sabe o que quer, pule direto para o passo 1.

**a) Entrevista de objetivos (rápida).** Antes de rodar qualquer coisa, entenda para que serve o Raio-X. Faça poucas perguntas, de preferência de uma vez, usando os botões de escolha quando fizer sentido (é mais fácil no celular). O que precisa descobrir:
- **De quem é o perfil?** É do próprio cliente (auditoria) ou de um concorrente/referência (inteligência competitiva)?
- **Qual o objetivo da entrega?** Guiar produção de conteúdo orgânico? Munição para anúncios? Diagnóstico para fechar/renovar contrato? Pitch de venda?
- **Tem algum foco específico?** (Ex.: "quero entender por que os Reels não engajam", "quero achar temas para o mês", "quero saber o que o concorrente faz melhor".)
- **É entrega completa ou versão enxuta?** (Cliente grande → completo; cliente pequeno/rápido → enxuto.)

Essa conversa não é burocracia: ela define quais achados priorizar no documento e evita entregar algo genérico. Registre as respostas e reflita-as no sumário executivo.

**b) Coletar o @ do perfil.** Peça o @ do Instagram do perfil a ser analisado (sem o "@" já serve). Confirme que é um perfil **público** — o Viral Finder e a leitura via Chrome só funcionam em perfis públicos.

**c) Guiar a exportação no Viral Finder.** Se a pessoa ainda não tem o CSV, ensine o caminho. O Viral Finder é uma ferramenta web que busca os posts de qualquer perfil público e ordena por engajamento, permitindo exportar tudo em planilha. Passo a passo para passar à pessoa:

1. Acesse **https://viralfinder.app** (busca e ranqueia posts por "viral score"; tem 3 buscas grátis sem cartão). *Obs.: existe também o viralfindr.com, similar, focado em download/repost — mas para o Raio-X o viralfinder.app é o indicado.*
2. Digite o **@ do perfil** no campo de busca e rode a análise.
3. Aguarde a ferramenta carregar todos os posts ordenados por engajamento.
4. Clique na opção de **exportar / download em planilha (CSV/Excel)**.
5. **Suba o arquivo aqui no chat** — ele fica disponível para análise automaticamente.

> Nota de manutenção: a interface exata do Viral Finder (nomes de botões) pode mudar. Se a pessoa não encontrar a opção de export, oriente a procurar por um ícone de download ou "Export" na tela de resultados, e confirme com o Arthur o passo exato se necessário. O que importa: o CSV precisa conter as colunas de métricas por post (likes, comments, views, caption, post_date, url).

**d) Confirmar acesso ao Chrome.** Pergunte se o Claude in Chrome está conectado (a leitura dos posts e comentários depende dele). Se não estiver, explique que o Raio-X ainda sai só com o CSV, mas a seção "Voz do Público" — o maior diferencial — fica limitada, e vale a pena conectar.

Com objetivos entendidos, @ em mãos, CSV no chat e Chrome confirmado, siga para o passo 1.

### 1. Rodar a análise quantitativa do CSV

Execute `scripts/analisar_csv.py` sobre o arquivo. Ele calcula tudo de uma vez: engajamento e taxa de engajamento por post, top performers por views e por taxa, padrões de gancho (CAIXA ALTA vs pergunta vs alerta), léxico de hashtags e menções, cadência mensal, deriva temática ao longo do tempo, e sinaliza posts suspeitos (ex.: views altíssimas com likes quebrados = provável repost de terceiros). Leia o JSON de saída antes de seguir — ele guia quais posts abrir.

```bash
python scripts/analisar_csv.py /mnt/user-data/uploads/data.csv > /home/claude/analise.json
```

### 2. Selecionar os posts para leitura profunda

Com base no JSON, escolha os posts a abrir via Chrome. Priorize: os top ~10 por taxa de engajamento, mais alguns de cada pilar temático distinto (para ter léxico do público em cada um), mais os posts "suspeitos" de repost (para confirmar autoria). Mire em cobrir **50-65% do alcance total** com 15-25 posts lidos — é o ponto de retorno decrescente.

### 3. Ler os posts via Claude in Chrome

Leia `references/navegacao-instagram.md` antes de começar — ele documenta as manhas que evitam perder tempo (a aba do Instagram morre com `browser_batch`; navegação standalone mantém viva; login wall bloqueia `web_fetch`; etc).

Para cada post: navegue, extraia o texto/comentários, e registre — autoria (é do perfil ou repost?), legenda completa, e principalmente **como o público reage** (palavras exatas, emojis, objeções, projeções). Guarde as citações mais reveladoras textualmente.

### 4. Consolidar os achados

Cruze o quantitativo (CSV) com o qualitativo (Chrome). Antes de escrever o documento, tenha claro:
- As 3-5 descobertas que mudam o jogo (o sumário executivo).
- Os pilares de conteúdo, ranqueados por **engajamento real**, não por view bruta.
- A fórmula do gancho comprovada com número.
- O léxico do público e o enquadramento emocional dominante (das citações reais).
- O ponto de inflexão / evolução da marca no tempo, se houver.
- Os gaps e oportunidades acionáveis, cada um com o próximo passo.
- Quaisquer riscos ou pontos de atenção (jurídico, percepção dividida).

### 5. Gerar o documento HTML

Leia `references/design-system.md` para o padrão visual e a estrutura de blocos. Construa o HTML autocontido (fontes via Google Fonts, tudo inline, sem dependências externas de JS). Salve em `/mnt/user-data/outputs/` e apresente com `present_files`.

Se tiver acesso a ferramenta de render (playwright), tire screenshot e revise visualmente antes de entregar — cheque especialmente gráficos (barras que não estouram a altura, escalas corretas) e overflow de texto.

## Modos de entrega

- **Completo (padrão):** todos os blocos.
- **Enxuto:** sumário executivo + pilares + gaps/oportunidades. Para clientes menores onde o dossiê inteiro não se justifica. Só use se o Arthur pedir "versão enxuta" ou sinalizar que é cliente pequeno.

## Princípios inegociáveis

- **Nunca invente dados.** Toda métrica vem do CSV; toda percepção vem de post lido. Se não leu, não afirma.
- **Higiene de dados.** Sinalize e corrija anomalias (reposts de terceiros inflando métricas, likes não capturados). Isso gera confiança.
- **Engajamento real > view bruta.** View infla com repost e entretenimento vazio; ranqueie por taxa de engajamento.
- **Acionável, não vaidoso.** "Poste às 19h" não vale nada. "Abra com tensão em CAIXA ALTA, +X% de engajamento" vale. Traduza número em decisão.
- **Neutralidade em temas sensíveis.** Para perfis políticos, trate marketing e dados de forma técnica e neutra; não emita opinião política; encaminhe questões eleitorais/jurídicas para a assessoria do cliente com o devido aviso de que não é aconselhamento jurídico.
