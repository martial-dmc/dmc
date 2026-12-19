# Construit /dossier-pmi-pmp (article du Blog du PMP) à partir de la page article déjà en ligne.
# Contenu : doc « Monter son dossier PMI pour le PMP en 2026 » (19/12/2026). Modifications à la vérification :
#  - « même si vous passez l'examen en français » retiré (examen en anglais avec aide linguistique, pas de source officielle) ;
#  - attestation : « avec notre numéro ATP » adouci (contenu de l'attestation non vérifié) ;
#  - source « ECO » sans lien trompeur vers une page générale ; titre exact du billet de blog du PMI.
import re, json, sys

SRC = "/home/claude/dmc/examen-pmp-2026.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/dmc/dossier-pmi-pmp.html"
URL = "https://www.dm-consulting.io/dossier-pmi-pmp"
TITLE = "Dossier PMI pour le PMP en 2026 : le guide complet | DM Consulting"
DESC = ("Monter son dossier PMI pour le PMP en 2026 : diplôme et mois d’expérience, description des projets, 35 heures, "
        "audit et erreurs à éviter. Le guide pas à pas, en français.")
DIAG = "https://pmp.dm-consulting.io/diagnostic?src=blog-dossier"
NB = "&nbsp;"

s = open(SRC).read()
s = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", s, count=1)
s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', s, count=1)
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Monter son dossier PMI pour le PMP® en 2026">', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', s, count=1)
s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', s, count=1)
s = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", s, flags=re.S)

FAQ = [
    ("Le dossier PMI est-il payant ?",
     'Non. Le dépôt est gratuit ; les frais d’examen se paient après acceptation, au moment de réserver l’examen. Le détail est dans notre article <a href="/prix-certification-pmp">Prix du PMP® en France en 2026</a>.'),
    ("Faut-il le remplir en anglais ?", "Oui. Rédigez vos descriptions de projets en anglais."),
    ("Combien de temps pour obtenir la réponse ?",
     "Environ 5 jours ouvrés après l’envoi, si le dossier n’est pas audité. En cas d’audit, comptez le temps de réunir les pièces (90 jours maximum), puis quelques jours de vérification."),
    ("Combien de temps mon éligibilité dure-t-elle ?",
     "Un an à partir de l’acceptation. Vous pouvez passer l’examen jusqu’à trois fois pendant cette année."),
    ("Mon expérience doit-elle être rémunérée ?",
     "Non, mais elle doit avoir eu lieu dans un cadre professionnel. Un projet scolaire ou personnel ne compte pas."),
    ("Je n’ai pas assez de mois. Que faire ?",
     "Continuez à cumuler, ou visez d’abord la certification CAPM®, que le PMI recommande dans ce cas."),
]
strip = lambda t: re.sub(r"<[^>]+>", "", t).replace("®", "")
ld = [
    {"@context": "https://schema.org", "@type": "Article", "headline": "Monter son dossier PMI pour le PMP en 2026",
     "description": DESC, "inLanguage": "fr-FR", "datePublished": "2026-12-19", "dateModified": "2026-12-19", "mainEntityOfPage": URL,
     "author": {"@type": "Person", "name": "Martial K. Djomatin", "jobTitle": "Formateur PMP"},
     "publisher": {"@type": "Organization", "name": "DM Consulting", "url": "https://www.dm-consulting.io/"}},
    {"@context": "https://schema.org", "@type": "FAQPage",
     "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in FAQ]},
]
k0 = s.find("</style>")
s = s[:k0] + '\n@media (max-width: 600px){.schema-svg{display:none !important}.schema-list{display:block !important}}\n' + s[k0:]
i = s.find("</head>")
s = s[:i] + "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld) + s[i:]

P = 'style="margin: 14px 0 0; font-size: 17px; line-height: 1.75; color: #3D4659;"'
H2 = 'style="font-family: Newsreader, serif; font-size: clamp(26px, 3vw, 32px); line-height: 1.2; color: #0E1A2F; margin: 56px 0 0;"'
UL = 'style="margin: 14px 0 0; padding-left: 22px; font-size: 17px; line-height: 1.7; color: #3D4659;"'
LI = 'style="margin: 8px 0 0;"'
B = "<strong>{}</strong>".format
def p(t): return f'<p {P}>{t}</p>\n'
def h2(t, id_=""): return f'<h2{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""} {H2}>{t}</h2>\n'
def ul(items, tag="ul"): return f'<{tag} {UL}>' + "".join(f'<li {LI}>{x}</li>' for x in items) + f'</{tag}>\n'
def table(head, rows):
    th = "".join(f'<th scope="col">{x}</th>' for x in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>\n'

# ---- schéma des étapes (SVG statique, couleurs du site) ----
def diagram():
    W, H, mx, ax = 240, 56, 230, 560
    edge, accent, ink, quiet = "#C9CED8", "#9A5208", "#0E1A2F", "#5B6475"
    def box(cx, cy, main=False):
        fill = f'fill="{accent}" fill-opacity="0.10"' if main else 'fill="#FFFFFF"'
        stroke = f'stroke="{accent}" stroke-width="2"' if main else f'stroke="{edge}" stroke-width="1.25"'
        return f'<rect x="{cx-W//2}" y="{cy-H//2}" width="{W}" height="{H}" rx="10" {fill} {stroke}/>'
    def label(cx, cy, main, sub, sub_ink=False):
        return (f'<text x="{cx}" y="{cy-4}" text-anchor="middle" font-weight="600" fill="{ink}">{main}</text>'
                f'<text x="{cx}" y="{cy+13}" text-anchor="middle" font-size="11.5" fill="{ink if sub_ink else quiet}">{sub}</text>')
    a = 'marker-end="url(#fleche)"'
    parts = [f'<svg viewBox="0 36 760 506" role="img" aria-labelledby="schema-titre" font-family="Inter, system-ui, sans-serif" font-size="13" class="schema-svg" style="width: 100%; height: auto; display: block;">',
             '<title id="schema-titre">Candidature PMP : créer un compte sur pmi.org, remplir le dossier, vérification par le PMI, audit éventuel, dossier accepté (frais d’examen payés à ce stade), réserver l’examen.</title>',
             f'<defs><marker id="fleche" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{edge}"/></marker></defs>',
             f'<g fill="none" stroke="{edge}" stroke-width="1.25">'
             f'<path d="M{mx} 104V128" {a}/><path d="M{mx} 184V208" {a}/><path d="M{mx} 264V286" {a}/>'
             f'<path d="M{mx+70} 326H{ax-W//2}" {a}/><path d="M{mx} 366V398" {a}/>'
             f'<path d="M{ax} 354V426H{mx+W//2}" {a}/><path d="M{mx} 454V478" {a}/></g>',
             box(mx, 76) + label(mx, 76, "Créer un compte sur pmi.org", "gratuit"),
             box(mx, 156) + label(mx, 156, "Remplir le dossier en ligne", "en anglais · 90 jours maximum"),
             box(mx, 236) + label(mx, 236, "Vérification par le PMI", "environ 5 jours ouvrés"),
             f'<polygon points="{mx-70},326 {mx},286 {mx+70},326 {mx},366" fill="#FFFFFF" stroke="{edge}" stroke-width="1.25"/>',
             f'<text x="{mx}" y="330" text-anchor="middle" font-weight="600" fill="{ink}">Audit ?</text>',
             f'<text x="{mx-82}" y="330" text-anchor="end" font-size="11.5" fill="{quiet}">tiré au sort</text>',
             f'<text x="{(mx+70+ax-W//2)//2}" y="318" text-anchor="middle" font-size="11.5" fill="{quiet}">oui</text>',
             f'<text x="{mx+10}" y="386" font-size="11.5" fill="{quiet}">non</text>',
             box(ax, 326) + label(ax, 326, "Audit : envoyer les pièces", "diplôme, 35 h, signatures · 90 j"),
             f'<text x="{(ax+mx+W//2)//2}" y="418" text-anchor="middle" font-size="11.5" fill="{quiet}">validé</text>',
             box(mx, 426, True) + label(mx, 426, "Dossier accepté", "frais d’examen payés à ce stade", True),
             box(mx, 506) + label(mx, 506, "Réserver l’examen", "1 an d’éligibilité · 3 tentatives"),
             '</svg>']
    return ('<figure style="margin: 28px 0 0; border: 1px solid #E6E8EC; border-radius: 16px; padding: clamp(12px, 2.5vw, 24px); background: #FFFFFF;">'
            '<p style="margin: 0 0 8px; font-size: 15px; font-weight: 600; color: #0E1A2F;">Les frais d’examen se paient seulement après acceptation du dossier</p>'
            + "".join(parts) +
            '<ol class="schema-list" style="display: none; margin: 4px 0 0; padding-left: 22px; font-size: 16px; line-height: 1.6; color: #3D4659;">'
            '<li style="margin: 6px 0 0;"><strong>Créer un compte sur pmi.org</strong> (gratuit)</li>'
            '<li style="margin: 6px 0 0;"><strong>Remplir le dossier en ligne</strong> (en anglais, 90 jours maximum)</li>'
            '<li style="margin: 6px 0 0;"><strong>Vérification par le PMI</strong> (environ 5 jours ouvrés)</li>'
            '<li style="margin: 6px 0 0;"><strong>Audit éventuel</strong>, tiré au sort : envoyer diplôme, attestation des 35 h et signatures sous 90 jours</li>'
            '<li style="margin: 6px 0 0;"><strong style="color: #9A5208;">Dossier accepté</strong> : les frais d’examen se paient à ce stade</li>'
            '<li style="margin: 6px 0 0;"><strong>Réserver l’examen</strong> (1 an d’éligibilité, 3 tentatives)</li></ol>'
            '<figcaption style="margin-top: 8px; font-size: 13px; color: #636B7D;">Candidature PMP : 6 étapes, 1 audit possible.</figcaption></figure>\n')

c = []
c.append('<p style="margin: 0; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9A5208;"><a href="/blog" style="color: #9A5208; text-decoration: none;">Le Blog du PMP</a> · Candidature</p>\n')
c.append('<h1 style="font-family: Newsreader, serif; font-size: clamp(36px, 4.6vw, 58px); line-height: 1.08; letter-spacing: -1px; color: #0E1A2F; margin-top: 16px;">Monter son dossier PMI pour le PMP® en&nbsp;2026</h1>\n')
c.append('<p style="margin: 20px 0 0; font-size: 15px; line-height: 1.6; color: #636B7D;">Par <a href="/#fondateur">Martial K. Djomatin</a>, formateur PMP® · DM Consulting, PMI® Authorized Training Partner n°&nbsp;C019704 · Mis à jour le 19&nbsp;décembre&nbsp;2026</p>\n')

c.append(h2("La réponse en 30 secondes"))
c.append(p("Le dossier PMI se remplit en ligne sur pmi.org, gratuitement, en anglais. Il tient en trois blocs :"))
c.append(ul([
    f"{B('Votre diplôme')}, qui fixe l’expérience exigée : 36 mois avec une licence, 48 mois avec un Bac+2, 60 mois avec le bac.",
    f"{B('Vos projets')}, un par un, chacun décrit en 200 à 500 mots, sur les 10 dernières années, sans compter deux fois les mois en parallèle.",
    f"{B('Vos 35 heures de formation')}, terminées avant l’envoi. Depuis le 1er décembre 2026, une formation en direct ne compte que si elle vient d’un partenaire agréé (ATP) du PMI.",
]))
c.append(p("Une fois le dossier envoyé, le PMI le vérifie en 5 jours ouvrés environ. Une partie des dossiers est tirée au sort pour un audit : vous avez alors 90 jours pour envoyer les justificatifs. Les frais d’examen se paient seulement après acceptation."))

c.append(h2("Avant de commencer : quatre vérifications", "verifications"))
c.append(p("Vérifiez ces quatre points avant d’ouvrir le formulaire. Un seul manque, et le dossier bloque."))
c.append(table(["Votre diplôme", "Expérience de direction de projet exigée"], [
    ["Baccalauréat (niveau 4)", "60 mois (5 ans)"],
    ["Bac+2, BTS, DUT (niveau 5)", "48 mois (4 ans)"],
    ["Licence ou plus (niveau 6 et plus)", "36 mois (3 ans)"],
    ["Diplôme d’un programme accrédité GAC par le PMI", "24 mois (2 ans)"],
]))
c.append(ul([
    f"{B('Votre niveau de diplôme.')} Le PMI raisonne en niveaux européens (CEC). Un titre « professionnel » ou « avancé » ne vaut un niveau 6 que si une autorité officielle le classe à ce niveau.",
    f"{B('Vos mois d’expérience sur les 10 dernières années.')} Seuls comptent les mois où vous avez dirigé des projets dans un cadre professionnel, sans double comptage.",
    f"{B('Vos 35 heures de formation, terminées.')} Le dossier ne part pas sans elles.",
    f"{B('Une certification CAPM® active ?')} Elle vous dispense de justifier les 35 heures.",
], "ol"))

c.append(h2("Les étapes, du compte pmi.org à l’examen", "etapes"))
c.append(p("Le dossier se dépose gratuitement ; vous ne payez l’examen qu’une fois le dossier accepté. Un audit ajoute une étape, pas un refus, si vos pièces sont prêtes."))
c.append(diagram())
c.append(p("La candidature s’enregistre au fur et à mesure : vous pouvez la reprendre en plusieurs fois, dans la limite de 90 jours après l’avoir commencée."))

c.append(h2("Décrire un projet : ce que le PMI veut lire", "projets"))
c.append(p("Chaque projet se déclare séparément. Le formulaire demande pour chacun : le titre du projet, l’organisation, votre fonction, l’approche (prédictive, agile ou hybride), la taille de l’équipe, le budget, les dates de début et de fin, puis une description. Le PMI indique qu’une description typique fait 200 à 500 mots."))
c.append(p("Ce qui compte, c’est votre rôle, pas le projet. Le PMI le rappelle lui-même : décrivez ce que vous avez dirigé, pas ce que l’entreprise a livré. Un intitulé de poste « chef de projet » ne suffit pas à faire compter un projet."))
c.append(p("Une description solide répond à six questions, dans cet ordre :"))
c.append(ul([
    f"{B('L’objectif')} : ce que le projet devait accomplir, en une phrase.",
    f"{B('Votre rôle')} : ce que vous dirigiez, et avec quelle autorité.",
    f"{B('Les activités que vous avez menées')} : cadrage, planning, budget, risques, parties prenantes, pilotage, clôture.",
    f"{B('Avec qui')} : l’équipe, le sponsor, les fournisseurs, les autres services.",
    f"{B('Les livrables')} : ce qui a été produit.",
    f"{B('Le résultat')} : la valeur obtenue, chiffrée si possible.",
], "ol"))
c.append(table(["Description faible", "Description solide"], [
    ["« J’ai participé au déploiement d’un nouveau logiciel. »",
     f"« J’ai dirigé le déploiement d’un ERP dans trois business units : recueil des besoins, planning des jalons, suivi des risques, plan de communication et bascule. Équipe de 8 personnes, budget de 400{NB}k€. Mise en service à la date prévue. »"],
]))
c.append(p("Rédigez en anglais, avec des verbes d’action à la première personne : <em>I led</em>, <em>I planned</em>, <em>I managed</em>, <em>I delivered</em>. N’exagérez rien : en cas d’audit, chaque projet doit être confirmé par écrit par quelqu’un qui l’a vu."))

c.append(h2("Compter ses mois sans chevauchement", "mois"))
c.append(p("Le PMI compte des mois, pas des projets. Deux projets menés en même temps ne doublent pas votre expérience."))
c.append(p("L’exemple du PMI : le projet I court du 1er janvier au 31 mars, il compte 3 mois. Le projet II court du 1er février au 31 mai, mais février et mars sont déjà comptés : il n’ajoute que 2 mois. Total : 5 mois, de janvier à mai."))
c.append(p("Avant de remplir le formulaire, faites une frise de vos projets sur 10 ans, mois par mois. Additionnez les mois couverts par au moins un projet. Vous savez alors si vous atteignez 36, 48 ou 60 mois, et quels projets déclarer en priorité."))
c.append(p("Ce qui ne compte pas : les projets scolaires, la recherche universitaire d’un diplôme, les événements personnels, les travaux chez soi, et le travail routinier, opérationnel ou administratif. Une tâche hebdomadaire récurrente n’est pas un projet ; une initiative avec un objectif, un début et une fin, si."))

c.append(h2("Déclarer les 35 heures de formation", "35-heures"))
c.append(p("Pour chaque formation, le formulaire demande l’organisme, l’intitulé, les dates et le nombre d’heures. Les heures doivent être terminées avant l’envoi du dossier."))
c.append(p("Trois règles décident si vos heures comptent :"))
c.append(ul([
    f"{B('Depuis le 1er décembre 2026, une formation en direct')} (en salle ou en visio avec un formateur) ne compte que si elle vient d’un partenaire agréé (ATP) du PMI, d’un prestataire agréé en Chine (REP) ou d’un programme universitaire accrédité. Les formations suivies avant cette date restent valables selon les anciennes règles.",
    f"{B('Une formation en ligne à votre rythme')} compte, quel que soit l’organisme, si elle se termine par une évaluation.",
    f"{B('Les livres et les examens blancs seuls ne comptent pas.')} Une heure de cours vaut une heure ; dans un cursus universitaire, seules les heures consacrées au management de projet comptent.",
]))
c.append(p("Gardez l’attestation de fin de formation : c’est la première pièce demandée en cas d’audit. Chez DM Consulting, partenaire agréé du PMI sous le n°&nbsp;C019704, l’attestation des 35 heures est remise à la fin de la formation."))

c.append(h2("L’audit : trois pièces à préparer dès maintenant", "audit"))
c.append(p("Le PMI tire au sort une partie des dossiers pour un audit, et se réserve le droit d’auditer n’importe quel candidat. Vous êtes prévenu par e-mail avant de payer l’examen. Tant que l’audit n’est pas bouclé, la suite est bloquée ; une fois validé, votre année d’éligibilité démarre."))
c.append(p("Vous avez 90 jours pour envoyer trois types de pièces :"))
c.append(table(["Pièce", "Ce qu’elle prouve", "Où l’obtenir"], [
    ["Copie du diplôme", "Votre niveau d’études", "Votre établissement"],
    ["Attestation de formation", "Les 35 heures", "L’organisme de formation"],
    ["Vérification signée, une par projet", "Votre rôle et vos dates", "Un manager, superviseur ou sponsor du projet"],
]))
c.append(p(f"{B('Le piège des diplômes français.')} L’ECO 2026 demande des documents attestant votre niveau d’études. Si votre diplôme n’indique pas de niveau, le PMI attend l’un de ces trois éléments : un lien ou un extrait du registre national des qualifications, une déclaration officielle de l’établissement ou du ministère, ou une évaluation formelle par un organisme reconnu. En France, la fiche de votre diplôme au RNCP, sur le site de France Compétences, indique son niveau : repérez-la avant d’envoyer votre dossier."))
c.append(p("Après réception des pièces, l’examen de l’audit prend quelques jours ouvrés. Le plus long, en pratique, c’est de retrouver un ancien manager pour signer : prévenez vos signataires avant même de déposer le dossier."))

c.append(h2("Les 7 erreurs qui retardent un dossier", "erreurs"))
c.append(ul([
    f"{B('Décrire le projet au lieu de son rôle.')} Le PMI veut savoir ce que vous avez dirigé.",
    f"{B('Compter deux fois les mois en parallèle.')} Faites la frise avant de remplir.",
    f"{B('Déclarer du travail courant.')} Le support, l’exploitation ou le reporting récurrent ne sont pas des projets.",
    f"{B('Remonter au-delà de 10 ans.')} Un projet plus ancien ne compte pas.",
    f"{B('Envoyer avant d’avoir fini les 35 heures.')} Les heures doivent être terminées au moment de l’envoi.",
    f"{B('Suivre une formation en direct hors ATP après le 1er décembre 2026.')} Elle ne compte plus.",
    f"{B('Laisser le formulaire traîner.')} Une fois commencée, la candidature doit être envoyée dans les 90 jours. Le dossier est enregistré au fur et à mesure, mais plus rien ne se modifie après l’envoi.",
], "ol"))

c.append(h2("Le dossier, première étape de la méthode FAST"))
c.append(p(f"Dans la méthode FAST, le {B('F')} veut dire {B('Fixer la date')} : dossier PMI et date d’examen posés en première semaine. Une préparation sans date s’étire ; un dossier déposé tôt laisse le temps d’absorber un audit sans décaler l’examen."))
c.append(p("Dans Fast PMP Clé en main, votre dossier d’éligibilité est rédigé avec vous, puis relu. Les frais d’examen et un an d’adhésion au PMI sont payés pour vous. En cas d’audit, nous vous accompagnons."))

c.append(h2("Questions fréquentes", "faq"))
faq_html = []
for q, a in FAQ:
    faq_html.append(
        '<details style="border-bottom: 1px solid #E6E8EC; padding: 20px 0;">'
        f'<summary style="display: flex; justify-content: space-between; gap: 16px; align-items: flex-start; font-size: 17px; font-weight: 600; color: #0E1A2F; line-height: 1.45;">{q.replace(" ?", "&nbsp;?")}'
        '<span class="plus" aria-hidden="true" style="flex: none; font-size: 22px; line-height: 1; color: #9A5208; transition: transform .2s;">+</span></summary>'
        f'<p style="margin: 12px 0 0; font-size: 16px; line-height: 1.7; color: #3D4659;">{a}</p></details>')
c.append('<div style="margin-top: 12px; border-top: 1px solid #E6E8EC;">' + "".join(faq_html) + '</div>\n')

c.append('<div style="margin-top: 64px; background: #0E1A2F; border-radius: 24px; padding: clamp(28px, 4vw, 44px); color: #FFFFFF;">'
         '<p style="margin: 0; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #E2A66B;">Où en êtes-vous sur l’examen 2026 ?</p>'
         '<h2 style="font-family: Newsreader, serif; font-size: clamp(26px, 3vw, 34px); line-height: 1.2; color: #FFFFFF; margin: 12px 0 0;">Dossier prêt ? Mesurez maintenant votre niveau.</h2>'
         '<p style="margin: 12px 0 0; font-size: 17px; line-height: 1.65; color: #C5CDDD;">Le diagnostic PMP® gratuit : 18 questions, environ 15 minutes, un score par domaine.</p>'
         '<div style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px;">'
         f'<a href="{DIAG}" style="text-decoration: none; background: #FFFFFF; color: #0E1A2F; padding: 15px 26px; border-radius: 999px; font-weight: 500; font-size: 16px; white-space: nowrap;">Faire le diagnostic gratuit</a>'
         '<a href="/fast-pmp-cle-en-main" style="text-decoration: none; border: 1px solid rgba(255,255,255,.35); color: #FFFFFF; padding: 14px 26px; border-radius: 999px; font-weight: 500; font-size: 16px; white-space: nowrap;">Voir Fast PMP Clé en main</a>'
         '</div></div>\n')

c.append(h2("Sources"))
c.append(ul([
    "PMI, <em>Project Management Professional (PMP)® — Grandes lignes du contenu de l’examen</em>, juillet 2026 (version française), pages 14 à 17 : admissibilité, formation, enregistrement de l’expérience.",
    'PMI, <a href="https://www.pmi.org/certifications/project-management-pmp/how-to-apply" rel="noopener"><em>How to apply for the PMP</em></a> : candidature, paiement après acceptation, règle des 35 heures au 1er décembre 2026.',
    'PMI, <a href="https://www.pmi.org/blog/pmp-application-experience" rel="noopener"><em>How to Apply for the PMP: What Counts as Project Management Experience</em></a>, 28 août 2026 : ce qui compte, mois sans chevauchement.',
    "PMI, manuel de certification PMP : délais de candidature (90 jours), de vérification et d’audit.",
]))

body = "".join(c)
i = s.find("</header>"); j = s.find("<footer")
assert 0 < i < j
s = (s[:i] + '</header>\n<main id="contenu" class="legal art" style="padding: clamp(48px, 7vw, 96px) 24px clamp(64px, 9vw, 120px);">\n'
     '<article style="max-width: 760px; margin: 0 auto;">\n' + body + '</article>\n</main>\n' + s[j:])
assert "en français" not in body.replace("PMP® en France", "")
open(OUT, "w").write(s)
print("ok", OUT, len(s))
