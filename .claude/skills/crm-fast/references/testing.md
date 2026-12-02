# Testar o app ANTES de entregar

No primeiro projeto entregamos um app quebrado 3 vezes seguidas porque não testamos. Nunca mais. Sempre rode ao menos a validação de sintaxe; se der, rode o teste headless.

## 1. Validação de sintaxe (sempre)

```bash
npm i -s @babel/core @babel/preset-react 2>/dev/null
node -e "
const babel=require('@babel/core'),fs=require('fs');
const h=fs.readFileSync('CAMINHO/app.html','utf8');
const m=h.match(/<script type=\"text\/babel\"[^>]*>([\s\S]*?)<\/script>/);
babel.transformSync(m[1],{presets:[['@babel/preset-react']],filename:'a.jsx'});
console.log('✓ compila');
"
```

## 2. Confirmar que a planilha lê (fora do navegador não há CORS)

```bash
curl -sL "URL_APPS_SCRIPT/exec?abas=ABA1,ABA2" | python3 -c "
import sys,json; d=json.load(sys.stdin)
por=d.get('abas',d)
for k,v in por.items(): print(k,'->','NULL' if v is None else str(len(v))+' linhas')
"
```

Se vier NULL numa aba, o nome não bate — corrija `ABAS_PADRAO`.

## 3. Teste headless completo (se Playwright disponível)

```bash
cd /home/claude && npx --yes playwright@1.47 install chromium >/dev/null 2>&1
npm i -s playwright@1.47 >/dev/null 2>&1
```

Roteiro que pega os bugs conhecidos:

```js
import { chromium } from 'playwright';
const b = await chromium.launch();
const p = await b.newPage();
const erros=[]; p.on('pageerror',e=>erros.push(e.message));

await p.goto('file:///CAMINHO/index.html');
await p.waitForTimeout(2500);
await p.locator('input').first().fill('adm');
await p.locator('input[type=password]').fill('SENHA');
await p.getByText('Entrar').click();
await p.waitForTimeout(8000);

// carga
console.log('cards:', await p.locator('.card').count());          // > 0 ?
// score (bug #3): não pode dar 0 quente com muitos leads
const resumo = await p.locator('aside').first().innerText();
console.log(resumo.match(/Quentes\s+(\d+)/)?.[0]);                // > 0 esperado
// persistência (bugs #7,#8): mover e reler
await p.locator('.card').first().click();
await p.waitForTimeout(600);
await p.locator('.painel').getByText('Contato feito').click();
await p.waitForTimeout(5000);
console.log('erros:', erros.length?erros.join('\n'):'nenhum');
await b.close();
```

Depois de mover, confira via curl que o status gravou na aba CRM_STATUS (recarregue e veja se o card continua na coluna nova). Limpe os leads de teste depois (POST com etapa "novo").

## 4. Conversions API (opcional, precisa de token)

Testa direto do navegador que o Meta aceita (não há CORS na Graph API):

```js
const r = await p.evaluate(async () => {
  const TOKEN="...", PIXEL="...";
  const sha=async t=>{const d=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(t));
    return [...new Uint8Array(d)].map(b=>b.toString(16).padStart(2,"0")).join("")};
  const res=await fetch(`https://graph.facebook.com/v21.0/${PIXEL}/events?access_token=${TOKEN}`,{
    method:"POST",headers:{"Content-Type":"application/json"},
    body:JSON.stringify({data:[{event_name:"CompleteRegistration",
      event_time:Math.floor(Date.now()/1000),action_source:"system_generated",
      event_id:"teste-1",user_data:{em:[await sha("teste@exemplo.com")]},
      custom_data:{content_name:"TESTE"}}]})});
  return {status:res.status, corpo:(await res.text()).slice(0,200)};
});
// espere status 200 e events_received: 1
```

## Regenerar o HTML standalone a partir do template

O `app-template.html` roda dentro do Claude (React já presente). Pra abrir com duplo clique, envolva com React via CDN:

```python
import re
html = open('app-template.html', encoding='utf-8').read()
estilo = re.search(r'<style>([\s\S]*?)</style>', html).group(1)
script = re.search(r'<script type="text/babel"[^>]*>([\s\S]*?)</script>', html).group(1)
out = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CRM Match</title>
<script crossorigin src="https://unpkg.com/react@18/umd/react.production.min.js"></script>
<script crossorigin src="https://unpkg.com/react-dom@18/umd/react-dom.production.min.js"></script>
<script src="https://unpkg.com/@babel/standalone@7/babel.min.js"></script>
<style>{estilo}</style></head><body>
<div id="app"></div>
<script type="text/babel" data-presets="react">
{script}
</script></body></html>'''
open('index.html','w',encoding='utf-8').write(out)
```
