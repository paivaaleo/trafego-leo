# Módulo 3 — Stalker de Marca (Identidade Visual)

Objetivo: extrair a identidade visual completa de um site (concorrente ou franquia) para reconstruir uma LP fiel. Nível "stalker": DOM, CSS computado, imagens.

## Passo a passo

### 1. Paleta com % de ocupação (não chutar cores)
Rodar no `javascript_tool` sobre a página do site-alvo:
```javascript
(() => {
  const rgbToHex = (rgb) => { const m = rgb.match(/\d+/g); if(!m) return null;
    const [r,g,b,a]=m.map(Number); if(a===0) return null;
    return '#'+[r,g,b].map(x=>x.toString(16).padStart(2,'0')).join('').toUpperCase(); };
  const bgArea={}, txtArea={}, fonts={};
  document.querySelectorAll('body *').forEach(el=>{
    const r=el.getBoundingClientRect(); if(r.width<2||r.height<2) return;
    const area=r.width*r.height, cs=getComputedStyle(el);
    const bg=rgbToHex(cs.backgroundColor); if(bg) bgArea[bg]=(bgArea[bg]||0)+area;
    const hasText=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
    if(hasText){ const c=rgbToHex(cs.color); if(c) txtArea[c]=(txtArea[c]||0)+area;
      const ff=cs.fontFamily.split(',')[0].replace(/["']/g,'').trim(); fonts[ff]=(fonts[ff]||0)+1; }
  });
  const top=(o,n=10)=>Object.entries(o).sort((a,b)=>b[1]-a[1]).slice(0,n)
    .map(([k,v])=>({cor:k, pct:+((v/(innerWidth*innerHeight))*100).toFixed(1)}));
  return {fundo:top(bgArea), texto:top(txtArea,6), fontes:Object.entries(fonts).sort((a,b)=>b[1]-a[1]).slice(0,5)};
})()
```

### 2. Efeitos e animações (o que dá "vida" à página)
Extrair via JS: gradientes, box-shadows (top 6), border-radius (top 6), transitions (property+duration+easing), animation-names. O **easing signature** (ex: `cubic-bezier(0.16,1,0.3,1)`) é o que replica o "feel" da marca.

### 3. Imagens oficiais
Varrer `<img>` e background-images. Para catálogos de franquia, as imagens de produto costumam estar num CDN público. Extrair src + nome do card. Baixar via `curl` no bash. Se >500KB, redimensionar pra 600-800px e quantizar (256 cores) pra ficar web-friendly.

### 4. Design brief
Consolidar num .md: paleta com %, fontes (com import do Google Fonts), sistema de efeitos, estrutura de seções observada, tabela imagem→card, e tabela "reclamação do cliente → solução". Esse brief é agnóstico de construtor (serve pra Lovable, v0, Manus, Claude Design).

## Aprendizados de campo
- A fonte real quase nunca é a óbvia — extrair, não supor.
- Franquias têm cor de marca oficial no `meta-theme-color` do HTML.
- Screenshots do site às vezes falham; o JS de extração é mais confiável.
- Entregar as imagens organizadas em pastas numeradas (01-destaque / 02-reserva) + índice, pois o Arthur sobe direto no construtor.

## Entrega de imagens no Drive
Se o Google Drive estiver conectado, criar as pastas via `Google Drive:create_file` (mimeType folder). MAS: upload de PNG via base64 inline TRUNCA (strings grandes demais) e corrompe. Preferir: (a) apresentar os arquivos via present_files pro Arthur baixar e subir manual, ou (b) subir direto no construtor (Manus/Lovable aceitam upload). Avisar o Arthur dessa limitação.
