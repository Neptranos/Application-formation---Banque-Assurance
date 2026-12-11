"""Grille officielle de l'examen AMF : annexe 1 de l'instruction AMF DOC-2010-09
(version modifiée le 14 septembre 2026).

Pour chaque paragraphe : nombre de questions à l'examen, catégorie (A ou C),
thème et intitulé résumé. Les totaux doivent donner 120 questions, dont 33 A
et 87 C, 56 sur les thèmes 1 à 6 et 64 sur les thèmes 7 à 12.
"""

PROGRAMME = {
    # Thème 1 — Cadre institutionnel et réglementaire français, européen et international
    "1.1": (2, "C", 1, "Cadre de tutelle français : législateur, ministère, DG Trésor ; AMF, ACPR et pôle commun ; RGAMF ; HCSF ; associations professionnelles ; CCLRF, CCSF"),
    "1.2.1": (2, "C", 1, "Processus législatif européen et trilogue ; ESMA, EBA, EIOPA ; niveaux réglementaires ; marché unique ; union bancaire (MSU, MRU, garantie des dépôts) ; passeport et équivalence"),
    "1.2.2": (1, "C", 1, "Cadre de tutelle international : FSB, Comité de Bâle, OICV, coopération internationale"),
    "1.3": (3, "C", 1, "Acteurs de l'intermédiation et de la distribution (PSI, EI, EC, SGP…) ; cumul des statuts ORIAS (CIF, IOBSP, intermédiaires en assurance) et agents immobiliers ; activités du CIF"),
    "1.5.1": (2, "C", 1, "Politique économique et monétaire, rôle de la BCE ; politique budgétaire ; indicateurs économiques ; rôle et fluctuations des marchés ; micro- et macroprudentiel"),
    "1.5.2": (2, "C", 1, "Marchés internationaux de capitaux et leurs risques ; indicateurs économiques et monétaires ; marchés émergents"),
    "1.8": (2, "C", 1, "Cadre juridique des services d'investissement ; agrément des PSI et des succursales ; agrément des produits ; fonctions réglementées ; responsabilité civile et assurances ; typologie des sanctions"),
    # Thème 2 — Déontologie, conformité et organisation déontologique des établissements
    "2.1": (2, "A", 2, "Fondements des règles de bonne conduite ; fonction de conformité (RCSI, RCCI) ; résilience opérationnelle numérique (DORA)"),
    "2.2": (2, "A", 2, "Gouvernance, rémunération et bonne conduite des émetteurs ; transactions personnelles ; listes ; barrières à l'information ; conflits d'intérêts ; enregistrements ; lanceurs d'alerte"),
    "2.3": (2, "A", 2, "Traitement des réclamations ; médiation de la consommation ; médiation bancaire et assurantielle ; médiateur de l'AMF"),
    # Thème 3 — Sécurité financière
    "3": (3, "A", 3, "Blanchiment, financement du terrorisme, vigilance, déclarations ; corruption (Sapin 2, AFA) ; échanges automatiques d'informations, embargos, FATCA"),
    # Thème 4 — Abus de marché
    "4": (2, "A", 4, "Règlement abus de marché : information privilégiée, initiés, manipulations, fausse information, front running, late trading, market timing, déclarations, sanctions"),
    # Thème 5 — Commercialisation
    "5.1": (4, "A", 5, "Gouvernance des produits ; démarchage ; vente à distance ; conseil ; publicité ; pouvoirs d'intervention sur les produits"),
    "5.2": (2, "C", 5, "Prospectus et documents d'informations clés ; frais et obligations de communication"),
    # Thème 6 — Relations avec les clients
    "6.1.1": (5, "A", 6, "Connaissance, évaluation et catégorisation du client (non professionnel, professionnel, contrepartie éligible)"),
    "6.1.2": (2, "C", 6, "Confidentialité, protection des données personnelles (RGPD, CNIL), secret professionnel, enregistrement et conservation des données"),
    "6.2": (5, "A", 6, "Information des clients : nature du conseil, services, instruments, produits complexes, risques, coûts, conflits d'intérêts, politique d'exécution ; suivi ; avis d'opéré"),
    "6.3": (3, "A", 6, "Agir au mieux des intérêts du client ; adéquation et caractère approprié ; offres groupées ; évaluation périodique ; déclaration d'adéquation ; rémunérations et avantages ; compétences des vendeurs"),
    "6.4": (3, "A", 6, "Meilleure exécution, meilleure sélection, instructions spécifiques, consentement à l'exécution hors plateforme"),
    "6.5": (2, "C", 6, "Charges et commissions (frais de bourse, droits de garde, souscription, rachat, gestion, surperformance) ; rétractation et annulation"),
    "6.6": (1, "C", 6, "Contrat de services et capacité ; procuration ; comptes joints et indivis ; démembrement"),
    "6.7": (1, "C", 6, "Insolvabilité du client particulier ; cessation des paiements de la personne morale"),
    "6.8": (2, "C", 6, "Protection des clients : droit de la consommation, concurrence, données ; protection des avoirs et systèmes d'indemnisation"),
    "6.9": (1, "C", 6, "Produits spéculatifs à haut risque : publicité (Sapin 2), mesures d'intervention sur les CFD et options binaires"),
    # Thème 7 — Instruments financiers, crypto-actifs, autres placements et leurs risques
    "7.1": (3, "C", 7, "Instruments financiers et couple rendement/risque ; risques de défaut, de marché, de liquidité, opérationnel ; biens divers et placements atypiques"),
    "7.2": (3, "C", 7, "Actions : types, valorisation, PER, rendement, volatilité"),
    "7.3": (3, "C", 7, "Obligations : types, valorisation, taux de rendement, sensibilité"),
    "7.4": (2, "C", 7, "Titres de créances négociables et instruments du marché monétaire ; indices de référence (Euribor, €STR)"),
    "7.5": (2, "C", 7, "Titres de créance et produits structurés : fonctionnement, décrément, maturité"),
    "7.6": (2, "C", 7, "Autres placements : assurance-vie, compte à terme, produits de bilan, titres hybrides, parts sociales de banques coopératives, organismes de titrisation"),
    "7.7": (1, "C", 7, "Produits dérivés (options, futures, swaps) et sous-jacents ; options binaires et CFD"),
    "7.8": (2, "C", 7, "OPC : valorisation, souscription et rachat"),
    "7.9": (1, "C", 7, "Biens divers : régime des intermédiaires en biens divers et compétences de l'AMF"),
    "7.10": (2, "C", 7, "Crypto-actifs (EMT, ART, autres) ; MiCA et PSCA ; marché primaire (ICO) et secondaire ; commercialisation"),
    # Thème 8 — Gestion collective / gestion pour compte de tiers
    "8.1": (1, "C", 8, "Acteurs de la gestion d'actifs (SGP, distributeur, dépositaire, prime broker, valorisateur, expert externe, CAC) ; obligations vis-à-vis du régulateur"),
    "8.2.1": (1, "C", 8, "Fondamentaux de la gestion d'actifs : mandat, OPCVM, FIA, répartition des risques, souscriptions et rachats"),
    "8.2.2": (2, "C", 8, "Mesures de performance et de risque : ratio de Sharpe, performance absolue et relative, benchmark, horizon, volatilité"),
    "8.4": (2, "C", 8, "Cadre réglementaire de la gestion sous mandat ; directives OPCVM et AIFM ; règlement MMF"),
    "8.5": (3, "C", 8, "Typologie des OPC : OPCVM, FIA grand public et professionnels, épargne salariale, ELTIF, fonds monétaires, titrisation, GFI, ETF"),
    "8.6": (1, "C", 8, "Types de gestion : active, passive, thématique, alternative"),
    "8.7": (15, "C", 8, "Finance durable : ISR, ESG, Taxonomie, SFDR, finance verte (EuGB, fonds bas carbone, Greenfin, risque climatique), finance solidaire (ESUS, Finansol), approches ISR, label ISR, RSE, notation extra-financière, CSRD, CS3D"),
    # Thème 9 — Fonctionnement et organisation des marchés
    "9.1": (2, "C", 9, "Lieux et modes d'exécution ; entreprises de marché ; MR, SMN, SON, gré à gré, internalisation ; comptant et terme (SRD) ; matières premières et limites de position"),
    "9.2": (2, "A", 9, "Typologie des ordres et traitement ; séance de bourse à Paris (ouverture, clôture, continu, fixing)"),
    "9.3": (1, "C", 9, "Transparence pré- et post-négociation ; LEI"),
    "9.4": (1, "C", 9, "Participants (teneurs de marché, apporteurs de liquidité, animateurs) ; libre accès aux infrastructures ; déclaration des transactions ; trading algorithmique"),
    "9.5": (1, "C", 9, "Sources de données de marché ; publication des transactions ; prestataires de services de communication de données"),
    # Thème 10 — Post-marché et infrastructures de marché
    "10.1": (2, "C", 10, "Acteurs du post-marché (dépositaires centraux et internationaux, sous-dépositaires, chambres, TCC, agents de transfert) ; tenue de registre ; passif des fonds ; épargne salariale"),
    "10.2": (1, "C", 10, "Organisation du post-marché ; règlement-livraison ; compensation ; EMIR, discipline de règlement"),
    # Thème 11 — Émissions et opérations sur titres
    "11.1": (1, "C", 11, "Marché primaire ; sondages de marché ; syndication et adjudication ; obligations de l'émetteur ; financement participatif"),
    "11.2": (1, "C", 11, "Introductions en bourse, offres au public, placements privés ; offres publiques ; variations de capital ; fusions ; dividendes"),
    # Thème 12 — Bases comptables et financières
    "12.1": (2, "C", 12, "Bilan et compte de résultat ; cash-flow ; ratios d'analyse financière ; analyse de la performance"),
    "12.2": (1, "C", 12, "Information financière des sociétés cotées ; franchissements de seuils"),
    "12.3": (2, "C", 12, "Fiscalité des particuliers (impôt sur le revenu, IFI, prélèvements sociaux) ; taxe sur les transactions financières"),
    "12.4": (1, "C", 12, "Fiscalité des sociétés et des produits proposés aux entreprises"),
}


def verifier():
    total = sum(v[0] for v in PROGRAMME.values())
    a = sum(v[0] for v in PROGRAMME.values() if v[1] == "A")
    p1 = sum(v[0] for v in PROGRAMME.values() if v[2] <= 6)
    assert (total, a, p1) == (120, 33, 56), (total, a, p1)


verifier()
