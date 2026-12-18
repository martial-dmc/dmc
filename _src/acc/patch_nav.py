# Ajoute l'onglet « Le Blog du PMP » (menu ordinateur, menu mobile, pied de page) à toutes les pages qui ont le menu du site.
# Idempotent : ne fait rien sur une page qui a déjà le lien.
import re, sys, glob

BLOG = "/blog"
files = sys.argv[1:] or sorted(glob.glob("/home/claude/dmc/*.html"))
for f in files:
    s = open(f).read()
    if 'class="nav-links"' not in s:
        print("ignorée (pas de menu) :", f); continue
    if f'href="{BLOG}"' in s:
        print("déjà faite :", f); continue
    # menu ordinateur
    s, n1 = re.subn(r'(<a href="/?#fondateur" style="text-decoration: none;">Le formateur</a>\n)',
                    r'\1<a href="/blog" style="text-decoration: none;">Le Blog du PMP</a>\n', s, count=1)
    # menu mobile
    s, n2 = re.subn(r'(<a href="/?#fondateur" style="text-decoration: none; padding: 14px 0; border-top: 1px solid #EEF0F3; font-size: 16px;">Le formateur</a>\n)',
                    r'\1<a href="/blog" style="text-decoration: none; padding: 14px 0; border-top: 1px solid #EEF0F3; font-size: 16px;">Le Blog du PMP</a>\n', s, count=1)
    # pied de page, colonne Ressources (avant « Diagnostic gratuit »)
    s, n3 = re.subn(r'(<span style="font-weight: 600; color: #0E1A2F;?">Ressources</span>\n)',
                    r'\1<a href="/blog" style="text-decoration: none; color: #5B6475;">Le Blog du PMP</a>\n', s, count=1)
    assert n1 == 1 and n2 == 1, (f, n1, n2)
    open(f, "w").write(s)
    print("ok", f, "menu", n1, "mobile", n2, "pied", n3)
