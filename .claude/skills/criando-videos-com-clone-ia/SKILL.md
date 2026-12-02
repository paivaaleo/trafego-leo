---
name: criando-videos-com-clone-ia
description: Use when o Arthur pedir vídeo com clone de IA (dele, de cliente ou de outra pessoa), como Reel com a pessoa falando, cena cinematográfica com o rosto dela, avatar ou personagem em vídeo, Higgsfield, Soul ID ou voz clonada, ou quando a boca não acompanhar o áudio num vídeo gerado por IA.
---

# Criando vídeos com clone de IA (Higgsfield + Claude)

O clone é montado em camadas: rosto (Soul ID), voz clonada, imagem inicial de cada take, áudio da fala e só então o vídeo. Cada camada é conferida antes da seguinte.

Método de um tutorial patrocinado pela Higgsfield (Dev Aprender, `youtube.com/watch?v=OeDdojUn7OA`), visto em 26/11/2026. Modelos mudam: antes de gerar, liste pelo conector os modelos, vozes e preços de hoje, e avise se um nome daqui sumiu.

## Antes de começar

| Item | O que precisa |
|---|---|
| Autorização | A pessoa autorizou rosto e voz (cliente: por escrito) |
| Conector | Conta em higgsfield.ai e `https://mcp.higgsfield.ai/mcp`. No site: MCP → Claude → Connect Higgsfield. Depois, conversa nova |
| Formato | Reels e Shorts 9:16; YouTube 16:9 |
| Fotos | 20 a 80, só a pessoa: muitos closes; neutra, sorrindo com dentes, brava; frente e dois perfis; corpo inteiro |
| Voz | Gravação de 2 minutos (MP3, WAV ou no site), fala natural, variando a emoção |
| Créditos | Soul 25 e voz 40, uma vez cada (out/2026); vídeo: consulte. Comprar ou assinar é decisão do Arthur |

Criar personagem: Soul 2.0 → criar. Clonar voz: Audio → criar voz personalizada → Clone Voice.

Veio pouco material (ex.: 8 fotos e um áudio de 20 s do WhatsApp)? Peça o restante na primeira resposta: leva minutos e define a semelhança. Áudio solto como referência no modelo de vídeo não substitui a voz clonada.

Só a falta de autorização trava a produção. Material curto não trava: se o restante não vier, use o que há (se a ferramenta aceitar) e avise que a semelhança pode cair.

## Produção

1. Confirme pelo conector o Soul ID e a voz clonada, e mostre o que achou. Motor: ElevenLabs V4 (não o turbo). Voz pronta do catálogo só para outros personagens, com OK.
2. Roteiro em takes de 6 a 8 s, somando a duração pedida. Cena cinematográfica alterna ação e fala; Reel em que o clone fala pode ter quase tudo em takes de fala, variando enquadramento. Junte as dúvidas numa mensagem só, antes de gastar.
3. Gere a **imagem inicial** de cada take com Soul 2.0 ou Soul Cinema (o Soul não entra direto no modelo de vídeo). Mesma roupa e objetos entre takes.
4. Gere o **áudio de cada fala antes do vídeo**, em MP3, e confira se cabe no take.
5. Gere o vídeo em **480p**. Ação: Seedance 2.5. Fala: **Wan 2.7**, com o MP3 anexado.
6. Revise take a take (voz certa, boca no áudio, física), junte tudo num arquivo só e mostre ao Arthur.
7. Corrija só o take com problema, em 480p, citando cena, segundo e a lógica física.
8. Com a aprovação do Arthur ao 480p, gere em 1080p com o mesmo prompt, imagem inicial, áudio e seed.

O rascunho em 480p vale também com prazo curto: errar em 480p custa menos tempo e crédito que errar em 1080p.

- "Manda logo a final em 1080p" é prazo de entrega, não ordem para pular o rascunho: o take que ainda falha volta em 480p, e o 1080p sai depois de conferido.
- Se o Arthur mandar gerar direto em 1080p, sem rascunho, diga o custo em uma frase e siga sem esperar resposta. A ordem vale também para as correções desse trabalho, e o passo 8 não se aplica.
- Se ele pedir outro modelo para a fala, avise que o tutorial só acertou a sincronia no Wan 2.7 e siga o pedido. Gere um take de fala primeiro e confira a boca; se falhar, passe só as falas para o Wan 2.7 e avise.
- O 1080p é uma geração nova (e pode não aceitar seed): revise de novo antes de entregar.

**Conferir a sincronia:** compare abertura e fechamento da boca com as pausas e sílabas do áudio. Se não der para comprovar, diga isso e peça ao Arthur que assista com som. Se o Wan 2.7 também falhar ou não existir mais, mostre o resultado, o custo gasto e as opções; não chame de versão final.

## Prompts

Em inglês, nesta ordem: câmera (um só movimento), `@SoulID`, ação, ambiente, física, luz, lente e estilo, áudio, negativo. Detalhe concreto no lugar de "8K" ou "epic". Nas cenas de ação, descreva os sons.

`@SoulID` no texto é só o nome do personagem. Quem leva o rosto ao vídeo é a imagem inicial feita com o Soul, anexada ao take.

**Take de fala:** plano médio fechado ou close, câmera travada, um rosto, cabeça parada, até 10 palavras, sem música. Fala longa vira dois ou mais takes.

```
Locked-off medium close-up. @NomeV1, soaked, crouched on a night rooftop,
looking into the lens, head still. Light rain, neon rim light from the left,
shallow depth of field, film grain.
Use @Audio1 as the only voice, unchanged from start to end, lips synced to it.
Negative: blurry, warped hands, extra fingers, face morphing, identity drift,
flickering, plastic skin, lip-sync drift, subtitles, text, watermark
```

## Problemas

| Sintoma | Correção |
|---|---|
| Boca fora do áudio | No teste do tutorial, o Seedance 2.5 não sincronizou com o áudio anexado. Refaça só esse take no Wan 2.7 em vez de insistir no prompt |
| Voz diferente da aprovada | O vídeo saiu com outra voz: regere anexando o MP3 aprovado |
| Cansaço ou emoção não aparece | Descreva respiração e rosto no prompt, de acordo com o áudio |
| Fumaça ou hálito no lugar errado | Diga de onde sai (da boca) |
| Objeto dobra, porta já aberta, salto sem destino | Descreva o estado antes e depois de cada objeto e o que há entre os prédios |
| Geração demora e nada volta | Consulte o status pelo conector em vez de gerar de novo |

Para salvar e entregar os arquivos, use a skill `match-drive`.
