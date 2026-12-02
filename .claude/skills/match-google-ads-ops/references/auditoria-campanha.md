# Módulo 1 — Auditoria de Campanha Google Ads

Objetivo: entrar na conta, varrer, achar os erros que sangram verba, entregar plano priorizado.

## Passo a passo

1. **Campanhas** (`ads.google.com/aw/campaigns`) — extrair via JS: nome, status, verba, estratégia de lance, impressões, cliques, CTR, CPC, conversões.
2. **Keywords** (clicar na campanha → Palavras-chave) — extrair status de cada uma, CPC, e principalmente os avisos de status.
3. **Conversões** (`ads.google.com/aw/conversions`) → "Ver todas as ações de conversão" — extrair status de cada ação.
4. **Recursos/Assets** (`.../assetreport/associations`) — conferir extensões (chamada, sitelink) e seus dados.

## Os erros clássicos (checklist de campo)

### 🔴 CPC inflado por "Maximizar conversões" sem histórico
Sintoma: CPC muito acima do normal com 0 conversões registradas.
Causa: estratégia de lance "Maximizar conversões" sem nenhuma conversão medida = Google otimiza cego e caro.
Conserto: trocar para **Maximizar cliques com CPC máximo travado** (ex: R$4) até juntar 15-20 conversões. Só depois voltar pra conversões.

### 🔴 Extensão de chamada com número ERRADO
Sintoma: extensão de chamada ativa gastando (cliques + custo) com um número que não é o da loja.
Como achar: no relatório de assets tipo `call`, ler o número e comparar com o número oficial confirmado.
Conserto: NÃO dá pra editar o número de um asset existente. Criar novo asset de chamada com o número certo + marcar "informar conversões de chamada" (30s mínimo), e remover o errado.

### 🔴 Conversões "Configuração incorreta" / "Pendente"
- "Calls from ads" e "Clicks to call" incorretas = falta extensão de chamada válida com contagem de conversão ligada (NÃO passam por GTM).
- "LEAD ..." pendentes = tag existe mas Google ainda não recebeu disparo REAL (fora do modo debug, container publicado). Resolve sozinho no 1º lead real.
- URL com barra dupla (`site//`) quebra a tag de página. Conferir.

### 🟡 Keyword com Índice de Qualidade baixo ("Raramente mostrado")
Sintoma: uma keyword de alto volume mal aparece.
Causa: anúncio/LP pouco relevante pra ela.
Conserto: criar RSA com a palavra no Título 1 apontando pra seção da LP que fala dela.

### 🟡 Keywords com cidade = "Baixo volume / Não qualificada"
Aprendizado: keyword tipo "[serviço] [cidade]" tem volume baixo demais e o Google nem ativa. Usar o **termo puro** ("[serviço]") + **geolocalização da campanha**. Remover todas as keywords com cidade no nome.

### 🟡 PMax com verba baixa
Pulveriza. Com verba curta (<R$2k/mês), pausar PMax e focar Search.

## Formato de entrega
Tabela de status por item (✅/🔴/🟡) + plano de ação numerado por prioridade (o que sangra dinheiro primeiro). Sempre terminar oferecendo o próximo conserto concreto.
