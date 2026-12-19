# Construit /blog (« Le Blog du PMP ») à partir de la page article déjà générée (même en-tête, pied, styles).
import re, json, sys

SRC = "/home/claude/dmc/examen-pmp-2026.html"
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/dmc/blog.html"
URL = "https://www.dm-consulting.io/blog"
TITLE = "Le Blog du PMP | DM Consulting"
DESC = "Examen PMP 2026, éligibilité, 35 heures de formation, méthode : les articles de DM Consulting pour préparer la certification PMP® en français."
DIAG = "https://pmp.dm-consulting.io/diagnostic?src=blog"

# Articles publiés (le plus récent en premier)
ARTICLES = [
    {"url": "/dossier-pmi-pmp", "date": "2026-12-19", "date_fr": "19 décembre 2026", "tag": "Candidature",
     "title": "Monter son dossier PMI pour le PMP® en&nbsp;2026",
     "excerpt": "Diplôme et mois d’expérience, description des projets, 35 heures, audit et les 7 erreurs qui retardent un dossier : le guide pas à pas pour faire accepter votre candidature."},
    {"url": "/prix-certification-pmp", "date": "2026-12-19", "date_fr": "19 décembre 2026", "tag": "Budget et financement",
     "title": "Prix du PMP®&nbsp;en France en&nbsp;2026&nbsp;: le budget complet",
     "excerpt": "Frais du PMI (membre ou non), 35 heures de formation, financement par l’employeur ou le CPF, coûts oubliés et renouvellement : le budget réel, de 750 € à 5 000 € selon le format."},
    {"url": "/examen-pmp-2026", "date": "2026-12-19", "date_fr": "19 décembre 2026", "tag": "Examen PMP® · ECO 2026",
     "title": "Examen PMP®&nbsp;2026&nbsp;: ce qui change, et comment s’y préparer",
     "excerpt": "Domaines repondérés (l’Environnement de l’entreprise passe de 8 % à 26 %), 240 minutes, études de cas, éligibilité sur 10 ans et nouvelle règle des 35 heures : le point complet, vérifié sur l’ECO 2026 du PMI."},
]

s = open(SRC).read()

# ---- <head> ----
s = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", s, count=1)
s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', s, count=1)
s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', s, count=1)
s = s.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">', 1)
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Le Blog du PMP">', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{DESC}">', s, count=1)
s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', s, count=1)
s = re.sub(r'<meta property="article:modified_time" content="[^"]*">\n', "", s, count=1)
s = re.sub(r'<script type="application/ld\+json">.*?</script>\n', "", s, flags=re.S)
ld = {"@context": "https://schema.org", "@type": "Blog", "name": "Le Blog du PMP", "url": URL, "inLanguage": "fr-FR",
      "publisher": {"@type": "Organization", "name": "DM Consulting", "url": "https://www.dm-consulting.io/"},
      "blogPost": [{"@type": "BlogPosting", "headline": a["title"].replace("®", "").replace("&nbsp;", " "), "url": "https://www.dm-consulting.io" + a["url"],
                    "datePublished": a["date"], "dateModified": a["date"]} for a in ARTICLES]}
i = s.find("</head>")
s = s[:i] + f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' + s[i:]

# ---- contenu ----
c = []
c.append('<p style="margin: 0; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9A5208;">Ressources</p>\n')
c.append('<h1 style="font-family: Newsreader, serif; font-size: clamp(40px, 5vw, 64px); line-height: 1.05; letter-spacing: -1px; color: #0E1A2F; margin-top: 16px;">Le Blog du PMP</h1>\n')
c.append('<p style="margin: 18px 0 0; font-size: 18px; line-height: 1.65; color: #3D4659; max-width: 620px;">Les changements de l’examen, l’éligibilité, les 35 heures, la méthode : des articles courts et vérifiés pour préparer le PMP® en français.</p>\n')
cards = []
for a in ARTICLES:
    cards.append(
        f'<a href="{a["url"]}" class="post" style="display: block; text-decoration: none; color: inherit; border: 1px solid #E6E8EC; border-radius: 20px; padding: clamp(24px, 3vw, 36px); background: #FFFFFF;">'
        f'<p style="margin: 0; font-size: 13px; letter-spacing: 1.5px; text-transform: uppercase; color: #9A5208;">{a["tag"]}</p>'
        f'<h2 style="font-family: Newsreader, serif; font-size: clamp(26px, 3vw, 34px); line-height: 1.15; color: #0E1A2F; margin: 12px 0 0;">{a["title"]}</h2>'
        f'<p style="margin: 12px 0 0; font-size: 16px; line-height: 1.7; color: #3D4659;">{a["excerpt"]}</p>'
        f'<p style="margin: 18px 0 0; display: flex; flex-wrap: wrap; gap: 8px 16px; align-items: center; font-size: 14px; color: #636B7D;">'
        f'<time datetime="{a["date"]}">{a["date_fr"]}</time><span aria-hidden="true">·</span>Martial K. Djomatin'
        f'<span style="margin-left: auto; color: #0E1A2F; font-weight: 500; font-size: 15px;">Lire l’article →</span></p></a>')
c.append('<div style="display: grid; gap: 20px; margin-top: 48px;">' + "".join(cards) + '</div>\n')
c.append('<div style="margin-top: 56px; background: #F4F5F7; border-radius: 24px; padding: clamp(24px, 3.5vw, 40px); display: flex; flex-wrap: wrap; gap: 20px 32px; align-items: center; justify-content: space-between;">'
         '<div style="flex: 1 1 320px;"><p style="margin: 0; font-family: Newsreader, serif; font-size: clamp(22px, 2.6vw, 28px); line-height: 1.2; color: #0E1A2F;">Où en êtes-vous sur les 3 domaines de l’ECO 2026 ?</p>'
         '<p style="margin: 8px 0 0; font-size: 15px; line-height: 1.6; color: #5B6475;">18 questions, environ 15 minutes, un score par domaine.</p></div>'
         f'<a class="btn-ink" href="{DIAG}" style="text-decoration: none; background: #0E1A2F; color: #FFFFFF; padding: 15px 26px; border-radius: 999px; font-weight: 500; font-size: 16px; white-space: nowrap;">Faire le diagnostic gratuit</a></div>\n')

body = "".join(c)
i = s.find("</header>"); j = s.find("<footer")
assert 0 < i < j
s = (s[:i] + '</header>\n<main id="contenu" class="legal art" style="padding: clamp(48px, 7vw, 96px) 24px clamp(64px, 9vw, 120px);">\n'
     '<div style="max-width: 860px; margin: 0 auto;">\n' + body + '</div>\n</main>\n' + s[j:])
css = '\n.post{transition:border-color .15s ease,box-shadow .15s ease}.post:hover{border-color:#C9CED8 !important;box-shadow:0 16px 32px -24px rgba(14,26,47,.35)}\n'
k = s.find("</style>"); s = s[:k] + css + s[k:]
open(OUT, "w").write(s)
print("ok", OUT, len(s))
