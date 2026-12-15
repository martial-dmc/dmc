import re, sys
STRIPE = sys.argv[1] if len(sys.argv) > 1 else "STRIPE_ESSENTIEL_A_RENSEIGNER"
NB = " "
S = r"(?:[  ]|&nbsp;)"
def rx(t):  # texte littéral, espaces souples
    return S.join(re.escape(w) for w in re.split(r"[  ]", t))
def nb(t):  # espaces insécables français dans le texte de remplacement
    t = re.sub(r"(?<=\d) (?=(?:€|%|h\b|min\b|mois|jours|semaines|questions))", NB, t)
    t = re.sub(r"(?<=\d) (?=\d{3}\b)", NB, t)
    return re.sub(r" (?=[?!:;»])", NB, t)
def sub(p, a, b, n=1, tag=""):
    q, c = re.subn(rx(a), lambda m: nb(b), p)
    assert c == n, (tag, a[:70], c)
    return q
def subraw(p, pat, rep, n=1, tag=""):
    q, c = re.subn(pat, rep, p); assert c == n, (tag, pat[:70], c); return q

# ---------- Accueil
f = "Accueil.dc.html"; p = open(f).read()
p = sub(p, "3 mois d'accès à la plateforme, le radar de diagnostic et 2 séances collectives par mois. Si vous passez à Fast PMP dans les 30 jours, les 350 € sont déduits.",
        "Le radar de vos points faibles, 20 minutes guidées par jour et 2 séances en direct par mois. Essai gratuit de 7 jours ; si vous passez à Fast PMP dans les 30 jours, vos 69 € sont déduits.", tag=f)
p = subraw(p, r">350" + S + r"€</span><span([^>]*)>" + S + r"TTC pour 3" + S + r"mois</span>", ">69" + NB + "€</span><span\\1> TTC tous les 3" + NB + "mois</span>", tag=f)
p = sub(p, "Pas encore prêt ? Commencez par la plateforme.", "Pas encore prêt ? Commencez par la plateforme, 7 jours gratuits.", tag=f)
open(f, "w").write(p)

# ---------- Formules
f = "Formules.dc.html"; p = open(f).read()
p = subraw(p, r">3" + S + r"mois d'accès à la plateforme</span>", ">7" + NB + "jours gratuits, puis par périodes de 3" + NB + "mois</span>", tag=f)
p = sub(p, "Plus de 10 000 questions et 20 minutes d'entraînement guidé par jour", "Plus de 3 500 questions et 20 minutes d'entraînement guidé par jour", tag=f)
p = sub(p, "4 examens blancs et radar de diagnostic", "Examens blancs illimités et radar de diagnostic", tag=f)
p = subraw(p, r">350" + S + r"€</span><span([^>]*)>" + S + r"TTC pour 3" + S + r"mois</span>", ">69" + NB + "€</span><span\\1> TTC tous les 3" + NB + "mois</span>", tag=f)
p = sub(p, "Si vous passez à Fast PMP dans les 30 jours suivant votre inscription, les 350 € sont déduits de son prix.",
        "Résiliable à tout moment. Si vous passez à Fast PMP dans les 30 jours, vos 69 € sont déduits de son prix.", tag=f)
p = subraw(p, r'href="https://buy\.stripe\.com/fZu3cw5YFdctbgna1S9fW00"([^>]*)>S\'inscrire à l\'Essentiel</a>', f'href="{STRIPE}"\\1>Commencer l\'essai gratuit</a>', tag=f)
# comparatif
p = subraw(p, r"(<span[^>]*>Plateforme et radar</span><span[^>]*>)3" + S + r"mois</span>", "\\1Par 3" + NB + "mois, résiliable</span>", tag=f)
p = subraw(p, r"(<span[^>]*>)4" + S + r"examens blancs</span>", "\\1Examens blancs en conditions réelles</span>", tag=f)
p = subraw(p, r"(<span[^>]*>Prix TTC</span><span[^>]*>)350" + S + r"€</span>", "\\g<1>69" + NB + "€ tous les 3" + NB + "mois</span>", tag=f)
faq_old = "Fast PMP Essentiel vous donne 3 mois d'accès à la plateforme et 2 séances collectives par mois, pour 350 €. Si vous passez à Fast PMP dans les 30 jours suivant votre inscription, ces 350 € sont déduits de son prix."
faq_new = "Fast PMP Essentiel vous donne la plateforme, le radar de diagnostic et 2 séances en direct par mois, pour 69 € tous les 3 mois, après 7 jours d'essai gratuit. Vous résiliez à tout moment, et si vous passez à Fast PMP dans les 30 jours, vos 69 € sont déduits de son prix."
p = sub(p, faq_old, faq_new, tag=f)
p = sub(p, "L'Essentiel se règle en ligne, par carte.", "L'Essentiel se règle en ligne, par carte, tous les 3 mois après l'essai gratuit.", tag=f)
open(f, "w").write(p)

# ---------- Fast PMP (Bootcamp)
f = "Bootcamp.dc.html"; p = open(f).read()
p = sub(p, "parmi plus de 10 000 questions.", "parmi plus de 3 500 questions.", tag=f)
p = subraw(p, r"Pas encore décidé" + S + r"\? Commencez par <strong([^>]*)>Fast PMP Essentiel</strong>" + S + r"\(350" + S + r"€\), déduits si vous passez à Fast PMP dans les 30" + S + r"jours\.",
           "Pas encore décidé" + NB + "? Essayez <strong\\1>Fast PMP Essentiel</strong> 7" + NB + "jours gratuitement, puis 69" + NB + "€ tous les 3" + NB + "mois, déduits si vous passez à Fast PMP dans les 30" + NB + "jours.", tag=f)
p = sub(p, "Fast PMP Essentiel vous donne 3 mois d'accès à la plateforme, le radar de diagnostic et 2 séances collectives par mois, pour 350 € TTC. Si vous passez à Fast PMP dans les 30 jours suivant votre inscription, ces 350 € sont déduits de son prix.",
        "Fast PMP Essentiel vous donne la plateforme, le radar de diagnostic et 2 séances en direct par mois, pour 69 € TTC tous les 3 mois, après 7 jours d'essai gratuit. Si vous passez à Fast PMP dans les 30 jours, vos 69 € sont déduits de son prix.", tag=f)
open(f, "w").write(p)

# ---------- Intégral, Entreprises
for f, a, b in [("Integral.dc.html", "Plateforme 12 mois : plus de 10 000 questions", "Plateforme 12 mois : plus de 3 500 questions"),
                ("Entreprises.dc.html", "Séances en direct, plus de 10 000 questions", "Séances en direct, plus de 3 500 questions")]:
    p = open(f).read(); p = sub(p, a, b, tag=f); open(f, "w").write(p)

# contrôle
for f in ["Accueil", "Formules", "Bootcamp", "Integral", "Entreprises", "Essentiel"]:
    p = open(f + ".dc.html").read()
    body = p[p.find("</helmet>"):p.find("</x-dc>")]
    for pat in [r"350" + S + "€", r"10" + S + "000", "fZu3cw5Y", r"2" + S + "500"]:
        if re.search(pat, body): print("RESTE", f, pat)
print("ok")
