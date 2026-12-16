"""Remet le menu du site, le fil d'Ariane et la barre de sommaire (format Intégral) sur la page Coaching."""
import re, sys
SITE = "/home/claude/fastpmp/project/site/"
integ = open(SITE + "Integral.dc.html").read()
p = SITE + "Bootcamp.dc.html"
s = open(p).read()
assert 'class="anchor-nav"' not in s, "déjà appliqué"

# 1. CSS du menu et de la barre, repris de l'Intégral
helm = integ[integ.find("<helmet"):integ.find("</helmet>")]
rules = [l for l in helm.split("\n") if "nav-toggle" in l or "anchor-" in l]
assert len(rules) >= 3, rules
css = "\n".join(rules) + "\n[id]{scroll-margin-top:76px}\n"
old = "#offre,#questions,#programme{scroll-margin-top:88px}\n"
assert s.count(old) == 1; s = s.replace(old, css)

# 2. En-tête du site, identique à l'Intégral
hdr = integ[integ.find("<header"):integ.find("</header>") + 9]
a, b = s.find("<header"), s.find("</header>") + 9
s = s[:a] + hdr + s[b:]

# 3. Fil d'Ariane en haut du hero
i = s.find('<section id="contenu"'); j = s.find(">", s.find("<div", i)) + 1
crumb = '\n<p style="margin: 0 0 -16px; flex: 1 1 100%; font-size: 14px; color: #636B7D;"><a href="Formules.dc.html" style="color: #5B6475;">Candidats PMP</a> · Fast PMP Coaching</p>'
s = s[:j] + crumb + s[j:]
s = s.replace('padding: clamp(56px, 7vw, 88px) 0 clamp(64px, 7.5vw, 96px)', 'padding: clamp(40px, 5vw, 56px) 0 clamp(64px, 7.5vw, 96px)', 1)

# 4. ids des sections sans ancre
secs = [m.start() for m in re.finditer(r'<section style="', s)]
def tag(start_text, new_id):
    global s
    k = s.find(start_text); assert k > 0, start_text
    st = s.rfind("<section", 0, k); assert s[st:st+16] == '<section style="', new_id
    s = s[:st] + f'<section id="{new_id}" ' + s[st+9:]
tag("Et toute la plateforme", "plateforme")
tag("VOTRE FORMATEUR" if "VOTRE FORMATEUR" in s else "Votre formateur", "formateur")
tag("De 60&nbsp;% à 93" if "De 60&nbsp;% à 93" in s else "Un vrai parcours", "resultats")
tag("Ils ont réussi" if "Ils ont réussi" in s else "ILS ONT", "avis")

# 5. Barre de sommaire après le hero (format Intégral)
nav = integ[integ.find('<nav class="anchor-nav"'):]
nav = nav[:nav.find("</nav>") + 6]
items = [("programme", "Programme"), ("plateforme", "Plateforme"), ("formateur", "Formateur"),
         ("resultats", "Résultats"), ("avis", "Avis"), ("offre", "Tarif et garantie"), ("questions", "FAQ")]
style = 'style="text-decoration: none; color: #3D4659; padding: 16px 0; flex: none;"'
links = "".join(f'<a href="#{h}" {style}>{t}</a>' for h, t in items)
nav = re.sub(r'(<div class="anchor-links"[^>]*>).*?(</div>)', lambda m: m[1] + links + m[2], nav, count=1, flags=re.S)
nav = re.sub(r'(<a class="btn-ink anchor-cta") href="[^"]*"([^>]*>)Réserver un appel', r'\1 href="#offre"\2Réserver ma place', nav)
assert "Réserver ma place" in nav and "#plateforme" in nav
k = s.find('<section', s.find('<section id="contenu"') + 10)
s = s[:k] + nav + "\n\n" + s[k:]
open(p, "w").write(s)
print("ok")
