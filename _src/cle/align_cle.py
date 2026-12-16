"""Clé en main remplace l'Intégral sur tout le site ; plateforme du Coaching : jusqu'à l'examen, 12 mois maximum. Restaurer depuis avant/ avant de relancer."""
import sys, re
NB = "\xa0"
SITE = "/home/claude/fastpmp/project/site/"
def edit(path, pairs, glob_cle=True):
    s = open(path).read()
    for a, b, *n in pairs:
        n = n[0] if n else 1
        c = s.count(a); assert c == n, (path.split("/")[-1], a[:80], c); s = s.replace(a, b)
    if glob_cle:
        s = s.replace("Fast PMP Intégral", "Fast PMP Clé en main")
    assert "Intégral" not in re.sub(r"remboursement intégral", "", s), (path, [s[m.start()-60:m.end()+20] for m in re.finditer("Intégral", s)][:3])
    open(path, "w").write(s); print("ok", path.split("/")[-1])

edit(SITE + "Accueil.dc.html", [
    (f"Vous partez de zéro{NB}: nous prenons tout en charge, de la formation de 35{NB}h jusqu'à l'examen, adhésion PMI et frais d'examen inclus.",
     f"Vous partez de zéro{NB}: vos 35{NB}h de formation, 4{NB}semaines de coaching, votre dossier et votre examen, adhésion PMI et frais d'examen inclus."),
    (f">8{NB}semaines <", f">35{NB}h + 4{NB}semaines <"),
    (f"4{NB}999{NB}€ TTC tout compris", f"2{NB}990{NB}€ TTC, examen inclus"),
    ("ou vous-même · du 15 février au 9 avril 2027", "ou vous-même · sessions du 15 février ou du 22 mars 2027"),
])
GAR_OLD = (f"Avec l'Intégral, vous suivez les 4 règles du plan et vous échouez à l'examen{NB}? Nous vous remboursons, nous payons votre repassage et nous vous accompagnons jusqu'à la certification{NB}; "
           f"pendant les 7{NB}jours qui suivent le démarrage, vous pouvez aussi changer d'avis sans condition. Avec le Coaching, si vous échouez à votre première tentative passée dans les 3{NB}mois suivant la fin du coaching, "
           f"nous vous remboursons les 699{NB}€, à condition d'avoir suivi au moins 6{NB}séances sur 8 et fait 3 examens blancs complets.")
GAR_NEW = (f"Si vous échouez à votre première tentative passée dans les 3{NB}mois suivant la fin du coaching, nous vous remboursons{NB}: 699{NB}€ pour le Coaching, "
           f"2{NB}990{NB}€ pour le Clé en main, déduction faite des frais d'examen et d'adhésion au PMI réglés pour vous. Trois conditions{NB}: avoir suivi au moins 6{NB}séances de groupe sur 8, "
           f"avoir fait les 3 examens blancs complets et nous envoyer votre résultat PMI.")
tile = lambda big, small: (f'<div style="background: #F4F5F7; border-radius: 18px; padding: 24px;"><div style="font-family: Newsreader, serif; font-size: 28px; color: #0E1A2F;">{big}</div>'
                           f'<div style="font-size: 14px; color: #5B6475; margin-top: 6px;">{small}</div></div>')
TILES_OLD = "\n".join([tile(f"80{NB}%", "des séances suivies, en direct ou en replay"), tile(f"5 jours sur 7", "vos 20 minutes d'entraînement"),
                       tile("4 sur 4", "examens blancs faits"), tile(f"14 jours", f"pour passer l'examen, dès 80{NB}% à l'examen blanc")])
TILES_NEW = "\n".join([tile("6 sur 8", "séances de groupe suivies"), tile("3 sur 3", f"examens blancs complets de 4{NB}h"),
                       tile(f"3{NB}mois", "pour passer l'examen après la fin du coaching"), tile("1 résultat", "votre résultat PMI, à nous envoyer")])
edit(SITE + "Formules.dc.html", [
    (f"l'Intégral si vous partez de zéro", "le Clé en main si vous partez de zéro"),
    (f">8{NB}semaines, de la formation à l'examen<", f">35{NB}h de formation, puis 4{NB}semaines de coaching<"),
    (f">4{NB}999{NB}€<", f">2{NB}990{NB}€<", 2),
    ("TTC tout compris · paiement en plusieurs fois possible, parlons-en", "TTC, examen inclus · paiement en plusieurs fois possible, parlons-en"),
    ("ou vous-même · session du 15 février au 9 avril 2027", "ou vous-même · sessions du 15 février ou du 22 mars 2027"),
    (f">Plateforme et replays pendant 3{NB}mois<", f">Plateforme et replays jusqu'à l'examen, 12{NB}mois maximum<"),
    (">Intégral<", ">Clé en main<"),
    (">2 par semaine<", ">8 + 3 entretiens<"),
    (f">3{NB}mois<", f">Jusqu'à 12{NB}mois<"),
    (f">12{NB}mois<", f">Jusqu'à 12{NB}mois<"),
    (f">8{NB}semaines<", f">35{NB}h + 4{NB}semaines<"),
    ("Le Coaching et l'Intégral se financent", "Le Coaching et le Clé en main se financent"),
    (GAR_OLD, GAR_NEW),
])
edit(SITE + "Entreprises.dc.html", [
    (f"4{NB}165,83{NB}€ HT · 4{NB}999{NB}€ TTC", f"2{NB}491,67{NB}€ HT · 2{NB}990{NB}€ TTC"),
    (f"45{NB}h sur 8{NB}semaines", f"35{NB}h de formation, puis 4{NB}semaines de coaching"),
    ("radar de diagnostic sur 8 axes, 4 examens blancs", "radar de diagnostic sur 8 axes, 3 examens blancs complets"),
    ("Remboursement, repassage payé, accompagnement jusqu'à la certification, si le plan est suivi", "Remboursement hors frais d'examen et d'adhésion PMI, si le plan est suivi"),
    (f">4{NB}165,83{NB}€ <", f">2{NB}491,67{NB}€ <"),
    (f"par participant · 4{NB}999{NB}€ TTC", f"par participant · 2{NB}990{NB}€ TTC"),
    (f"Prochaine session{NB}: du 15 février au 9 avril 2027", f"Prochaines sessions{NB}: 15 février et 22 mars 2027"),
])
s = open(SITE + "Formules.dc.html").read()
G = '<div style="flex: 1 1 460px; min-width: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px;">\n'
i = s.find(G); assert i > 0 and s.count(G) == 1; i += len(G); j = s.find("\n</div>\n</div>", i); assert "des séances suivies" in s[i:j]
s = s[:i] + TILES_NEW + s[j:]; open(SITE + "Formules.dc.html", "w").write(s)
s = open(SITE + "Entreprises.dc.html").read()
s2 = re.sub(r'\n?<a href="docs/Fiche-formation-Fast-PMP-Integral\.pdf"[^>]*>Télécharger la fiche \(PDF\)</a>', "", s); assert s2 != s and "Fiche-formation" not in s2
open(SITE + "Entreprises.dc.html", "w").write(s2)
edit(SITE + "Bootcamp.dc.html", [
    ("Inclus pendant 3&nbsp;mois", "Inclus jusqu'à votre examen"),
    ("3&nbsp;mois inclus", "Jusqu'à 12&nbsp;mois"),
    ("La plateforme pendant 3&nbsp;mois</span><br><span style=\"font-size: 15px; color: #5B6475\">plus de 3&nbsp;500 questions, examens blancs illimités",
     "La plateforme jusqu'à votre examen</span><br><span style=\"font-size: 15px; color: #5B6475\">plus de 3&nbsp;500 questions, examens blancs illimités, 12&nbsp;mois maximum"),
    ("Vous gardez la plateforme pendant 3&nbsp;mois et vous rejoignez une séance de groupe de rattrapage par mois jusqu'à votre examen.",
     "Vous gardez la plateforme jusqu'à votre examen, dans la limite de 12&nbsp;mois, et vous rejoignez une séance de groupe de rattrapage par mois."),
])
edit(SITE + "Essentiel.dc.html", [(f"3{NB}mois inclus", f"Jusqu'à 12{NB}mois")])
edit("/home/claude/coach/Essentiel.maquette.dc.html", [("3&nbsp;mois inclus", "Jusqu'à 12&nbsp;mois")])

L = "/home/claude/dm-site/legal.py"
edit(L, [
    ("plateforme d'entraînement pendant 3 mois.\",", "plateforme d'entraînement jusqu'à l'examen, dans la limite de 12 mois.\","),
    ("\"<strong>Fast PMP Intégral</strong> : parcours de 8 semaines incluant la formation de 35 heures, l'adhésion au PMI et les frais d'examen.\",",
     "\"<strong>Fast PMP Clé en main</strong> : formation de 35 heures sur 5 jours, suivie de 4 semaines de coaching en groupe de 6 participants maximum (8 séances en direct, 3 entretiens individuels, 3 examens blancs complets), dossier PMI rédigé avec le participant, adhésion au PMI et frais d'examen inclus, plateforme d'entraînement jusqu'à l'examen dans la limite de 12 mois, et une séance mensuelle en direct pendant 1 an après la certification.\","),
    ("f\"<strong>Fast PMP Intégral</strong> : 4{NB}999{NB}€ TTC, selon les modalités convenues à l'inscription.\",",
     "f\"<strong>Fast PMP Clé en main</strong> : 2{NB}990{NB}€ TTC, adhésion au PMI et frais d'examen inclus, selon les modalités convenues à l'inscription.\","),
    ("p(\"<strong>Fast PMP Intégral.</strong> Si vous échouez à l'examen PMP® alors que vous avez respecté les quatre règles ci-dessous, DM Consulting vous rembourse le prix de la formule, prend en charge les frais de votre nouveau passage et continue de vous accompagner jusqu'à la certification :\"),\n"
     "    ul([\n        f\"avoir suivi au moins 80{NB}% des séances, en direct ou en replay ;\",\n        f\"avoir fait vos 20{NB}minutes d'entraînement au moins 5 jours sur 7 ;\",\n"
     "        \"avoir passé les 4 examens blancs ;\",\n        f\"avoir passé l'examen dans les 14 jours suivant l'obtention de 80{NB}% à l'examen blanc.\",\n    ]),",
     "p(f\"<strong>Fast PMP Clé en main.</strong> Si vous échouez à votre première tentative à l'examen PMP®, passée dans les 3{NB}mois suivant la fin du coaching, DM Consulting vous rembourse les 2{NB}990{NB}€, déduction faite des frais d'examen et d'adhésion au PMI réglés pour vous, à trois conditions : avoir suivi au moins 6 séances de groupe sur 8, avoir fait les 3 examens blancs complets et nous envoyer votre résultat PMI.\"),"),
])
