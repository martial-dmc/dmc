"""Remplace l'offre Fast PMP par Fast PMP Coaching sur les autres pages du site et dans les CGV."""
import re, sys, pathlib
SITE = pathlib.Path("/home/claude/fastpmp/project/site")
NB = " "
S = r"(?:[  ]|&nbsp;)"
def rx(t): return S.join(re.escape(w) for w in re.split(r"[  ]", t))
def nb(t):
    t = re.sub(r"(?<=\d) (?=(?:€|%|h\b|min\b|mois|jours|semaines|questions|séances))", NB, t)
    t = re.sub(r"(?<=\d) (?=\d{3}\b)", NB, t)
    return re.sub(r" (?=[?!:;»])", NB, t)
def sub(p, a, b, n=1, tag=""):
    q, c = re.subn(rx(a), lambda m: nb(b), p); assert c == n, (tag, a[:80], c); return q
def subraw(p, pat, rep, n=1, tag=""):
    q, c = re.subn(pat, rep, p); assert c == n, (tag, pat[:80], c); return q
FOOT = (r'(href="Bootcamp\.dc\.html"[^>]*>)Fast PMP</a>', r"\1Fast PMP Coaching</a>")

# ---------- Accueil
f = SITE / "Accueil.dc.html"; p = f.read_text()
p = sub(p, "Vous suivez le plan et vous échouez ? Nous vous remboursons, nous payons votre repassage et nous restons à vos côtés.",
        "Vous suivez le plan et vous échouez à l'examen ? Nous vous remboursons, selon les conditions écrites de chaque formule.", tag=f.name)
p = subraw(p, r'(href="Bootcamp\.dc\.html"[^>]*>\s*<span[^>]*>[^<]*</span>\s*<span[^>]*>)Fast PMP</span>', r"\1Fast PMP Coaching</span>", tag=f.name)
p = sub(p, "Vous n'avez pas encore passé l'examen, ou vous y avez échoué ? En 4 semaines, le bootcamp vous prépare à le réussir. Votre dossier PMI est rédigé pour vous.",
        "Vous n'avez pas encore passé l'examen, ou vous y avez échoué ? En 4 semaines, un formateur suit vos progrès en groupe de 6, et votre dossier PMI est rédigé avec vous.", tag=f.name)
p = subraw(p, r">1" + S + r"199" + S + r"€" + S + r"TTC</span>", ">699" + NB + "€" + NB + "TTC</span>", tag=f.name)
p = sub(p, "Paiement en plusieurs fois possible · promos du 4 janvier ou du 1er février 2027", "Financement possible · sessions du 4 janvier ou du 1er février 2027", tag=f.name)
p = sub(p, "Découvrir Fast PMP →", "Découvrir Fast PMP Coaching →", tag=f.name)
p = sub(p, "si vous passez à Fast PMP dans les 30 jours, vos 69 € sont déduits.", "si vous passez à Fast PMP Coaching dans les 30 jours, vos 69 € sont déduits.", tag=f.name)
p = subraw(p, *FOOT, tag=f.name)
f.write_text(p)

# ---------- Formules
f = SITE / "Formules.dc.html"; p = f.read_text()
p = sub(p, "Fast PMP si vous avez déjà vos 35 heures,", "le Coaching si vous avez déjà vos 35 heures,", tag=f.name)
p = subraw(p, r"(<h2[^>]*>)Fast PMP</h2>", r"\1Fast PMP Coaching</h2>", tag=f.name)
p = sub(p, "En 4 semaines, le bootcamp vous prépare à le réussir.", "En 4 semaines, un formateur suit vos progrès et vous prépare à le réussir.", tag=f.name)
for a, b in [("Dossier PMI rédigé pour vous</span>", "Dossier PMI rédigé avec vous, relu avant envoi</span>"),
             ("2 séances d'1 h en direct par semaine</span>", "8 séances en groupe de 6 et 3 entretiens individuels</span>"),
             ("Un examen blanc par semaine, jusqu'à 4 h</span>", "Examens blancs illimités, dont un complet de 4 h</span>"),
             ("Plateforme et replays accessibles 12 mois</span>", "Plateforme et replays pendant 3 mois</span>"),
             ("4 semaines, puis l'examen dans les 14 jours</span>", "4 semaines, puis un rattrapage par mois jusqu'à l'examen</span>")]:
    i = p.find("Fast PMP Coaching</h2>"); j = p.find('href="Bootcamp.dc.html#promos"', i); assert 0 < i < j
    p = p[:i] + subraw(p[i:j], ">" + rx(a.replace("</span>", "")) + "</span>", ">" + nb(b), tag=f.name) + p[j:]
p = subraw(p, r">1" + S + r"199" + S + r"€</span></div>", ">699" + NB + "€</span></div>", tag=f.name)
p = sub(p, "TTC · paiement en plusieurs fois possible, parlons-en", "TTC, en une fois · financement possible", tag=f.name)
p = sub(p, "Promos : 4 janvier ou 1er février 2027", "Sessions : 4 janvier ou 1er février 2027", tag=f.name)
p = subraw(p, r'href="Bootcamp\.dc\.html#promos"', 'href="Bootcamp.dc.html#offre"', tag=f.name)
p = sub(p, "Si vous passez à Fast PMP dans les 30 jours, vos 69 € sont déduits de son prix.", "Si vous passez à Fast PMP Coaching dans les 30 jours, vos 69 € sont déduits de son prix.", tag=f.name)
# comparatif
p = subraw(p, r"(<span[^>]*>)Fast PMP(</span><span[^>]*>)35" + S + r"h déjà faites", r"\1Coaching\g<2>35" + NB + "h déjà faites", tag=f.name)
p = subraw(p, r"(<span[^>]*>Séances en direct</span><span[^>]*>2 par mois</span><span[^>]*>)2 par semaine</span>", r"\g<1>8 + 3 entretiens</span>", tag=f.name)
p = subraw(p, r"(<span[^>]*>Plateforme et radar</span><span[^>]*>Par 3" + S + r"mois, résiliable</span><span[^>]*>)12" + S + r"mois</span>", r"\g<1>3" + NB + "mois</span>", tag=f.name)
p = subraw(p, r"(<span[^>]*>Prix TTC</span><span[^>]*>69" + S + r"€ tous les 3" + S + r"mois</span><span[^>]*>)1" + S + r"199" + S + r"€</span>", r"\g<1>699" + NB + "€</span>", tag=f.name)
p = sub(p, "Fast PMP et l'Intégral se financent par l'employeur, l'OPCO ou France Travail (AIF).", "Le Coaching et l'Intégral se financent par l'employeur, l'OPCO ou France Travail (AIF).", tag=f.name)
# garantie
p = subraw(p, r">Fast PMP et Fast PMP Intégral</p>", ">Fast PMP Intégral et Fast PMP Coaching</p>", tag=f.name)
p = sub(p, "Vous suivez le plan et vous échouez à l'examen ? Nous vous remboursons, nous payons votre repassage et nous vous accompagnons jusqu'à la certification. Et pendant les 7 jours qui suivent le démarrage, vous pouvez changer d'avis : nous vous remboursons sans condition.",
        "Avec l'Intégral, vous suivez les 4 règles du plan et vous échouez à l'examen ? Nous vous remboursons, nous payons votre repassage et nous vous accompagnons jusqu'à la certification ; pendant les 7 jours qui suivent le démarrage, vous pouvez aussi changer d'avis sans condition. Avec le Coaching, si vous échouez à votre première tentative passée dans les 3 mois suivant la fin du coaching, nous vous remboursons les 699 €, à condition d'avoir suivi au moins 6 séances sur 8 et fait 3 examens blancs complets.", tag=f.name)
# FAQ
p = sub(p, "Si oui, Fast PMP, ou l'Essentiel si vous préférez vous entraîner seul.", "Si oui, Fast PMP Coaching, ou l'Essentiel si vous préférez vous entraîner seul.", tag=f.name)
p = sub(p, "si vous passez à Fast PMP dans les 30 jours, vos 69 € sont déduits de son prix.", "si vous passez à Fast PMP Coaching dans les 30 jours, vos 69 € sont déduits de son prix.", tag=f.name)
p = sub(p, "Fast PMP est fait pour vous. Envoyez-nous votre rapport de résultats", "Fast PMP Coaching est fait pour vous. Envoyez-nous votre rapport de résultats", tag=f.name)
p = sub(p, "Fast PMP et Fast PMP Intégral peuvent être financés", "Fast PMP Coaching et Fast PMP Intégral peuvent être financés", tag=f.name)
p = subraw(p, *FOOT, tag=f.name)
f.write_text(p)

# ---------- Intégral
f = SITE / "Integral.dc.html"; p = f.read_text()
p = subraw(p, r">Le bootcamp Fast PMP<", ">Le coaching Fast PMP<", tag=f.name)
p = sub(p, "Ses semaines 3 à 6 sont le bootcamp Fast PMP, dont", "Ses semaines 3 à 6 reprennent le coaching Fast PMP, dont", tag=f.name)
p = subraw(p, r"(<strong[^>]*>)Fast PMP(</strong>)" + S + r"suffit," + S + r"à" + S + r"1" + S + r"199" + S + r"€\.", r"\1Fast PMP Coaching\2 suffit, à 699" + NB + "€.", tag=f.name)
p = sub(p, "Voir Fast PMP →", "Voir le Coaching →", tag=f.name)
p = subraw(p, *FOOT, tag=f.name)
f.write_text(p)

# ---------- Entreprises
f = SITE / "Entreprises.dc.html"; p = f.read_text()
p = subraw(p, *FOOT, tag=f.name)
f.write_text(p)

# ---------- Essentiel
f = SITE / "Essentiel.dc.html"; p = f.read_text()
p = sub(p, "Envie d'être accompagné ensuite ? Passez à Fast PMP sous 30 jours", "Envie d'être accompagné ensuite ? Passez au Coaching sous 30 jours", tag=f.name)
p = sub(p, "Comparer l'Essentiel et Fast PMP", "Comparer l'Essentiel et le Coaching", tag=f.name)
p = subraw(p, r'(<th scope="col"[^>]*>)Fast PMP</th>', r"\1Coaching</th>", tag=f.name)
for a, b in [("Vous voulez être accompagné jusqu'à l'examen", "Vous voulez un plan et un formateur pendant 4 semaines"),
             ("12 mois", "3 mois inclus"),
             ("2 par semaine, groupe de 6", "8 en groupe de 6 et 3 entretiens individuels"),
             ("Dossier rédigé, suivi individuel", "Rédigé avec vous, relu, aide en cas d'audit"),
             ("1 199 € (69 € déduits)", "699 € (69 € déduits)")]:
    p = subraw(p, r"(<td[^>]*>)" + rx(a) + "</td>", lambda m, b=b: m.group(1) + nb(b) + "</td>", tag=f.name + ":" + a)
p = sub(p, "69 € déduits vers Fast PMP", "69 € déduits vers le Coaching", tag=f.name)
p = sub(p, "Fast PMP est fait pour vous", "Fast PMP Coaching est fait pour vous", tag=f.name)
p = subraw(p, *FOOT, tag=f.name)
f.write_text(p)

# ---------- CGV
f = pathlib.Path("/home/claude/dm-site/legal.py"); p = f.read_text()
def one(a, b):
    global p
    assert p.count(a) == 1, a[:80]; p = p.replace(a, b)
one('''        "<strong>Fast PMP</strong> : bootcamp de 4 semaines en groupe de 6 participants maximum, pour les personnes qui ont déjà suivi leurs 35 heures de formation.",''',
    '''        "<strong>Fast PMP Coaching</strong> : préparation de 4 semaines à l'examen, en groupe de 6 participants maximum, pour les personnes qui ont déjà suivi leurs 35 heures de formation : 8 séances en direct, 3 entretiens individuels, dossier PMI rédigé avec le participant, plateforme d'entraînement pendant 3 mois.",''')
one("L'inscription à Fast PMP et à Fast PMP Intégral suppose", "L'inscription à Fast PMP Coaching et à Fast PMP Intégral suppose")
one('''        f"<strong>Fast PMP</strong> : 1{NB}199{NB}€ TTC. Un acompte de 199{NB}€ réserve votre place ; il est déduit du prix. Le solde est dû avant le démarrage de la promo.",''',
    '''        f"<strong>Fast PMP Coaching</strong> : 699{NB}€ TTC, payables en une fois, en ligne, à la réservation de la session. Les inscriptions ferment 14{NB}jours avant le démarrage.",''')
one('''    p("Fast PMP ne comprend ni l'adhésion au PMI ni les frais d'examen, qui restent à votre charge."),''',
    '''    p("Fast PMP Coaching ne comprend ni la formation de 35 heures, ni l'adhésion au PMI, ni les frais d'examen, qui restent à votre charge."),''')
one('''    p("Cette garantie s'applique à Fast PMP et à Fast PMP Intégral. Elle ne s'applique pas à Fast PMP Essentiel."),
    p("Si vous échouez''', '''    p("Cette garantie s'applique à Fast PMP Coaching et à Fast PMP Intégral, selon des conditions propres à chaque formule. Elle ne s'applique pas à Fast PMP Essentiel."),
    p(f"<strong>Fast PMP Coaching.</strong> Si vous échouez à votre première tentative à l'examen PMP®, passée dans les 3{NB}mois suivant la fin du coaching, DM Consulting vous rembourse les 699{NB}€ en totalité, à trois conditions : avoir suivi au moins 6 séances de groupe sur 8, avoir fait 3 examens blancs complets et nous envoyer votre résultat PMI."),
    p("<strong>Fast PMP Intégral.</strong> Si vous échouez''')
one("Passage à Fast PMP.</strong> Si vous vous inscrivez à Fast PMP dans les 30", "Passage à Fast PMP Coaching.</strong> Si vous vous inscrivez à Fast PMP Coaching dans les 30")
one("les 69{NB}€ déjà réglés sont déduits du prix de Fast PMP.", "les 69{NB}€ déjà réglés sont déduits du prix de Fast PMP Coaching.")
f.write_text(p)
print("ok")
