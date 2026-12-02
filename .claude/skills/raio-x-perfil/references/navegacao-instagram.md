# Navegação do Instagram via Claude in Chrome

Manhas descobertas em campo para ler posts e comentários do Instagram sem perder tempo. O Instagram é hostil a leitura automatizada — estas regras evitam os becos sem saída.

## Regras de ouro

1. **`browser_batch` MATA a aba no Instagram.** Sequências de `navigate`+`get_page_text` num único batch fazem a aba deixar de existir ("Tab no longer exists"). **Sempre navegue e extraia em chamadas separadas (standalone).** É mais lento, mas é o único jeito estável.

2. **A aba reinicia às vezes de qualquer forma.** Se a aba cair, chame `tabs_context_mcp` com `createIfEmpty: true` para pegar/gerar uma nova, e continue.

3. **`web_fetch` é bloqueado** pelo login wall do Instagram — só devolve tela de login. Não use `web_fetch` para posts do Instagram; use o Chrome.

4. **URLs de post só podem ser abertas se já apareceram no contexto** (do CSV). Pegue a URL do post direto da coluna `url` do CSV.

## Fluxo por post

```
navigate(tabId, url_do_post)          # standalone
get_page_text(tabId)                  # standalone — devolve legenda + comentários
```

Se `get_page_text` devolver vazio ("Page may contain only images"), o post carregou como vídeo/canvas. Nesse caso:
- Tire `screenshot` para ver a capa e o texto sobreposto, OU
- Use `javascript_tool` com `document.body.innerText.slice(0,2000)` para forçar extração de texto.

## Lendo o perfil (bio, seguidores, destaques)

```
navigate(tabId, https://www.instagram.com/<usuario>/)
javascript_tool: document.querySelector('header')?.innerText   # bio, contagem de seguidores
screenshot                                                     # destaques, grid, foto
```

A bio e as contagens vêm limpas pelo `innerText` do header. Os destaques e o grid precisam de screenshot (são imagens).

## O que registrar de cada post lido

- **Autoria real:** o post é do perfil analisado ou é um repost de outra conta que marcou o perfil? (Checar o @ no topo.) Isso corrige a leitura de métricas — reposts de terceiros medem o alcance da *outra* página.
- **Legenda completa** (o CSV às vezes trunca).
- **Voz do público:** as palavras exatas dos comentários, emojis recorrentes, objeções (discordâncias), e projeções (o que o público assume/deseja). Guarde 4-8 citações textuais reveladoras — elas viram a seção "Voz do Público" e são copy pronta.

## Ritmo

Ler 15-25 posts é o suficiente para cobrir 50-65% do alcance e mapear todos os pilares. Priorize os top por engajamento + um representante de cada pilar temático + os suspeitos de repost. Depois disso o retorno é decrescente.
