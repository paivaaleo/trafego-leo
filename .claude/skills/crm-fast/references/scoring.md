# Calibração do Score

O score decide se um lead é Quente / Morno / Frio a partir das respostas do formulário. Ele SÓ funciona se os padrões de comparação casarem com os valores reais que o Meta gravou. Por isso o passo 2 (estudar a planilha) é obrigatório antes de calibrar.

## Regra de ouro: normalize antes de comparar

O Meta grava respostas com underscore no lugar de espaço e às vezes com ponto final:
- `"em_até_3_meses."`  (não `"em até 3 meses"`)
- `"sim,_já_sei_o_saldo."`
- `"acima_de_r$_8.000"`

A função tem uma helper `norm()` que resolve isso. Todos os valores passam por ela antes do regex:

```js
const norm = v => String(v||"").toLowerCase().replace(/_/g," ").replace(/\s+/g," ").trim();
```

Sintoma de que esqueceu a normalização: "Quentes: 0" com dezenas de leads. Foi o bug #3 do primeiro projeto.

## Estrutura padrão (imobiliário — ajuste por vertical)

Três eixos, 0–7 pontos. ≥5 quente, ≥3 morno, resto frio.

| Eixo | Peso | O que procurar |
|---|---|---|
| Prazo de compra | até 3 | "quero fechar agora" / "este mês" = 3; "3 meses" = 2; "6 meses" = 1 |
| Entrada / FGTS | até 2 | "já tenho / já sei o saldo / reservado" = 2; "vou usar / posso reunir" = 1 |
| Renda | até 2 | faixa alta = 2; faixa média = 1 |

O prazo pesa mais que renda de propósito: intenção de compra prevê conversão melhor que capacidade financeira isolada, e bate com o benchmark (quem responde rápido e quer fechar agora converte muito mais).

## Como calibrar pra um cliente novo

1. No passo 2, liste as PERGUNTAS reais do formulário e os VALORES de resposta possíveis (a planilha mostra os que já vieram; o formulário no Meta mostra todos).
2. Identifique quais perguntas mapeiam pra: intenção/prazo, capacidade financeira, e qualquer sinal forte de qualificação da vertical (ex.: "já tem financiamento aprovado", "é para uso próprio ou investimento").
3. Ajuste os regex de `calcularScore` pra casar com os valores reais, sempre depois de `norm()`.
4. Ajuste os textos de `porque.push(...)` pra refletir o motivo (aparece no painel do lead).

## Outras verticais

O eixo muda conforme o negócio. Exemplos:
- **Estética/saúde:** procedimento de interesse (ticket) + urgência + já é cliente.
- **Educação:** curso de interesse + quando pretende começar + forma de pagamento.
- **B2B:** cargo/porte da empresa + orçamento + timing de decisão.

Mantenha sempre 3 eixos e o teto de 7 pra os limiares (5/3) continuarem válidos, ou ajuste os limiares junto.

## Validação de dados (separado do score)

A função `validar()` marca dados suspeitos (telefone com dígitos de menos/mais, nome sem sobrenome, e-mail sem `@`/domínio). Não mexe no score — só avisa o corretor pra conferir antes de ligar. Vale pra qualquer vertical, não precisa calibrar.
