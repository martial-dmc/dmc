"""Greffe le contenu de la nouvelle page d'accueil (construite) dans la page d'accueil de production (en-tête, pied, styles et scripts de l'autre session)."""
import re, sys
prod = open("/home/claude/acc/index.prod.html").read()
mine = open("/home/claude/acc/index.built.html").read()
mid = mine[mine.find("</header>") + 9:mine.find("<footer")]
assert "<header" not in mid and "<footer" not in mid and "<script" not in mid
# cible du lien d'évitement
k = mid.find("<section"); assert k >= 0 and 'id="contenu"' not in mid
mid = mid[:k] + '<section id="contenu"' + mid[k + len("<section"):]
# apostrophes typographiques dans le texte (pas dans les attributs)
mid = re.sub(r">([^<]+)<", lambda m: ">" + m.group(1).replace("'", "\u2019") + "<", mid)
# styles : ceux de production, plus les règles de la maquette qui manquent
ps = prod[prod.find("<style>") + 7:prod.find("</style>")]
ms = mine[mine.find("<style>") + 7:mine.find("</style>")]
have = set(l.strip() for l in ps.split("\n"))
extra = [l for l in ms.split("\n") if l.strip() and l.strip() not in have]
out = prod.replace(ps, ps.rstrip("\n") + "\n" + "\n".join(extra) + "\n", 1)
h = out.find("</header>") + 9; f = out.find("<footer")
root = re.search(r'<div style="(font-family: Inter, system-ui, sans-serif; color: #0F1729; background: #FFFFFF; font-size: 17px; line-height: 1.55)">', mine); assert root
out = out[:h] + '\n<div style="font-family: Inter, system-ui, sans-serif; color: #0F1729; font-size: 17px; line-height: 1.55">' + mid + '</div>\n' + out[f:]
assert out.count("<header") == 1 and out.count("<footer") == 1 and 'class="skip" href="#contenu"' in out and 'id="contenu"' in out
open(sys.argv[1], "w").write(out)
print("ok", len(out), "règles ajoutées:", len(extra))
