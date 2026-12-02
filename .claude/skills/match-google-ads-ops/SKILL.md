---
name: match-google-ads-ops
description: Execução, otimização e auditoria de campanhas de Google Ads da Match Inteligência (Goiânia, Arthur Ghannam). Complementa a arthur-deus-supremo-do-trafego atuando na fase pós-aprovação. Acione SEMPRE que o Arthur pedir para auditar conta ou campanha de Google Ads; investigar por que uma campanha não converte, gasta caro ou tem CPC alto; extrair volume real de palavras-chave por cidade no Keyword Planner; montar lista de keywords e negativas para campanha local; conferir rastreamento GTM e conversões (leads WhatsApp, ligações, extensão de chamada); extrair paleta, fontes, efeitos e imagens de um site de concorrente ou franquia para reconstruir uma LP; ou mencionar diagnóstico de campanha, mineração de keyword, stalker de marca, debug de conversão, extensão de chamada errada, índice de qualidade baixo. NÃO use para pesquisa de concorrentes pré-venda ou plano de mídia inicial (isso é a arthur-deus-supremo-do-trafego).
---

# Match Google Ads — Execução, Otimização e Auditoria

Skill operacional da **Match Inteligência**. Enquanto a `arthur-deus-supremo-do-trafego` planeja, esta EXECUTA e CONSERTA. São 4 módulos independentes — leia o módulo relevante em `references/` conforme a demanda.

## Contexto Match (fixo)
- Agência: Match Inteligência (matchinteligencia.com.br), Goiânia/GO
- Arthur Ghannam (estratégia/comercial)
- Português BR, terminologia de mídia paga (verba, conjunto, leilão, CPL, CPC, negativa, extensão)
- Ferramentas: Claude in Chrome (navegador logado nas contas do cliente), Keyword Planner, GTM, Meta Ads Library

## Regra de ouro de segurança
NUNCA altere a conta do cliente sozinho (adicionar asset, mudar lance, publicar). SEMPRE navegue, extraia, diagnostique e mostre — e deixe o **clique final de salvar para o Arthur**. Alterações gastam dinheiro real.

## Técnica central de extração (vale para todos os módulos)
Screenshots do Google Ads/GTM frequentemente vêm VAZIOS (JS pesado). NÃO dependa deles. Use `javascript_tool` para extrair dados de tabelas:
```javascript
(() => {
  const rows = [...document.querySelectorAll('tr,[role="row"]')];
  const data = []; const seen = new Set();
  rows.forEach(r => {
    const txt = r.innerText ? r.innerText.trim().replace(/\s+/g,' ') : '';
    if (txt && txt.length>2 && txt.length<220 && !seen.has(txt)) { seen.add(txt); data.push(txt); }
  });
  return {n: data.length, linhas: data.slice(0,40)};
})()
```
Se o grupo de abas MCP não enxergar a aba certa, peça a URL direta ao Arthur e navegue por ela.

---

## Os 4 módulos

### Módulo 1 — Auditoria de Campanha
Leia `references/auditoria-campanha.md`.
Quando: "audita a conta", "por que não converte", "CPC tá caro", "campanha limitada".
Entrega: laudo dos erros clássicos + plano de ação priorizado.

### Módulo 2 — Mineração de Palavras-chave Local
Leia `references/mineracao-keywords.md`.
Quando: "monta as keywords", "qual o volume real", "lista pra campanha de X em Goiânia".
Entrega: lista única (copiar/colar) por tier + negativas + análise de volume real.

### Módulo 3 — Stalker de Marca (identidade visual)
Leia `references/stalker-marca.md`.
Quando: "extrai o design desse site", "pega as cores/fontes/imagens da franquia", "briefing pra LP".
Entrega: paleta com %, fontes, efeitos/animações, imagens oficiais baixadas + design brief.

### Módulo 4 — Debug de Rastreamento (GTM + Conversões)
Leia `references/debug-tracking.md`.
Quando: "tag não dispara", "conversão pendente", "config incorreta", "extensão com número errado".
Entrega: diagnóstico da cadeia dataLayer→GTM→Google Ads + conserto.

---

## Fluxo típico (projeto novo)
1. Planejamento → skill `arthur-deus-supremo-do-trafego`
2. **Módulo 3** (stalker) → extrai identidade pra LP nova
3. **Módulo 2** (keywords) → lista com volume real
4. Monta campanha (guiando o Arthur, ele dá os cliques)
5. **Módulo 4** (tracking) → garante que conversão mede
6. **Módulo 1** (auditoria) → recorrente, toda semana/quinzena
