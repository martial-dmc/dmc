"""Reconstruit la page Fast PMP Intégral (maquette) en page de vente complète, à partir des faits déjà validés."""
import re, pathlib

SRC = pathlib.Path("/home/claude/fastpmp/project/site")
NB = " "
CAL = "https://calendly.com/komlan-djomatin/appel-pmp-20-min"
V = "clamp(56px, 7.5vw, 104px)"
GAP = "clamp(36px, 4.5vw, 56px)"

old = (SRC / "Integral.dc.html").read_text()
boot = (SRC / "Bootcamp.dc.html").read_text()

head = boot[:boot.find("</helmet>") + 9].replace("DM Consulting — Fast PMP</title>", "DM Consulting — Fast PMP Intégral</title>")
assert "Fast PMP Intégral</title>" in head
root_open = old[old.find("</helmet>") + 9:old.find("<header")]
header = old[old.find("<header"):old.find("</header>") + 9]
footer = old[old.find("<footer"):old.find("</footer>") + 9]
sticky = re.search(r'<div class="sticky-cta".*?</div>\n', old, re.S).group(0)
tail = old[old.find("</x-dc>"):]


def section(html, sid):
    i = html.find(f'<section id="{sid}"')
    assert i > 0, sid
    return html[i:html.find("</section>", i) + 10]


faq = section(old, "faq")
sessions = section(old, "sessions").replace("border-top: 1px solid #E6E8EC;", "", 1)

i = boot.find('<div style="flex: 1 1 420px; min-width: 0; background: #FFFFFF; border-radius: 24px; padding: 28px 28px 22px;')
radar_card = boot[i:boot.find("</section>", i)].rstrip()
radar_card = radar_card[:radar_card.rfind("</div>")].rstrip()

LOGO_Q = "/_blob/767699e90ee6177a5be9b70dbfc41189"
LOGO_ATP = "/_blob/09122a52ba7631c0283e5065a076584c"
PHOTO = "/_blob/23221906ec52bce3c20609f3a6798a90"

H2 = 'style="font-family: Newsreader, serif; font-size: clamp(34px, 3.8vw, 52px); line-height: 1.1; letter-spacing: -0.8px; color: #0E1A2F;"'
H2W = 'style="font-family: Newsreader, serif; font-size: clamp(34px, 3.8vw, 52px); line-height: 1.1; letter-spacing: -0.8px;"'
EYE = 'style="margin: 0 0 20px; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #5B6475;"'
INK = 'style="background: #0E1A2F; color: #FFFFFF; text-decoration: none; padding: 17px 28px; border-radius: 999px; font-weight: 500; font-size: 16px;"'
LINE = 'style="color: #0E1A2F; text-decoration: none; padding: 16px 28px; border-radius: 999px; font-weight: 500; font-size: 16px; border: 1px solid #C9CED8;"'


def crow(k, v):
    return f'<div style="display: flex; justify-content: space-between; gap: 16px; padding: 13px 0; border-top: 1px solid #EEF0F3;"><span style="color: #5B6475;">{k}</span><span style="text-align: right;">{v}</span></div>'


def obstacle(q, a):
    return (f'<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 6px 32px; padding: 20px 0; border-top: 1px solid #E6E8EC;">'
            f'<span style="font-size: 16px; color: #5B6475;">{q}</span><span style="font-size: 16px; font-weight: 500; color: #0E1A2F;">{a}</span></div>')


def step(when, title, text, last=False):
    pr = "0" if last else "24px"
    return (f'<div style="padding: 28px {pr} 0 0;"><div style="font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase; color: #9A5208;">{when}</div>'
            f'<h3 style="font-family: Newsreader, serif; font-size: 24px; color: #0E1A2F; margin-top: 12px;">{title}</h3>'
            f'<p style="margin: 10px 0 0; font-size: 15px; line-height: 1.6; color: #5B6475;">{text}</p></div>')


def inc(label, last=False):
    bb = " border-bottom: 1px solid rgba(255,255,255,.14);" if last else ""
    return f'<div style="padding: 15px 0; border-top: 1px solid rgba(255,255,255,.14);{bb}">{label}</div>'


def rule(big, text, last=False):
    pr = "0" if last else "16px"
    return (f'<div style="padding: 20px {pr} 0 0; font-size: 14px; line-height: 1.55; color: #5B6475;">'
            f'<span style="display: block; font-family: Newsreader, serif; font-size: 22px; color: #0E1A2F;">{big}</span>{text}</div>')


def dom(title, pct, text):
    p = f' <span style="color: #9A5208;">· {pct}</span>' if pct else ""
    return (f'<div style="background: #F4F5F7; border-radius: 18px; padding: 24px;"><div style="font-weight: 600; color: #0E1A2F;">{title}{p}</div>'
            f'<p style="margin: 10px 0 0; font-size: 15px; line-height: 1.65; color: #5B6475;">{text}</p></div>')


def obj(n, t):
    return (f'<div style="display: flex; gap: 16px; padding: 14px 0; border-top: 1px solid #E6E8EC; font-size: 16px; line-height: 1.5;">'
            f'<span style="font-family: Newsreader, serif; color: #9A5208;">{n}</span><span>{t}</span></div>')


def fig(quote, name, role):
    ini = "".join(w[0] for w in name.replace(".", "").split())[:2].upper()
    return (f'<figure style="margin: 0; border-top: 1px solid #C9CED8; padding-top: 24px;"><blockquote style="margin: 0; font-family: Newsreader, serif; font-size: 21px; line-height: 1.45; color: #0E1A2F;">« {quote} »</blockquote>'
            f'<figcaption style="margin-top: 16px; font-size: 14px; color: #5B6475; display: flex; align-items: center; gap: 12px;">'
            f'<span aria-hidden="true" style="flex: none; width: 40px; height: 40px; border-radius: 50%; background: #FFFFFF; color: #0E1A2F; display: inline-flex; align-items: center; justify-content: center; font-weight: 600; font-size: 13px; letter-spacing: .5px;">{ini}</span>'
            f'<span><span style="color: #0E1A2F; font-weight: 600;">{name}</span><br><span style="font-size: 13px;">{role}</span></span></figcaption></figure>')


def info(k, v, first=False):
    bt = "" if first else " border-top: 1px solid #D9DDE4;"
    return f'<div style="padding: 18px 0;{bt}"><div style="font-size: 13px; color: #636B7D;">{k}</div><div style="font-size: 15px; line-height: 1.6; margin-top: 6px;">{v}</div></div>'


anchor = '''<nav class="anchor-nav" aria-label="Sommaire de la page" style="position: sticky; top: 0; z-index: 40; background: rgba(255,255,255,.96); backdrop-filter: blur(8px); border-bottom: 1px solid #E6E8EC; padding: 0 24px;">
<div style="max-width: 1240px; margin: 0 auto; display: flex; align-items: center; justify-content: space-between; gap: 24px;">
<div class="anchor-links" style="display: flex; gap: 28px; font-size: 14px; font-weight: 500; overflow-x: auto; white-space: nowrap; scrollbar-width: none;">''' + "".join(
    f'<a href="#{i}" style="text-decoration: none; color: #3D4659; padding: 16px 0; flex: none;">{t}</a>'
    for i, t in [("cle-en-main", "Clé en main"), ("parcours", "Parcours"), ("inclus", "Inclus"), ("garantie", "Garantie"), ("programme", "Programme"), ("sessions", "Session"), ("infos", "Infos pratiques"), ("faq", "FAQ")]
) + f'''</div>
<a class="btn-ink anchor-cta" href="{CAL}" style="flex: none; background: #0E1A2F; color: #FFFFFF; text-decoration: none; padding: 9px 18px; border-radius: 999px; font-weight: 500; font-size: 14px;">Réserver un appel</a>
</div>
</nav>
'''

body = f'''
<section style="padding: clamp(40px, 5vw, 56px) 24px clamp(56px, 7vw, 88px);">
<div style="max-width: 1240px; margin: 0 auto;">
<p style="margin: 0; font-size: 14px; color: #636B7D;"><a href="Formules.dc.html" style="color: #5B6475;">Candidats PMP</a> · Fast PMP Intégral</p>
<div style="display: flex; flex-wrap: wrap; gap: 56px 72px; align-items: center; margin-top: 40px;">
<div style="flex: 1 1 600px; min-width: 0;">
<p style="margin: 0 0 24px; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9A5208;">Fast PMP Intégral · La certification PMP® clé en main</p>
<h1 style="font-family: Newsreader, serif; font-size: clamp(38px, 4.2vw, 58px); line-height: 1.08; letter-spacing: -1px; color: #0E1A2F;">De la formation à l'examen PMP®, en <em style="font-style: italic;">8{NB}semaines</em>. Nous nous occupons de tout.</h1>
<p style="margin: 28px 0 0; font-size: 19px; line-height: 1.65; color: #5B6475; max-width: 600px;">Les 35{NB}heures de formation exigées par le PMI, votre adhésion, votre dossier, la préparation et l'examen, dans un seul parcours. Vous n'avez qu'une chose à faire : vous rendre disponible.</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 36px;">
<a class="btn-ink" href="{CAL}" {INK}>Réserver un appel</a>
<a class="btn-line" href="#inclus" {LINE}>Voir ce qui est inclus</a>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 20px 32px; align-items: center; margin-top: 44px; font-size: 14px; color: #5B6475;">
<span style="display: flex; align-items: center; gap: 10px;"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#0E1A2F" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2l8 4v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10V6l8-4z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg><span style="color: #0E1A2F; font-weight: 600;">Certifié ou remboursé</span></span>
<span style="display: flex; align-items: center; gap: 10px;"><img src="{LOGO_ATP}" alt="PMI Authorized Training Partner" style="width: 36px; height: 36px;"><span>Authorized Training Partner du PMI®</span></span>
<span style="display: flex; align-items: center; gap: 10px;"><img src="{LOGO_Q}" alt="Qualiopi, processus certifié, République française" style="height: 34px; width: auto;"><span>Actions de formation</span></span>
</div>
</div>
<div style="flex: 1 1 380px; min-width: 0;">
<div style="border: 1px solid #E6E8EC; border-radius: 24px; padding: 36px; box-shadow: 0 30px 60px -30px rgba(14,26,47,.18);">
<p style="margin: 0; font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase; color: #9A5208;">Prochaine session</p>
<div style="font-family: Newsreader, serif; font-size: 36px; color: #0E1A2F; margin-top: 10px;">Lundi 15 février 2027</div>
<div style="margin-top: 24px; font-size: 15px;">
{crow("Durée", "8" + NB + "semaines, jusqu'au 9 avril")}
{crow("Format", "5 journées à distance, puis le soir")}
{crow("Volume", "45" + NB + "h de formation en direct")}
{crow("Groupe", "6 participants maximum")}
</div>
<div style="background: #FBF3EA; border-radius: 12px; padding: 14px 16px; font-size: 14px; line-height: 1.5; color: #6B3E12; margin-top: 8px;">Adhésion au PMI et frais d'examen inclus dans le prix.</div>
<div style="margin-top: 24px;"><span style="font-family: Newsreader, serif; font-size: 44px; color: #0E1A2F;">4{NB}999{NB}€</span><span style="font-size: 15px; color: #5B6475;"> TTC</span></div>
<div style="font-size: 14px; color: #5B6475; margin-top: 4px;">Tout compris · employeur, OPCO, France Travail (AIF) ou vous-même</div>
<a class="btn-ink" href="{CAL}" style="display: block; text-align: center; margin-top: 20px; background: #0E1A2F; color: #FFFFFF; text-decoration: none; padding: 16px; border-radius: 999px; font-weight: 500;">Réserver un appel</a>
</div>
</div>
</div>
</div>
</section>

{anchor}
<section id="cle-en-main" style="padding: {V} 24px;">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 40px 72px;">
<div style="flex: 1 1 400px; min-width: 0;">
<p {EYE}>Clé en main</p>
<h2 {H2}>Chaque obstacle du PMP®, et ce qui le règle.</h2>
<p style="margin: 22px 0 0; font-size: 17px; line-height: 1.7; color: #5B6475;">Le PMP® ne se joue pas seulement à l'examen. Il faut d'abord justifier de 35{NB}heures de formation, adhérer au PMI et faire accepter son dossier. L'Intégral prend tout cela en charge.</p>
</div>
<div style="flex: 1 1 560px; min-width: 0; border-bottom: 1px solid #E6E8EC;">
{obstacle("« Il me faut 35" + NB + "heures de formation. »", "Formation de 35" + NB + "h en direct, attestation remise")}
{obstacle("« L'adhésion au PMI, je ne sais pas faire. »", "Adhésion faite avec vous, incluse pour 1 an")}
{obstacle("« Le dossier me fait peur, l'audit encore plus. »", "Dossier rédigé pour vous, soutien en cas d'audit")}
{obstacle("« Comment réviser avec mon agenda ? »", "20" + NB + "min par jour, 2 séances d'1" + NB + "h le soir par semaine")}
{obstacle("« Qui réserve et paie l'examen ? »", "Frais d'examen réglés, date réservée pour vous")}
{obstacle("« Et si j'échoue ? »", "Remboursement et repassage payé, si vous suivez le plan")}
</div>
</div>
</section>

<section id="parcours" style="padding: {V} 24px; background: #F4F5F7;">
<div style="max-width: 1240px; margin: 0 auto;">
<p {EYE}>Votre parcours</p>
<h2 {H2}>8{NB}semaines, quatre étapes.</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 230px), 1fr)); margin-top: {GAP}; border-top: 1px solid #C9CED8;">
{step("Semaine 1", "Formation de 35" + NB + "h", "5 journées à distance sur Teams, du 15 au 19 février. Vous recevez votre attestation.")}
{step("Semaine 2", "Démarches PMI", "Adhésion faite avec vous, dossier rédigé pour vous. Vous démarrez les 20" + NB + "min d'entraînement par jour.")}
{step("Semaines 3 à 6", "Le bootcamp Fast PMP", "2 séances d'1" + NB + "h en direct par semaine, un examen blanc par semaine, en groupe de 6.")}
{step("Semaines 7 et 8", "L'examen", "Vous passez l'examen dès 80" + NB + "% à l'examen blanc. Nous réservons la date et vous suivons jusqu'au jour J.", True)}
</div>
</div>
</section>

<section id="radar" style="padding: {V} 24px;">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 64px; align-items: center;">
<div style="flex: 1 1 440px; min-width: 0;">
<p {EYE}>Votre radar de diagnostic</p>
<h2 {H2}>Vous y allez quand les chiffres disent que vous êtes prêt.</h2>
<div style="margin-top: 32px; font-size: 16px; line-height: 1.6;">
<div style="padding: 16px 0; border-top: 1px solid #C9CED8;"><strong style="font-weight: 600; color: #0E1A2F;">8 axes, ceux de l'examen 2026.</strong> <span style="color: #5B6475;">Chaque examen blanc et chaque entraînement met votre radar à jour.</span></div>
<div style="padding: 16px 0; border-top: 1px solid #C9CED8;"><strong style="font-weight: 600; color: #0E1A2F;">Comparé au seuil de 80{NB}% et à la moyenne de votre promo.</strong> <span style="color: #5B6475;">Un code couleur indique ce qui est acquis, fragile ou à retravailler.</span></div>
<div style="padding: 16px 0; border-top: 1px solid #C9CED8; border-bottom: 1px solid #C9CED8;"><strong style="font-weight: 600; color: #0E1A2F;">Un clic sur un axe affiche vos questions ratées.</strong> <span style="color: #5B6475;">Vous pouvez les refaire aussitôt, et les séances en direct portent sur vos points faibles.</span></div>
</div>
</div>
{radar_card.replace("background: #FFFFFF; border-radius: 24px; padding: 28px 28px 22px;", "background: #FFFFFF; border: 1px solid #E6E8EC; border-radius: 24px; padding: 28px 28px 22px;", 1)}
</div>
</section>

<section id="inclus" style="padding: {V} 24px; background: #0E1A2F; color: #FFFFFF;">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 56px 72px;">
<div style="flex: 1 1 560px; min-width: 0;">
<p style="margin: 0 0 20px; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9AA5BC;">Tout ce qui est inclus</p>
<h2 {H2W}>Un seul prix, rien à ajouter.</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 250px), 1fr)); gap: 0 40px; margin-top: 40px; font-size: 16px; line-height: 1.45;">
{inc("Formation de 35" + NB + "h, attestation remise")}
{inc("Adhésion au PMI, 1 an")}
{inc("Frais d'examen réglés, date réservée")}
{inc("Dossier PMI rédigé pour vous : vous le relisez et le validez")}
{inc("Soutien en cas d'audit du dossier")}
{inc("8 séances d'1" + NB + "h en direct, avec replays")}
{inc("Suivi individuel : 2 × 1" + NB + "h, réponse sous 24" + NB + "h")}
{inc("Plateforme : plus de 10" + NB + "000 questions")}
{inc("Radar de diagnostic sur les 8 axes de l'examen")}
{inc("20" + NB + "min d'entraînement guidé par jour")}
{inc("4 examens blancs, de 1" + NB + "h à 4" + NB + "h", True)}
{inc("Certifié ou remboursé", True)}
</div>
<p style="margin: 28px 0 0; font-size: 15px; line-height: 1.7; color: #C5CDDD;"><strong style="font-weight: 600; color: #FFFFFF;">4 bonus offerts :</strong> anti-stress et timing du jour J, Programme PMP en entreprise (18{NB}PDU), profil LinkedIn réécrit, carte cadeau de 100{NB}€.</p>
</div>
<div style="flex: 1 1 380px; min-width: 0; display: flex; flex-direction: column; justify-content: center;">
<div style="background: #FFFFFF; color: #1D2433; border-radius: 24px; padding: 44px 40px;">
<div style="font-size: 14px; color: #5B6475;">Prix tout compris</div>
<div style="font-family: Newsreader, serif; font-size: 72px; line-height: 1; color: #0E1A2F; margin-top: 8px;">4{NB}999{NB}€</div>
<div style="font-size: 14px; color: #5B6475; margin-top: 8px;">TTC · 35{NB}h de formation, préparation, adhésion PMI (1 an) et examen</div>
<div style="margin-top: 28px; display: flex; flex-direction: column; gap: 12px; font-size: 15px; line-height: 1.5;">
<span style="padding-top: 12px; border-top: 1px solid #EEF0F3;">Financement : employeur, OPCO ou France Travail (AIF)</span>
<span style="padding-top: 12px; border-top: 1px solid #EEF0F3;">Ou par vous-même : paiement en plusieurs fois possible, parlons-en</span>
<span style="padding-top: 12px; border-top: 1px solid #EEF0F3;">Non éligible au CPF</span>
<a href="Bootcamp.dc.html" style="padding-top: 12px; border-top: 1px solid #EEF0F3; color: #1D2433; text-decoration: none;">Vous avez déjà vos 35{NB}heures ? <strong style="font-weight: 600;">Fast PMP</strong> suffit, à 1{NB}199{NB}€. <span style="color: #9A5208; font-weight: 600;">Voir Fast PMP →</span></a>
</div>
<a class="btn-ink" href="{CAL}" style="display: block; text-align: center; margin-top: 28px; background: #0E1A2F; color: #FFFFFF; text-decoration: none; padding: 17px; border-radius: 999px; font-weight: 500;">Réserver un appel</a>
<p style="margin: 14px 0 0; text-align: center; font-size: 14px; line-height: 1.5; color: #5B6475;">20{NB}minutes pour vérifier votre éligibilité et votre financement.</p>
</div>
</div>
</div>
</section>

<section id="garantie" style="padding: {V} 24px;">
<div style="max-width: 900px; margin: 0 auto; text-align: center;">
<svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#0E1A2F" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2l8 4v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10V6l8-4z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>
<h2 style="font-family: Newsreader, serif; font-size: clamp(34px, 3.8vw, 52px); line-height: 1.1; letter-spacing: -0.8px; color: #0E1A2F; margin-top: 20px;">Certifié ou remboursé.</h2>
<p style="margin: 22px auto 0; font-size: 18px; line-height: 1.7; color: #5B6475; max-width: 680px;">Vous suivez le plan et vous échouez à l'examen ? Nous vous remboursons les 4{NB}999{NB}€, nous payons votre repassage et nous vous accompagnons jusqu'à votre certification. Et pendant les 7{NB}jours qui suivent le démarrage, vous pouvez changer d'avis : nous vous remboursons sans condition.</p>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 190px), 1fr)); margin-top: 48px; text-align: left; border-top: 1px solid #E6E8EC;">
{rule("80" + NB + "%", "des séances suivies, en direct ou en replay")}
{rule("5 jours sur 7", "vos 20" + NB + "min d'entraînement")}
{rule("4 sur 4", "examens blancs faits")}
{rule("14 jours", "pour passer l'examen, dès 80" + NB + "% à l'examen blanc", True)}
</div>
</div>
</section>

<section id="programme" style="padding: {V} 24px; border-top: 1px solid #E6E8EC;">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 48px 72px;">
<div style="flex: 1 1 420px; min-width: 0;">
<p {EYE}>Programme</p>
<h2 {H2}>Les trois domaines de l'examen 2026, et vos démarches.</h2>
<h3 style="font-family: Newsreader, serif; font-size: 26px; color: #0E1A2F; margin-top: 40px;">Objectifs pédagogiques</h3>
<p style="margin: 12px 0 14px; font-size: 15px; color: #5B6475;">À l'issue de la formation, vous serez capable de :</p>
{obj(1, "valider les 35" + NB + "h de formation exigées par le PMI")}
{obj(2, "constituer et faire valider votre dossier d'éligibilité PMI")}
{obj(3, "maîtriser les 3 domaines de l'examen : Personnes, Processus, Environnement commercial")}
{obj(4, "répondre aux questions situationnelles en approche prédictive, agile et hybride")}
{obj(5, "atteindre 80" + NB + "% aux examens blancs et réussir l'examen au premier passage")}
<div style="border-top: 1px solid #E6E8EC;"></div>
</div>
<div style="flex: 1 1 520px; min-width: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 240px), 1fr)); gap: 16px; align-content: start;">
{dom("Démarches PMI", "", "Adhésion, dossier d'éligibilité, inscription et réservation de l'examen.")}
{dom("Personnes", "33" + NB + "%", "Vision commune, leadership de l'équipe, conflits, parties prenantes, communication, transfert de connaissances.")}
{dom("Processus", "41" + NB + "%", "Plan intégré, périmètre, valeur, ressources, achats, finances, qualité, planning, avancement, clôture.")}
{dom("Environnement commercial", "26" + NB + "%", "Gouvernance, conformité, changements, risques, obstacles, amélioration continue.")}
</div>
</div>
</section>

<section id="formateur" style="padding: {V} 24px; background: #0E1A2F; color: #FFFFFF;">
<div style="max-width: 1120px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 40px 64px; align-items: center;">
<div style="flex: 0 0 auto; display: flex; flex-direction: column; align-items: center; text-align: center; margin: 0 auto;">
<img src="{PHOTO}" alt="Martial K. Djomatin, PMP®" style="width: 180px; height: 180px; max-width: 100%; border-radius: 50%; object-fit: cover; display: block; box-shadow: 0 0 0 6px rgba(255,255,255,.08);">
<div style="margin-top: 18px; font-family: Newsreader, serif; font-size: 20px;">Martial K. Djomatin</div>
<div style="margin-top: 4px; font-size: 14px; color: #9AA5BC;">PMP® · Fondateur de DM Consulting</div>
</div>
<div style="flex: 1 1 520px; min-width: 0;">
<p style="margin: 0 0 16px; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9AA5BC;">Votre formateur</p>
<h2 style="font-family: Newsreader, serif; font-size: clamp(26px, 2.8vw, 36px); line-height: 1.2; letter-spacing: -0.4px;">« J'ai vu trop de chefs de projet brillants échouer au PMP® par manque de méthode, pas de compétence. »</h2>
<p style="margin: 18px 0 0; font-size: 16px; line-height: 1.7; color: #C5CDDD; max-width: 640px;">Ex-responsable opérationnel du Groupe SII, 95{NB}consultants pilotés pour Bouygues Telecom, formateur PMP® pour de grands organismes.</p>
<a href="Accueil.dc.html#fondateur" style="display: inline-block; margin-top: 20px; color: #FFFFFF; font-weight: 600; font-size: 15px;">En savoir plus sur Martial →</a>
</div>
</div>
</section>

<section id="resultats" style="padding: {V} 24px; background: #F4F5F7;">
<div style="max-width: 1240px; margin: 0 auto;">
<div style="display: flex; flex-wrap: wrap; gap: 32px 72px; align-items: flex-end;">
<div style="flex: 1 1 520px; min-width: 0;">
<p {EYE}>Résultats</p>
<h2 {H2}>Une nouvelle formule, sur une méthode qui a fait ses preuves.</h2>
</div>
<p style="flex: 1 1 420px; min-width: 0; margin: 0; font-size: 16px; line-height: 1.7; color: #5B6475;">L'Intégral ouvre en février 2027 : ses premiers résultats seront publiés après cette session. Ses semaines 3 à 6 sont le bootcamp Fast PMP, dont <strong style="font-weight: 600; color: #0E1A2F;">98{NB}% des participants ont réussi l'examen au premier passage</strong> entre 2024 et 2026.</p>
</div>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 300px), 1fr)); gap: 32px; margin-top: {GAP};">
{fig("Passed above target. Au-delà de ça, je me suis passionné pour le sujet.", "Johnny D.", "Fast PMP · PMP® Above Target")}
{fig("J'ai passé l'examen PMP ce matin, et je l'ai eu !", "Pauline C.", "Fast PMP · PMP® Above Target dans les 3 domaines")}
{fig("Son expertise, sa pédagogie et sa disponibilité m'ont beaucoup apporté.", "Ousmane D.", "PMP®, décembre 2026")}
</div>
</div>
</section>

{sessions}

<section id="infos" style="padding: 0 24px {V};">
<div style="max-width: 1240px; margin: 0 auto;">
<p {EYE}>Informations pratiques</p>
<h2 style="font-family: Newsreader, serif; font-size: clamp(32px, 3.4vw, 46px); line-height: 1.1; color: #0E1A2F;">Tout ce qu'il faut savoir avant de vous inscrire.</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); gap: 24px; margin-top: 48px;">
<div style="background: #F4F5F7; border-radius: 22px; padding: 14px 32px 20px; align-self: start;">
{info("Pour qui", "Chefs de projet, PMO et managers qui visent le PMP® et n'ont pas encore leurs 35" + NB + "heures de formation.", True)}
{info("Prérequis", "Conditions d'expérience du PMI, vérifiées ensemble avant l'inscription.")}
{info("Durée et format", "45" + NB + "h sur 8" + NB + "semaines : 5 journées à distance, puis 8 séances d'1" + NB + "h en direct le soir.")}
{info("Délai d'accès", "Session du 15 février au 9 avril 2027, 6 places.")}
{info("Méthodes mobilisées", "Formation en direct, révisions, plateforme d'entraînement, fiches et vidéos, suivi individuel.")}
</div>
<div style="background: #F4F5F7; border-radius: 22px; padding: 14px 32px 20px; align-self: start;">
{info("Modalités d'évaluation", "Diagnostic de départ, entraînement quotidien, 4 examens blancs, examen officiel PMI.", True)}
{info("Tarif et financement", "4" + NB + "999" + NB + "€ TTC tout compris. Par votre employeur, son OPCO, France Travail (AIF), ou par vous-même. Paiement en plusieurs fois possible : parlons-en. Non éligible au CPF.")}
{info("Accessibilité", "Le parcours peut être adapté : contactez notre référent handicap, Martial K. Djomatin.")}
{info("Résultats", "Nouvelle formation : premiers résultats publiés après la session de février 2027. Pour référence, Fast PMP : 98" + NB + "% de réussite au premier passage (2024-2026).")}
{info("Contact", "martial@dm-consulting.io · 06" + NB + "61" + NB + "85" + NB + "58" + NB + "28")}
</div>
</div>
</div>
</section>

{faq}

'''
out = head + root_open + header + "\n" + body + footer + "\n\n" + sticky + "</div>\n" + tail
(SRC / "Integral.dc.html").write_text(out)
print("ok", len(out))
