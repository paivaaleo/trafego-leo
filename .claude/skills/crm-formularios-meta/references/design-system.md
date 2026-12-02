# Design System — app CRM

O app é um **ativo interno da Match** (ferramenta de trabalho web), não um entregável de cliente. Por isso usa uma paleta clara/corporativa própria de dashboard, diferente do visual mobile-first escuro dos decks de cliente. Mantenha assim, salvo pedido do Arthur.

## Paleta do app (clara, dashboard)

| Uso | Cor |
|---|---|
| Azul primário (botões, ativo) | `#1B6EC2` |
| Azul escuro (hover) | `#12539A` |
| Navy (texto principal) | `#2B3440` |
| Cinza (texto secundário) | `#6B7A8C` |
| Linha/borda | `#E2E7EE` |
| Fundo geral | `#F4F6F9` |
| Branco (cartões) | `#FFFFFF` |
| Vermelho (alerta, score quente) | `#C8452F` |
| Âmbar (score morno, lead antigo) | `#C98A1B` |

Score: quente = vermelho, morno = âmbar, frio = cinza. Selo com fundo clarinho da mesma cor.

## Logo Match (SVG inline, sem dependência)

```jsx
<svg height={altura} viewBox="0 0 44 40" fill="none">
  <path d="M0 0h13l10 12L13 24V12L0 0z" fill="#1B6EC2"/>
  <path d="M0 12h13v28H0V12z" fill="#1B6EC2"/>
  <path d="M31 0h13v18H31V0z" fill="#1B6EC2"/>
  <path d="M31 22h13v18H31V22z" fill="#1B6EC2"/>
</svg>
```
Ao lado, wordmark "Match" peso 500 + "int." sobrescrito menor. O "M" é dois blocos azuis com um corte diagonal.

## Princípios de layout

- Fonte do sistema (`-apple-system, Segoe UI, Inter, Roboto...`) — nada de web font, o app tem que abrir rápido e offline.
- Números com `font-variant-numeric: tabular-nums` (telefones, contadores, métricas alinham).
- Sidebar fixa 246px à esquerda; vira drawer no mobile (<820px).
- Cartões com borda de 1px `#E2E7EE`, raio 9px, sem sombra pesada. Sombra sutil só no hover dos cards do kanban.
- Selos e chips com raio alto (pill), texto 600.
- Tudo em português. Sem emoji na interface.

## Identidade de cliente

O visual do app é da Match, mas dá pra pôr o nome do cliente nos textos ("Entre para ver os leads da Nome do Cliente"). Não troque a paleta por cliente — é ferramenta interna, a marca é a Match. Se um cliente quiser o painel com a marca dele, aí é outra conversa (white-label), confirme com o Arthur.
