---
name: espiao-meta-ads
description: Use when o Arthur pedir para espionar, espiar ou analisar os anúncios de um concorrente ou nicho na Meta Ads Library (Facebook/Instagram), ver o que um anunciante está rodando, copy, criativos, ofertas ou há quanto tempo anuncia, e as ferramentas search_ad_library / scrape_ad_library_url do MCP facebook-ads estiverem disponíveis.
---

# Espião Meta Ads

## Visão geral
Raspa a Ad Library pública (sem token, qualquer país) pelo MCP `facebook-ads` e vira leitura estratégica. **A Library mostra o que o concorrente roda, não o que funciona.** Nunca atribua anúncio a um anunciante sem confirmar a identidade.

## Pré-requisito
Precisa das ferramentas `search_ad_library` e `scrape_ad_library_url`. Se não existirem, o MCP não está registrado: repositório em `~/facebook-ads-library-mcp`, com o patch `locale=en_US` (sem ele a busca em português volta vazia), venv + `python -m playwright install chromium`, e `claude mcp add facebook-ads -s user -- <repo>/venv/bin/python <repo>/facebook_ads_mcp_complete.py`. Avise o Arthur; não troque pela API oficial `ads_archive` (só traz anúncio político fora da UE).

## Fluxo
1. **Sempre `country="BR"`.** O default da ferramenta é `MX`.
2. **Descoberta por nome da marca:** `search_ad_library(query="<marca>", country="BR", active_status="all")`. Use `advertiser_page_id` só se a busca por nome falhar: essa visão hidrata mal no headless.
3. **Triagem:** leia o dict `advertisers` e confirme a página por `advertiser_handle` + `landing_domain` + cidade/DDD na copy. Homônimos são comuns. Mais de um candidato → pergunte ao Arthur. Nenhum → diga "não encontrei" e liste os parecidos como NÃO CONFIRMADOS. Nunca misture anunciantes no relatório.
4. **Nicho sem marca:** busque pelo serviço + cidade (ex.: "implante dentário Goiânia") com `scroll_rounds=15`. A Library não filtra por cidade.
5. **Vazio ou `success=false`:** HTTP 403 é normal neste scraper; quem decide é `total_ads_parsed`. Tente uma vez com `wait_seconds=20`, depois `active_status="all"`, depois variações do nome. Persistindo, relate o bloqueio. Não tente burlar CAPTCHA ou login.

## Lendo os campos
| Campo | Leitura |
|---|---|
| `started_running` | Longevidade: anúncio antigo ativo = provável vencedor; parado cedo = provável fracasso (só indício) |
| `ads_using_creative` | Variações do mesmo criativo = teste ou escala |
| `cta` + `landing_domain` | Destino: WhatsApp, LP, formulário, Instagram |
| `body`, `link_text` | Ângulo e oferta (cite com `library_id`) |
| `platforms` | Onde veiculam |
| `raw_markdown` | Ignore: duplica `ads[]` e pesa 16 mil caracteres |

## Entregável
1. **Cabeçalho de confiança:** página analisada, como a identidade foi confirmada, data da coleta, filtros.
2. **Números:** ativos × inativos, anúncio mais antigo e mais novo, criativos com mais variações.
3. **Ângulos e ofertas**, com 2 ou 3 trechos de copy e `library_id`.
4. **Formatos, CTA e destino.**
5. **Brechas para o cliente** e 3 ou 4 testes de contra-ataque.
6. **Limites:** a Library não mostra gasto, segmentação nem resultado; a contagem raspada é um piso, não o total.

Para apresentação ao cliente ou plano de mídia → `arthur-deus-supremo-do-trafego`. Para briefing de arte → `match-briefing-criativos`.

## Erros comuns
| Erro | Correção |
|---|---|
| Esquecer `country` e buscar no México | Sempre `BR` |
| Começar por `advertiser_page_id` | Começar pelo nome; page_id é plano B |
| Tratar 403 como falha | Julgar por `total_ads_parsed` |
| Chamar de "vencedor" o anúncio longevo | Dizer "indício"; não há dado de resultado |
| Colar o JSON bruto no relatório | Sintetizar; descartar `raw_markdown` |
