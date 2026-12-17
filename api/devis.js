// Demande de devis entreprise : envoie la demande à martial@dm-consulting.io via Resend.
// Variables Vercel : RESEND_API_KEY (obligatoire), RESEND_FROM (facultatif, adresse d'un domaine vérifié
// dans Resend, ex. « DM Consulting <devis@dm-consulting.io> » ; elle active aussi la copie au prospect).

const TO = "martial@dm-consulting.io";
const FIELDS = {
  nom: 120, entreprise: 160, email: 160, telephone: 40,
  participants: 20, formule: 60, financement: 60, message: 3000,
};

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

async function send(key, body) {
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!r.ok) throw new Error(`Resend ${r.status}: ${(await r.text()).slice(0, 200)}`);
}

module.exports = async (req, res) => {
  if (req.method !== "POST") {
    res.setHeader("Allow", "POST");
    return res.status(405).json({ ok: false, error: "method" });
  }
  let data = req.body;
  if (typeof data === "string") {
    try { data = JSON.parse(data); } catch { data = {}; }
  }
  data = data || {};

  if (data.site) return res.status(200).json({ ok: true }); // champ piège rempli : robot

  const v = {};
  for (const [k, max] of Object.entries(FIELDS)) v[k] = String(data[k] || "").trim().slice(0, max);
  const missing = ["nom", "entreprise", "email"].filter((k) => !v[k]);
  if (missing.length || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.email)) {
    return res.status(400).json({ ok: false, error: "champs", missing });
  }

  const key = process.env.RESEND_API_KEY;
  if (!key) return res.status(503).json({ ok: false, error: "config" });
  const from = process.env.RESEND_FROM || "DM Consulting <onboarding@resend.dev>";

  const rows = [
    ["Nom", v.nom], ["Entreprise", v.entreprise], ["E-mail", v.email], ["Téléphone", v.telephone],
    ["Participants", v.participants], ["Formule", v.formule], ["Financement", v.financement],
  ].filter(([, x]) => x);
  const html = `<h2 style="font-family:Georgia,serif">Demande de devis</h2><table cellpadding="6">${rows
    .map(([k, x]) => `<tr><td style="color:#5B6475">${k}</td><td><b>${esc(x)}</b></td></tr>`)
    .join("")}</table>${v.message ? `<p style="white-space:pre-wrap">${esc(v.message)}</p>` : ""}`;
  const text = rows.map(([k, x]) => `${k} : ${x}`).join("\n") + (v.message ? `\n\n${v.message}` : "");

  try {
    await send(key, { from, to: [TO], reply_to: v.email, subject: `Devis PMP – ${v.entreprise} (${v.participants || "?"} participant·s)`, html, text });
    if (process.env.RESEND_FROM) {
      await send(key, {
        from, to: [v.email], reply_to: TO,
        subject: "Votre demande de devis PMP® – DM Consulting",
        text: `Bonjour ${v.nom},\n\nMerci pour votre demande. Martial K. Djomatin vous répond sous 24 h ouvrées avec un devis et, si besoin, les éléments pour votre OPCO.\n\nRécapitulatif :\n${text}\n\nDM Consulting · 06 61 85 58 28 · martial@dm-consulting.io`,
      });
    }
    return res.status(200).json({ ok: true });
  } catch (e) {
    console.error(e);
    return res.status(502).json({ ok: false, error: "envoi" });
  }
};
