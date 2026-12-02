# Deploy no Vercel — passo a passo pro Arthur

Entregue estes passos no chat. A parte da variável de ambiente só o Arthur consegue fazer (é a conta dele).

## Estrutura da pasta

```
crm-vercel/
├── index.html      (o app — nome PRECISA ser index.html)
└── api/
    └── capi.js     (função de servidor que guarda o token)
```

Empacote num `.zip` pra facilitar o upload (o Vercel abre o zip sozinho e reconhece a pasta `api` como função de servidor):

```bash
cd crm-vercel && zip -r ../crm-vercel.zip . -x ".*"
```

## Parte 1 — Publicar (Vercel Drop)

1. Cria conta em **vercel.com** (login com Google, grátis).
2. Vai em **vercel.com/drop**.
3. Arrasta o **crm-vercel.zip** pra dentro da página (arrasta o zip inteiro, não descompacta).
4. Escolhe o time, dá um nome ao projeto (ex.: `crm-<cliente>`).
5. **Deploy**. Em segundos sai um link tipo `crm-cliente.vercel.app`.

## Parte 2 — Token protegido (variável de ambiente)

Só necessário se for usar a Conversions API (devolver eventos pro Meta).

1. No projeto → **Settings** (menu do topo).
2. Menu da esquerda → **Environment Variables**. (Cuidado: NÃO é "Environments" no plural, que é outra coisa — ambientes de deploy. Se o layout esconder, usa o campo "Find" e digita "Environment Variables", ou procura dentro de "Build and Deployment".)
3. Adiciona:
   - **Key:** `META_CAPI_TOKEN`
   - **Value:** o token da Conversions API do cliente
   - Marca os três ambientes (Production, Preview, Development)
4. **Save**.

## Parte 3 — Republicar pra variável valer

Variável nova só entra num deploy novo:

1. **Deployments** (menu do topo).
2. No deploy mais recente → três pontinhos `...` → **Redeploy** → confirma.

## Parte 4 — Testar

1. Abre o link do Vercel, faz login.
2. Aba **Eventos Meta** → marca **"Enviar eventos ao mover leads"**.
3. Move um lead pra "Qualificado" e volta na aba.
4. Em "Envios desta sessão" deve aparecer o evento com "1 evento recebido". Se aparecer, o loop com o Meta fechou e o token está seguro no servidor.

## Limitações do Vercel Drop (avise o Arthur)

- **Cada drop cria projeto novo.** Não republica no mesmo projeto — toda atualização gera URL nova E perde a variável de ambiente configurada. Pra iterar sem trocar de link e manter o token, o caminho é conectar a um repositório no GitHub (a URL fica fixa, atualizações sobem sozinhas). Só migre pra isso quando o Arthur topar mexer com GitHub — ele costuma adiar.
- **Senha do app não protege de verdade.** Está no código-fonte. Pra travar acesso, use **Settings → Deployment Protection** (senha do próprio Vercel, barra antes de carregar a página) ou login server-side de verdade.

## Alternativa sem Vercel

Se o cliente não quiser deploy: o app abre com duplo clique no `index.html` standalone (React via CDN). Funciona tudo — kanban, score, persistência, relatório — MENOS a Conversions API, que precisa da função de servidor. Pra uso interno rápido, resolve.
