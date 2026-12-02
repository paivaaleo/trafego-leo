# Design System — Documento Raio-X

O Raio-X sai como HTML autocontido (uma página, tudo inline, fontes via Google Fonts, zero dependência de JS externo). A estética é de **dossiê de inteligência** — precisão de dashboard tático, autoridade, dark premium. Não é relatório corporativo genérico nem clichê militar (nada de verde-oliva/camuflado).

## Tokens (base — ajuste o `--signal` à marca do cliente)

```css
--void:#0B0E11;        /* fundo */
--panel:#12171C;       /* cartões */
--panel-2:#171E24;     /* cartões aninhados */
--line:#232C34;        /* divisórias */
--line-bright:#33414C; /* divisórias em hover/destaque */
--ink:#E8EDF1;         /* texto principal */
--ink-dim:#94A3AF;     /* texto secundário */
--ink-faint:#5E6E7A;   /* legendas/mono */
--signal:#E5B23C;      /* ACENTO — trocar conforme a marca do cliente */
--signal-deep:#B8871F;
--alert:#D94A38;       /* alertas, carga política, riscos */
--cool:#4F9DB8;        /* segundo acento frio */
--ok:#5CA271;          /* positivo / alto desempenho */
```

**Adaptação por cliente:** o `--signal` (a cor de destaque) deve mudar conforme a marca. Para um cliente de estética/beleza, algo mais quente/rosé; para jurídico, um azul sóbrio. Mantenha a estrutura dark e troque só o acento.

## Tipografia

- **Display/títulos:** Archivo (peso 800-900), caixa alta, letter-spacing negativo. Carrega a personalidade.
- **Corpo:** Archivo (400-600).
- **Dados/labels/mono:** IBM Plex Mono — usado em eyebrows, números de seção, labels de cartão, "carimbos". É o que dá o ar de dossiê.

```html
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800;900&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
```

## Estrutura de blocos (modo completo)

Numerados como seções de dossiê (00, 01, 02...). Cada seção tem eyebrow mono + título display + subtítulo.

- **Hero** — título "Raio-X de Perfil" + cartão-ficha do sujeito (carimbo "CONFIDENCIAL · USO INTERNO MATCH", seguidores, nº de posts, nº lidos a fundo, período).
- **00 · Sumário executivo** — grid de 4-6 "achados" que mudam o jogo. Cada um: número do achado (mono), título, parágrafo com dados em negrito, tag de categoria (hot/op).
- **01 · Retrato quantitativo** — faixa de 5 stats grandes + nota de higiene de dados (anomalias corrigidas).
- **02 · Anatomia do que funciona** — os pilares de conteúdo, cada um em linha com: rail numerado, tom/emoção, descrição, e métrica de potência com barra. Ordenados por engajamento real.
- **03 · Laboratório do gancho** — comparação lado a lado (padrão que ganha vs. que perde) com % de engajamento, exemplos reais em mono, e uma "regra prática extraída".
- **04 · A voz do público** — coluna de citações reais (com destaque para pinadas e críticas) + caixa de léxico (chips de palavras, enquadramento emocional, emojis-assinatura).
- **05 · Ponto de inflexão** — gráfico de barras de cadência/deriva no tempo + flag do ponto de virada + split "como a marca se apresenta (bio)" vs "como a marca já age (feed)". Omitir se o perfil não tiver uma evolução relevante.
- **06 · Gaps & oportunidades** — lista de movimentos acionáveis, cada um com letra, título, descrição e selo de impacto (alto/médio). Fechar com caixa de risco/atenção se houver (ex.: jurídico).
- **07 · Como foi feito** — grid de método (nº posts, nº lidos, % de alcance coberto, nº de pilares). Transparência que justifica o valor.
- **Footer** — marca Match + nota de confidencialidade.

**Modo enxuto:** só Hero + 00 + 02 + 06 + footer.

## Cuidados de execução (erros já cometidos)

- **Gráfico de barras:** a altura das barras deve representar o dado real (ex.: volume de posts). Não deixe barras de valor baixo preenchendo 100% da altura — escale contra o maior valor (o maior fica ~80-90% da altura). Sempre teste renderizando.
- **CSS de seção:** cuidado com especificidade — classes por tipo (`.section`) e por elemento podem se cancelar em paddings/margins. Prefira classes específicas.
- **Responsivo:** grids caem para 1 coluna no mobile (`@media(max-width:760px)`).
- **Copyright/citações:** as citações do público são dados reais observados; use-as como evidência, atribuindo ao "público/comentários", não a indivíduos nomeados.

## Esqueleto de referência

Use a estrutura descrita acima como molde de cada novo Raio-X.
