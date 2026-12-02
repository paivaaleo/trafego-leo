---
name: criando-apresentacoes-match
description: Use when o Arthur pedir apresentação, deck, slides, proposta comercial ou diagnóstico para apresentar a cliente da Match, ou quando pedir para ajustar um deck desse padrão.
---

# Criando apresentações da Match

O padrão é um deck de cerca de 35 slides: HTML 1920x1080, tudo preto, Montserrat embutida, coruja Lumi, movimento em toda entrada, clique revela. De cliente para cliente só muda o contexto. Fluxo: **fontes → entrevista → briefing → roteiro aprovado → deck.json → fill.py → conferência**.

## Fluxo (siga na ordem)

1. **Reúna o que já existe antes de perguntar**: arquivos anexados (transcrição, PDF, HTML de análise), skill `consultando-pituco` (grupo do cliente), skill `match-cerebro` (ficha e calls), Drive (reports). Pré-preencha o briefing e marque cada item como **fato** (veio de fonte) ou **suposição**.
2. **Entreviste** com a ferramenta de perguntas (`intake.md`): de 1 a 4 perguntas por rodada, só o que falta, com opções quando der. Em subagente ou sem a ferramenta, não pare: escreva as suposições e siga.
3. **Escreva o briefing** (`briefing-template.md`) e salve ao lado do deck.
4. **Mostre o roteiro em texto**: formato, uma linha por slide, e o que está suposto. Espere o OK do Arthur antes de gerar.
5. **Monte o `deck.json`**: `python3 scripts/fill.py --skeleton padrao --areas 2 --evidencia linha-tempo-3-kicker,dados-barras > deck.json` (formatos: curto, padrao, completo; blocos em `--list`). `--evidencia` escolhe o slide de prova de cada arco, na ordem das áreas: `dados-barras` (4 números), `dados-barras-3` (3 números), `linha-tempo-3-kicker` (caso contado) ou `nenhum`; ele substitui a prova que o formato já traga. **Prova só entra se houver fonte** (número ou caso contado pelo cliente); sem fonte, use `nenhum` naquele arco e marque a suposição. Troque, tire ou repita blocos. Para cada bloco, `python3 scripts/fill.py --vars <bloco>` mostra a ATENÇÃO do bloco, as variáveis, o limite de caracteres e o exemplo do bloco. Escreva texto novo: nunca copie o exemplo, e não derive números que a fonte não trouxe.
   **Squad:** os blocos de solução comportam o orquestrador + **2 agentes de área**. Com 3 áreas, a terceira (gestão, financeiro) fica com o orquestrador e entra só como arco de problema, como no formato padrão. Mais de 2 agentes de área pede blocos novos: avise o Arthur em vez de forçar.
6. **Gere**: `python3 scripts/fill.py deck.json --out <saida.html> --title "Proposta <Cliente>"`. Ele para com erro se faltar variável, houver ícone inexistente, travessão, número fora do formato ou texto de outro cliente sobrando. Onde salvar: se o pedido disser, siga; senão a skill `match-drive`.
7. **Confira**: `python3 scripts/check.py <deck.html>` mede cada slide e aponta texto que passa da margem, sai do cartão ou se sobrepõe (corrija e rode de novo até zerar). Depois `bash scripts/shots.sh <deck.html> <pasta>` e olhe cada imagem (quebra feia, espaço vazio, mensagem fora de ordem). Sirva com `python3 -m http.server`, abra no navegador do app, passe por todos os slides com `window.__deck` (`go`, `step`, `max`, `count`) e confira o console sem erro.
8. **Entregue** (SendUserFile, se existir; senão o caminho) e liste: suposições, números de exemplo, valores que faltaram, nomes provisórios.

## Regras (vieram de correções do Arthur)

- **Todos os slides pretos.** Gráfico entra num cartão branco grande. Texto pequeno usa `--mute2`.
- **Cor só em slide sobre ferramentas de marca** (planilha, WhatsApp, Trello), nunca nos demais.
- **Título descreve o conteúdo.** Sem chavão. Sem travessão. Sem "real" nem "de verdade".
- **Um arco por problema**: divisor, o problema com o dado do cliente, o agente que resolve e um exemplo prático (mensagem, quadrinhos). Nunca misture problemas de áreas diferentes numa lista só, e nunca apresente a solução antes de aprofundar o problema.
- **Solução é um squad**, não um agente isolado: orquestrador + um agente por área + aplicativo da gestão. O sistema atual do cliente fica; o objetivo não é substituí-lo.
- **Nomes de agentes são fictícios e novos a cada cliente** (provisórios; diga isso). Nunca reaproveite os de outro cliente.
- **Número inventado** (painel, conversa, relatório) leva o selo "Exemplo ilustrativo". Não prometa ganho percentual sem fonte. Prazo sugerido diz "a combinar".
- **Dado de mercado** só com fonte e data. A abertura de 3 slides é o Stanford HAI AI Index 2026; revise a fonte uma vez por ano. Leia as notas de cada slide: elas dizem o que o dado não prova.
- **Preço, parceiro e forma de pagamento só se o Arthur disser.** Sem valor, o slide de investimento sai e fica só o escopo. O chip "Valor de parceiro" (`chip_1`) só vale para parceiro ou cliente anterior; senão escreva "Valor da proposta". Fase sem escopo definido: "A definir com vocês", nunca invente.
- **Contato humano**: preserve o que o cliente pediu para manter humano; nada de orientação clínica. Quem assiste (dono, gestor) pode ser citado pelo nome; a equipe operacional (atendente, recepcionista, profissional) nunca. Nomes de pessoas em exemplos de mensagem são fictícios.
- **Nome de agente**: os textos usam "o agente". Prefira nome masculino; se for feminino, ajuste os artigos. Nomes curtos (até 6 letras) cabem no aplicativo.
- **Linguagem simples**, frases curtas, `notes_1` em cada slide com o que falar e o que perguntar.

## Medidas (palco 1920)

Montserrat 800 ocupa ~0.62 em por caractere. O `max` de cada variável vem de um deck de referência: passar dele avisa, passar de 1,6 vez dá erro. O aviso é indicativo; quem decide é o `check.py`. Textos curtos de título (painel, dados, cadeia) cabem em uma linha só; não conte com "título de duas linhas". Se o `check.py` apontar estouro, encurte o texto, não a fonte.

## Arquivos

- `intake.md`: as perguntas, por rodada. `briefing-template.md`: o briefing.
- `blocks/`: 32 blocos com marcadores `{{var}}`, `registry.json` (variáveis e exemplos) e `sequences.json` (formatos).
- `scripts/fill.py` (preenche e valida), `build.py` (monta o HTML e confere), `check.py` (mede encaixe de cada slide), `shots.sh` (capturas).
- `assets/`: CSS, `engine.js`, fonte e as imagens do Stanford em `assets/intro/`.
- `patterns.md`: atributos do engine e rosto próprio de agente.

## Quando o padrão evoluir

Edite um bloco direto em `blocks/<id>.html` (e o `registry.json` se mudar variáveis), ou monte um deck novo à mão.
