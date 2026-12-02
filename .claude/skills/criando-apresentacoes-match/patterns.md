# Padrões e engine

Atributos do engine que os blocos usam, para quando for preciso criar um slide livre. Tempos `--d:NNN` são atrasos em ms da entrada.

## Atributos e classes do engine

| Uso | Como |
|---|---|
| Entrada | `rise` (sobe), `pop` (escala), `fade`; atraso `style="--d:700"` |
| Título animado por palavra | `<h2 class="h2" data-words style="--d:100">` (aceita `<br>`) |
| Clique revela | `class="frag" data-step="1"` (1 a 5); `st1`..`st5` entram no slide |
| Contador | `<span class="count" data-to="9900" data-sep="1" data-dur="1500">0</span>` |
| Ícone de traço | `<span data-icon="check"></span>` (nomes em `engine.js`, `ICONS`) |
| Coruja Lumi | `<span class="lumi-slot" data-lumi="draw">` (`""` = sem desenhar) |
| Rosto do agente | `<span class="lumi-slot" data-felix="draw">` |
| Notas (tecla N) | `data-notes="..."` na section |
| Marca no topo | automática em todos menos o slide 1 |
| Modo estático | `#s5p` na URL mostra o estado final do slide 5 |

Ícones disponíveis: mic, doc, bell, kanban, clock, cal, bolt, people, check, chat, screen, grid, eye, chart, send, app, search. Para outro, acrescente `nome:[ 'path', ... ]` (viewBox 120, traço) em `ICONS` no `engine.js`.

## Blocos

O catálogo de slides agora é o diretório `blocks/`. `python3 scripts/fill.py --list` mostra cada bloco e quando usar; `--vars <bloco>` mostra as variáveis. Para um padrão que não existe nos blocos (cenário interativo com sliders, opções clicáveis, linha do tempo com bolinha), monte o trecho (classes `.scn`, `.sl`, `.rng`, `.opt`, ganchos `HOOKS` no script) e inclua como slide livre.

## Listas curtas e espaço vazio

- `.fxr` e `.inc`: espaçamento vertical = 560 ÷ número de itens, no máximo 160px.
- Cartões `.cap` com texto curto: baixe a altura para 440px e suba os cartões para top 420.
- Gráfico de fonte externa: cartão branco `.chartcard` de 1240x672 e coluna de destaque ao lado.

## Rosto próprio do agente

O engine desenha um robô genérico. Para um rosto do cliente, escreva `face.js` e passe `--js face.js` ao build:

```js
window.AGENT_FACE = function (draw) {
  var j = 0;
  function p(tag, attrs) { return '<' + tag + ' class="lp" pathLength="1" style="--j:' + (j++) + '" ' + attrs + '/>'; }
  return '<svg class="lumi' + (draw ? ' drawn' : '') + '" viewBox="0 0 120 120" role="img" aria-label="Agente">' +
    '<g fill="none" stroke="currentColor" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">' +
    p('path', 'd="M22 70Q22 28 60 28Q98 28 98 70Q98 100 60 100Q22 100 22 70Z"') +   // contorno
    p('path', 'd="M46 44Q60 36 74 44"') +                                            // detalhe
    p('path', 'd="M48 82Q60 92 72 82"') + '</g>' +                                    // boca
    '<g class="eyes" fill="currentColor"><circle class="pupil" cx="46" cy="64" r="5"/><circle class="pupil" cx="74" cy="64" r="5"/></g></svg>';
};
```

Cada traço precisa de `class="lp"` e `pathLength="1"` para a animação de desenho, e os olhos ficam em `<g class="eyes">` para seguirem o mouse.
