"""Menu du site, fil d'Ariane et barre de sommaire (format Intégral) sur la page Essentiel. Usage: site_nav_essentiel.py <fichier>"""
import re, sys
integ = open("/home/claude/fastpmp/project/site/Integral.dc.html").read()
p = sys.argv[1]; s = open(p).read()
assert 'class="anchor-nav"' not in s, "déjà appliqué"
helm = integ[integ.find("<helmet"):integ.find("</helmet>")]
css = "\n".join(l for l in helm.split("\n") if "nav-toggle" in l or "anchor-" in l) + "\n[id]{scroll-margin-top:76px}\n"
old = "#offre,#questions{scroll-margin-top:88px}\n"; assert s.count(old) == 1; s = s.replace(old, css)
hdr = integ[integ.find("<header"):integ.find("</header>") + 9]
a, b = s.find("<header"), s.find("</header>") + 9; s = s[:a] + hdr + s[b:]
i = s.find('<section id="contenu"'); j = s.find(">", s.find("<div", i)) + 1
s = s[:j] + '\n<p style="margin: 0 0 -16px; flex: 1 1 100%; font-size: 14px; color: #636B7D;"><a href="Formules.dc.html" style="color: #5B6475;">Candidats PMP</a> · Fast PMP Essentiel</p>' + s[j:]
old = "padding: clamp(56px, 7vw, 88px) 0 clamp(64px, 7.5vw, 96px)"; k = s.find(old, i); assert 0 < k - i < 600
s = s[:k] + "padding: clamp(40px, 5vw, 56px) 0 clamp(64px, 7.5vw, 96px)" + s[k + len(old):]
def tag(text, new_id):
    global s
    k = s.find(text); assert k > 0, text
    st = s.rfind("<section", 0, k); assert s[st:st+16] == '<section style="', new_id
    s = s[:st] + f'<section id="{new_id}" ' + s[st+9:]
tag("Trois étapes jusqu'à votre date", "fonctionnement")
tag("Tout l'examen, dans les conditions du jour", "plateforme")
tag("Un vrai parcours sur la plateforme", "resultats")
tag("Témoignage", "avis")
nav = integ[integ.find('<nav class="anchor-nav"'):]; nav = nav[:nav.find("</nav>") + 6]
items = [("fonctionnement", "Fonctionnement"), ("plateforme", "Plateforme"), ("resultats", "Résultats"),
         ("avis", "Avis"), ("offre", "Tarif et essai"), ("questions", "FAQ")]
st = 'style="text-decoration: none; color: #3D4659; padding: 16px 0; flex: none;"'
links = "".join(f'<a href="#{h}" {st}>{t}</a>' for h, t in items)
nav = re.sub(r'(<div class="anchor-links"[^>]*>).*?(</div>)', lambda m: m[1] + links + m[2], nav, count=1, flags=re.S)
nav = re.sub(r'(<a class="btn-ink anchor-cta") href="[^"]*"([^>]*>)Réserver un appel', r'\1 href="#offre"\2Essai gratuit', nav)
assert "Essai gratuit" in nav
k = s.find('<section', s.find('<section id="contenu"') + 10); s = s[:k] + nav + "\n\n" + s[k:]
assert 'href="#haut"' not in s or 'id="haut"' in s
open(p, "w").write(s); print("ok", p)
