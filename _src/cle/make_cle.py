"""Fabrique site/Integral.dc.html (Fast PMP Clé en main, remplace l'Intégral) depuis CleEnMain.dc.html du canevas des pages de vente."""
import re, sys, pathlib
sys.path.insert(0, "/home/claude/coach")
S = pathlib.Path("/home/claude/fastpmp/project/site")
BLOBS = {"77fd9a17bb6f9c6ed0970dcfdd603ae6": "8109155e43b7f8d869cd27391596a110", "4a51a963a5e3eb7340dae6e1eefd3377": "767699e90ee6177a5be9b70dbfc41189",
         "80e0e4382716fc3f8f5b18b1db218c4a": "09122a52ba7631c0283e5065a076584c", "0491928aa79360e925c5d2961557a0b5": "d3d073bda654044a3c19b7685332e615",
         "368148b3d9b35023ac82e00cc9c267ff": "db28f751fe1867b595502f01b2b06ef1", "bc78b385ec1fc83b05a2d1be78641f41": "0c5cbad47e64e7b8a09c72cd9da72f3c"}
SITE = {"https://www.dm-consulting.io/fast-pmp-integral": "Integral.dc.html", "https://www.dm-consulting.io/fast-pmp-essentiel": "Essentiel.dc.html",
        "https://www.dm-consulting.io/fast-pmp": "Bootcamp.dc.html", "https://www.dm-consulting.io/entreprises": "Entreprises.dc.html",
        "https://www.dm-consulting.io/mentions-legales": "/mentions-legales", "https://www.dm-consulting.io/confidentialite": "/confidentialite",
        "https://www.dm-consulting.io/cgv": "/cgv"}
def one(p, a, b, n=1):
    c = p.count(a); assert c == n, (a[:90], c); return p.replace(a, b)

p = pathlib.Path("/home/claude/cle/CleEnMain.src.html").read_text()
integ = pathlib.Path("/home/claude/cle/Integral.avant.dc.html").read_text()
for a, b in BLOBS.items(): p = p.replace(a, b)
for a, b in SITE.items(): p = p.replace(f'href="{a}"', f'href="{b}"')
assert not re.findall(r'https://www\.dm-consulting\.io[^"]*', p)
p = re.sub(r"<title>[^<]*</title>", "<title>DM Consulting — Fast PMP Clé en main</title>", p, count=1)
p = one(p, "diagnostic?src=essentiel", "diagnostic?src=cle-en-main")
# pied de page : noms des formules
p = one(p, '>Fast PMP Intégral</a>', '>Fast PMP Clé en main</a>')
p = re.sub(r'(href="Bootcamp\.dc\.html"[^>]*>)Fast PMP</a>', r'\1Fast PMP Coaching</a>', p); assert "Fast PMP Coaching</a>" in p
# ordre du pied de page : Clé en main d'abord (déjà), cible du lien d'évitement
p = one(p, '<section style="background: #F4F5F7; padding: 0 24px">\n<div style="max-width: 1240px; margin: 0 auto; padding: clamp(56px',
        '<section id="contenu" style="background: #F4F5F7; padding: 0 24px">\n<div style="max-width: 1240px; margin: 0 auto; padding: clamp(56px')

# ---- garantie : remboursement hors frais d'examen et d'adhésion PMI (CGV art. 7)
G_OLD = "Si vous échouez, votre coaching continue gratuitement et votre second passage est payé, pendant 12&nbsp;mois. Il suffit d'avoir suivi au moins 6 séances de groupe sur 8 et fait les 3 examens blancs complets."
G_NEW = ("Si vous échouez à votre première tentative passée dans les 3&nbsp;mois suivant la fin du coaching, nous vous remboursons les 2&nbsp;990&nbsp;€, "
         "déduction faite des frais d'examen et d'adhésion au PMI réglés pour vous. Trois conditions&nbsp;: avoir suivi au moins 6 séances de groupe sur 8, "
         "avoir fait les 3 examens blancs complets et nous envoyer votre résultat PMI.")
p = one(p, G_OLD, G_NEW, 2)
p = one(p, ">Jusqu'à votre réussite.</h2>", ">Certifié ou remboursé.</h2>")
p = one(p, '<td>Certifié ou remboursé</td><td style="background: #F7F8FA">Certifié ou remboursé</td>',
        '<td>Certifié ou remboursé</td><td style="background: #F7F8FA">Remboursé, hors frais d\'examen</td>')

# ---- sessions (reprises de l'Intégral), inscription par appel
sess_row = lambda title, sub: (f'<div style="border: 1px solid #E6E8EC; border-radius: 14px; padding: 14px 16px; display: flex; flex-direction: column; gap: 2px">'
                               f'<span style="font-weight: 600; color: #0E1A2F">{title}</span><span style="font-size: 14px; color: #5B6475">{sub}</span></div>')
sessions = ('<div style="display: flex; flex-direction: column; gap: 10px">\n<p style="margin: 0; font-weight: 600; color: #0E1A2F">Prochaines sessions</p>\n'
            + sess_row("Lundi 15 février 2027", "35&nbsp;h de formation du 15 au 19 février, puis 4&nbsp;semaines de coaching · 6 places") + "\n"
            + sess_row("Lundi 22 mars 2027", "35&nbsp;h de formation du 22 au 26 mars, puis 4&nbsp;semaines de coaching · 6 places") + "\n"
            + '<p style="margin: 0; font-size: 13px; color: #5B6475">Ces dates ne vous conviennent pas&nbsp;? Une session ouvre chaque mois&nbsp;: dites-le-nous pendant l\'appel.</p>\n</div>\n')
cta = '<a class="btn" href="https://calendly.com/komlan-djomatin/appel-pmp-20-min" style="text-decoration: none; text-align: center; background: #0E1A2F; color: #FFFFFF; padding: 17px 24px; border-radius: 999px; font-size: 16px; font-weight: 500">Réserver un appel de 20&nbsp;minutes</a>'
p = one(p, "</ul>\n" + cta, "</ul>\n" + sessions + cta)
p = one(p, "2&nbsp;990&nbsp;€ TTC, examen inclus · finançable par votre entreprise</p>\n</div>\n\n<!-- Aperçu",
        "2&nbsp;990&nbsp;€ TTC, examen inclus · prochaine session le 15 février 2027 · certifié ou remboursé</p>\n</div>\n\n<!-- Aperçu")
p = one(p, "On fait le point sur votre éligibilité, vos dates et votre financement.</p>",
        'On fait le point sur votre éligibilité, vos dates et votre financement. En vous inscrivant, vous acceptez nos <a href="/cgv" style="color: inherit">conditions générales de vente</a>.</p>')

# ---- Programme et informations pratiques (Qualiopi), repris de l'Intégral et adaptés
def section(src, sid):
    i = src.find(f'id="{sid}"'); i = src.rfind("<section", 0, i); j = src.find("</section>", i) + 10; return src[i:j]
prog = section(integ, "programme").replace('id="programme"', 'id="objectifs"', 1)
prog = prog.replace("border-top: 1px solid #E6E8EC;", "", 1)
infos = section(integ, "infos")
infos = re.sub(r'<p style="margin: 20px 0 0;"><a class="btn-line" href="docs/Fiche-formation-Fast-PMP-Integral\.pdf".*?</a></p>\n', "", infos, flags=re.S)
assert "Fiche-formation" not in infos
infos = infos.replace("\xa0", " ")
for a, b in [
    ("45 h sur 8 semaines : 5 journées à distance, puis 8 séances d'1 h en direct le soir. Plateforme et replays accessibles 12 mois.",
     "35 h de formation sur 5 journées à distance, puis 4 semaines de coaching : 8 séances d'1 h en direct le soir et 3 entretiens individuels d'1 h. Plateforme et replays jusqu'à votre examen, 12 mois maximum."),
    ("Session du 15 février au 9 avril 2027, 6 places.", "Sessions du 15 février et du 22 mars 2027, 6 places chacune."),
    ("Diagnostic de départ, entraînement quotidien, 4 examens blancs, examen officiel PMI.",
     "Diagnostic de départ, évaluation finale de la formation de 35 h, entraînement quotidien, 3 examens blancs complets, examen officiel PMI."),
    ("4 999 € TTC tout compris.", "2 990 € TTC, frais d'examen et adhésion PMI inclus."),
]:
    infos = one(infos, a, b)
infos = re.sub(r" ([:;?!€])", "\u00a0\\1", infos).replace("2 990", "2\u00a0990").replace("35 h", "35\u00a0h")
p = one(p, '<section id="questions"', prog + "\n\n" + infos + "\n\n" + '<section id="questions"')
p = one(p, "Comparez les trois formules dans l'offre, juste au-dessus.", "Comparez les trois formules dans l'offre, plus haut.") if "juste au-dessus" in p else p

# ---- ids des sections sans ancre
def tag(text, new_id):
    global p
    k = p.find(text); assert k > 0, text
    st = p.rfind("<section", 0, k); assert p[st:st+16] == '<section style="', new_id
    p = p[:st] + f'<section id="{new_id}" ' + p[st+9:]
tag("Et toute la plateforme, entre les séances.", "plateforme")
tag("du diagnostic au feu vert.", "formateur")
tag("Un vrai parcours sur la plateforme", "resultats")
tag("Ils ont réussi avec Fast PMP", "avis")

# ---- menu du site, fil d'Ariane, barre de sommaire (format Intégral)
helm = integ[integ.find("<helmet"):integ.find("</helmet>")]
css = "\n".join(l for l in helm.split("\n") if "nav-toggle" in l or "anchor-" in l) + "\n[id]{scroll-margin-top:76px}\n"
p = one(p, "#offre,#questions,#programme{scroll-margin-top:88px}\n", css)
hdr = integ[integ.find("<header"):integ.find("</header>") + 9]
a, b = p.find("<header"), p.find("</header>") + 9; p = p[:a] + hdr + p[b:]
i = p.find('<section id="contenu"'); j = p.find(">", p.find("<div", i)) + 1
p = p[:j] + '\n<p style="margin: 0 0 -16px; flex: 1 1 100%; font-size: 14px; color: #636B7D;"><a href="Formules.dc.html" style="color: #5B6475;">Candidats PMP</a> · Fast PMP Clé en main</p>' + p[j:]
old = "padding: clamp(56px, 7vw, 88px) 0 clamp(64px, 7.5vw, 96px)"; k = p.find(old, i); assert 0 < k - i < 600
p = p[:k] + "padding: clamp(40px, 5vw, 56px) 0 clamp(64px, 7.5vw, 96px)" + p[k + len(old):]
nav = integ[integ.find('<nav class="anchor-nav"'):]; nav = nav[:nav.find("</nav>") + 6]
items = [("programme", "Parcours"), ("plateforme", "Plateforme"), ("formateur", "Formateur"), ("resultats", "Résultats"), ("avis", "Avis"),
         ("offre", "Tarif et garantie"), ("objectifs", "Programme"), ("infos", "Infos pratiques"), ("questions", "FAQ")]
st = 'style="text-decoration: none; color: #3D4659; padding: 16px 0; flex: none;"'
links = "".join(f'<a href="#{h}" {st}>{t}</a>' for h, t in items)
nav = re.sub(r'(<div class="anchor-links"[^>]*>).*?(</div>)', lambda m: m[1] + links + m[2], nav, count=1, flags=re.S)
assert "Réserver un appel" in nav
k = p.find('<section', p.find('<section id="contenu"') + 10); p = p[:k] + nav + "\n\n" + p[k:]
# captures : cadrage malgré les attributs width/height ajoutés à la construction
p = one(p, "</style>\n</helmet>", ".duo img,.gallery img{height:auto}\n#objectifs h2,#objectifs h3,#infos h2{font-weight:400;margin:0}\n</style>\n</helmet>")
(S / "Integral.dc.html").write_text(p)
print("ok", len(p))
