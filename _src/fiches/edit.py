import re,pathlib
NB=" "
SP=r"(?:[   ]|&nbsp;)"
OPEN=re.compile(r"<(strong|span|br)>")
def rx(lit):
    out=re.sub(r"\\? ",lambda m:SP,re.escape(lit).replace("\\ "," "))
    return re.sub(r"<(strong|span|br)>",lambda m:"(<"+m.group(1)+r"\b[^>]*>)",out)
def sub(p,a,b,n=1,tag=""):
    def rep(m):
        caps=list(m.groups()); kinds=OPEN.findall(a); used=[False]*len(caps)
        def one(t):
            for i,k in enumerate(kinds):
                if k==t.group(1) and not used[i]:
                    used[i]=True; return caps[i]
            return t.group(0)
        return OPEN.sub(one,b)
    q,c=re.subn(rx(a),rep,p)
    assert c==n,(tag,a,c)
    return q
E={}
E["V2-Recto"]=[
("Ton PMP® en 4 semaines.","Votre PMP® en 4 semaines."),
("TON PARCOURS EN 4 SEMAINES","VOTRE PARCOURS EN 4 SEMAINES"),
("Dossier PMI réalisé<br>pour toi","Dossier PMI rédigé<br>pour vous"),
("Prêt dès 75 %","Prêt dès 80 %"),
("Tout ce que tu reçois","Tout ce que vous recevez"),
("<strong>Ton dossier PMI</strong> préparé par notre équipe","<strong>Votre dossier PMI</strong> rédigé pour vous"),
("disponibles pour les sessions de révision","accessibles 12 mois"),
("réponse sous 12 h maximum","réponse sous 24 h"),
("<strong>Accès plateforme</strong> : 10 000+ questions avec l’astuce de réponse","<strong>Plateforme 12 mois</strong> : plus de 10 000 questions"),
("2 rendez-vous de 1 h de suivi individuel","2 jalons d’1 h en tête-à-tête"),
("aide en cas d’audit PMI, masterclass, profil LinkedIn… détail au verso","aide en cas d’audit PMI, Programme PMP en entreprise, profil LinkedIn… détail au verso"),
("TON PRIX TOUT COMPRIS","VOTRE PRIX"),
("pour réserver ta place","d’acompte pour réserver votre place"),
("Puis <strong>1 000 €</strong>, paiement jusqu’à 10 fois","Paiement en plusieurs fois : parlons-en"),
("Ou payé par ton employeur","Finançable : employeur, OPCO, France Travail"),
("Tu respectes ces 4 règles et tu n’es pas certifié ? Nous te remboursons les 1 199 €, nous payons ton repassage et nous t’accompagnons jusqu’à la certification.","Vous respectez ces 4 règles et vous n’êtes pas certifié ? Nous vous remboursons les 1 199 €, nous payons votre repassage et nous vous accompagnons jusqu’à la certification."),
("Faire ses 20 min","Faire vos 20 min"),
("dès 75 % à l’examen blanc","dès 80 % à l’examen blanc"),
("<strong>Pas encore à 75 % en fin de session ?</strong> Session suivante offerte, puis remboursement si besoin.","<strong>7 jours pour changer d’avis</strong> après le démarrage : remboursement sans condition."),
("PMP®, ton formateur","PMP®, votre formateur"),
("Envie de réussir ton PMP® ? Réserve ton appel gratuit.","Envie de réussir votre PMP® ? Réservez un appel gratuit."),
("pour vérifier ton éligibilité et ton agenda.","pour vérifier votre éligibilité et votre agenda."),
("Scanne le code ou va sur","Scannez le code ou rendez-vous sur"),
("¹ Participants 2024-2026.","¹ Participants Fast PMP 2024-2026."),
]
E["V2-Verso"]=[
("tu seras capable de","vous serez capable de"),
("faire valider ton dossier","faire valider votre dossier"),
("atteindre 75 % aux examens blancs","atteindre 80 % aux examens blancs"),
("12 masterclass de mise en pratique du PMP en entreprise","Programme PMP en entreprise (18 PDU)"),
("replays disponibles","replays 12 mois"),
("(10 000+ questions)","(plus de 10 000 questions)"),
("1 199 € TTC tout compris.","1 199 € TTC."),
("Option : adhésion + examen PMI : env. 500 €","Option non incluse : adhésion + examen PMI, env. 500 €"),
("199 € la réservation, paiement jusqu’à 10 fois.","199 € d’acompte. Paiement en plusieurs fois possible : parlons-en."),
("Finançable par ton employeur.","Employeur, OPCO ou France Travail (AIF). Non éligible au CPF."),
]
E["Integral-Recto"]=[
("Adhésion et dossier PMI<br>montés avec vous","Adhésion faite avec vous<br>Dossier rédigé pour vous"),
("Prêt dès 75 %","Prêt dès 80 %"),
("<strong>8 séances en direct</strong>, avec replays","<strong>8 séances en direct</strong>, replays 12 mois"),
("2 × 1 h, réponse sous 12 h","2 jalons d’1 h, réponse sous 24 h"),
("<strong>Votre dossier PMI</strong> : préparé avec vous","<strong>Votre dossier PMI</strong> : rédigé pour vous"),
("<strong>Accès plateforme</strong> : 10 000+ questions","<strong>Plateforme 12 mois</strong> : plus de 10 000 questions"),
("pack jour J, masterclass, profil LinkedIn réécrit… détail au verso","pack jour J, Programme PMP en entreprise, profil LinkedIn… détail au verso"),
("4 999 €<span","4 999 €<span"),
("Pris en charge par votre entreprise","Employeur, OPCO, France Travail ou vous-même"),
("<strong>Soit 5 998,80 € TTC</strong> par participant","<strong>Soit 4 165,83 € HT</strong> par participant"),
("<span>Février 2027</span>","<span>15 février 2027</span>"),
("Clôture des inscriptions","Fin de session"),
("[À CONFIRMER]","9 avril 2027"),
("Nous vous remboursons les 4 999 € HT,","Nous vous remboursons les 4 999 €,"),
("dès 75 % à l’examen blanc","dès 80 % à l’examen blanc"),
("<strong>Pas encore à 75 % en fin de session ?</strong> Session suivante offerte, puis remboursement si besoin.","<strong>7 jours pour changer d’avis</strong> après le démarrage : remboursement sans condition."),
("PMP®, ton formateur","PMP®, votre formateur"),
]
E["Integral-Verso"]=[
("atteindre 75 % aux examens blancs","atteindre 80 % aux examens blancs"),
("12 masterclass de mise en pratique du PMP en entreprise","Programme PMP en entreprise (18 PDU)"),
("séances le soir, replays,","séances le soir, replays 12 mois,"),
("révisions, 10 000+ questions,","révisions, plus de 10 000 questions,"),
("Inscription jusqu’à [date à confirmer] pour la session de février 2027","Session du 15 février au 9 avril 2027, 6 places"),
("4 999 € HT (5 998,80 € TTC), adhésion PMI et examen inclus","4 999 € TTC (4 165,83 € HT), adhésion PMI et examen inclus"),
("Prise en charge par votre entreprise ou son OPCO (organisme certifié Qualiopi)","Employeur, OPCO, France Travail (AIF) ou vous-même. Paiement en plusieurs fois possible : parlons-en. Non éligible au CPF."),
]
def nbsp(t):
    t=re.sub(r"(?<=\d) (?=(?:€|%|h\b|min\b|mois|semaines|jours|PDU|places|fois|ans|règles))",NB,t)
    t=re.sub(r"(?<=\d) (?=\d{3}\b)",NB,t)
    t=re.sub(r" (?=[?!:;»])",NB,t); t=t.replace("« ","«"+NB)
    return t
for n,eds in E.items():
    p=pathlib.Path(f"src/{n}.dc.html").read_text()
    for a,b in eds: p=sub(p,a,nbsp(b),tag=n)
    if n=="Integral-Recto":
        p,c=re.subn(r"(4"+SP+"999"+SP+"€<span[^>]*>)"+SP+"?HT",lambda m:m.group(1)+NB+"TTC",p); assert c==1,c
    for bad in ["75"+NB+"%","75 %"," HT<","10 fois","12 h","masterclass","À CONFIRMER","tout compris."," ton "," ta "," tu "]:
        body=re.sub(r"<[^>]+>|«[^»]*»","",p[p.find("</helmet>"):p.find("</x-dc>")])
        if bad in body: print("RESTE",n,repr(bad))
    p = re.sub(r"(plus de |Plus de )10(?:[ \u00a0\u202f]|&nbsp;)000", lambda m: m.group(1) + "3\u00a0500", p)
    pathlib.Path(f"new/{n}.dc.html").write_text(p)
print("ok")
