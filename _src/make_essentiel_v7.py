"""Fabrique site/Essentiel.dc.html à partir de la V7 de la page de vente (canevas « Fast PMP Essentiel – refonte »)."""
import re, pathlib, sys
NB = " "
SRC = pathlib.Path("/home/claude/essv7/Main-v7.dc.html")
OUT = pathlib.Path("/home/claude/fastpmp/project/site/Essentiel.dc.html")
STRIPE = sys.argv[1] if len(sys.argv) > 1 else "STRIPE_ESSENTIEL_A_RENSEIGNER"
p = SRC.read_text()

def one(a, b, n=1):
    global p
    c = p.count(a); assert c == n, (a[:80], c); p = p.replace(a, b)

one("<title>Fast PMP Essentiel, version 7</title>", "<title>DM Consulting — Fast PMP Essentiel</title>")
# images : logos déjà présents dans la maquette du site, et les trois copiées depuis le canevas
for a, b in {"77fd9a17bb6f9c6ed0970dcfdd603ae6": "8109155e43b7f8d869cd27391596a110",
             "4a51a963a5e3eb7340dae6e1eefd3377": "767699e90ee6177a5be9b70dbfc41189",
             "80e0e4382716fc3f8f5b18b1db218c4a": "09122a52ba7631c0283e5065a076584c",
             "0491928aa79360e925c5d2961557a0b5": "d3d073bda654044a3c19b7685332e615",
             "368148b3d9b35023ac82e00cc9c267ff": "db28f751fe1867b595502f01b2b06ef1",  # capture recadrée sur la question et le graphique
             "bc78b385ec1fc83b05a2d1be78641f41": "0c5cbad47e64e7b8a09c72cd9da72f3c"}.items():
    assert a in p, a; p = p.replace(a, b)
# liens du site
for a, b in {"https://www.dm-consulting.io/fast-pmp-integral": "Integral.dc.html",
             "https://www.dm-consulting.io/fast-pmp-essentiel": "Essentiel.dc.html",
             "https://www.dm-consulting.io/fast-pmp": "Bootcamp.dc.html",
             "https://www.dm-consulting.io/entreprises": "Entreprises.dc.html",
             "https://www.dm-consulting.io/mentions-legales": "/mentions-legales",
             "https://www.dm-consulting.io/confidentialite": "/confidentialite",
             "https://www.dm-consulting.io/cgv": "/cgv"}.items():
    p = p.replace(f'href="{a}"', f'href="{b}"')
# page /programme inexistante : lien vers la présentation du formateur
one('<a href="https://www.dm-consulting.io/programme" style="font-weight: 500">Voir le programme des prochaines séances →</a>',
    '<a href="Accueil.dc.html#fondateur" style="font-weight: 500">Découvrir votre formateur →</a>')
assert "dm-consulting.io/" not in p.replace("pmp.dm-consulting.io", "").replace("martial@dm-consulting.io", ""), re.findall(r"https://www\.dm-consulting\.io[^\"]*", p)
# essai gratuit : page de paiement Stripe (la maquette d'inscription ne part pas en ligne)
p = p.replace('href="Inscription.dc.html"', f'href="{STRIPE}"')
assert "Inscription.dc.html" not in p
# nombre de questions
S = r"(?:[ \u00a0]|&nbsp;)"
p, c = re.subn(r"Plus de 2" + S + r"500" + S + "questions", "Plus de 3&nbsp;500&nbsp;questions", p); assert c >= 1, c
assert not re.search(r"2" + S + r"500", p), "2 500 restant"
# consentement aux CGV sous le bouton de l'offre
a = "Ensuite, 69 € tous les 3 mois, renouvelés automatiquement jusqu'à résiliation."
a = S.join(re.escape(w) for w in re.split(r"[ \u00a0]", a))
m = re.search(a, p); assert m, "phrase offre"
p = p[:m.end()] + ' En vous inscrivant, vous acceptez nos <a href="/cgv" style="color: inherit">conditions générales de vente</a>.' + p[m.end():]
# cible du lien d'évitement « Aller au contenu »
m = re.search(r"<!-- HERO -->\n<(section|div)( id=\"[^\"]*\")?", p); assert m, "hero"
if 'id="contenu"' not in p:
    p = p[:m.end()] + (' id="contenu"' if not m.group(2) else "") + p[m.end():] if not m.group(2) else p.replace(m.group(0), m.group(0)) 
assert 'id="contenu"' in p or m.group(2), "contenu"
# les attributs width/height ajoutés à la construction ne doivent pas écraser le cadrage 4:3 des captures
one("</style>\n</helmet>", ".gallery img{height:auto}\n</style>\n</helmet>")
OUT.write_text(p)
print("ok", OUT, len(p), "lien:", STRIPE)
