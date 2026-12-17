"""Construit le site statique DM Consulting à partir des pages de la maquette."""
import re, shutil, json, pathlib, datetime
import legal

SRC = pathlib.Path("/home/claude/fastpmp/project/site")
OUT = pathlib.Path("/home/claude/dm-site/public")
BLOBS = pathlib.Path("/tmp/claude-tool-results/d7667a4a-f4d9-5c5c-91ac-ee12ffb0fb29")
SITE = "https://www.dm-consulting.io"

PAGES = {
    "Accueil": ("index", "/", "Formation PMP® : spécialiste de la certification PMP en France | DM Consulting",
                "Préparez et réussissez la certification PMP® du premier coup : Fast PMP Clé en main (35 h, coaching et examen inclus) ou Fast PMP Coaching en 4 semaines, en groupes de 6. Certifié ou remboursé."),
    "Formules": ("formules", "/formules", "Nos formules PMP® : Fast PMP Clé en main, Coaching, Essentiel | DM Consulting",
                 "Comparez nos formules de préparation au PMP® : Fast PMP Clé en main (35 h, coaching et examen inclus), Fast PMP Coaching (4 semaines en groupe de 6) et Fast PMP Essentiel."),
    "Integral": ("fast-pmp-cle-en-main", "/fast-pmp-cle-en-main", "Fast PMP Clé en main : formation, coaching et examen PMP® inclus | DM Consulting",
                 "Vos 35 h de formation, 4 semaines de coaching en groupe de 6, votre dossier PMI et votre examen : un seul interlocuteur. 2 990 € TTC, examen inclus, certifié ou remboursé."),
    "Bootcamp": ("fast-pmp-coaching", "/fast-pmp-coaching", "Fast PMP Coaching : 4 semaines pour arriver prêt à l'examen PMP® | DM Consulting",
                 "Un formateur qui suit vos progrès, 8 séances en groupe de 6, 3 entretiens individuels et votre dossier PMI rédigé avec vous. 699 € TTC, certifié ou remboursé."),
    "CoachingConfirmation": ("fast-pmp-coaching-confirmation", "/fast-pmp-coaching-confirmation", "Réservation confirmée | DM Consulting",
                 "Votre place en Fast PMP Coaching est réservée : les prochaines étapes."),
    "CleConfirmation": ("fast-pmp-cle-en-main-confirmation", "/fast-pmp-cle-en-main-confirmation", "Réservation confirmée | DM Consulting",
                 "Votre place en Fast PMP Clé en main est réservée : les prochaines étapes."),
    "Essentiel": ("fast-pmp-essentiel", "/fast-pmp-essentiel", "Fast PMP Essentiel : sachez quand vous êtes prêt pour le PMP® | DM Consulting",
                  "Révisez le PMP® seul, avec un cadre : radar de vos points faibles, 20 minutes guidées par jour et 2 séances en direct par mois. 7 jours gratuits, puis 69 € TTC tous les 3 mois."),
    "Entreprises": ("entreprises", "/entreprises", "Certification PMP® de vos chefs de projet | DM Consulting Entreprises",
                    "Faites certifier vos chefs de projet PMP® : formation, adhésion PMI, dossier et examen pris en charge de bout en bout. Organisme certifié Qualiopi."),
}
LINKS = {"Accueil.dc.html": "/", "Formules.dc.html": "/formules", "Integral.dc.html": "/fast-pmp-cle-en-main", "CleConfirmation.dc.html": "/fast-pmp-cle-en-main-confirmation",
         "Bootcamp.dc.html": "/fast-pmp-coaching", "CoachingConfirmation.dc.html": "/fast-pmp-coaching-confirmation", "Entreprises.dc.html": "/entreprises", "Essentiel.dc.html": "/fast-pmp-essentiel"}
IMGS = {"8109155e43b7f8d869cd27391596a110": ("logo-dm-consulting.png", "d974a3c7", 720, 160),
        "767699e90ee6177a5be9b70dbfc41189": ("qualiopi.png", "1bbdc094", 523, 232),
        "09122a52ba7631c0283e5065a076584c": ("pmi-atp.png", "d5e868fe", 339, 341),
        "23221906ec52bce3c20609f3a6798a90": ("martial-djomatin.png", "6ddf610d", 512, 512)}
# images de la page Essentiel (copiées depuis le canevas de la page de vente)
JPGS = {"d3d073bda654044a3c19b7685332e615": ("plateforme-examen-calculatrice.jpg", "33dd4fa4", 760, 570),
        "db28f751fe1867b595502f01b2b06ef1": ("plateforme-glisser-deposer-v2.jpg", "c9a1e0f2", 696, 522),
        "0c5cbad47e64e7b8a09c72cd9da72f3c": ("martial-djomatin-portrait.jpg", "7479e024", 600, 600)}

FONT_CSS = """@font-face{font-family:Inter;font-style:normal;font-weight:400;font-display:swap;src:url(/fonts/inter-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:Inter;font-style:normal;font-weight:500;font-display:swap;src:url(/fonts/inter-latin-500-normal.woff2) format("woff2")}
@font-face{font-family:Inter;font-style:normal;font-weight:600;font-display:swap;src:url(/fonts/inter-latin-600-normal.woff2) format("woff2")}
@font-face{font-family:Newsreader;font-style:normal;font-weight:400;font-display:swap;src:url(/fonts/newsreader-latin-400-normal.woff2) format("woff2")}
@font-face{font-family:Newsreader;font-style:normal;font-weight:500;font-display:swap;src:url(/fonts/newsreader-latin-500-normal.woff2) format("woff2")}
@font-face{font-family:Newsreader;font-style:italic;font-weight:400;font-display:swap;src:url(/fonts/newsreader-latin-400-italic.woff2) format("woff2")}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
img{max-width:100%}
details summary{cursor:pointer;list-style:none}details summary::-webkit-details-marker{display:none}
details[open] .plus{transform:rotate(45deg)}
.legal a{color:#0E1A2F}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}}
"""
FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1B2A4E"/><text x="30" y="43" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" font-weight="700" font-size="26" fill="#fff">DM</text><circle cx="53" cy="41" r="4" fill="#F59E0B"/></svg>'

LEGAL_LINKS = ('<p style="margin: 32px 0 0; font-size: 14px; display: flex; flex-wrap: wrap; gap: 8px 24px;">'
               '<a href="/mentions-legales" style="color: #5B6475;">Mentions légales</a>'
               '<a href="/cgv" style="color: #5B6475;">Conditions générales de vente</a>'
               '<a href="/confidentialite" style="color: #5B6475;">Politique de confidentialité</a></p>\n')


def typo(html):
    """Espaces insécables avant ? ! : ; » et après « (texte uniquement)."""
    def t(x):
        x = re.sub(r"(?<=[^\s<>]) (?=[?!:;»])", "\u00a0", x)
        return re.sub(r"« ", "«\u00a0", x)
    return "".join(s if s.startswith("<") else t(s) for s in re.split(r"(<[^>]+>)", html))


def fix_links(html, home=False):
    for k, v in LINKS.items():
        html = html.replace(f'href="{k}#', f'href="{v if v != "/" else "/"}#').replace(f'href="{k}"', f'href="{v}"')
    for bid, (name, _, w, h) in IMGS.items():
        html = html.replace(f'src="/_blob/{bid}"', f'src="/img/{name}" width="{w}" height="{h}"')
    for bid, (name, _, w, h) in JPGS.items():
        html = html.replace(f'src="/_blob/{bid}"', f'src="/img/{name}" width="{w}" height="{h}"')
    html = html.replace('href="docs/', 'href="/docs/')
    assert "/_blob/" not in html and ".dc.html" not in html
    return html


def head(title, desc, path, style):
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">{'<meta name="robots" content="noindex">' if path in NOINDEX else ''}
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="DM Consulting">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:locale" content="fr_FR">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/newsreader-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
{FONT_CSS}{style}
</style>
</head>
<body>
"""


def parse(name):
    p = (SRC / f"{name}.dc.html").read_text()
    helmet = p[p.find("<helmet>") + 8:p.find("</helmet>")]
    style = re.search(r"<style>(.*?)</style>", helmet, re.S).group(1).strip()
    body = p[p.find("</helmet>") + 9:p.find("</x-dc>")].strip()
    return style, body

NOINDEX = {"/fast-pmp-coaching-confirmation", "/fast-pmp-cle-en-main-confirmation"}
LANDING = {"Essentiel", "Bootcamp", "CoachingConfirmation", "Integral", "CleConfirmation"}   # pages avec leur propre en-tête et pied de page


def static_sessions(body, name):
    """Choix de session de la page Coaching : rendu statique des <sc-for>/<sc-if> et petit script qui met à jour le bouton."""
    src = (SRC / f"{name}.dc.html").read_text()
    unesc = lambda v: re.sub(r"\\u([0-9a-fA-F]{4})", lambda u: chr(int(u.group(1), 16)), v)
    sess = [{k: unesc(v) for k, v in re.findall(r"(\w+): '([^']*)'", m)} for m in re.findall(r"\{ (id: '[^}]*)\}", src)]
    assert len(sess) >= 1 and all("href" in s for s in sess), sess
    m = re.search(r'<sc-for list="\{\{sessions\}\}"[^>]*>(.*?)</sc-for>', body, re.S); assert m
    on = re.search(r'<sc-if value="\{\{s\.checked\}\}"[^>]*>(.*?)</sc-if>', m.group(1), re.S).group(1).strip()
    off = re.search(r'<sc-if value="\{\{s\.notChecked\}\}"[^>]*>(.*?)</sc-if>', m.group(1), re.S).group(1).strip()
    st = lambda t: re.search(r'<label style="([^"]*)"', t).group(1)
    cl = lambda t: re.findall(r'<span style="([^"]*)">\{\{s\.close\}\}', t)[0]
    out = []
    for i, s in enumerate(sess):
        t = on if i == 0 else off
        t = t.replace('checked="{{s.checked}}"', "checked" if i == 0 else "")
        t = t.replace('onChange="{{s.pick}}"', f'data-href="{s["href"]}" data-short="{s["short"]}"')
        t = t.replace("<label ", '<label class="sess" ', 1).replace('<span style="' + cl(t) + '">{{s.close}}', '<span class="sess-close" style="' + cl(t) + '">{{s.close}}')
        for k in ("label", "dates", "close", "id"):
            t = t.replace("{{s.%s}}" % k, s[k])
        assert "{{" not in t, t
        out.append(t)
    body = body.replace(m.group(0), "\n".join(out))
    body = body.replace("{{ctaHref}}", sess[0]["href"]).replace("{{ctaLabel}}", "Réserver la session du " + sess[0]["short"])
    js = json.dumps({"on": st(on), "off": st(off), "con": cl(on), "coff": cl(off)})
    body += """
<script>
(function(){var S=%s,c=document.getElementById('cta-session');document.querySelectorAll('.sess input').forEach(function(r){r.addEventListener('change',function(){
document.querySelectorAll('.sess').forEach(function(l){var x=l.querySelector('input').checked;l.setAttribute('style',x?S.on:S.off);var k=l.querySelector('.sess-close');if(k)k.setAttribute('style',x?S.con:S.coff)});
if(c&&r.checked){c.href=r.dataset.href;c.textContent='Réserver la session du '+r.dataset.short}})})})();
</script>""" % js
    return body


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    (OUT / "fonts").mkdir()
    for bid, (name, tag, w, h) in IMGS.items():
        src = next(BLOBS.glob(f"*{tag}.png"))
        shutil.copy(src, OUT / "img" / name)
    for bid, (name, tag, w, h) in JPGS.items():
        shutil.copy(next(BLOBS.glob(f"*{tag}.jpg")), OUT / "img" / name)
    nm = pathlib.Path("/home/claude/dm-site/node_modules/@fontsource")
    for f in ["inter/files/inter-latin-400-normal.woff2", "inter/files/inter-latin-500-normal.woff2", "inter/files/inter-latin-600-normal.woff2",
              "newsreader/files/newsreader-latin-400-normal.woff2", "newsreader/files/newsreader-latin-500-normal.woff2", "newsreader/files/newsreader-latin-400-italic.woff2"]:
        shutil.copy(nm / f, OUT / "fonts" / f.split("/")[-1])
    (OUT / "favicon.svg").write_text(FAVICON)
    (OUT / "docs").mkdir()
    for f in pathlib.Path("/home/claude/fiches/out").glob("*.pdf"):
        if f.name not in ("Fiche-formation-Fast-PMP.pdf", "Fiche-formation-Fast-PMP-Integral.pdf"):   # remplacés par le Coaching et le Clé en main
            shutil.copy(f, OUT / "docs" / f.name)

    shared = {}
    for name, (slug, path, title, desc) in PAGES.items():
        style, body = parse(name)
        body = fix_links(body)
        if name == "Accueil":
            body = body.replace('href="/#', 'href="#')
        # lien mort : fiche PDF
        body = re.sub(r'\n?<a class="btn-line" href="#"[^>]*>Télécharger la fiche \(PDF\)</a>', "", body)
        assert 'href="#"' not in body, name
        # liens légaux dans le pied de page (la page Essentiel a les siens)
        i = 1 if name in LANDING else body.rfind('<p style="margin: 48px 0 0; padding-top: 24px; border-top: 1px solid #E6E8EC;')
        has_legal = 'href="/mentions-legales"' in body or 'href="mentions-legales' in body
        assert i > 0 or has_legal, name
        if name not in LANDING and not has_legal:
            body = body[:i] + LEGAL_LINKS + body[i:].replace("margin: 48px 0 0;", "margin: 24px 0 0;", 1)
        # mention CGV près des paiements
        if name == "Formules":
            a = '>Une question\u00a0? Réserver un appel</a>'
            assert body.count(a) == 1
            body = body.replace(a, a + '\n<p style="margin: 12px 0 0; text-align: center; font-size: 12px; color: #636B7D;">En vous inscrivant, vous acceptez nos <a href="/cgv" style="color: #636B7D;">conditions générales de vente</a>.</p>')
        if name in ("Bootcamp", "Integral"):
            body = static_sessions(body, name)
            assert 'href="/cgv"' in body
        if name in ("Essentiel", "Bootcamp", "Integral"):
            assert 'href="/cgv"' in body and "STRIPE_ESSENTIEL" not in body.replace("STRIPE_ESSENTIEL_A_RENSEIGNER", "") 
            # bouton collant sur mobile : visible quand ni le bouton du haut ni l'offre ne sont à l'écran
            assert body.count("{{stickyClass}}") == 1
            body = body.replace(" {{stickyClass}}", "")
            body += """
<script>
(function(){var s=document.querySelector('.sticky-cta');if(!s||!('IntersectionObserver' in window))return;var v={'hero-cta':true,'offre-card':false};
var io=new IntersectionObserver(function(es){es.forEach(function(e){v[e.target.id]=e.isIntersecting});s.classList.toggle('is-on',!v['hero-cta']&&!v['offre-card'])});
['hero-cta','offre-card'].forEach(function(id){var el=document.getElementById(id);if(el)io.observe(el)});})();
</script>"""
        html = head(title, desc, path, style) + body + "\n</body>\n</html>\n"
        (OUT / f"{slug}.html").write_text(html)
        if name == "Formules":
            shared["style"] = style
            shared["header"] = body[body.find("<header"):body.find("</header>") + 9]
            shared["footer"] = body[body.find("<footer"):body.find("</footer>") + 9]
            shared["sticky"] = re.search(r'<div class="sticky-cta".*?</div>\n', body, re.S).group(0)
            shared["open"] = body[:body.find("<header")]

    # en-tête sans onglet actif pour les pages légales
    header = shared["header"].replace(' font-weight: 600; border-bottom: 1px solid #0E1A2F; padding-bottom: 2px;', '')
    today = datetime.date(2026, 12, 4).strftime("4 décembre 2026")
    for slug, (title, desc, content) in legal.PAGES.items():
        main_html = f"""<main class="legal" style="padding: clamp(48px, 7vw, 96px) 24px clamp(64px, 9vw, 120px);">
<div style="max-width: 760px; margin: 0 auto;">
<p style="margin: 0; font-size: 13px; letter-spacing: 2px; text-transform: uppercase; color: #9A5208;">Informations légales</p>
<h1 style="font-family: Newsreader, serif; font-size: clamp(36px, 4.4vw, 56px); line-height: 1.08; letter-spacing: -1px; color: #0E1A2F; margin-top: 16px;">{title}</h1>
<p style="margin: 18px 0 0; font-size: 14px; color: #636B7D;">Version du {today}</p>
<p style="margin: 24px 0 0; padding: 16px 20px; background: #FBF3EA; color: #6B3E12; border-radius: 12px; font-size: 15px; line-height: 1.6;">Projet de texte. Les passages surlignés sont à compléter, et l'ensemble est à faire valider par un juriste avant la mise en production.</p>
{typo(content)}
</div>
</main>
"""
        html = (head(f"{title} | DM Consulting", desc, f"/{slug}", shared["style"]) + shared["open"] + header + "\n" + main_html
                + shared["footer"] + "\n" + shared["sticky"] + "</div>\n</body>\n</html>\n")
        (OUT / f"{slug}.html").write_text(html)

    (OUT / "404.html").write_text(
        head("Page introuvable | DM Consulting", "Cette page n'existe pas ou plus.", "/404", shared["style"]) + shared["open"] + header +
        """<main style="padding: 120px 24px; text-align: center;">
<h1 style="font-family: Newsreader, serif; font-size: clamp(40px, 5vw, 64px); color: #0E1A2F;">Cette page n'existe pas.</h1>
<p style="margin: 20px 0 0; font-size: 18px; color: #5B6475;">Elle a peut-être été déplacée avec la nouvelle version du site.</p>
<p style="margin: 36px 0 0;"><a class="btn-ink" href="/" style="background: #0E1A2F; color: #FFFFFF; text-decoration: none; padding: 16px 28px; border-radius: 999px; font-weight: 500;">Revenir à l'accueil</a></p>
</main>
""" + shared["footer"] + "\n</div>\n</body>\n</html>\n")

    urls = [p[1] for p in PAGES.values() if p[1] not in NOINDEX] + [f"/{s}" for s in legal.PAGES]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    (OUT / "vercel.json").write_text(json.dumps({
        "cleanUrls": True, "trailingSlash": False,
        "redirects": [{"source": "/fast-pmp", "destination": "/fast-pmp-coaching", "permanent": True},
                      {"source": "/docs/Fiche-formation-Fast-PMP.pdf", "destination": "/fast-pmp-coaching", "permanent": False},
                      {"source": "/fast-pmp-integral", "destination": "/fast-pmp-cle-en-main", "permanent": True},
                      {"source": "/docs/Fiche-formation-Fast-PMP-Integral.pdf", "destination": "/fast-pmp-cle-en-main", "permanent": False}],
        "headers": [{"source": "/fonts/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
                    {"source": "/img/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=604800"}]}],
    }, indent=2))
    for f in sorted(OUT.rglob("*")):
        if f.is_file():
            print(f"{f.stat().st_size:>8}  {f.relative_to(OUT)}")


if __name__ == "__main__":
    main()
