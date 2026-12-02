# Narrativa do report

## Princípio

Positiva e verdadeira ao mesmo tempo. A narrativa escolhe **o que destacar e como dizer**; nunca muda o número. Se uma frase só fica boa com número arredondado, escondido ou fora de contexto, a frase está errada.

## Tom

- Português simples, de gente para gente. Sem jargão de mídia (CPA, CPM, ROAS só aparece como rótulo "Retorno (ROAS)" no comparativo; nas frases diga "retorno sobre o investimento", "custo por compra").
- Frases curtas, uma ideia por frase. Verbo de ação: "vendeu mais", "alcançou", "rendeu mais".
- Fala com o dono do negócio, não com o gestor de tráfego.
- Sem exagero ("explodiu", "incrível", "recorde") a menos que o dado seja de fato recorde e comprovado.

## O que cada campo diz

| Campo | Papel | Tamanho ideal |
|---|---|---|
| `resumo` | A manchete do período: o principal número que melhorou, antes contra depois | até 180 caracteres |
| `ranking` | O que mais funcionou (campanha/oferta) e por quê, em 1 frase | até 170 |
| `serie.leitura` | O que o gráfico diário mostra (pico, constância) | até 150 |
| `aprendizados` | 2 a 4 achados, cada um com um número real | até 115 cada |
| `proximos_resumo` | Ponte: "com essa base, o foco agora é..." | até 150 |
| `proximos_passos` | 2 a 4 ações com prazo (Esta semana, Próxima semana, ...) | texto até 110 |
| `fechamento` | Convite para continuar, otimista e concreto | até 150 |

## Quando uma métrica piorou

O conferidor avisa. Faça assim:

1. O número real continua nos cards/tabela (o script mostra, com ▼ quando é ruim).
2. Na narrativa, **não destaque** a métrica que piorou, mas também **não afirme o contrário**. Se o custo por resultado subiu, não escreva "custo estável".
3. Dê contexto verdadeiro quando houver ("o custo subiu junto com o volume de testes de criativos novos") e ligue a um próximo passo ("ajuste de públicos na próxima semana").
4. Se a piora for grande e sem explicação, **avise o usuário no chat** antes de entregar: ele decide como apresentar ao cliente.

Frases proibidas: "custo estável" quando subiu mais de 1%; "melhor semana" sem comparar com todas as semanas; qualquer comparação com período que não seja o declarado no rodapé.

## Meta x pedidos reais

O Meta atribui compras ao anúncio (janela de atribuição, só quem clicou/viu). O sistema de pedidos do cliente (ex.: Cardápio Web) conta tudo, inclusive pedido sem clique no anúncio. **Nunca coloque os dois no mesmo card** nem diga "o anúncio gerou N pedidos" usando o número do sistema do cliente.

- Card/tabela com "Compras" = número do Meta, rotulado como tal na fonte do rodapé.
- Se quiser usar pedidos reais (ótimos para mostrar o negócio crescendo), faça um slide ou frase separada e diga a fonte ("pedidos no cardápio, fonte: Cardápio Web").

## Números

- Todo número em frase vem de `metricas`, `campanhas`, `serie` ou do que o script calcula (ticket, ROAS, custo por resultado, variação). O conferidor reclama de número que não está nos dados.
- Número externo (promoção, preço de combo, data) entra em `numeros_permitidos` com a origem anotada no seu raciocínio; só use se o usuário confirmou.
- Datas escritas como no rodapé (`30/10 a 05/11/2026`).

## Próximos passos

- Só proponha o que o usuário pode cumprir (não prometa "dobrar vendas").
- Prazo relativo (Esta semana, Próxima semana, Em duas semanas, Fim do mês), não data fixa, para o deck continuar valendo na reunião.
- Se o usuário já tem plano em andamento (ex.: fotos novas, remarketing), use-o; não invente.
