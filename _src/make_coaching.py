"""Fabrique site/Bootcamp.dc.html (Fast PMP Coaching) et site/CoachingConfirmation.dc.html depuis le canevas de la page de vente."""
import re, pathlib
S_DIR = pathlib.Path("/home/claude/fastpmp/project/site")
LINKS = {"2027-01-04": "https://buy.stripe.com/fZu8wQ3Qx0pH4RZ5LC9fW03",
         "2027-02-01": "https://buy.stripe.com/fZudRabiZ2xPacjei89fW04"}
BLOBS = {"77fd9a17bb6f9c6ed0970dcfdd603ae6": "8109155e43b7f8d869cd27391596a110",   # logo
         "4a51a963a5e3eb7340dae6e1eefd3377": "767699e90ee6177a5be9b70dbfc41189",   # Qualiopi
         "80e0e4382716fc3f8f5b18b1db218c4a": "09122a52ba7631c0283e5065a076584c",   # PMI ATP
         "0491928aa79360e925c5d2961557a0b5": "d3d073bda654044a3c19b7685332e615",   # capture calculatrice
         "368148b3d9b35023ac82e00cc9c267ff": "db28f751fe1867b595502f01b2b06ef1",   # capture glisser-déposer, recadrée
         "bc78b385ec1fc83b05a2d1be78641f41": "0c5cbad47e64e7b8a09c72cd9da72f3c"}   # portrait
SITE = {"https://www.dm-consulting.io/fast-pmp-integral": "Integral.dc.html",
        "https://www.dm-consulting.io/fast-pmp-essentiel": "Essentiel.dc.html",
        "https://www.dm-consulting.io/fast-pmp": "Bootcamp.dc.html",
        "https://www.dm-consulting.io/entreprises": "Entreprises.dc.html",
        "https://www.dm-consulting.io/mentions-legales": "/mentions-legales",
        "https://www.dm-consulting.io/confidentialite": "/confidentialite",
        "https://www.dm-consulting.io/cgv": "/cgv"}

def common(p):
    for a, b in BLOBS.items():
        p = p.replace(a, b)
    for a, b in SITE.items():
        p = p.replace(f'href="{a}"', f'href="{b}"')
    rest = re.findall(r'https://www\.dm-consulting\.io[^"]*', p)
    assert not rest, rest
    return p

def one(p, a, b, n=1):
    c = p.count(a); assert c == n, (a[:80], c); return p.replace(a, b)

# ---------- page Coaching
p = pathlib.Path("/home/claude/coach/Coaching-v5.dc.html").read_text()
p = common(p)
p = one(p, "<title>Fast PMP Coaching, version 5</title>", "<title>DM Consulting — Fast PMP Coaching</title>")
p = one(p, 'href="Bootcamp.dc.html" style="text-decoration: none; color: #5B6475">Fast PMP</a>', 'href="Bootcamp.dc.html" style="text-decoration: none; color: #5B6475">Fast PMP Coaching</a>')
p = one(p, "diagnostic?src=essentiel", "diagnostic?src=coaching")
# paiement : un lien Stripe par session
p = one(p, 'href="Confirmation.dc.html"', 'id="cta-session" href="{{ctaHref}}"')
for sid, url in LINKS.items():
    a = f"{{ id: '{sid}',"
    p = one(p, a, f"{{ id: '{sid}', href: '{url}',")
p = one(p, "ctaLabel: 'Réserver la session du ' + current.short };", "ctaLabel: 'Réserver la session du ' + current.short, ctaHref: current.href };")
# consentement aux CGV sous le bouton
p = one(p, "Paiement sécurisé. Les inscriptions ferment 14&nbsp;jours avant le démarrage.</p>",
        'Paiement sécurisé. Les inscriptions ferment 14&nbsp;jours avant le démarrage. En réservant, vous acceptez nos <a href="/cgv" style="color: inherit">conditions générales de vente</a>.</p>')
# cible du lien d'évitement
p = one(p, "<!-- HERO -->\n<section ", '<!-- HERO -->\n<section id="contenu" ') if 'id="contenu"' not in p else p
# cadrage 4:3 des captures malgré les attributs width/height ajoutés à la construction
p = one(p, "</style>\n</helmet>", ".duo img{height:auto}\n</style>\n</helmet>")
(S_DIR / "Bootcamp.dc.html").write_text(p)

# ---------- page de confirmation après paiement
c = pathlib.Path("/home/claude/coach/Confirmation.dc.html").read_text()
c = common(c)
c = c.replace('href="Coaching-v5.dc.html"', 'href="Bootcamp.dc.html"')
c = re.sub(r"<title>[^<]*</title>", "<title>DM Consulting — Réservation confirmée</title>", c, count=1)
(S_DIR / "CoachingConfirmation.dc.html").write_text(c)
print("ok")
