# Construit /examen-pmp-2026 à partir du gabarit de la page CGV (en-tête, pied, polices et styles du site).
# Contenu : doc « Examen PMP 2026 : ce qui change » (19/12/2026), vérifié contre l'ECO 2026 du PMI.
# Retiré : la question « Peut-on passer l'examen en français ? » (pas de source officielle, décision de Martial).
import re, json, sys

SRC = "/home/claude/dmc/cgv.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/dmc/examen-pmp-2026.html"
URL = "https://www.dm-consulting.io/examen-pmp-2026"
TITLE = "Examen PMP 2026 : ce qui change | DM Consulting"
DESC = ("Nouvel examen PMP depuis le 9 juillet 2026 : 3 domaines repondérés, 240 minutes, études de cas, "
        "éligibilité sur 10 ans. Le point complet, en français.")
DIAG = "https://pmp.dm-consulting.io/diagnostic?src=examen-2026"

s = open(SRC).read()

# ---- <head> ----
head_old = s[:s.find("<style>")]
head_new = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="DM Consulting">
<meta property="og:title" content="Examen PMP® 2026 : ce qui change, et comment s’y préparer">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:locale" content="fr_FR">
<meta property="article:modified_time" content="2026-12-19">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/newsreader-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
'''
assert head_old.count("<title>") == 1
s = head_new + s[len(head_old):]

# ---- styles propres à l'article ----
CSS = ('\n.art table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5;color:#3D4659;margin-top:20px}'
       '.art th,.art td{text-align:left;padding:12px 14px;border-bottom:1px solid #E6E8EC;vertical-align:top}'
       '.art th{font-weight:600;color:#0E1A2F;background:#F4F5F7;font-size:14px}'
       '.art td:first-child{color:#0E1A2F}.art strong{color:#0E1A2F;font-weight:600}'
       '.tbl{overflow-x:auto;-webkit-overflow-scrolling:touch}'
       '@media (max-width: 560px){.art table{font-size:14px}.art th,.art td{padding:10px 8px}}\n')
i = s.find("</style>")
s = s[:i] + CSS + s[i:]

# ---- données structurées (Article + FAQ) ----
FAQ = [
    ("Qu’est-ce qui change à l’examen PMP en 2026 ?",
     "Depuis le 9 juillet 2026, l’examen PMP suit l’ECO 2026 : le domaine Environnement de l’entreprise passe de 8 % à 26 %, "
     "l’examen dure 240 minutes pour 180 questions avec des études de cas et des questions sur graphiques, et l’expérience se compte sur les 10 dernières années."),
    ("J’ai commencé à réviser avec des supports 2021. Dois-je tout recommencer ?",
     "Non. Les principes de fond restent les mêmes. Concentrez-vous sur ce qui a bougé : le domaine Environnement de l’entreprise (26 %), les études de cas et la part d’agile-hybride (60 %)."),
    ("Combien de tentatives pour l’examen PMP ?",
     "Jusqu’à trois tentatives pendant l’année d’éligibilité. Après trois échecs, il faut attendre un an avant une nouvelle candidature."),
    ("Mes 35 heures de formation déjà suivies restent-elles valables ?",
     "Oui, si elles ont été suivies avant le 1er décembre 2026 et portent sur le management de projet. Il n’y a pas de date limite sur l’ancienneté des heures de formation."),
]
ld = [
    {"@context": "https://schema.org", "@type": "Article",
     "headline": "Examen PMP 2026 : ce qui change, et comment s’y préparer",
     "description": DESC, "inLanguage": "fr-FR", "dateModified": "2026-12-19", "datePublished": "2026-12-19",
     "mainEntityOfPage": URL,
     "author": {"@type": "Person", "name": "Martial K. Djomatin", "jobTitle": "Formateur PMP"},
     "publisher": {"@type": "Organization", "name": "DM Consulting", "url": "https://www.dm-consulting.io/"}},
    {"@context": "https://schema.org", "@type": "FAQPage",
     "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
]
LD = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
i = s.find("</head>")
s = s[:i] + LD + s[i:]

# ---- contenu ----
P = 'style="margin: 14px 0 0; font-size: 17px; line-height: 1.75; color: #3D4659;"'
H2 = 'style="font-family: Newsreader, serif; font-size: clamp(26px, 3vw, 32px); line-height: 1.2; color: #0E1A2F; margin: 56px 0 0;"'
H3 = 'style="font-family: Newsreader, serif; font-size: 23px; line-height: 1.25; color: #0E1A2F; margin: 32px 0 0;"'
UL = 'style="margin: 14px 0 0; padding-left: 22px; font-size: 17px; line-height: 1.7; color: #3D4659;"'
LI = 'style="margin: 8px 0 0;"'

def p(t): return f'<p {P}>{t}</p>\n'
def h2(t, id_=""): return f'<h2{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""} {H2}>{t}</h2>\n'
def h3(t): return f'<h3 {H3}>{t}</h3>\n'
def ul(items, tag="ul"): return f'<{tag} {UL}>' + "".join(f'<li {LI}>{x}</li>' for x in items) + f'</{tag}>\n'
def table(head, rows):
    th = "".join(f'<th scope="col">{x}</th>' for x in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>\n'

B = "<strong>{}</strong>".format
c = []
c.append('<p style="margin: 0; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9A5208;"><a href="/blog" style="color: #9A5208; text-decoration: none;">Le Blog du PMP</a> · Examen PMP® · ECO 2026</p>\n')
c.append('<h1 style="font-family: Newsreader, serif; font-size: clamp(36px, 4.6vw, 58px); line-height: 1.08; letter-spacing: -1px; color: #0E1A2F; margin-top: 16px;">Examen PMP®&nbsp;2026&nbsp;: ce qui change, et comment s’y préparer</h1>\n')
c.append('<p style="margin: 20px 0 0; font-size: 15px; line-height: 1.6; color: #636B7D;">Par <a href="/#fondateur">Martial K. Djomatin</a>, formateur PMP® · DM Consulting, PMI® Authorized Training Partner n°&nbsp;C019704 · Mis à jour le 19&nbsp;décembre&nbsp;2026</p>\n')

c.append(h2("La réponse en 30 secondes"))
c.append(p(f"Depuis le {B('9 juillet 2026')}, l’examen PMP® suit un nouveau référentiel : les <em>Grandes lignes du contenu de l’examen</em> (ECO) 2026 du PMI. Quatre changements comptent pour un candidat :"))
c.append(ul([
    f"{B('Le domaine « Environnement de l’entreprise » passe de 8 % à 26 % des questions.')} Gouvernance, conformité, risques et changements y sont désormais rattachés.",
    f"{B('L’examen dure 240 minutes')} (contre 230), toujours pour 180 questions, avec {B('des études de cas')} et {B('des questions sur graphiques')}.",
    f"{B('Votre expérience projet se compte sur les 10 dernières années')} (contre 8), avec un nouveau palier pour les diplômes Bac+2.",
    f"{B('60 % des questions portent sur l’agile et l’hybride')}, 40 % sur le prédictif.",
], "ol"))
c.append(p("Ce qui ne change pas : 35 heures de formation obligatoires, le principe des questions en situation, et la méthode de notation."))

c.append(h2("Avant / après : le tableau complet", "tableau"))
c.append(table(["", "Examen 2021 (jusqu’au 8 juillet 2026)", "Examen 2026 (depuis le 9 juillet 2026)"], [
    ["Nombre de questions", "180 (dont 5 non notées)", "180 (dont 10 non notées)"],
    ["Durée", "230 minutes", B("240 minutes")],
    ["Pauses", "2 × 10 min", "2 × 10 min (la 1re après les études de cas)"],
    ["Humain (People)", "42 %", B("33 %")],
    ["Processus", "50 %", B("41 %")],
    ["Environnement de l’entreprise", "8 %", B("26 %")],
    ["Nombre de tâches évaluées", "35", B("26")],
    ["Prédictif / agile‑hybride", "~50&nbsp;/&nbsp;50", B("40&nbsp;/&nbsp;60")],
    ["Nouveaux formats", "—", B("Études de cas, questions sur graphiques")],
    ["Fenêtre d’expérience", "8 dernières années", B("10 dernières années")],
    ["Référence associée", "PMBOK® 7", "PMBOK® 8"],
]))

c.append(h2("Les trois domaines, en clair"))
c.append(h3("Humain — 33 % (8 tâches)"))
c.append(p("C’est votre capacité à faire avancer des personnes : construire une vision commune, gérer les conflits, diriger l’équipe, impliquer et aligner les parties prenantes, transférer les connaissances, piloter la communication. Le poids baisse, mais chaque question est plus situationnelle : on vous demande ce que vous faites, pas ce que dit le guide."))
c.append(h3("Processus — 41 % (10 tâches)"))
c.append(p(f"Le cœur du métier : plan de management intégré, périmètre, {B('livraison axée sur la valeur')}, ressources, approvisionnements, finances, qualité, échéancier, état du projet, clôture. Nouveauté notable : le choix de l’approche (prédictive, agile ou hybride) fait partie de la tâche de planification. Vous devez savoir <em>recommander</em> une approche, pas seulement l’appliquer."))
c.append(h3("Environnement de l’entreprise — 26 % (8 tâches)"))
c.append(p("C’est le vrai changement de l’examen 2026. Ce domaine, que le PMI appelle aussi « Environnement commercial », couvre désormais :"))
c.append(ul([
    f"la {B('gouvernance')} du projet (règles, seuils et voies d’escalade) ;",
    f"la {B('conformité')} (réglementation, sécurité, durabilité) ;",
    f"la {B('maîtrise des changements')} ;",
    f"la levée des {B('obstacles')} et des points à traiter ;",
    f"la {B('gestion des risques')} ;",
    f"l’{B('amélioration continue')} ;",
    f"le {B('changement organisationnel')} ;",
    f"la veille sur l’{B('environnement externe')} (réglementation, technologie, géopolitique, marché).",
]))
c.append(p("En pratique, plus d’une question sur quatre vous place dans la peau d’un chef de projet qui doit arbitrer avec la direction, le juridique ou un régulateur. C’est le domaine où les candidats qui révisent avec des supports 2021 perdent le plus de points."))

c.append(h2("Deux nouveaux types de questions"))
c.append(ul([
    f"{B('Études de cas (scénarios).')} On vous présente une entreprise ou un projet, parfois avec des tableaux ou des graphiques, puis une série de questions qui s’appuient toutes sur ce contexte. Elles arrivent en début d’examen, avant la première pause : une fois la pause prise, vous ne pouvez plus y revenir.",
    f"{B('Questions sur graphiques.')} Vous devez lire un tableau, un diagramme ou une courbe avant de répondre. Savoir interpréter un graphique d’avancement ou un registre devient une compétence d’examen.",
]))
c.append(p("Les formats déjà connus restent : choix unique, réponses multiples, glisser-déposer, appariement, zones à cliquer, listes déroulantes."))

c.append(h2("Deux sujets qui entrent dans l’examen : l’IA et la durabilité"))
c.append(p(f"Le PMI a intégré l’{B('intelligence artificielle')} et la {B('durabilité')} dans son analyse du métier de chef de projet. Vous ne les trouverez pas comme domaines à part : elles apparaissent dans les exigences du projet, la qualité, la conformité et les risques. Attendez-vous à des scénarios où un projet doit tenir compte d’un impact environnemental ou d’un outil d’IA."))
c.append(p(f"Plus largement, l’examen 2026 juge la réussite d’un projet à la {B('valeur')} qu’il apporte, et plus seulement au respect du délai, du budget et du périmètre."))

c.append(h2("Êtes-vous éligible ? Les nouvelles règles", "eligibilite"))
c.append(p(f"Toute votre expérience doit avoir été acquise {B('dans les 10 dernières années')}, dans un cadre professionnel, en dirigeant des projets."))
c.append(table(["Votre diplôme", "Expérience de direction de projet exigée"], [
    ["Baccalauréat (niveau 4)", "60 mois (5 ans)"],
    [f"Bac+2, BTS, DUT (niveau 5) — {B('nouveau palier')}", "48 mois (4 ans)"],
    ["Licence ou plus (niveau 6+)", "36 mois (3 ans)"],
    ["Diplôme d’un programme accrédité GAC par le PMI", "24 mois (2 ans)"],
]))
c.append(p("Deux points à retenir pour votre dossier :"))
c.append(ul([
    f"les mois se comptent {B('sans chevauchement')} : deux projets menés en parallèle pendant 3 mois comptent pour 3 mois, pas 6 ;",
    f"les tâches routinières, administratives ou opérationnelles ne comptent pas. Décrivez ce que vous avez {B('dirigé')}.",
]))

c.append(h2("Les 35 heures de formation : ce qui a changé le 1er décembre 2026", "35-heures"))
c.append(p("Les 35 heures de formation en management de projet restent obligatoires (sauf si vous détenez une certification CAPM® active). Elles doivent couvrir les sujets de l’ECO 2026. Les livres et les examens blancs seuls ne sont pas acceptés."))
c.append(p(f"Depuis le {B('1er décembre 2026')}, les heures de formation {B('en direct')} (en salle ou en visio avec un formateur) ne comptent que si elles sont dispensées par un {B('partenaire de formation agréé (ATP) du PMI')}, un prestataire agréé en Chine (REP) ou un programme universitaire accrédité. DM Consulting est ATP sous le n°&nbsp;C019704. Les formations suivies avant le 1er décembre 2026 restent valables selon les anciennes règles."))

c.append(h2("Le PMBOK® 8 n’est pas l’examen"))
c.append(p(f"C’est l’erreur la plus fréquente. Le PMI le rappelle lui-même : l’examen se fonde sur l’{B('ECO')}, pas sur le guide PMBOK®. Le PMBOK 8 reste une bonne référence, mais lire le guide de bout en bout ne vous prépare pas aux études de cas ni aux arbitrages de gouvernance. Ce qui prépare, c’est de s’entraîner sur des questions écrites pour l’ECO 2026."))

c.append(h2("Ce que ça change pour votre préparation"))
c.append(p(f"Nous préparons nos candidats avec la méthode {B('FAST')}, construite pour le nouvel examen :"))
c.append(ul([
    f"{B('F — Fixer la date.')} Date d’examen et dossier PMI posés en première semaine. Une préparation sans date s’étire.",
    f"{B('A — Auditer le niveau.')} Un diagnostic de départ, score par domaine ECO 2026, pour savoir où vous perdez des points, en particulier sur l’Environnement de l’entreprise.",
    f"{B('S — Sprinter sur les faiblesses.')} Révision ciblée sur vos domaines faibles, jamais « tout reprendre ».",
    f"{B('T — Tester en conditions réelles.')} Examens blancs de 240 minutes, études de cas comprises, débriefés question par question.",
]))

c.append(h2("Questions fréquentes", "faq"))
faq_html = []
for q, a in [
    ("J’ai commencé à réviser avec des supports 2021. Dois-je tout recommencer ?", FAQ[1][1]),
    ("Combien de tentatives ai-je ?", "Jusqu’à trois tentatives pendant votre année d’éligibilité. Après trois échecs, il faut attendre un an avant de déposer une nouvelle candidature."),
    ("La notation a-t-elle changé ?", "Non, le PMI indique que la méthode de notation est la même. Sur les 180 questions, 170 sont notées."),
    ("Mes 35 heures déjà faites restent-elles valables ?", FAQ[3][1]),
    ("Combien de temps faut-il pour se préparer ?", "Cela dépend de votre point de départ. C’est précisément ce que mesure notre diagnostic gratuit."),
]:
    faq_html.append(
        '<details style="border-bottom: 1px solid #E6E8EC; padding: 20px 0;">'
        f'<summary style="display: flex; justify-content: space-between; gap: 16px; align-items: flex-start; font-size: 17px; font-weight: 600; color: #0E1A2F; line-height: 1.45;">{q.replace(' ?', '&nbsp;?')}'
        '<span class="plus" aria-hidden="true" style="flex: none; font-size: 22px; line-height: 1; color: #9A5208; transition: transform .2s;">+</span></summary>'
        f'<p style="margin: 12px 0 0; font-size: 16px; line-height: 1.7; color: #3D4659;">{a}</p></details>')
c.append('<div style="margin-top: 12px; border-top: 1px solid #E6E8EC;">' + "".join(faq_html) + '</div>\n')

c.append('<div style="margin-top: 64px; background: #0E1A2F; border-radius: 24px; padding: clamp(28px, 4vw, 44px); color: #FFFFFF;">'
         '<p style="margin: 0; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #E2A66B;">Où en êtes-vous sur l’examen 2026 ?</p>'
         '<h2 style="font-family: Newsreader, serif; font-size: clamp(26px, 3vw, 34px); line-height: 1.2; color: #FFFFFF; margin: 12px 0 0;">Mesurez votre niveau sur les 3 domaines de l’ECO 2026.</h2>'
         '<p style="margin: 12px 0 0; font-size: 17px; line-height: 1.65; color: #C5CDDD;">Le diagnostic PMP® gratuit : 18 questions, environ 15 minutes, et un score par domaine.</p>'
         '<div style="display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px;">'
         f'<a href="{DIAG}" style="text-decoration: none; background: #FFFFFF; color: #0E1A2F; padding: 15px 26px; border-radius: 999px; font-weight: 500; font-size: 16px; white-space: nowrap;">Faire le diagnostic gratuit</a>'
         '<a href="/fast-pmp-cle-en-main" style="text-decoration: none; border: 1px solid rgba(255,255,255,.35); color: #FFFFFF; padding: 14px 26px; border-radius: 999px; font-weight: 500; font-size: 16px; white-space: nowrap;">Voir Fast PMP Clé en main</a>'
         '</div>'
         '<p style="margin: 18px 0 0; font-size: 14px; line-height: 1.6; color: #C5CDDD;">Fast PMP Clé en main : 35 heures de formation, coaching en groupe de 6, adhésion PMI et frais d’examen inclus.</p>'
         '</div>\n')

c.append(h2("Sources"))
c.append(ul([
    "PMI, <em>Project Management Professional (PMP)® — Grandes lignes du contenu de l’examen</em>, juillet 2026 (version française).",
    'PMI, <a href="https://www.pmi.org/certifications/project-management-pmp/new-exam" rel="noopener"><em>What’s new in the updated PMP® exam?</em></a>, pmi.org.',
]))

body = "\n".join(c)
i = s.find("</header>"); j = s.find("<footer")
main_new = ('</header>\n<main id="contenu" class="legal art" style="padding: clamp(48px, 7vw, 96px) 24px clamp(64px, 9vw, 120px);">\n'
            '<article style="max-width: 760px; margin: 0 auto;">\n' + body + '</article>\n</main>\n')
assert 0 < i < j
s = s[:i] + main_new + s[j:]
assert "Peut-on passer" not in s and "en français ?" not in s
open(OUT, "w").write(s)
print("ok", OUT, len(s))
