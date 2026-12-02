# Módulo 4 — Debug de Rastreamento (GTM + Conversões)

Objetivo: achar por que uma conversão não é medida, percorrendo a cadeia dataLayer → GTM → Google Ads.

## A cadeia (onde cada elo quebra)

```
LP (botão) → dataLayer.push({event:'X'}) → Gatilho GTM (Event = X) → Tag de conversão → Google Ads (ação de conversão)
```

Se algum elo não bate, a conversão não conta. Debugar na ordem:

### Elo 1 — A LP dispara o evento?
Pedir ao Arthur o Preview/Debug do GTM (Tag Assistant). Nos prints, ver:
- Coluna esquerda (timeline): quais nomes de evento aparecem ao clicar (ex: `LEAD CIDADE`, `clique_whatsapp`).
- "Tags disparadas": a tag de conversão certa entra em "fired"?
Se a tag dispara no debug, o elo LP→GTM está OK.

### Elo 2 — Os nomes batem?
Erro clássico: o gatilho espera `Event = LEAD CIDADE` mas a LP emite `clique_whatsapp`. Conferir em GTM → Acionadores (`.../triggers`): extrair nome do gatilho + o filtro de evento. Comparar com o que a LP realmente emite.
Conserto (2 caminhos): ajustar a LP pra emitir o nome esperado, OU ajustar o gatilho pra escutar o que a LP emite (mais rápido, só mexe no GTM).

### Elo 3 — GTM → Google Ads
Na tag de conversão do Google Ads (GTM → Tags), conferir ID de conversão + rótulo. Se disparar mas com ID/rótulo errado, a conversão fica "pendente" pra sempre.

### Elo 4 — Status no Google Ads
- **"Pendente / Em análise"**: normal. Espera 1º disparo REAL (fora do debug, container PUBLICADO, não só salvo). Resolve sozinho.
- **"Configuração incorreta"**: elo quebrado. Se for conversão de chamada, ver Módulo 1 (extensão de chamada).

## Armadilhas descobertas de campo
- **Tag dispara no debug ≠ conversão conta.** Debug conta disparo; Google Ads só conta REAL + publicado.
- **"Conversões pendentes" ≠ erro.** Muitas vezes é só falta de lead real ainda.
- **Conversões de ligação NÃO passam pelo GTM** — são nativas do Google Ads (extensão de chamada). GTM não conserta.
- **Container precisa estar PUBLICADO** (botão Enviar/azul), não só salvo no workspace.
- **URL com barra dupla** (`site//`) quebra a tag de página.
- **`api.whatsapp.com` vs `wa.me`**: `api.whatsapp.com` gera popup "Abrir? Cancelar/Abrir" e é bloqueado em várias redes — não impede a tag disparar, mas derruba o lead real. Sempre `wa.me`.

## Formato de entrega
Mapear cada elo com ✅/🔴 e apontar o elo exato que quebrou. Nunca alterar sozinho — mostrar o conserto e deixar o clique final pro Arthur.
