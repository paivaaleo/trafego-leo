/**
 * Função de servidor (roda no Vercel, não no navegador).
 * Recebe o evento do app SEM token, pega o token da variável de
 * ambiente META_CAPI_TOKEN e fala com o Meta. Assim o token nunca
 * chega ao navegador de quem abre a página.
 */

const PIXEL_ID = "SEU_PIXEL_ID";

async function sha256(txt) {
  if (!txt) return undefined;
  const { createHash } = await import("node:crypto");
  return createHash("sha256").update(String(txt).toLowerCase().trim()).digest("hex");
}

export default async function handler(req, res) {
  if (req.method !== "POST") {
    return res.status(405).json({ ok: false, erro: "use POST" });
  }

  const token = process.env.META_CAPI_TOKEN;
  if (!token) {
    return res.status(500).json({ ok: false, erro: "META_CAPI_TOKEN não configurado no Vercel" });
  }

  try {
    const { evento, email, telefone, empreendimento, score, id, valor } = req.body || {};
    if (!evento) return res.status(400).json({ ok: false, erro: "faltou o nome do evento" });

    const user_data = {};
    const em = await sha256(email);
    const ph = await sha256(telefone ? String(telefone).replace(/\D/g, "") : "");
    if (em) user_data.em = [em];
    if (ph) user_data.ph = [ph];

    const corpo = {
      data: [
        {
          event_name: evento,
          event_time: Math.floor(Date.now() / 1000),
          action_source: "system_generated",
          event_id: `${id || "sem-id"}-${evento}`,
          user_data,
          custom_data: {
            content_name: empreendimento || "",
            lead_score: score || "",
            ...(evento === "Purchase" ? { currency: "BRL", value: valor || 0 } : {}),
          },
        },
      ],
    };

    const r = await fetch(
      `https://graph.facebook.com/v21.0/${PIXEL_ID}/events?access_token=${token}`,
      { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) }
    );
    const j = await r.json();

    if (!r.ok) {
      return res.status(200).json({ ok: false, erro: j.error?.message || "Meta recusou" });
    }
    return res.status(200).json({ ok: true, recebidos: j.events_received || 1 });
  } catch (e) {
    return res.status(200).json({ ok: false, erro: String(e.message || e) });
  }
}
