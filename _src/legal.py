"""Contenu des pages légales (projets à faire valider)."""
NB = " "
T = lambda s: f'<span class="todo">{s}</span>'

H2 = 'style="font-family: Newsreader, serif; font-size: 28px; line-height: 1.2; color: #0E1A2F; margin: 48px 0 0;"'
P = 'style="margin: 14px 0 0; font-size: 16px; line-height: 1.75; color: #3D4659;"'
LI = 'style="margin: 8px 0 0;"'


def h2(t):
    return f"<h2 {H2}>{t}</h2>"


def p(t):
    return f"<p {P}>{t}</p>"


def ul(items):
    return f'<ul style="margin: 14px 0 0; padding-left: 22px; font-size: 16px; line-height: 1.7; color: #3D4659;">' + "".join(f"<li {LI}>{i}</li>" for i in items) + "</ul>"


MENTIONS = "".join([
    h2("Éditeur du site"),
    p(f"DM Consulting, société par actions simplifiée à associé unique (SASU), au capital de 1{NB}000{NB}€.<br>"
      f"Siège social : 26 avenue de Paris, 94380 Bonneuil-sur-Marne, France.<br>"
      f"SIREN : 977{NB}651{NB}793 · RCS Créteil.<br>"
      f"TVA intracommunautaire : FR50{NB}977651793.<br>"
      f"Téléphone : 06{NB}61{NB}85{NB}58{NB}28 · E-mail : <a href=\"mailto:martial@dm-consulting.io\">martial@dm-consulting.io</a>"),
    h2("Directeur de la publication"),
    p("Martial K. Djomatin, président de DM Consulting."),
    h2("Organisme de formation"),
    p(f"Déclaration d'activité enregistrée sous le numéro 11941242194 auprès du préfet de région Île-de-France. Cet enregistrement ne vaut pas agrément de l'État."),
    p("Certification qualité Qualiopi délivrée au titre de la catégorie d'action suivante : actions de formation. Certificat n° 1000211-1, délivré par Certifopac."),
    h2("Hébergement"),
    p("Le site est hébergé par Vercel Inc., 440 N Barranca Avenue #4133, Covina, CA 91723, États-Unis · <a href=\"https://vercel.com\">vercel.com</a>."),
    h2("Propriété intellectuelle"),
    p("Les textes, illustrations, supports et éléments graphiques de ce site appartiennent à DM Consulting, sauf mention contraire. Toute reproduction sans accord écrit préalable est interdite."),
    p("PMP®, PMBOK® et PMI® sont des marques déposées du Project Management Institute, Inc. DM Consulting est Authorized Training Partner du PMI®."),
    h2("Données personnelles"),
    p("Le traitement de vos données est décrit dans notre <a href=\"/confidentialite\">politique de confidentialité</a>."),
    h2("Contact"),
    p("Pour toute question sur le site ou son contenu : <a href=\"mailto:martial@dm-consulting.io\">martial@dm-consulting.io</a>."),
])

CGV = "".join([
    h2("1. Objet"),
    p("Les présentes conditions générales de vente s'appliquent à toutes les formations et à tous les accès vendus par DM Consulting sur le site dm-consulting.io, à des particuliers comme à des professionnels. Passer commande vaut acceptation de ces conditions."),
    h2("2. Nos formules"),
    ul([
        "<strong>Fast PMP Essentiel</strong> : abonnement à la plateforme d'entraînement par périodes de 3 mois, avec 2 séances collectives en direct par mois, précédé d'un essai gratuit de 7 jours.",
        "<strong>Fast PMP Coaching</strong> : préparation de 4 semaines à l'examen, en groupe de 6 participants maximum, pour les personnes qui ont déjà suivi leurs 35 heures de formation : 8 séances en direct, 3 entretiens individuels, dossier PMI rédigé avec le participant, plateforme d'entraînement jusqu'à l'examen, dans la limite de 12 mois.",
        "<strong>Fast PMP Clé en main</strong> : formation de 35 heures sur 5 jours, suivie de 4 semaines de coaching en groupe de 6 participants maximum (8 séances en direct, 3 entretiens individuels, 3 examens blancs complets), dossier PMI rédigé avec le participant, adhésion au PMI et frais d'examen inclus, plateforme d'entraînement jusqu'à l'examen dans la limite de 12 mois, et une séance mensuelle en direct pendant 1 an après la certification.",
        "<strong>Formations pour les entreprises</strong> : sur devis.",
    ]),
    p("Le contenu, la durée, les dates et le prix de chaque formule sont ceux affichés sur sa page au jour de la commande."),
    h2("3. Inscription"),
    p("L'inscription se fait en ligne, par paiement sur la page sécurisée de notre prestataire Stripe, ou après un échange avec DM Consulting. Vous recevez une confirmation par e-mail."),
    p("Pour un particulier qui finance lui-même sa formation, un contrat de formation professionnelle est établi avant le démarrage. Pour une entreprise ou un financeur, une convention de formation est signée."),
    p("L'inscription à Fast PMP Coaching et à Fast PMP Clé en main suppose de remplir les conditions d'éligibilité fixées par le PMI. DM Consulting les vérifie avec vous. Si vous n'êtes pas éligible, les sommes versées vous sont remboursées."),
    h2("4. Prix et paiement"),
    p(f"Les prix sont indiqués en euros, toutes taxes comprises, TVA à 20{NB}% incluse. Pour les entreprises, le montant hors taxes figure sur le devis."),
    ul([
        f"<strong>Fast PMP Essentiel</strong> : 69{NB}€ TTC par période de 3{NB}mois, prélevés par carte à la fin de l'essai gratuit, puis au début de chaque nouvelle période (voir l'article 8).",
        f"<strong>Fast PMP Coaching</strong> : 699{NB}€ TTC, payables en une fois, en ligne, à la réservation de la session. Les inscriptions ferment 14{NB}jours avant le démarrage.",
        f"<strong>Fast PMP Clé en main</strong> : 2{NB}990{NB}€ TTC, adhésion au PMI et frais d'examen inclus, payables en une fois, en ligne, à la réservation de la session, ou selon les modalités convenues avec votre employeur ou votre financeur. Les inscriptions ferment 14{NB}jours avant le démarrage.",
    ]),
    p("Un paiement en plusieurs fois peut être accordé au cas par cas ; ses modalités vous sont alors communiquées par écrit avant tout engagement."),
    p("Fast PMP Coaching ne comprend ni la formation de 35 heures, ni l'adhésion au PMI, ni les frais d'examen, qui restent à votre charge."),
    h2("5. Droit de rétractation"),
    p("Si vous êtes un particulier et que vous commandez à distance, vous disposez de 14 jours à compter de votre commande pour vous rétracter, sans avoir à donner de motif. Il suffit de nous écrire à <a href=\"mailto:martial@dm-consulting.io\">martial@dm-consulting.io</a>. Nous vous remboursons dans les 14 jours suivant votre demande, par le moyen de paiement utilisé."),
    p("Si vous avez demandé que la prestation commence avant la fin de ce délai, le montant correspondant à ce qui a déjà été fourni reste dû."),
    h2("6. Annulation et report"),
    p("Passé le délai de rétractation, toute demande d'annulation ou de report se fait par écrit. DM Consulting propose en priorité un report sur une promo ultérieure."),
    p("Si DM Consulting doit annuler ou reporter une promo, vous avez le choix entre le report sur la promo suivante et le remboursement intégral des sommes versées."),
    h2("7. Garantie « Certifié ou remboursé »"),
    p("Cette garantie s'applique à Fast PMP Coaching et à Fast PMP Clé en main, selon des conditions propres à chaque formule. Elle ne s'applique pas à Fast PMP Essentiel."),
    p(f"<strong>Fast PMP Coaching.</strong> Si vous échouez à votre première tentative à l'examen PMP®, passée dans les 3{NB}mois suivant la fin du coaching, DM Consulting vous rembourse les 699{NB}€ en totalité, à trois conditions : avoir suivi au moins 6 séances de groupe sur 8, avoir fait 3 examens blancs complets et nous envoyer votre résultat PMI."),
    p(f"<strong>Fast PMP Clé en main.</strong> Si vous échouez à votre première tentative à l'examen PMP®, passée dans les 3{NB}mois suivant la fin du coaching, DM Consulting vous rembourse les 2{NB}990{NB}€, déduction faite des frais d'examen et d'adhésion au PMI réglés pour vous, à trois conditions : avoir suivi au moins 6 séances de groupe sur 8, avoir fait les 3 examens blancs complets et nous envoyer votre résultat PMI."),
    p(f"La demande se fait par écrit, accompagnée du rapport de résultat remis par le PMI. Elle doit nous parvenir dans les 30{NB}jours qui suivent la réception du résultat de l'examen. Nous y répondons sous 15{NB}jours ; le remboursement intervient dans les 30{NB}jours qui suivent son acceptation."),
    p("Par ailleurs, pendant les 7 jours qui suivent le démarrage de votre promo, vous pouvez renoncer à la formation et être remboursé, sans condition."),
    h2("8. Fast PMP Essentiel : essai, renouvellement et résiliation"),
    p(f"<strong>Essai gratuit.</strong> L'abonnement commence par un essai gratuit de 7{NB}jours, avec un accès complet à la plateforme. Votre carte bancaire est enregistrée par notre prestataire Stripe à l'inscription, mais rien n'est prélevé pendant l'essai. Nous vous envoyons un rappel par e-mail 2{NB}jours avant sa fin. Si vous annulez avant la fin de l'essai, aucun montant n'est prélevé."),
    p(f"<strong>Premier paiement et renouvellement.</strong> Sans annulation de votre part, 69{NB}€ TTC sont prélevés à la fin de l'essai pour une première période de 3{NB}mois. L'abonnement se renouvelle ensuite automatiquement, par périodes de 3{NB}mois, au même prix. Au moins un mois avant chaque renouvellement, nous vous écrivons pour vous rappeler sa date et votre possibilité de ne pas renouveler."),
    p("<strong>Résiliation.</strong> Vous résiliez à tout moment depuis votre compte, ou en nous écrivant à <a href=\"mailto:martial@dm-consulting.io\">martial@dm-consulting.io</a>. La résiliation prend effet à la fin de la période déjà payée : votre accès reste ouvert jusqu'à cette date, et aucun autre prélèvement n'a lieu."),
    p(f"<strong>Remboursement.</strong> Après chaque prélèvement, vous pouvez demander le remboursement de la période concernée pendant 14{NB}jours, sur simple demande écrite. Ce remboursement met fin à l'abonnement."),
    p(f"<strong>Passage à Fast PMP Coaching.</strong> Si vous vous inscrivez à Fast PMP Coaching dans les 30{NB}jours suivant le premier prélèvement de votre abonnement Essentiel, les 69{NB}€ déjà réglés sont déduits du prix de Fast PMP Coaching."),
    h2("9. Accès à la plateforme"),
    p("L'accès à la plateforme et aux replays est personnel et ne peut être ni cédé ni partagé. Sa durée est celle indiquée sur la page de votre formule. DM Consulting peut suspendre un accès en cas d'utilisation contraire aux présentes conditions."),
    h2("10. Examen et rôle du PMI"),
    p("La certification PMP® est délivrée par le Project Management Institute, organisme indépendant de DM Consulting. Le PMI décide seul de l'éligibilité des candidats, des audits de dossier et des résultats d'examen."),
    h2("11. Propriété intellectuelle"),
    p("Les supports, questions, examens blancs, vidéos et replays restent la propriété de DM Consulting. Ils sont réservés à votre usage personnel pour votre préparation. Toute copie, diffusion ou revente est interdite."),
    h2("12. Accessibilité"),
    p("Nos parcours peuvent être adaptés aux personnes en situation de handicap. Contactez notre référent handicap, Martial K. Djomatin, avant votre inscription."),
    h2("13. Réclamations"),
    p(f"Toute réclamation peut être adressée à <a href=\"mailto:martial@dm-consulting.io\">martial@dm-consulting.io</a>. Nous en accusons réception et y répondons sous 15{NB}jours."),
    h2("14. Médiation de la consommation"),
    p(f"Si vous êtes un particulier et qu'une réclamation écrite n'a pas abouti, vous pouvez saisir gratuitement le médiateur de la consommation dont relève DM Consulting : {T('nom et coordonnées du médiateur à compléter')}."),
    h2("15. Données personnelles"),
    p("Les données collectées lors de votre inscription sont traitées conformément à notre <a href=\"/confidentialite\">politique de confidentialité</a>."),
    h2("16. Droit applicable"),
    p("Les présentes conditions sont soumises au droit français. En cas de litige, une solution amiable est recherchée en priorité. À défaut, les tribunaux français sont compétents."),
])

CONF = "".join([
    h2("Qui traite vos données"),
    p("Le responsable du traitement est DM Consulting, 26 avenue de Paris, 94380 Bonneuil-sur-Marne. Contact : <a href=\"mailto:martial@dm-consulting.io\">martial@dm-consulting.io</a>."),
    h2("Quelles données, et pourquoi"),
    ul([
        "<strong>Prise de rendez-vous</strong> : nom, e-mail, téléphone et réponses que vous donnez en réservant un appel. Ces données servent à préparer et tenir l'échange.",
        "<strong>Inscription et paiement</strong> : nom, e-mail et informations de paiement. Le paiement est traité par Stripe : DM Consulting n'a jamais accès à votre numéro de carte.",
        "<strong>Formation</strong> : votre compte sur la plateforme, vos réponses aux questions, vos résultats aux examens blancs et votre assiduité. Ces données servent à suivre votre progression, à adapter les séances et à appliquer la garantie.",
        "<strong>Diagnostic gratuit</strong> : votre e-mail et vos réponses, pour vous envoyer votre résultat.",
        "<strong>Obligations légales</strong> : factures, contrats, attestations et preuves exigées d'un organisme de formation.",
    ]),
    h2("Sur quelle base"),
    p("Ces traitements reposent sur l'exécution du contrat ou des démarches que vous engagez avant de vous inscrire, sur nos obligations légales, et sur notre intérêt légitime à répondre à vos demandes."),
    h2("Qui y a accès"),
    p("Vos données sont accessibles à DM Consulting et à ses prestataires, pour les seuls besoins décrits ci-dessus :"),
    ul([
        "Vercel, pour l'hébergement du site ;",
        "Supabase, pour la plateforme d'entraînement, dont les données sont hébergées dans l'Union européenne ;",
        "Stripe, pour le paiement ;",
        "Calendly, pour la prise de rendez-vous ;",
        "Billetweb, pour l'inscription aux Apéros PMP.",
    ]),
    p("Certains de ces prestataires sont établis hors de l'Union européenne. Les transferts sont alors encadrés par les garanties prévues par la réglementation. Vos données ne sont jamais vendues."),
    p("Si votre formation est financée par votre employeur ou un organisme financeur, les informations d'assiduité et de résultat qu'ils sont en droit d'exiger leur sont transmises."),
    h2("Combien de temps"),
    ul([
        f"Données de prospects : 3{NB}ans après le dernier contact.",
        f"Données de formation : pendant la durée de votre accès, puis 3{NB}ans après la fin de la formation. Les factures sont conservées 10{NB}ans, conformément à nos obligations comptables.",
        "Factures et pièces comptables : 10 ans.",
    ]),
    h2("Cookies"),
    p("Ce site ne dépose aucun cookie publicitaire ni outil de mesure d'audience. Les pages de Stripe, Calendly et Billetweb, vers lesquelles certains boutons vous dirigent, appliquent leurs propres règles."),
    h2("Vos droits"),
    p("Vous pouvez demander l'accès à vos données, leur rectification, leur effacement, leur portabilité, ou vous opposer à leur traitement, en écrivant à <a href=\"mailto:martial@dm-consulting.io\">martial@dm-consulting.io</a>. Nous répondons dans un délai d'un mois."),
    p("Vous pouvez aussi adresser une réclamation à la CNIL : <a href=\"https://www.cnil.fr\">cnil.fr</a>."),
])

PAGES = {
    "mentions-legales": ("Mentions légales", "Mentions légales du site dm-consulting.io, édité par DM Consulting.", MENTIONS),
    "cgv": ("Conditions générales de vente", "Conditions générales de vente des formations Fast PMP de DM Consulting.", CGV),
    "confidentialite": ("Politique de confidentialité", "Comment DM Consulting collecte et protège vos données personnelles.", CONF),
}
