# Construit /prix-certification-pmp (article du Blog du PMP) à partir de la page article déjà en ligne (même en-tête, pied, styles).
# Contenu : doc « Prix du PMP en France en 2026 » (19/12/2026). Modifications à la vérification :
#  - noms d'organismes concurrents retirés (fourchettes de prix conservées) ;
#  - CPF : la phrase « le PMP n'est pas inscrit au répertoire » est remplacée (statut actuel non vérifiable) ; 150 € confirmé (décret 2026-234) ;
#  - Clé en main : « adhésion PMI et frais d'examen inclus », prix TTC.
import re, json, sys

SRC = "/home/claude/dmc/examen-pmp-2026.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/dmc/prix-certification-pmp.html"
URL = "https://www.dm-consulting.io/prix-certification-pmp"
TITLE = "Prix du PMP en France en 2026 : le budget complet | DM Consulting"
DESC = ("Combien coûte la certification PMP en 2026 ? Frais du PMI, 35 heures de formation, financement : "
        "le budget réel, de 750 € à 5 000 € selon le format.")
DIAG = "https://pmp.dm-consulting.io/diagnostic?src=blog-prix"

s = open(SRC).read()
s = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", s, count=1)
s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', s, count=1)
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Prix du PMP® en France en 2026 : le budget complet">', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', s, count=1)
s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', s, count=1)
s = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", s, flags=re.S)

FAQ = [
    ("Combien coûte la certification PMP en France en 2026 ?",
     "Entre 750 € et 5 000 € environ : examen du PMI (environ 360 à 400 € pour un membre), adhésion facultative (environ 150 à 165 €) et 35 heures de formation obligatoires (de moins de 200 € à plus de 4 000 € selon le format)."),
    ("Combien coûte l’examen PMP en euros ?",
     "Environ 360 à 400 € pour un membre du PMI et 575 à 640 € pour un non-membre, selon le taux de change. Le PMI fixe ses prix en dollars (425 $ et 675 $ en novembre 2026)."),
    ("L’adhésion au PMI est-elle obligatoire ?",
     "Non, mais elle est rentable : la réduction sur l’examen dépasse son coût dès la première tentative."),
    ("Peut-on passer le PMP sans formation ?",
     "Non. 35 heures de formation en management de projet sont exigées, sauf si vous détenez une certification CAPM® active. Les livres et les examens blancs seuls ne comptent pas."),
    ("Le PMP est-il finançable par le CPF ?",
     "Seulement via une formation qui prépare une certification enregistrée auprès de France Compétences. Le financement par l’employeur reste la voie la plus courante."),
    ("Combien coûte un repassage ?",
     "275 $ pour un membre, 375 $ pour un non-membre, dans la limite de trois tentatives par année d’éligibilité."),
]
ld = [
    {"@context": "https://schema.org", "@type": "Article", "headline": "Prix du PMP en France en 2026 : le budget complet",
     "description": DESC, "inLanguage": "fr-FR", "datePublished": "2026-12-19", "dateModified": "2026-12-19", "mainEntityOfPage": URL,
     "author": {"@type": "Person", "name": "Martial K. Djomatin", "jobTitle": "Formateur PMP"},
     "publisher": {"@type": "Organization", "name": "DM Consulting", "url": "https://www.dm-consulting.io/"}},
    {"@context": "https://schema.org", "@type": "FAQPage",
     "mainEntity": [{"@type": "Question", "name": q.replace("®", ""), "acceptedAnswer": {"@type": "Answer", "text": a.replace("®", "")}} for q, a in FAQ]},
]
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
NB = "&nbsp;"

c = []
c.append('<p style="margin: 0; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9A5208;"><a href="/blog" style="color: #9A5208; text-decoration: none;">Le Blog du PMP</a> · Budget et financement</p>\n')
c.append('<h1 style="font-family: Newsreader, serif; font-size: clamp(36px, 4.6vw, 58px); line-height: 1.08; letter-spacing: -1px; color: #0E1A2F; margin-top: 16px;">Prix du PMP® en France en&nbsp;2026&nbsp;: le budget complet</h1>\n')
c.append('<p style="margin: 20px 0 0; font-size: 15px; line-height: 1.6; color: #636B7D;">Par <a href="/#fondateur">Martial K. Djomatin</a>, formateur PMP® · DM Consulting, PMI® Authorized Training Partner n°&nbsp;C019704 · Mis à jour le 19&nbsp;décembre&nbsp;2026</p>\n')

c.append(h2("La réponse en 30 secondes"))
c.append(p(f"Obtenir la certification PMP® coûte {B('entre 750 € et 5 000 € environ')} en 2026. Le budget se compose de trois postes :"))
c.append(ul([
    f"{B('L’examen du PMI')} : environ 360 à 400 € si vous êtes membre du PMI, 575 à 640 € sinon.",
    f"{B('L’adhésion au PMI')} (facultative) : environ 150 à 165 € la première année. Elle se rembourse presque toujours sur le prix de l’examen.",
    f"{B('Les 35 heures de formation obligatoires')} : c’est le poste qui fait varier le budget, de moins de 200 € pour un cours en ligne à plus de 4 000 € pour un stage de 5 jours.",
], "ol"))
c.append(p("Les montants en euros sont des conversions approximatives : le PMI fixe ses prix en dollars."))

c.append(h2("Les frais officiels du PMI", "frais-pmi"))
c.append(p("Le PMI ne facture rien au dépôt du dossier. Vous payez l’examen une fois votre candidature acceptée, au moment de réserver votre date."))
c.append(table(["Frais (tarifs relevés en novembre 2026)", "Membre du PMI", "Non-membre"], [
    ["Examen PMP, 1re tentative", f"425{NB}$ (≈{NB}360-400{NB}€)", f"675{NB}$ (≈{NB}575-640{NB}€)"],
    ["Repassage (dans l’année d’éligibilité)", f"275{NB}$ (≈{NB}235-260{NB}€)", f"375{NB}$ (≈{NB}320-355{NB}€)"],
    ["Adhésion au PMI, 1re année", f"164{NB}$ + 10{NB}$ de frais d’inscription", "—"],
]))
c.append(p(f"{B('Faut-il adhérer au PMI ?')} Presque toujours, oui. L’écart sur l’examen (250 $) dépasse le coût de l’adhésion (174 $ la première année). L’écart se creuse encore en cas de repassage. L’adhésion donne aussi accès au guide PMBOK® en numérique."))
c.append(p("Le PMI revoit ses tarifs régulièrement et les fixe par région. Vérifiez le montant affiché sur pmi.org au moment de payer."))

c.append(h2("Les 35 heures de formation : de 200 € à plus de 4 000 €", "formation"))
c.append(p("La formation est obligatoire pour candidater, sauf si vous détenez une certification CAPM® active. Les prix dépendent surtout du format."))
c.append(table(["Format", "Prix constatés en France (décembre 2026)"], [
    ["Cours en ligne à la demande, sans formateur", "moins de 200 € à environ 700 €"],
    ["Formation à distance avec coaching", "1 650 € à 3 500 €"],
    ["Stage de 5 jours (35 h) en salle ou en classe virtuelle", "3 150 € à 4 620 €"],
]))
c.append(p("Fourchettes relevées sur les pages publiques d’organismes de formation français le 19 décembre 2026, hors taxes ou toutes taxes comprises selon l’organisme."))
c.append(p("Deux points avant de comparer les prix :"))
c.append(ul([
    f"{B('Depuis le 1er décembre 2026, une formation en direct ne compte pour vos 35 heures que si elle est donnée par un partenaire agréé du PMI (ATP)')}, un prestataire agréé en Chine ou un programme universitaire accrédité. Une formation en direct moins chère mais non agréée peut ne pas être acceptée dans votre dossier.",
    f"{B('Regardez ce qui est inclus.')} Certains prix comprennent l’examen, l’adhésion, les examens blancs ou un second passage ; d’autres non. Comparez des budgets complets, pas des prix d’appel.",
]))

c.append(h2("Budget total selon votre façon de vous préparer", "budget"))
c.append(p("Calculé pour un candidat qui adhère au PMI (adhésion + examen ≈ 510 à 565 €), sans repassage."))
c.append(table(["Scénario", "Formation", "Budget total estimé"], [
    ["En autonomie : cours en ligne + révisions seul", "200 à 700 €", B("environ 750 à 1 250 €")],
    ["À distance avec un coach", "1 650 à 3 500 €", B("environ 2 200 à 4 000 €")],
    ["Stage intensif de 5 jours", "3 150 à 4 620 €", B("environ 3 700 à 5 200 €")],
]))
c.append(p("Le moins cher n’est pas toujours le plus économique. Un échec coûte au minimum 275 $ de repassage, plus des semaines de révisions en plus. Le vrai calcul : le prix de la préparation, divisé par vos chances de réussir du premier coup."))

c.append(h2("Comment financer votre PMP", "financement"))
c.append(ul([
    f"{B('Votre employeur.')} C’est le financement le plus courant pour le PMP. La formation peut entrer dans le plan de développement des compétences de l’entreprise, avec une prise en charge possible par son OPCO. Condition : l’organisme doit être certifié Qualiopi.",
    f"{B('Le CPF.')} Il ne finance que les formations qui préparent une certification enregistrée auprès de France Compétences : vérifiez la fiche de la formation sur moncompteformation.gouv.fr. Une participation forfaitaire de 150 € reste à votre charge depuis le 2 avril 2026, sauf cas d’exonération ; votre employeur peut la prendre en charge.",
    f"{B('France Travail.')} Si vous êtes demandeur d’emploi, une aide individuelle à la formation peut être demandée à votre conseiller.",
    f"{B('Indépendants.')} Votre fonds d’assurance formation (FIFPL, AGEFICE selon votre activité) peut prendre en charge une partie du coût.",
]))
c.append(p("DM Consulting est certifié Qualiopi : nos formations peuvent être financées par votre employeur. Elles ne sont pas éligibles au CPF à ce jour."))

c.append(h2("Les coûts qu’on oublie"))
c.append(ul([
    f"{B('Le repassage.')} 275 $ pour un membre, 375 $ pour un non-membre, à chaque nouvelle tentative (trois au maximum dans l’année d’éligibilité).",
    f"{B('Le report ou l’annulation de l’examen.')} Des frais peuvent s’appliquer si vous déplacez votre date trop tard. Consultez les conditions avant de réserver.",
    f"{B('Les examens blancs.')} Indispensables pour l’examen 2026 et ses études de cas. Ils sont parfois inclus dans la formation, parfois vendus à part.",
    f"{B('Votre temps.')} Comptez plusieurs semaines de révisions en plus des 35 heures. C’est souvent le vrai coût.",
]))

c.append(h2("Le coût pour garder la certification"))
c.append(p("La certification PMP est valable 3 ans. Pour la renouveler, il faut :"))
c.append(ul([
    f"cumuler {B('60 unités de développement professionnel (PDU)')} sur 3 ans (formations, webinaires, lectures, contributions au métier) ;",
    f"payer des {B('frais de renouvellement')}, couramment indiqués à environ 60 $ pour un membre et 150 $ pour un non-membre.",
]))
c.append(p("Beaucoup de PDU s’obtiennent gratuitement, notamment via les webinaires réservés aux membres du PMI."))

c.append(h2("Nos formules Fast PMP", "formules"))
c.append(table(["Formule", "Prix", "Ce qui est compris"], [
    ['<a href="/fast-pmp-cle-en-main">Fast PMP Clé en main</a>', f"2{NB}990{NB}€ TTC", "35 heures de formation par un partenaire agréé du PMI, coaching en groupe de 6, adhésion PMI et frais d’examen inclus"],
    ['<a href="/fast-pmp-coaching">Fast PMP Coaching</a>', f"699{NB}€ TTC", "4 semaines de coaching en groupe de 6, pour ceux qui ont déjà leurs 35 heures"],
    ['<a href="/fast-pmp-essentiel">Fast PMP Essentiel</a>', f"69{NB}€ TTC tous les 3 mois", "Plateforme d’entraînement, 7 jours d’essai gratuits"],
]))
c.append(p("Avec le Clé en main, vous connaissez votre budget dès le départ : formation, adhésion au PMI et examen sont dans le même prix."))

c.append(h2("Questions fréquentes", "faq"))
faq_html = []
for q, a in FAQ[1:]:
    faq_html.append(
        '<details style="border-bottom: 1px solid #E6E8EC; padding: 20px 0;">'
        f'<summary style="display: flex; justify-content: space-between; gap: 16px; align-items: flex-start; font-size: 17px; font-weight: 600; color: #0E1A2F; line-height: 1.45;">{q.replace(' ?', '&nbsp;?')}'
        '<span class="plus" aria-hidden="true" style="flex: none; font-size: 22px; line-height: 1; color: #9A5208; transition: transform .2s;">+</span></summary>'
        f'<p style="margin: 12px 0 0; font-size: 16px; line-height: 1.7; color: #3D4659;">{a}</p></details>')
c.append('<div style="margin-top: 12px; border-top: 1px solid #E6E8EC;">' + "".join(faq_html) + '</div>\n')

c.append('<div style="margin-top: 64px; background: #0E1A2F; border-radius: 24px; padding: clamp(28px, 4vw, 44px); color: #FFFFFF;">'
         '<p style="margin: 0; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #E2A66B;">Avant de payer quoi que ce soit</p>'
         '<h2 style="font-family: Newsreader, serif; font-size: clamp(26px, 3vw, 34px); line-height: 1.2; color: #FFFFFF; margin: 12px 0 0;">Sachez quelle préparation vous suffit vraiment.</h2>'
         '<p style="margin: 12px 0 0; font-size: 17px; line-height: 1.65; color: #C5CDDD;">Le diagnostic PMP® gratuit : 18 questions, environ 15 minutes, et votre niveau sur chaque domaine de l’examen 2026.</p>'
         '<div style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px;">'
         f'<a href="{DIAG}" style="text-decoration: none; background: #FFFFFF; color: #0E1A2F; padding: 15px 26px; border-radius: 999px; font-weight: 500; font-size: 16px; white-space: nowrap;">Faire le diagnostic gratuit</a>'
         '<a href="/formules#comparer" style="text-decoration: none; border: 1px solid rgba(255,255,255,.35); color: #FFFFFF; padding: 14px 26px; border-radius: 999px; font-weight: 500; font-size: 16px; white-space: nowrap;">Comparer les formules</a>'
         '</div></div>\n')

c.append(h2("Sources"))
c.append(ul([
    "PMI, <em>Grandes lignes du contenu de l’examen PMP®</em>, juillet 2026 : exigences de formation, repassage, renouvellement.",
    'PMI, <a href="https://www.pmi.org/certifications/project-management-pmp/new-exam" rel="noopener"><em>What’s new in the updated PMP® exam?</em></a> : règle du 1er décembre 2026 sur les formations en direct.',
    "Tarifs du PMI : relevés de la boutique du PMI publiés par AgileFever (4 novembre 2026).",
    "Participation forfaitaire CPF : décret n° 2026-234 du 30 mars 2026 (service-public.gouv.fr).",
    "Prix des formations : pages publiques d’organismes de formation français, consultées le 19 décembre 2026.",
]))

body = "".join(c)
i = s.find("</header>"); j = s.find("<footer")
assert 0 < i < j
s = (s[:i] + '</header>\n<main id="contenu" class="legal art" style="padding: clamp(48px, 7vw, 96px) 24px clamp(64px, 9vw, 120px);">\n'
     '<article style="max-width: 760px; margin: 0 auto;">\n' + body + '</article>\n</main>\n' + s[j:])
for bad in ["Orsys", "Dawan", "Ambient", "Crossthink", "Elitek", "PM Coaching"]:
    assert bad not in s, bad
open(OUT, "w").write(s)
print("ok", OUT, len(s))
