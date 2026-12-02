---
name: report-resultados-match
description: Monta o report de resultados de tráfego pago (Meta Ads) em Google Slides, no padrão visual da Match Inteligência (capa, resultados, antes e depois, evolução, campanhas, criativos, aprendizados, próximos passos), com narrativa positiva e honesta e números conferidos. Pergunta só o período (e o cliente, se houver mais de uma conta) e puxa tudo do MCP do Meta Ads instalado. Use sempre que pedirem report, relatório de resultados, apresentação de resultados, "o report do cliente X", "números de antes contra depois", "fechamento do mês/da semana" ou o "report que fazíamos no Manus", mesmo que não digam Slides ou Meta Ads.
---

# Report de resultados Match (Meta Ads → Google Slides)

Gera um deck de 9 slides no mesmo padrão do deck das propostas da Match: fundo cinza em degradê, azul Match, Montserrat, cartões arredondados. A narrativa é sempre positiva, mas **todo número é verdadeiro e rastreável**. Relatório com número errado já gerou reclamação de cliente, então a conferência não é opcional.

## O que perguntar (e só isso)

1. **Período** do report (ex.: "30/10 a 05/11", "semana passada", "outubro").
2. **Cliente / conta**, apenas se o MCP listar mais de uma conta e o usuário não tiver dito qual.

Não pergunte layout, cor, métricas ou comparação. Defaults:

- Período anterior = **mesmo número de dias imediatamente antes** do período pedido (se pediu 30/10 a 05/11, compara com 23/10 a 29/10). Diga isso no fim; se o usuário quiser outro, refaça.
- Se o período pedido for relativo ("semana passada"), converta para datas absolutas e confirme em uma linha antes de puxar.

## Fluxo

Os scripts ficam em `scripts/` ao lado deste arquivo. Use caminho absoluto (`~/.claude/skills/report-resultados-match/`).

### 1. Descobrir as ferramentas (genérico, serve para qualquer pessoa)

O MCP do Meta Ads pode ter outro nome ou prefixo no Claude de quem usa. Procure com ToolSearch (ex.: `ads_get_ad_entities`, "meta ads insights", "ad account") e carregue o que achar. Também precisa de um conector de **Google Slides** (update_presentation / read_presentation) e **Google Drive** (copy_file, download_file_content). Se faltar o de Slides ou Drive, veja "Plano B" no fim.

Algumas implementações do Meta Ads exigem parâmetros fixos em toda chamada (ex.: `client_conversation_id`, `client_model`); leia o schema da ferramenta antes de chamar.

### 2. Puxar os números (somente leitura)

Para a conta e **para os dois períodos** (atual e anterior), use `time_range` explícito (AAAA-MM-DD):

- **Conta (nível ad_account)**: gasto, resultados (compras/leads/conversas, conforme o objetivo da conta), receita (valor de compras), alcance, impressões, cliques no link.
- **Campanhas (nível campaign)** só do período atual: gasto, resultados, receita.
- **Série diária (time_increment=1)** do período atual: resultados por dia.
- **Anúncios (nível ad)** do período atual: os 3 com mais resultados e seus criativos; use a ferramenta de criativos para pegar `image_url` de cada um. Prefira imagem de feed/quadrada: Story (vertical) aparece cortada na caixa do slide.

Defina o "resultado" do report pelo objetivo real da conta (delivery = compras no cardápio; geração de leads = leads). Registre o nome em `resultado_rotulo` (minúsculo, plural: "compras", "leads", "conversas").

Se o cliente tem uma fonte de verdade externa (ex.: pedidos reais do Cardápio Web), use-a para conferir, mas **não misture** com o número do Meta no mesmo card. Veja `references/narrativa.md` (seção "Meta x pedidos reais").

### 3. Montar `report.json`

Siga o formato de `references/formato-report.md`. Regras:

- Valores **brutos** (gasto 1000.5, não "R$ 1.000,50"). Quem formata é o script; nada de digitar número formatado à mão.
- `campanhas_completas: true` só se a lista inclui TODAS as campanhas com gasto no período (o conferidor então exige que a soma bata com o total).
- `totais_conta` = total independente puxado direto no nível da conta (não somado por você). Serve para o conferidor pegar divergência.
- `serie.confere_com: "resultados"` quando a série diária deve somar o total de resultados.
- `fonte` = de onde vieram os números ("Meta Ads, conta <nome da conta>").

Escreva em pasta temporária/scratch, não dentro da skill.

### 4. Conferir (obrigatório, bloqueia se houver erro)

```bash
python3 ~/.claude/skills/report-resultados-match/scripts/check_numbers.py report.json --out conferencia.md
```

- **ERRO** (exit 1): corrija os dados antes de seguir. Nunca contorne.
- **AVISO**: leia. Aviso de "métrica piorou" pede ajuste de narrativa (veja abaixo), não esconder o número. Aviso de "narrativa cita número que não está nos dados" pede corrigir o texto.

### 5. Escrever a narrativa

Leia `references/narrativa.md` antes. Em resumo: positiva, simples, de dono de restaurante para dono de restaurante; destaca o que melhorou com o número real; o que piorou aparece com o número e vira "ajuste em andamento", nunca sumido; zero número que não esteja nos dados; zero promessa de resultado futuro. Limites de tamanho estão no script (ele avisa se passar).

### 6. Criar o deck

1. Copie o modelo (Drive `copy_file`, `originalFileId` = `template_id` em `template_ids.json`; título "Report <Cliente> <período>"). O modelo converte slides com IDs fixos (p1..p9), por isso o preenchimento é por ID.
2. Gere os pedidos:
   ```bash
   python3 ~/.claude/skills/report-resultados-match/scripts/fill_report.py report.json --out requests.json
   ```
   Saída ~10 a 20 KB: lista para `requests` do `update_presentation`. Leia os AVISO de tamanho de texto e encurte se pedirem.
3. Envie o conteúdo de `requests.json` com `update_presentation` na **cópia** (nunca no modelo). Mande a lista inteira em uma chamada.
4. Slides sem dados (ex.: sem criativos) são removidos e a numeração se ajusta sozinha.

### 7. Verificar visualmente (não pule)

Exporte a cópia como PDF (Drive `download_file_content`, `exportMimeType: application/pdf`; a resposta é grande e vai para arquivo: decodifique com `jq -r .content arquivo | base64 -d > deck.pdf`) e renderize as páginas em PNG (pymupdf: `page.get_pixmap(dpi=110)`). Olhe **todas** as páginas: texto vazando, caixa vazia, `{{` sobrando, imagem estranha, barra errada. Corrija com `update_presentation` pontual e reexporte.

### 8. Entregar

Responda em pt-BR com: link do Slides, período e comparação usados (datas explícitas), fonte, os 3 números principais, e qualquer ressalva (aviso do conferidor, métrica que piorou, criativo cortado). **Nunca envie o deck ao cliente**; quem envia é o usuário.

## Regras que não mudam

- Só leitura no Meta Ads. Este skill não cria, edita, pausa nem ativa nada na conta.
- Período e fonte sempre escritos no rodapé do deck (o script já faz).
- Não arredonde para "contar uma história melhor". Se o número não sustenta a frase, mude a frase.
- Dado pessoal de cliente final não entra no deck.

## Plano B (sem conector de Slides/Drive)

Se o Claude não tiver Slides/Drive: gere o `.pptx` local com `scripts/build_template_pptx.py` (precisa de python-pptx) e substitua os `{{placeholders}}` com os mesmos valores calculados, ou entregue `report.json` + `conferencia.md` e peça para o usuário conectar o Google Slides. Não invente outro layout.

## Manutenção do modelo

- Modelo oficial (Drive de Arthur): `template_id` em `template_ids.json`. Quem for usar a skill precisa ter acesso de leitura a ele. Se não tiver, faça upload de `assets/modelo-report-match.pptx` ao Drive (conversão automática para Slides), leia a apresentação com `read_presentation` (campos: slides.objectId, slides.pageElements.objectId/description/size/transform) e rode `scripts/map_template.py` para gerar um novo `template_ids.json`.
- Mudou o visual? Edite `scripts/build_template_pptx.py`, gere o pptx, reenvie, rode `map_template.py`.
- Logo: hoje é um "M" em texto azul; para o logo real use `build_template_pptx.py --logo-png <arquivo>`.
- Detalhes do design em `references/design.md`.
