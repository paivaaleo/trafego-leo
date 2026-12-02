# Formato do report.json

Formato do arquivo de entrada:

| Campo | Obrigatório | Descrição |
|---|---|---|
| `cliente` | sim | Nome que aparece na capa (vira MAIÚSCULAS) |
| `agencia` | não | `{nome, site, email}` do último slide; sem isso, a linha some |
| `fonte` | sim | "Meta Ads, conta <nome>"; vai no rodapé de todos os slides |
| `periodo` / `periodo_anterior` | sim | `{inicio, fim}` em AAAA-MM-DD. O anterior termina antes do atual começar |
| `resultado_rotulo` | não | "compras", "leads", "conversas" (padrão: "resultados") |
| `metricas.antes` / `.depois` | sim | Brutos: `gasto, resultados, receita, alcance, cliques, impressoes` (o que existir). ROAS, custo por resultado, ticket e CTR são calculados |
| `totais_conta` | recomendado | `{antes:{...}, depois:{...}}` com total puxado direto da conta; conferidor compara |
| `campanhas` | não | `[{nome, gasto, resultados, receita}]` do período atual; até 3 com resultado aparecem |
| `campanhas_completas` | não | `true` se a lista cobre todo o gasto (soma tem que bater) |
| `serie` | não | `{titulo, formato, confere_com, leitura, pontos:[{label, valor, grupo:"depois"}]}`, até 10 pontos |
| `criativos` | não | `[{nome, gasto, resultados, imagem_url?}]`, até 3; sem `imagem_url` a caixa fica vazia (evite) |
| `destaques` | não | Lista de até 4 métricas para os cartões (padrão: resultados, receita, custo_por_resultado, alcance) |
| `comparativo` | não | Até 5 métricas da tabela antes e depois (padrão inclui roas) |
| `numeros_permitidos` | não | Números externos citados na narrativa (ex.: "10%") |
| `narrativa` | sim | Ver `references/narrativa.md` |

Métricas válidas em `destaques`/`comparativo`: `resultados, receita, roas, custo_por_resultado, alcance, cliques, gasto, ticket, impressoes, ctr, cpc`.

Seções ausentes removem o slide correspondente (série → "Evolução"; campanhas → "Campanhas"; criativos → "Criativos"; aprendizados → "Aprendizados"; próximos passos → "Próximos passos"). Capa, resultados, antes e depois e encerramento sempre existem.
