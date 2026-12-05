"""Génère la page de détail Fast PMP Essentiel (maquette) à partir des blocs des autres pages."""
import re, pathlib

SRC = pathlib.Path("/home/claude/fastpmp/project/site")
NB = " "
PAY = "https://buy.stripe.com/fZu3cw5YFdctbgna1S9fW00"
CAL = "https://calendly.com/komlan-djomatin/appel-pmp-20-min"
DIAG = "https://pmp.dm-consulting.io/diagnostic?src=site"
V = "clamp(56px, 7.5vw, 104px)"

boot = (SRC / "Bootcamp.dc.html").read_text()
form = (SRC / "Formules.dc.html").read_text()

head = boot[:boot.find("</helmet>") + 9].replace("DM Consulting — Fast PMP</title>", "DM Consulting — Fast PMP Essentiel</title>")
assert "Fast PMP Essentiel</title>" in head
root_open = boot[boot.find("</helmet>") + 9:boot.find("<header")]
header = form[form.find("<header"):form.find("</header>") + 9].replace(' class="hdr-sticky"', "")
footer = boot[boot.find("<footer"):boot.find("</footer>") + 9]
tail = boot[boot.find("</x-dc>"):]

# carte radar (illustration) reprise de la page Fast PMP
i = boot.find('<div style="flex: 1 1 420px; min-width: 0; background: #FFFFFF; border-radius: 24px; padding: 28px 28px 22px;')
j = boot.find("</section>", i)
radar_card = boot[i:j].rstrip()
assert radar_card.endswith("</div>\n</div>") or radar_card.endswith("</div></div>") or True
radar_card = radar_card[:radar_card.rfind("</div>")].rstrip()  # retire la fermeture du conteneur flex
radar_card = radar_card.replace("Moyenne de la promo", "Moyenne du groupe").replace("moyenne de la promo", "moyenne du groupe")

H2 = 'style="font-family: Newsreader, serif; font-size: clamp(34px, 3.8vw, 52px); line-height: 1.1; letter-spacing: -0.8px; color: #0E1A2F;"'
EYE = 'style="margin: 0 0 20px; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #5B6475;"'
INK = 'style="background: #0E1A2F; color: #FFFFFF; text-decoration: none; padding: 17px 28px; border-radius: 999px; font-weight: 500; font-size: 16px;"'
LINE = 'style="color: #0E1A2F; text-decoration: none; padding: 16px 28px; border-radius: 999px; font-weight: 500; font-size: 16px; border: 1px solid #C9CED8;"'


def faq(q, a):
    return (f'<details style="border-bottom: 1px solid #C9CED8; padding: 24px 0;"><summary style="display: flex; justify-content: space-between; gap: 16px; font-size: 18px; font-weight: 500; color: #0E1A2F;">{q}'
            f'<span class="plus" style="font-size: 24px; font-weight: 300; transition: transform .2s;">+</span></summary><p style="margin: 14px 0 0; font-size: 16px; line-height: 1.7; color: #5B6475;">{a}</p></details>')


def item(n, title, text):
    return (f'<div style="border-top: 1px solid #0E1A2F; padding-top: 24px;">\n<div style="font-size: 13px; letter-spacing: 1.5px; color: #9A5208; margin-bottom: 10px;">0{n}</div>\n'
            f'<h3 style="font-family: Newsreader, serif; font-size: 26px; color: #0E1A2F;">{title}</h3>\n'
            f'<p style="margin: 12px 0 0; font-size: 16px; line-height: 1.7; color: #5B6475;">{text}</p>\n</div>')


def row(label, a, b):
    return (f'<div class="cmp-row" style="display: grid; grid-template-columns: 1fr 1.2fr 1.2fr; gap: 24px; padding: 16px 0; border-bottom: 1px solid #EEF0F3;">'
            f'<span style="color: #5B6475;">{label}</span><span>{a}</span><span>{b}</span></div>')


def info(k, v, first=False):
    bt = "" if first else " border-top: 1px solid #D9DDE4;"
    return f'<div style="padding: 18px 0;{bt}"><div style="font-size: 13px; color: #636B7D;">{k}</div><div style="font-size: 15px; line-height: 1.6; margin-top: 6px;">{v}</div></div>'


body = f'''
<section style="padding: clamp(40px, 5vw, 56px) 24px clamp(56px, 7vw, 88px);">
<div style="max-width: 1240px; margin: 0 auto;">
<p style="margin: 0; font-size: 14px; color: #636B7D;"><a href="Formules.dc.html" style="color: #5B6475;">Candidats PMP</a> · Fast PMP Essentiel</p>
<div style="display: flex; flex-wrap: wrap; gap: 56px 72px; align-items: center; margin-top: 40px;">
<div style="flex: 1 1 560px; min-width: 0;">
<p style="margin: 0 0 24px; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9A5208;">Fast PMP Essentiel · Pour s'entraîner seul, avec un cadre</p>
<h1 style="font-family: Newsreader, serif; font-size: clamp(38px, 4.2vw, 58px); line-height: 1.08; letter-spacing: -1px; color: #0E1A2F;">3{NB}mois pour vous entraîner au PMP®, <em style="font-style: italic;">à votre rythme</em>.</h1>
<p style="margin: 28px 0 0; font-size: 19px; line-height: 1.65; color: #5B6475; max-width: 580px;">Vous avez déjà vos 35{NB}heures de formation et vous voulez réviser seul. L'Essentiel vous donne la plateforme Fast PMP, son radar de diagnostic et 2{NB}séances collectives par mois.</p>
<div style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 36px;">
<a class="btn-ink" href="{PAY}" {INK}>S'inscrire à l'Essentiel</a>
<a class="btn-line" href="{DIAG}" {LINE}>Tester mon niveau gratuitement</a>
</div>
<p style="margin: 16px 0 0; font-size: 13px; color: #636B7D;">En vous inscrivant, vous acceptez nos conditions générales de vente.</p>
</div>
<div style="flex: 1 1 360px; min-width: 0;">
<div style="border: 1px solid #E6E8EC; border-radius: 24px; padding: 36px; box-shadow: 0 30px 60px -30px rgba(14,26,47,.18);">
<p style="margin: 0; font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase; color: #9A5208;">Accès 3{NB}mois</p>
<div style="margin-top: 12px;"><span style="font-family: Newsreader, serif; font-size: 56px; line-height: 1; color: #0E1A2F;">350{NB}€</span><span style="font-size: 15px; color: #5B6475;"> TTC</span></div>
<div style="margin-top: 24px; font-size: 15px;">
<div style="display: flex; justify-content: space-between; gap: 16px; padding: 13px 0; border-top: 1px solid #EEF0F3;"><span style="color: #5B6475;">Plateforme</span><span>3{NB}mois d'accès</span></div>
<div style="display: flex; justify-content: space-between; gap: 16px; padding: 13px 0; border-top: 1px solid #EEF0F3;"><span style="color: #5B6475;">Séances collectives</span><span>2 × 1{NB}h par mois</span></div>
<div style="display: flex; justify-content: space-between; gap: 16px; padding: 13px 0; border-top: 1px solid #EEF0F3;"><span style="color: #5B6475;">Examens blancs</span><span>4, de 1{NB}h à 4{NB}h</span></div>
<div style="display: flex; justify-content: space-between; gap: 16px; padding: 13px 0; border-top: 1px solid #EEF0F3;"><span style="color: #5B6475;">Démarrage</span><span>Quand vous voulez</span></div>
</div>
<div style="background: #FBF3EA; border-radius: 12px; padding: 14px 16px; font-size: 14px; line-height: 1.5; color: #6B3E12; margin-top: 8px;">Vous passez à Fast PMP dans les 30{NB}jours ? Les 350{NB}€ sont déduits de son prix.</div>
<a class="btn-ink" href="{PAY}" style="display: block; text-align: center; margin-top: 20px; background: #0E1A2F; color: #FFFFFF; text-decoration: none; padding: 16px; border-radius: 999px; font-weight: 500;">S'inscrire à l'Essentiel</a>
</div>
</div>
</div>
</div>
</section>

<section id="contenu" style="padding: {V} 24px; background: #F4F5F7;">
<div style="max-width: 1240px; margin: 0 auto;">
<p {EYE}>Ce que vous recevez</p>
<h2 {H2}>Tout pour vous entraîner, rien de superflu.</h2>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 48px; margin-top: clamp(36px, 4.5vw, 56px);">
{item(1, "La plateforme, 3" + NB + "mois", "Plus de 10" + NB + "000 questions au format de l'examen 2026, classées par domaine, avec une explication pour chaque réponse.")}
{item(2, "20" + NB + "minutes par jour", "Un entraînement guidé quotidien, centré sur vos points faibles. Vous avancez sans avoir à décider quoi réviser.")}
{item(3, "4 examens blancs", "De 1" + NB + "h à 4" + NB + "h, en conditions réelles : minuteur, calculatrice d'examen, correction détaillée.")}
{item(4, "2 séances par mois", "Deux séances collectives d'1" + NB + "h en direct chaque mois, pour poser vos questions et corriger les erreurs les plus fréquentes.")}
</div>
</div>
</section>

<section id="radar" style="padding: {V} 24px;">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 64px; align-items: center;">
<div style="flex: 1 1 440px; min-width: 0;">
<p {EYE}>Votre radar de diagnostic</p>
<h2 {H2}>Vous savez toujours quoi travailler.</h2>
<div style="margin-top: 32px; font-size: 16px; line-height: 1.6;">
<div style="padding: 16px 0; border-top: 1px solid #C9CED8;"><strong style="font-weight: 600; color: #0E1A2F;">8 axes, ceux de l'examen 2026.</strong> <span style="color: #5B6475;">Chaque examen blanc et chaque entraînement met votre radar à jour.</span></div>
<div style="padding: 16px 0; border-top: 1px solid #C9CED8;"><strong style="font-weight: 600; color: #0E1A2F;">Un seuil clair : 80{NB}%.</strong> <span style="color: #5B6475;">Un code couleur indique ce qui est acquis, fragile ou à retravailler.</span></div>
<div style="padding: 16px 0; border-top: 1px solid #C9CED8; border-bottom: 1px solid #C9CED8;"><strong style="font-weight: 600; color: #0E1A2F;">Un clic sur un axe affiche vos questions ratées.</strong> <span style="color: #5B6475;">Vous pouvez les refaire aussitôt.</span></div>
</div>
</div>
{radar_card.replace("background: #FFFFFF; border-radius: 24px; padding: 28px 28px 22px;", "background: #FFFFFF; border: 1px solid #E6E8EC; border-radius: 24px; padding: 28px 28px 22px;", 1)}
</div>
</section>

<section id="comparer" style="padding: {V} 24px; background: #F4F5F7;">
<div style="max-width: 1240px; margin: 0 auto;">
<p {EYE}>Essentiel ou Fast PMP ?</p>
<h2 {H2}>Seul avec un cadre, ou accompagné jusqu'à l'examen.</h2>
<p style="margin: 22px 0 0; font-size: 17px; line-height: 1.7; color: #5B6475; max-width: 720px;">L'Essentiel vous donne les outils. Fast PMP y ajoute un groupe de 6, un suivi individuel, votre dossier PMI rédigé pour vous et la garantie «{NB}certifié ou remboursé{NB}».</p>
<div style="margin-top: clamp(36px, 4.5vw, 56px); background: #FFFFFF; border-radius: 22px; padding: 8px clamp(18px, 4vw, 36px); overflow-x: auto;">
<div class="cmp" style="min-width: 640px; font-size: 15px;">
<div class="cmp-row" style="display: grid; grid-template-columns: 1fr 1.2fr 1.2fr; gap: 24px; padding: 20px 0; border-bottom: 1px solid #0E1A2F;"><span></span><span style="font-family: Newsreader, serif; font-size: 22px; color: #0E1A2F;">Fast PMP Essentiel</span><span style="font-family: Newsreader, serif; font-size: 22px; color: #0E1A2F;">Fast PMP</span></div>
{row("Pour qui", "Vous révisez seul, à votre rythme", "Vous voulez être accompagné jusqu'à l'examen")}
{row("Accès à la plateforme", "3" + NB + "mois", "12" + NB + "mois")}
{row("Radar et examens blancs", "Inclus", "Inclus")}
{row("Séances en direct", "2 séances collectives d'1" + NB + "h par mois", "2 × 1" + NB + "h par semaine, en groupe de 6")}
{row("Suivi individuel", "Non inclus", "2 jalons d'1" + NB + "h, hotline sous 24" + NB + "h")}
{row("Dossier PMI", "Non inclus", "Rédigé pour vous")}
{row("Garantie", "Non incluse", "Certifié ou remboursé")}
{row("Adhésion PMI et examen", "Non inclus", "En option, environ 500" + NB + "€")}
<div class="cmp-row" style="display: grid; grid-template-columns: 1fr 1.2fr 1.2fr; gap: 24px; padding: 16px 0;"><span style="color: #5B6475;">Prix</span><span style="font-weight: 600;">350{NB}€ TTC pour 3{NB}mois</span><span style="font-weight: 600;">1{NB}199{NB}€ TTC</span></div>
</div>
</div>
<div style="margin-top: 32px; display: flex; flex-wrap: wrap; gap: 12px 24px; align-items: center; font-size: 15px; color: #5B6475;">
<span>Vous hésitez encore{NB}?</span>
<a href="Bootcamp.dc.html" style="font-weight: 600;">Voir Fast PMP →</a>
<a href="{CAL}" style="font-weight: 600;">Réserver un appel de 20{NB}minutes →</a>
</div>
</div>
</section>

<section id="infos" style="padding: {V} 24px;">
<div style="max-width: 1240px; margin: 0 auto; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); gap: 24px;">
<div style="background: #0E1A2F; color: #FFFFFF; border-radius: 22px; padding: clamp(28px, 4vw, 44px); align-self: start;">
<p style="margin: 0 0 16px; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9AA5BC;">Passer à Fast PMP</p>
<h2 style="font-family: Newsreader, serif; font-size: clamp(28px, 3vw, 38px); line-height: 1.15;">Vos 350{NB}€ ne sont pas perdus.</h2>
<p style="margin: 18px 0 0; font-size: 16px; line-height: 1.7; color: #C5CDDD;">Si vous vous inscrivez à Fast PMP dans les 30{NB}jours suivant votre inscription à l'Essentiel, les 350{NB}€ sont déduits de son prix. Vous gardez votre progression et votre radar.</p>
<a href="Bootcamp.dc.html" style="display: inline-block; margin-top: 24px; background: #FFFFFF; color: #0E1A2F; text-decoration: none; padding: 14px 24px; border-radius: 999px; font-weight: 500; font-size: 15px;">Découvrir Fast PMP</a>
</div>
<div style="background: #F4F5F7; border-radius: 22px; padding: 14px 32px 20px;">
{info("Pour qui", "Chefs de projet, PMO et managers qui ont déjà suivi leurs 35" + NB + "heures de formation et préparent l'examen PMP® seuls.", True)}
{info("Prérequis", "Avoir suivi les 35" + NB + "heures de formation exigées par le PMI. Pas encore le cas" + NB + "? Fast PMP Intégral les inclut.")}
{info("Durée et format", "3" + NB + "mois d'accès en ligne, à votre rythme. 2 séances collectives d'1" + NB + "h en direct par mois.")}
{info("Tarif", "350" + NB + "€ TTC pour 3" + NB + "mois, payables à l'inscription.")}
{info("Non inclus", "Les séances en groupe de 6, le dossier PMI, le suivi individuel, la garantie, l'adhésion PMI et l'examen.")}
{info("Accessibilité", "Le parcours peut être adapté : contactez notre référent handicap, Martial K. Djomatin.")}
{info("Contact", "martial@dm-consulting.io · 06" + NB + "61" + NB + "85" + NB + "58" + NB + "28")}
</div>
</div>
</section>

<section id="faq" style="padding: {V} 24px; background: #F4F5F7;">
<div style="max-width: 820px; margin: 0 auto;">
<h2 style="font-family: Newsreader, serif; font-size: clamp(32px, 3.4vw, 46px); line-height: 1.1; color: #0E1A2F;">Questions fréquentes</h2>
<div style="margin-top: 40px; border-top: 1px solid #C9CED8;">
{faq("L'Essentiel suffit-il pour réussir le PMP® ?", "Il vous donne les outils d'entraînement : les questions, les examens blancs et le radar. Il ne comprend ni suivi individuel ni garantie. Si vous voulez être accompagné jusqu'à l'examen, Fast PMP est fait pour cela.")}
{faq("Je n'ai pas encore mes 35" + NB + "heures de formation.", "L'Essentiel ne les fournit pas. Fast PMP Intégral inclut la formation de 35" + NB + "heures, l'adhésion au PMI et l'examen.")}
{faq("Que se passe-t-il au bout de 3" + NB + "mois ?", "Votre accès à la plateforme prend fin. Vous pouvez passer à Fast PMP à tout moment ; dans les 30" + NB + "jours suivant votre inscription, les 350" + NB + "€ sont déduits de son prix.")}
{faq("Comment se déroulent les séances collectives ?", "Deux fois par mois, une séance d'1" + NB + "h en direct, en ligne, ouverte aux inscrits de l'Essentiel. Ce ne sont pas les séances en groupe de 6 du bootcamp Fast PMP.")}
{faq("Puis-je payer en ligne ?", "Oui : l'inscription se règle en ligne par carte, sur une page de paiement sécurisée.")}
</div>
<div style="margin-top: 40px; display: flex; flex-wrap: wrap; align-items: center; gap: 16px;">
<a class="btn-ink" href="{PAY}" {INK}>S'inscrire à l'Essentiel</a>
<span style="font-size: 15px; color: #5B6475;">350{NB}€ TTC pour 3{NB}mois · <a href="{CAL}" style="color: #5B6475;">une question ? Réserver un appel</a></span>
</div>
</div>
</section>

'''
sticky = (f'<div class="sticky-cta" style="display: none; position: fixed; left: 0; right: 0; bottom: 0; z-index: 50; padding: 12px 16px; background: #FFFFFF; border-top: 1px solid #E6E8EC; box-shadow: 0 -6px 24px rgba(14,26,47,.08);">'
          f'<a class="btn-ink" href="{PAY}" style="flex: 1; text-align: center; background: #0E1A2F; color: #FFFFFF; text-decoration: none; padding: 15px; border-radius: 999px; font-weight: 500; font-size: 16px;">S\'inscrire · 350{NB}€</a></div>\n')

# CSS du tableau comparatif mobile (présent sur la page des formules)
cmp_css = re.search(r"@media \(max-width: 700px\)\{\.cmp\{.*?\}\}", form).group(0)
head = head.replace("</style>", cmp_css + "\n</style>")
footer_noborder = footer.replace("border-top: 1px solid #E6E8EC; ", "", 1)
out = head + root_open + header + "\n" + body + footer_noborder + "\n\n" + sticky + "</div>\n" + tail
(SRC / "Essentiel.dc.html").write_text(out)
print("ok", len(out))
