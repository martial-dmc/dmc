"""Nouvelle page d'accueil depuis la maquette (canevas 93e23147 · Main.dc.html) : trous remplis avec les faits du site, menu et pied de page du site."""
import re, pathlib
S = pathlib.Path("/home/claude/fastpmp/project/site")
src = pathlib.Path("/home/claude/acc/Accueil.src.html").read_text()
old = pathlib.Path("/home/claude/acc/Accueil.avant.dc.html").read_text()
p = src
def one(a, b, n=1):
    global p
    c = p.count(a); assert c == n, (a[:100], c); p = p.replace(a, b)
LOGO, QUALIOPI, PMI, PORTRAIT = "8109155e43b7f8d869cd27391596a110", "767699e90ee6177a5be9b70dbfc41189", "09122a52ba7631c0283e5065a076584c", "0c5cbad47e64e7b8a09c72cd9da72f3c"
CAL = "https://calendly.com/komlan-djomatin/appel-pmp-20-min"
DIAG = "https://pmp.dm-consulting.io/diagnostic?src=site"
APERO = "https://www.billetweb.fr/apero-pmp-30-min-chrono-questions-dexamen-pmp1"
ESS = "https://buy.stripe.com/cNi28sfzfb4l1FN3Du9fW02"

one("<title>DM Consulting – page d'accueil proposée</title>", "<title>DM Consulting — Accueil</title>")
# ---- styles : ceux du site pour le menu et le pied de page
oh = old[old.find("<style>") + 7:old.find("</style>")]
keep = [l for l in oh.split("\n") if l.startswith((".btn-ink", ".btn-line", ".nav-toggle", "@media (max-width: 960px)", "h1,h2,h3{text-wrap"))]
assert len(keep) == 5, keep
one("@media (max-width:420px){.wm{display:none}}", "\n".join(keep) + "\n@media (max-width: 560px){.nav-cta{display:none !important}.sticky-cta{display:flex !important}footer{padding-bottom:104px !important}}\n.note{min-height:42px}@media (max-width: 1100px){.note{min-height:63px}}.sub{min-height:52px}@media (max-width: 760px){.note,.sub{min-height:0}}\n.eco td+td,.eco th+th{white-space:nowrap;padding-left:12px}\n@media (max-width: 480px){.eco{font-size:14px !important}}\n.sr{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}\n.av{width:36px;height:36px;border-radius:50%;border:2px solid #FFFFFF;background:#EEF0F3;color:#0E1A2F;font-size:12px;font-weight:600;display:inline-flex;align-items:center;justify-content:center;box-sizing:border-box}")
# ---- en-tête : celui du site
a, b = p.find("<!-- NAV -->"), p.find("</header>") + 9
p = p[:a] + old[old.find("<header"):old.find("</header>") + 9] + p[b:]

# ---- hero
one("98 % de réussite au premier passage, en groupes de 6, sur l'examen 2026. Suivez le plan : vous êtes certifié, ou remboursé*.",
    "98 % de réussite au premier passage*, des groupes de 6 et des contenus à jour de l'examen 2026. Suivez le plan&nbsp;: vous êtes certifié, ou remboursé.")
one('<a href="#" style="text-decoration: none; background: #0F1729; color: #FFFFFF; padding: 16px 28px; border-radius: 999px; font-weight: 500; font-size: 16px">Choisir ma formule</a>',
    '<a href="#formules" style="text-decoration: none; background: #0F1729; color: #FFFFFF; padding: 16px 28px; border-radius: 999px; font-weight: 500; font-size: 16px">Choisir ma formule</a>')
one('<a href="#" style="text-decoration: none; border: 1px solid #C9CDD6; padding: 15px 27px; border-radius: 999px; font-weight: 500; font-size: 16px">Tester mon niveau gratuitement</a>',
    f'<a href="{DIAG}" style="text-decoration: none; border: 1px solid #C9CDD6; padding: 15px 27px; border-radius: 999px; font-weight: 500; font-size: 16px">Tester mon niveau gratuitement</a>')
av = re.search(r'<div style="display: flex">\n(<div data-picture-slot[^\n]*Photo certifié 1</div>\n.*?Photo certifié 4</div>\n)</div>', p, re.S)
assert av
p = p.replace(av.group(1), "".join(f'<span class="av" aria-hidden="true"{" style=\"margin-left: -10px\"" if i else ""}>{x}</span>\n' for i, x in enumerate(["PC", "JD", "OD", "MR"])))
one("Rejoint par plus de 750 candidats", "Plus de 750 personnes formées")
one(">À remplacer par la capture réelle</p>", ">Illustration de la plateforme Fast PMP</p>")
one(">À remplacer par la capture réelle (format téléphone)</p>", ">Illustration de la plateforme Fast PMP</p>")

# ---- bandeau de confiance : vrais logos, sans trous
one('<div data-picture-slot="contain" style="width: 56px; height: 56px; background: #F1EEF7; border-radius: 50%; font-size: 10px; color: #5B6475">PMI ATP</div>',
    f'<img src="/_blob/{PMI}" alt="PMI Authorized Training Partner" style="width: 56px; height: 56px; display: block; align-self: flex-start; object-fit: contain">')
one('<div data-picture-slot="contain" style="width: 120px; height: 56px; background: #F4F5F8; font-size: 11px; color: #5B6475">Logo Qualiopi</div>',
    f'<img src="/_blob/{QUALIOPI}" alt="Qualiopi, processus certifié, République française" style="height: 56px; width: auto; max-width: none; display: block; align-self: flex-start; object-fit: contain">')
one("de réussite au premier passage, sur [N] candidats*", "de réussite au premier passage*")
one("personnes formées depuis [ANNÉE]", "personnes formées")
one("* Participants Fast PMP ayant passé l'examen entre 2024 et 2026.", "* Taux calculé sur les participants Fast PMP qui ont passé l'examen entre 2024 et 2026.")

# ---- formules
one('Vous ne savez pas où vous en êtes ? <a href="#">Faites le diagnostic gratuit</a>.', f'Vous ne savez pas où vous en êtes&nbsp;? <a href="{DIAG}">Faites le diagnostic gratuit</a>.')
detail = lambda href, color: f'\n<a href="{href}" style="text-align: center; font-size: 15px; font-weight: 500; color: {color}">Voir le détail</a>'
one('<a href="#" style="text-decoration: none; background: #FFFFFF; color: #0F1729; text-align: center; padding: 15px; border-radius: 999px; font-weight: 600; font-size: 16px">Réserver ma place – session du 15 février</a>\n<p style="font-size: 13px; color: #C9CEDA; text-align: center; margin-top: -8px">6 places par session · [paiement en ligne ou devis employeur]</p>',
    '<a href="Integral.dc.html#offre" style="text-decoration: none; background: #FFFFFF; color: #0F1729; text-align: center; padding: 15px; border-radius: 999px; font-weight: 600; font-size: 16px">Réserver ma place</a>\n<p style="font-size: 13px; color: #C9CEDA; text-align: center; margin-top: -8px">6 places par session · paiement en ligne ou devis pour votre employeur</p>' + detail("Integral.dc.html", "#FFFFFF"))
one('<a href="#" style="text-decoration: none; border: 1px solid #0F1729; text-align: center; padding: 14px; border-radius: 999px; font-weight: 600; font-size: 16px">Rejoindre la session du 4 janvier</a>\n<p style="font-size: 13px; color: #5B6475; text-align: center; margin-top: -8px">6 places par session · [modalité de paiement]</p>',
    '<a href="Bootcamp.dc.html#offre" style="text-decoration: none; border: 1px solid #0F1729; text-align: center; padding: 14px; border-radius: 999px; font-weight: 600; font-size: 16px">Réserver ma place</a>\n<p style="font-size: 13px; color: #5B6475; text-align: center; margin-top: -8px">6 places par session · paiement en ligne sécurisé</p>' + detail("Bootcamp.dc.html", "#0F1729"))
one('<a href="#" style="text-decoration: none; border: 1px solid #0F1729; text-align: center; padding: 14px; border-radius: 999px; font-weight: 600; font-size: 16px">Essayer 7 jours gratuitement</a>\n<p style="font-size: 13px; color: #5B6475; text-align: center; margin-top: -8px">Puis 69 € TTC tous les 3 mois</p>',
    f'<a href="{ESS}" style="text-decoration: none; border: 1px solid #0F1729; text-align: center; padding: 14px; border-radius: 999px; font-weight: 600; font-size: 16px">Essayer 7 jours gratuitement</a>\n<p style="font-size: 13px; color: #5B6475; text-align: center; margin-top: -8px">Puis 69 € TTC tous les 3 mois, résiliable. En vous inscrivant, vous acceptez nos <a href="/cgv" style="color: inherit">CGV</a>.</p>' + detail("Essentiel.dc.html", "#0F1729"))
one("Sans engagement<br>Accès immédiat", "Sans engagement<br>Résiliable à tout moment")
one('Vous hésitez ? <a href="#">Comparer les formules</a> · Vous certifiez une équipe ? <a href="#">Voir l\'offre entreprises</a>',
    'Vous hésitez&nbsp;? <a href="Formules.dc.html#comparer">Comparer les formules</a> · Vous certifiez une équipe&nbsp;? <a href="Entreprises.dc.html">Voir l\'offre entreprises</a>')
# critères : contraste suffisant et lecture d'écran
p = p.replace("border-bottom: 1px solid #EEF0F3; color: #8A92A3\">", "border-bottom: 1px solid #EEF0F3; color: #636B7D\">")
fi = p.find('<section id="formules"'); fj = p.find('<section id="plateforme"'); f = p[fi:fj]
f = re.sub(r'(<svg[^>]*>.*?</svg>)<span>', lambda m: m.group(1) + '<span><span class="sr">' + ("Inclus : " if "M5 12" in m.group(1) or "M20 6" in m.group(1) or "5 12" in m.group(1) else "Non inclus : ") + "</span>", f, flags=re.S)
assert f.count('class="sr"') == 18, f.count('class="sr"')
p = p[:fi] + f + p[fj:]

# ---- plateforme, examen
one("Écrans illustratifs : à remplacer par les captures réelles de la plateforme (compte de démonstration).", "Écrans illustratifs de la plateforme Fast PMP.")
one('<a href="#" style="font-weight: 600; font-size: 16px">Mesurer mon niveau sur l\'examen 2026 →</a>', f'<a href="{DIAG}" style="font-weight: 600; font-size: 16px">Mesurer mon niveau sur l\'examen 2026 →</a>')
one('Source : <a href="#">Examination Content Outline PMP, PMI</a> (lien à ajouter)', "Source : Examination Content Outline du PMP®, PMI, version 2026.")

# ---- témoignages : initiales, pas de liens inventés, Mathieu R. à la place du trou
p = re.sub(r'<div data-picture-slot style="width: 80px; height: 80px;[^"]*">Photo</div>',
           '<span aria-hidden="true" style="width: 80px; height: 80px; border-radius: 50%; background: #E9EBF0; color: #0F1729; font-size: 22px; font-weight: 600; display: inline-flex; align-items: center; justify-content: center">PC</span>', p, count=1)
for ini in ["JD", "OD", "MR"]:
    p = re.sub(r'<div data-picture-slot style="width: 56px; height: 56px;[^"]*">Photo</div>',
               f'<span aria-hidden="true" style="width: 56px; height: 56px; border-radius: 50%; background: #F4F5F8; color: #0F1729; flex-shrink: 0; font-size: 16px; font-weight: 600; display: inline-flex; align-items: center; justify-content: center">{ini}</span>', p, count=1)
assert "data-picture-slot" not in p.split('id="formateur"')[0], "photo slot left"
p = p.replace(' · <a href="#" style="font-size: 12px; color: #5B6475">LinkedIn</a>', "")
one('<p style="font-size: 16px; color: #5B6475">« [Nouveau témoignage : un résultat chiffré et un bénéfice concret de la méthode FAST.] »</p>',
    '<p style="font-size: 16px">« J\'ai passé le PMP mardi dernier en pleine canicule et j\'ai eu le niveau pour valider. »</p>')
one('<p style="font-weight: 600">[Prénom N.]</p><p style="color: #5B6475">[Fonction]</p><p><span style="font-size: 12px; font-weight: 600; color: #1E7B4F">PMP · [Résultat]</span></p>',
    '<p style="font-weight: 600">Mathieu R.</p><p><span style="font-size: 12px; font-weight: 600; color: #1E7B4F">PMP®</span></p>')
one("Extraits de recommandations publiées sur LinkedIn et de messages de stagiaires, reproduits avec leur accord.",
    "Extraits de recommandations publiées sur le profil LinkedIn de Martial K. Djomatin et de messages reçus de stagiaires.")

# ---- formateur (ancre #fondateur, utilisée par le menu de toutes les pages)
one('<section id="formateur" style="scroll-margin-top: 72px;', '<section id="fondateur" style="scroll-margin-top: 104px;')
one('<div data-picture-slot style="width: 100%; max-width: 340px; aspect-ratio: 4 / 5; background: #2B3448; border-radius: 20px; color: #C9CEDA; font-size: 14px">Martial en séance · lumière chaude</div>',
    f'<img src="/_blob/{PORTRAIT}" alt="Martial K. Djomatin, PMP®" style="width: 100%; max-width: 260px; height: auto; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 50%; display: block; box-shadow: 0 0 0 6px rgba(255,255,255,.08)">')
one('<div class="g3" style="gap: 24px; border-top: 1px solid #2B3448; padding-top: 24px">\n<div><p style="font-family: Newsreader, Georgia, serif; font-size: 40px; line-height: 1">[X] ans</p><p style="font-size: 14px; color: #C9CEDA; padding-top: 6px">de pilotage de projets</p></div>\n',
    '<div class="g2" style="gap: 24px; border-top: 1px solid #2B3448; padding-top: 24px">\n')
one("Formateur PMP pour [organismes à nommer]", "Formateur PMP®, intervenant pour de grands organismes")
one("Manager de transition depuis [année]", "Manager de transition")
one('<a href="#" style="align-self: flex-start; text-decoration: none; background: #FFFFFF; color: #0F1729;', f'<a href="{CAL}" style="align-self: flex-start; text-decoration: none; background: #FFFFFF; color: #0F1729;')

# ---- ressources
one('<a href="#" style="text-decoration: none; align-self: flex-start; background: #0F1729; color: #FFFFFF; padding: 12px 22px; border-radius: 999px; font-weight: 500; font-size: 15px">Faire le diagnostic</a>',
    f'<a href="{DIAG}" style="text-decoration: none; align-self: flex-start; background: #0F1729; color: #FFFFFF; padding: 12px 22px; border-radius: 999px; font-weight: 500; font-size: 15px">Faire le diagnostic</a>')
one('<p style="color: #5B6475">Votre score</p>', '<p style="color: #5B6475">Exemple de résultat</p>')
one('<a href="#" style="text-decoration: none; align-self: flex-start; border: 1px solid #0F1729; padding: 11px 21px; border-radius: 999px; font-weight: 500; font-size: 15px">M\'inscrire</a>',
    f'<a href="{APERO}" style="text-decoration: none; align-self: flex-start; border: 1px solid #0F1729; padding: 11px 21px; border-radius: 999px; font-weight: 500; font-size: 15px">Voir les prochaines dates</a>')
one('letter-spacing: 0.08em">Prochain</p><p style="font-family: Newsreader, Georgia, serif; font-size: 40px; line-height: 1.1; padding-top: 10px">[JJ]</p><p style="font-size: 14px; padding-bottom: 12px">[mois] · 19 h</p>',
    'letter-spacing: 0.08em">Chaque mois</p><p style="font-family: Newsreader, Georgia, serif; font-size: 40px; line-height: 1.1; padding-top: 10px">19 h</p><p style="font-size: 14px; padding-bottom: 12px">30 min en direct</p>')

# ---- FAQ
one('Une autre question ? <a href="#">Réservez 20 minutes avec Martial</a> ou appelez le 06 61 85 58 28.',
    f'Une autre question&nbsp;? <a href="{CAL}">Réservez 20 minutes avec Martial</a> ou appelez le <a href="tel:+33661855828">06 61 85 58 28</a>.')
one("Si vous avez suivi le plan, nous vous remboursons, selon les conditions écrites de chaque formule. [Lien vers les conditions de remboursement]",
    "Avec Fast PMP Coaching, si vous échouez à votre première tentative passée dans les 3&nbsp;mois suivant la fin du coaching, nous vous remboursons, à condition d'avoir suivi au moins 6 séances de groupe sur 8, fait les 3 examens blancs complets et de nous envoyer votre résultat. Avec Fast PMP Clé en main, c'est la garantie Feu vert&nbsp;: si vous échouez à votre première tentative après votre feu vert, vous choisissez le remboursement de votre formation (moins les frais d'examen et d'adhésion au PMI payés pour vous) ou une place gratuite dans la prochaine cohorte de coaching, avec votre second passage payé. Le détail est dans nos <a href=\"/cgv\">conditions générales de vente</a>.")
m = re.search(r'<details style="border-bottom: 1px solid #E6E8EE"><summary[^>]*>L\'examen se passe-t-il en français \?.*?</details>\n', p, re.S); assert m
p = p.replace(m.group(0), "")
one("Sur la plateforme, comptez 20 minutes guidées par jour, plus les séances en direct. [Volume hebdomadaire total à préciser pour chaque formule.]",
    "Comptez 20 minutes guidées par jour sur la plateforme, plus les séances en direct&nbsp;: 2 séances de 30&nbsp;min par semaine pendant les 4 semaines de coaching. Avec le Clé en main, la formation de 35&nbsp;h se déroule d'abord sur 5 journées.")
one("Un financement est aussi possible pour Fast PMP Coaching. [Éligibilité au CPF à confirmer.]",
    "Un financement est aussi possible pour Fast PMP Coaching. Nos formules ne sont pas éligibles au CPF.")
one("[À préciser : paiement en ligne, devis pour votre employeur ou appel de confirmation, et délai de réponse.]",
    "Vous choisissez votre session et vous payez en ligne, par carte, sur la page sécurisée de notre prestataire Stripe. Vous recevez aussitôt votre facture par e-mail, puis le formateur vous écrit sous 24&nbsp;h ouvrées. Si votre employeur finance, réservez plutôt un appel&nbsp;: nous établissons un devis et une convention.")

# ---- appel final
one('<div data-picture-slot style="width: 72px; height: 72px; border-radius: 50%; background: #DADDE4; font-size: 10px; color: #5B6475">Martial</div>',
    f'<img src="/_blob/{PORTRAIT}" alt="Martial K. Djomatin" style="width: 72px; height: 72px; border-radius: 50%; object-fit: cover; display: block">')
one('<a href="#" style="text-decoration: none; background: #0F1729; color: #FFFFFF; padding: 16px 28px; border-radius: 999px; font-weight: 500">Réserver un appel</a><a href="#" style="text-decoration: none; border: 1px solid #C9CDD6; padding: 15px 27px; border-radius: 999px; font-weight: 500">06 61 85 58 28</a>',
    f'<a href="{CAL}" style="text-decoration: none; background: #0F1729; color: #FFFFFF; padding: 16px 28px; border-radius: 999px; font-weight: 500">Réserver un appel</a><a href="tel:+33661855828" style="text-decoration: none; border: 1px solid #C9CDD6; padding: 15px 27px; border-radius: 999px; font-weight: 500">06 61 85 58 28</a>')

# ---- barre mobile : celle du site (barres collantes contextuelles), pas celle de la maquette
m = re.search(r'<!-- BARRE D\'ACTION MOBILE -->\n<div class="mbar"[^>]*>\n<a [^>]*>[^<]*</a>\n</div>\n', p); assert m
p = p.replace(m.group(0), "")
sticky = re.search(r'<div class="sticky-cta".*?</div>', old, re.S).group(0)
# ---- pied de page : celui du site (mentions légales, Qualiopi)
a, b = p.find("<!-- FOOTER -->"), p.find("</footer>") + 9
assert 0 < a < b
p = p[:a] + old[old.find("<footer"):old.find("</footer>") + 9] + "\n\n" + sticky + p[b:]
# ancres : décalage sous le menu collant du site
p = p.replace("scroll-margin-top: 72px", "scroll-margin-top: 104px")
assert 'href="#"' not in p and "[" not in re.sub(r"<script.*?</script>|<style>.*?</style>", "", p, flags=re.S), [m.group(0) for m in re.finditer(r"\[[^\]]{0,60}\]", p)][:5]
assert "data-picture-slot" not in p

# ======== corrections après relecture (17 déc.) ========
# 1. alignement : même largeur et mêmes marges que le menu et le pied de page du site
p = p.replace("max-width: 1200px", "max-width: 1240px")
p = re.sub(r'(max-width: 1240px; margin: 0 auto; padding: (?:\d+px|0)) 32px', r'\1 24px', p)
# 2. ombre de l'illustration du haut qui débordait sur la bande de confiance
one("box-shadow: 0 30px 60px -20px rgba(15,23,41,0.35)", "box-shadow: 0 24px 40px -24px rgba(15,23,41,0.35)")
# 3. bande de confiance : quatre colonnes de même structure (visuel de 56 px, légende au même style, alignées en haut)
p = p.replace('<div style="border-top: 1px solid #E6E8EE; border-bottom: 1px solid #E6E8EE; padding: 32px 0; gap: 32px; align-items: end" class="g4">',
              '<div style="border-top: 1px solid #E6E8EE; border-bottom: 1px solid #E6E8EE; padding: 32px 0; gap: 32px; align-items: start" class="g4">')
assert 'align-items: start" class="g4"' in p
CAP = 'font-size: 15px; line-height: 1.45; color: #5B6475'
one('<p style="font-size: 15px; font-weight: 500">Authorized Training Partner du PMI</p>', f'<p style="{CAP}">Authorized Training Partner du PMI®</p>')
one('<p style="font-size: 12px; color: #5B6475; line-height: 1.4">Certification délivrée au titre<br>des actions de formation</p>', f'<p style="{CAP}">Certification délivrée au titre des actions de formation</p>')
p = p.replace('<p style="font-family: Newsreader, Georgia, serif; font-size: 48px; line-height: 1">98 %</p>\n<p style="font-size: 15px; color: #5B6475">de réussite au premier passage*</p>',
              f'<p style="font-family: Newsreader, Georgia, serif; font-size: 48px; line-height: 56px; height: 56px">98 %</p>\n<p style="{CAP}">de réussite au premier passage*</p>')
p = p.replace('<p style="font-family: Newsreader, Georgia, serif; font-size: 48px; line-height: 1">750+</p>\n<p style="font-size: 15px; color: #5B6475">personnes formées</p>',
              f'<p style="font-family: Newsreader, Georgia, serif; font-size: 48px; line-height: 56px; height: 56px">750+</p>\n<p style="{CAP}">personnes formées</p>')
assert p.count(CAP) == 4, p.count(CAP)
p = p.replace('<div style="display: flex; flex-direction: column; gap: 4px">\n<p style="font-family: Newsreader', '<div style="display: flex; flex-direction: column; gap: 10px">\n<p style="font-family: Newsreader')
# 4. marque PMP® comme sur le reste du site
for a, b in [("Le PMP,<br>du", "Le PMP®,<br>du"), ("Où en êtes-vous dans votre PMP ?", "Où en êtes-vous dans votre PMP® ?"),
             (">100 % PMP</h3>", ">100 % PMP®</h3>"), (">Diagnostic PMP</h3>", ">Diagnostic PMP®</h3>"),
             (">Parlons de votre PMP.</h2>", ">Parlons de votre PMP®.</h2>"), ("Suis-je éligible à la certification PMP ?", "Suis-je éligible à la certification PMP® ?"),
             ("échouer au PMP par manque", "échouer au PMP® par manque")]:
    one(a, b)
# 5. un seul libellé pour le même chiffre
one(">candidats préparés</p>", ">personnes formées</p>")
# 6. structure des titres : les sections témoignages et formateur ont un vrai titre
one('<p style="text-align: center; font-size: 13px; letter-spacing: 0.16em; text-transform: uppercase; color: #5B6475; font-weight: 500; padding-bottom: 28px">Ils l\'ont fait</p>',
    '<h2 style="text-align: center; font-family: Inter, system-ui, sans-serif; font-size: 13px; letter-spacing: 0.16em; text-transform: uppercase; color: #5B6475; font-weight: 500; padding-bottom: 28px">Ils l\'ont fait</h2>')
one('<p style="font-size: 13px; letter-spacing: 0.16em; text-transform: uppercase; color: #C9CEDA; font-weight: 500">Votre formateur</p>',
    '<h2 style="font-family: Inter, system-ui, sans-serif; font-size: 13px; letter-spacing: 0.16em; text-transform: uppercase; color: #C9CEDA; font-weight: 500">Votre formateur</h2>')
p = p.replace("{{accent}}", "#9A5208")
assert "{{" not in p.split("<script type=\"text/x-dc\"")[0]

# ======== charte du site (couleurs, titres, surtitres, boutons, espacements) ========
mid_a, mid_b = p.find("</header>"), p.find("<footer")
m = p[mid_a:mid_b]
for a, b in [("#0F1729", "#0E1A2F"), ("#F4F5F8", "#F4F5F7"), ("#E6E8EE", "#E6E8EC"), ("#C9CDD6", "#C9CED8"), ("#C9CEDA", "#C5CDDD"),
             ("#2B3448", "rgba(255,255,255,.15)"), ("#E7B57E", "#E2A66B"), ("#1E7B4F", "#1F7A4D"), ("#E3F2EA", "#E3F1EA")]:
    m = m.replace(a, b)
def fix_style(rx, fn):
    global m
    m = re.sub(r'style="([^"]*)"', lambda mm: 'style="' + (fn(mm.group(1)) if re.search(rx, mm.group(1)) else mm.group(1)) + '"', m)
drop = lambda st, *keys: "; ".join(x for x in [y.strip() for y in st.split(";")] if x and not any(x.startswith(k + ":") for k in keys))
# surtitres : comme sur le site (normal, espacement 2 px)
fix_style(r"text-transform: uppercase", lambda st: st if "position: absolute" in st else drop(st, "letter-spacing", "font-weight") + "; font-weight: 400; letter-spacing: 2px")
# badge « La plus complète » : comme sur la page Formules
m = m.replace("background: #9A5208; color: #FFFFFF; font-size: 12px; font-weight: 600; letter-spacing: 0.08em;", "background: #E2A66B; color: #0E1A2F; font-size: 12px; font-weight: 600; letter-spacing: 1px;")
# titres H2 (serif) : une seule taille, interligne et approche du site
fix_style(r"clamp\(32px, 4\.5vw, 46px\)", lambda st: drop(st, "font-size", "line-height", "letter-spacing") + "; font-size: clamp(34px, 3.8vw, 46px); line-height: 1.1; letter-spacing: -0.8px")
# titres H3 : interligne serré
m = re.sub(r'<h3 style="([^"]*)"', lambda mm: '<h3 style="' + (mm.group(1) if "line-height" in mm.group(1) else mm.group(1) + "; line-height: 1.2") + '"', m)
# boutons : 16 px, poids 500, mêmes hauteurs
def btn(st):
    st = drop(st, "font-weight") + "; font-weight: 500"
    st = st.replace("padding: 15px 26px", "padding: 16px 28px").replace("padding: 15px;", "padding: 16px;").replace("padding: 14px;", "padding: 15px;")
    if st.endswith("padding: 15px"): st = st[:-2] + "6px"
    if st.endswith("padding: 14px"): st = st[:-2] + "5px"
    return st if "font-size" in st else st + "; font-size: 16px"
m = re.sub(r'(<a [^>]*?)style="([^"]*border-radius: 999px[^"]*)"', lambda mm: mm.group(1) + 'style="' + btn(mm.group(2)) + '"', m)
# texte courant : 16 / 18 / 20 px comme le reste du site
m = m.replace("font-size: 17px; color: #5B6475; padding-bottom: 40px", "font-size: 18px; color: #5B6475; padding-bottom: 40px")
m = m.replace("font-size: 17px", "font-size: 16px")
# espacements verticaux des sections : ceux du site
m = m.replace("padding: 88px 24px 72px", "padding: clamp(56px, 7vw, 88px) 24px clamp(48px, 6vw, 72px)")
m = m.replace("padding: 112px 24px", "padding: clamp(56px, 7.5vw, 104px) 24px").replace("padding: 104px 24px", "padding: clamp(56px, 7.5vw, 104px) 24px")
m = m.replace("padding: 0 24px 104px", "padding: 0 24px clamp(56px, 7.5vw, 104px)")

# petits écrans : cartes et boutons sans retour à la ligne
m = m.replace("border-radius: 24px; padding: 36px 32px;", "border-radius: 24px; padding: 36px clamp(20px, 2.4vw, 32px);")
m = re.sub(r'(<a href="[^"]*" style="text-decoration: none; (?:background: #FFFFFF; color: #0E1A2F; )?(?:border: 1px solid #0E1A2F; )?text-align: center; )padding: (1[56])px;', lambda mm: mm.group(1) + "padding: " + mm.group(2) + "px 12px;", m)
m = m.replace("border: 1px solid #0E1A2F; padding: 11px 21px; border-radius: 999px;", "border: 1px solid #0E1A2F; padding: 11px 21px; border-radius: 999px; white-space: nowrap;")
m = m.replace("align-self: flex-start; text-decoration: none; background: #FFFFFF; color: #0E1A2F; padding: 16px 28px", "align-self: flex-start; text-decoration: none; background: #FFFFFF; color: #0E1A2F; padding: 16px 24px")
# grande citation : plus mesurée sur téléphone
m = m.replace("font-style: italic; font-size: 36px; line-height: 1.3", "font-style: italic; font-size: clamp(26px, 3.4vw, 36px); line-height: 1.3")
# petits titres H3 : 26 px comme sur les autres pages
m = re.sub(r'(<h3 style="[^"]*?)font-size: (?:24|28)px', r'\1font-size: 26px', m)

# cartes de formules : prix et boutons à la même hauteur d'une carte à l'autre
m = m.replace('<p style="font-size: 16px; color: #C5CDDD">De zéro', '<p class="sub" style="font-size: 16px; color: #C5CDDD">De zéro')
m = m.replace('<p style="font-size: 16px; color: #5B6475">Vos 35 h sont faites', '<p class="sub" style="font-size: 16px; color: #5B6475">Vos 35 h sont faites')
m = m.replace('<p style="font-size: 16px; color: #5B6475">Votre entraînement quotidien', '<p class="sub" style="font-size: 16px; color: #5B6475">Votre entraînement quotidien')
assert m.count('class="sub"') == 3
m = re.sub(r'<p (style="font-size: 13px; color: #(?:C5CDDD|5B6475); text-align: center; margin-top: -8px")>', r'<p class="note" \1>', m)
assert m.count('class="note"') == 3, m.count('class="note"')
m = m.replace("15 février ou 22 mars 2027", "15 février ou 22&nbsp;mars&nbsp;2027").replace("4 janvier ou 1er février 2027", "4 janvier ou 1er&nbsp;février&nbsp;2027")
# badges des témoignages : PMP® partout
m = m.replace(">PMP · Above Target<", ">PMP® · Above Target<").replace(">PMP · décembre 2026<", ">PMP® · décembre 2026<")
# illustration de l'examen blanc : pas de coupure sur mobile
m = m.replace('<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="font-weight: 600">Examen blanc n° 4</span><span style="font-family: Newsreader, Georgia, serif; font-size: 26px; color: #1F7A4D">Above Target</span></div>',
              '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 4px 12px"><span style="font-weight: 600; white-space: nowrap">Examen blanc n°&nbsp;4</span><span style="font-family: Newsreader, Georgia, serif; font-size: clamp(22px, 2vw, 26px); color: #1F7A4D; white-space: nowrap">Above Target</span></div>')
assert "Examen blanc n°&nbsp;4</span>" in m
# tableau de l'examen 2026 : chiffres insécables, texte plus compact sur téléphone
m = m.replace('<table style="width: 100%; border-collapse: collapse; font-size: 16px">', '<table class="eco" style="width: 100%; border-collapse: collapse; font-size: 16px">')
assert 'class="eco"' in m

# noms des formules : sur une ligne dans les trois cartes, à toutes les largeurs
m = re.sub(r'(<h3 style="font-family: Newsreader, Georgia, serif; font-weight: 400; )font-size: 32px(; line-height: 1\.1)', r'\1font-size: clamp(24px, 2.4vw, 32px)\2', m)
assert m.count("clamp(24px, 2.4vw, 32px)") == 3, m.count("clamp(24px, 2.4vw, 32px)")
p = p[:mid_a] + m + p[mid_b:]
# racine : 16 px / 1.6 comme le site
one("color: #0F1729; background: #FFFFFF; font-size: 17px; line-height: 1.55", "color: #0E1A2F; background: #FFFFFF; font-size: 16px; line-height: 1.6")
p = p.replace("a{color:#0F1729}", "a{color:#0E1A2F}")

# bandeau de confiance : logo ou pictogramme à gauche, texte à droite (même mise en page que la page Clé en main)
def _item(visuel, titre, sous):
    return ('<div style="padding: 20px 0; display: flex; align-items: center; gap: 16px">\n' + visuel +
            f'\n<p style="font-size: 15px; line-height: 1.45; color: #5B6475"><span style="color: #0E1A2F; font-weight: 600">{titre}</span><br>{sous}</p>\n</div>')
_pict = lambda svg: ('<span aria-hidden="true" style="flex: none; width: 48px; height: 48px; border-radius: 50%; background: #F4F5F7; display: inline-flex; align-items: center; justify-content: center">'
                     '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#0E1A2F" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">' + svg + '</svg></span>')
_band = ('<div style="border-top: 1px solid #E6E8EC; border-bottom: 1px solid #E6E8EC; padding: 8px 0; column-gap: 32px" class="trust">\n' +
    _item(f'<img src="/_blob/{PMI}" alt="PMI Authorized Training Partner" style="width: 48px; height: 48px; flex: none; display: block; object-fit: contain">',
          'Authorized Training Partner', 'du PMI®, n°&nbsp;C019704') + '\n' +
    _item(f'<img src="/_blob/{QUALIOPI}" alt="Qualiopi, processus certifié, République française" style="height: 48px; width: auto; max-width: none; flex: none; display: block; object-fit: contain">',
          'Certifié Qualiopi', 'Actions de formation') + '\n' +
    _item(_pict('<path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4z"/><path d="M7 6H4v1a3 3 0 0 0 3 3M17 6h3v1a3 3 0 0 1-3 3"/>'),
          '98&nbsp;% de réussite', 'au premier passage*') + '\n' +
    _item(_pict('<circle cx="12" cy="8" r="4"/><path d="M5 20a7 7 0 0 1 14 0"/><path d="M15.5 13.5l1.5 1.5 3-3"/>'),
          '750+ personnes formées', 'depuis 2018') + '\n</div>')
p, n = re.subn(r'<div style="border-top: 1px solid #E6E8EC; border-bottom: 1px solid #E6E8EC; padding: 32px 0; gap: 32px; align-items: start" class="g4">.*?\n</div>\n(?=<p style="font-size: 13px; color: #5B6475; padding-top: 12px">\* Taux)',
               lambda m: _band + '\n', p, count=1, flags=re.S)
assert n == 1, n
p = p.replace('\n.eco td+td,.eco th+th{', '\n.trust{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}@media (max-width: 1100px){.trust{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width: 560px){.trust{grid-template-columns:minmax(0,1fr)}}\n.eco td+td,.eco th+th{', 1)
assert '.trust{display:grid' in p

# formateur : faits validés par Martial le 17/12
for a, b in [('<p style="font-family: Newsreader, Georgia, serif; font-size: 40px; line-height: 1">95</p><p style="font-size: 14px; color: #C5CDDD; padding-top: 6px">consultants pilotés pour Bouygues Telecom</p>',
              '<p style="font-family: Newsreader, Georgia, serif; font-size: 40px; line-height: 1">150+</p><p style="font-size: 14px; color: #C5CDDD; padding-top: 6px">consultants pilotés dans le secteur de la technologie</p>'),
             ('padding-top: 12px">Ex-responsable opérationnel, Groupe SII</p>', 'padding-top: 12px">Ancien directeur des opérations dans une ESN</p>'),
             ('padding-top: 12px">Manager de transition</p>', 'padding-top: 12px">Manager de transition pour les entreprises</p>')]:
    assert p.count(a) == 1, a
    p = p.replace(a, b)
assert 'Bouygues' not in p and 'SII' not in p

# dernier appel : bandeau horizontal photo | texte | action (grille, se replie sur tablette et téléphone)
# faits vérifiés dans Calendly (17/12) : « Appel PMP — 20 min », non payant, en visio Google Meet
_old = re.search(r'<div style="background: #F4F5F7; border-radius: 28px; padding: 72px 32px; display: flex; flex-direction: column; align-items: center; gap: 18px; text-align: center">\n(<img src="/_blob/0c5cbad47e64e7b8a09c72cd9da72f3c"[^>]*>)\n(<h2 [^>]*>Parlons de votre PMP®\.</h2>)\n(<p [^>]*>20 minutes avec Martial[^<]*</p>)\n<div style="display: flex; gap: 12px; flex-wrap: wrap; justify-content: center">(.*?)</div>\n</div>', p)
assert _old, "bloc Parlons introuvable"
_cal = re.search(r'<a href="(https://calendly\.com/[^"]+)"[^>]*>Réserver un appel</a>', _old.group(4)).group(1)
_ph = ('<div class="cta-ph" style="display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center">\n'
       '<img src="/_blob/0c5cbad47e64e7b8a09c72cd9da72f3c" alt="Martial K. Djomatin" style="width: clamp(88px, 9vw, 120px); height: clamp(88px, 9vw, 120px); border-radius: 50%; object-fit: cover; display: block">\n'
       '<p style="font-size: 13px; line-height: 1.35; color: #5B6475; white-space: nowrap"><span style="color: #0E1A2F; font-weight: 600">Martial K. Djomatin</span><br>Formateur PMP®</p>\n</div>')
_tx = ('<div class="cta-tx" style="display: flex; flex-direction: column; gap: 10px; min-width: 0">\n' + _old.group(2) + '\n'
       '<p style="font-size: 18px; color: #5B6475">Un échange avec Martial pour vérifier votre éligibilité au PMP®, caler votre date d\'examen et choisir la formule adaptée à votre situation et à votre budget.</p>\n</div>')
_bt = ('<div class="cta-bt" style="display: flex; flex-direction: column; align-items: center; gap: 10px; text-align: center">\n'
       f'<a href="{_cal}" style="text-decoration: none; background: #0E1A2F; color: #FFFFFF; padding: 16px 32px; border-radius: 999px; font-weight: 500; font-size: 16px; white-space: nowrap; align-self: stretch">Réserver mon appel gratuit</a>\n'
       '<p style="font-size: 13px; color: #5B6475; white-space: nowrap">20 min en visio · sans engagement</p>\n'
       '<p style="font-size: 15px; color: #5B6475; white-space: nowrap">ou appelez le <a href="tel:+33661855828" style="color: #0E1A2F; font-weight: 500; text-decoration: underline; text-underline-offset: 3px">06&nbsp;61&nbsp;85&nbsp;58&nbsp;28</a></p>\n</div>')
_new = ('<div class="ctab" style="background: #F4F5F7; border-radius: 28px; padding: clamp(28px, 3.5vw, 40px) clamp(24px, 4vw, 48px)">\n'
        + _ph + '\n' + _tx + '\n' + _bt + '\n</div>')
p = p[:_old.start()] + _new + p[_old.end():]
p = p.replace('\n.eco td+td,.eco th+th{', '\n.ctab{display:grid;grid-template-columns:auto minmax(0,1fr) auto;grid-template-areas:"ph tx bt";align-items:center;column-gap:clamp(24px,3vw,40px);row-gap:20px}.cta-ph{grid-area:ph}.cta-tx{grid-area:tx}.cta-bt{grid-area:bt;min-width:250px}'
              '@media (max-width: 1023px){.ctab{grid-template-columns:auto minmax(0,1fr);grid-template-areas:"ph tx" "ph bt"}.cta-bt{align-items:flex-start !important;text-align:left !important;min-width:0}.cta-bt a{align-self:flex-start !important}.cta-ph{align-self:start}}'
              '@media (max-width: 560px){.ctab{grid-template-columns:minmax(0,1fr);grid-template-areas:"ph" "tx" "bt"}.cta-ph{align-items:flex-start !important;text-align:left !important}.cta-bt{align-items:stretch !important;text-align:center !important}.cta-bt a{align-self:stretch !important}}\n.eco td+td,.eco th+th{', 1)
assert '.ctab{display:grid' in p

# cartes des formules : croix grise (au lieu du tiret) pour ce qui n'est pas inclus ; le rond « prérequis » du Coaching reste
_n = p.count('role="img" aria-label="Non inclus" style="flex-shrink: 0"><path d="M7 12h10"/></svg>')
assert _n == 6, _n
p = p.replace('role="img" aria-label="Non inclus" style="flex-shrink: 0"><path d="M7 12h10"/></svg>',
              'aria-hidden="true" style="flex-shrink: 0"><path d="M6.5 6.5l11 11M17.5 6.5l-11 11"/></svg>')

# lien vers la page « Examen PMP 2026 : ce qui change » (19/12)
_a = '<p style="font-size: 13px; color: #5B6475; padding-top: 12px">Source : Examination Content Outline du PMP®, PMI, version 2026.</p>'
assert p.count(_a) == 1
p = p.replace(_a, '<p style="font-size: 13px; color: #5B6475; padding-top: 12px">Source : Examination Content Outline du PMP®, PMI, version 2026. <a href="/examen-pmp-2026" style="color: #0E1A2F; font-weight: 500">Le point complet sur l’examen 2026 →</a></p>')
(S / "Accueil.dc.html").write_text(p)
print("ok", len(p))
