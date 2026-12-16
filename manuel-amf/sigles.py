"""Dictionnaire des sigles du manuel : forme développée et explication courte.

SIGLES[sigle] = (forme développée, ce que c'est)
ou, pour un sigle ambigu, une liste [(motif de contexte ou None, développé, explication), ...] :
le premier motif (expression régulière) trouvé dans le texte voisin l'emporte, None sert par défaut.

Utilisé par :
  - tools/maj_glossaire.py (annexe 3 du manuel : glossaire des sigles) ;
  - appli-amf/tools/extraire.py (développement des sigles dans l'application).
"""

SIGLES = {
    # ------------------------------------------------------------- autorités et institutions
    "ACPR": ("Autorité de contrôle prudentiel et de résolution",
             "Autorité française adossée à la Banque de France : elle agrée et contrôle les banques et les assurances, et organise la résolution des banques en difficulté."),
    "AMF": ("Autorité des marchés financiers",
            "Autorité publique indépendante française qui régule les marchés financiers, protège l'épargne investie et contrôle les sociétés de gestion, les CIF et les règles de bonne conduite."),
    "BCE": ("Banque centrale européenne",
            "Banque centrale de la zone euro, à Francfort : elle conduit la politique monétaire et supervise directement les grandes banques de la zone euro."),
    "ESMA": ("European Securities and Markets Authority — Autorité européenne des marchés financiers",
             "Autorité européenne, à Paris, qui harmonise la régulation des marchés et coordonne les autorités nationales comme l'AMF."),
    "EBA": ("European Banking Authority — Autorité bancaire européenne",
            "Autorité européenne, à Paris, qui harmonise la réglementation et la supervision des banques."),
    "EIOPA": ("European Insurance and Occupational Pensions Authority — Autorité européenne des assurances et des pensions professionnelles",
              "Autorité européenne, à Francfort, chargée de l'assurance et des retraites professionnelles."),
    "AES": ("Autorités européennes de surveillance",
            "Nom commun des trois autorités européennes : ESMA (marchés), EBA (banques) et EIOPA (assurances)."),
    "CERS": ("Comité européen du risque systémique",
             "Organe européen (ESRB en anglais), présidé par la présidente de la BCE, qui surveille les risques pour la stabilité de l'ensemble du système financier."),
    "ESRB": ("European Systemic Risk Board — Comité européen du risque systémique",
             "Nom anglais du CERS : il surveille les risques qui menacent l'ensemble du système financier européen."),
    "SESF": ("Système européen de surveillance financière",
             "Ensemble formé par le CERS, les trois autorités européennes (ESMA, EBA, EIOPA) et les autorités nationales."),
    "MSU": ("Mécanisme de surveillance unique",
            "Premier pilier de l'union bancaire : la BCE supervise directement les grandes banques de la zone euro, avec les autorités nationales (ACPR en France)."),
    "MRU": ("Mécanisme de résolution unique",
            "Deuxième pilier de l'union bancaire : il organise la résolution (le traitement ordonné de la faillite) des banques de la zone euro."),
    "CRU": ("Conseil de résolution unique",
            "Autorité européenne, à Bruxelles, qui décide de la résolution des grandes banques de la zone euro dans le cadre du MRU."),
    "SGD": ("Système de garantie des dépôts",
            "Fonds qui indemnise les déposants en cas de faillite de leur banque (en France, le FGDR)."),
    "EDIS": ("European Deposit Insurance Scheme — système européen de garantie des dépôts",
             "Troisième pilier de l'union bancaire, proposé mais pas encore adopté : une garantie des dépôts commune à la zone euro."),
    "AMLA": ("Anti-Money Laundering Authority — Autorité européenne de lutte contre le blanchiment",
             "Nouvelle autorité européenne, à Francfort, créée en 2024 ; elle supervisera directement certains établissements à partir de 2028."),
    "HCSF": ("Haut Conseil de stabilité financière",
             "Autorité française présidée par le ministre de l'Économie, qui conduit la politique macroprudentielle (par exemple les normes d'octroi des crédits immobiliers)."),
    "AFA": ("Agence française anticorruption",
            "Service de l'État créé par la loi Sapin 2 : il contrôle les programmes anticorruption des grandes entreprises."),
    "AFT": ("Agence France Trésor",
            "Service du ministère de l'Économie qui gère la dette de l'État et émet les OAT et les BTF."),
    "GAFI": ("Groupe d'action financière",
             "Organisme intergouvernemental (FATF en anglais), siégeant à l'OCDE à Paris, qui fixe les normes mondiales de lutte contre le blanchiment et le financement du terrorisme."),
    "FATF": ("Financial Action Task Force — Groupe d'action financière",
             "Nom anglais du GAFI, qui fixe les normes mondiales de lutte contre le blanchiment."),
    "OICV": ("Organisation internationale des commissions de valeurs",
             "Association mondiale des régulateurs de marchés (IOSCO en anglais), dont l'AMF est membre ; elle fixe des principes de régulation des marchés de titres."),
    "IOSCO": ("International Organization of Securities Commissions — Organisation internationale des commissions de valeurs",
              "Nom anglais de l'OICV, l'association mondiale des régulateurs de marchés."),
    "CSF": ("Conseil de stabilité financière",
            "Organisme créé par le G20 en 2009 (FSB en anglais), installé à Bâle : il coordonne les régulateurs financiers du monde entier et suit les réformes d'après-crise."),
    "FSB": ("Financial Stability Board — Conseil de stabilité financière",
            "Nom anglais du CSF : il coordonne, pour le G20, les régulateurs financiers du monde entier."),
    "BRI": ("Banque des règlements internationaux",
            "« Banque des banques centrales », à Bâle (Suisse) ; elle héberge le Comité de Bâle, qui fixe les normes prudentielles des banques."),
    "AICA": ("Association internationale des contrôleurs d'assurance",
             "Association mondiale des superviseurs de l'assurance (IAIS en anglais), qui fixe les normes de supervision des assureurs."),
    "IAIS": ("International Association of Insurance Supervisors — Association internationale des contrôleurs d'assurance",
             "Nom anglais de l'AICA, qui fixe les normes mondiales de supervision des assureurs."),
    "IASB": ("International Accounting Standards Board — Bureau international des normes comptables",
             "Organisme privé, à Londres, qui rédige les normes comptables internationales IFRS."),
    "ISSB": ("International Sustainability Standards Board — Bureau international des normes de durabilité",
             "Organisme créé en 2021 à côté de l'IASB ; il rédige des normes internationales de reporting de durabilité."),
    "OCDE": ("Organisation de coopération et de développement économiques",
             "Organisation internationale, à Paris, qui élabore notamment les normes d'échange automatique d'informations fiscales."),
    "FMI": ("Fonds monétaire international",
            "Institution internationale, à Washington, qui veille à la stabilité monétaire mondiale et prête aux pays en difficulté."),
    "ONU": ("Organisation des Nations unies",
            "Organisation internationale ; son Conseil de sécurité adopte notamment des sanctions financières (gel des avoirs)."),
    "OIT": ("Organisation internationale du travail",
            "Agence de l'ONU qui adopte les conventions internationales sur le droit du travail (travail des enfants, travail forcé…)."),
    "CNIL": ("Commission nationale de l'informatique et des libertés",
             "Autorité française de protection des données personnelles ; elle contrôle le respect du RGPD."),
    "DGCCRF": ("Direction générale de la concurrence, de la consommation et de la répression des fraudes",
               "Administration française chargée de la protection des consommateurs."),
    "PNF": ("Parquet national financier",
            "Parquet spécialisé, créé en 2013, qui poursuit les infractions financières complexes (délits boursiers, corruption, grande fraude fiscale)."),
    "DG": ("Direction générale",
           "« DG Trésor » : direction générale du Trésor, au ministère de l'Économie ; elle prépare les textes financiers et gère le gel des avoirs."),
    "COB": ("Commission des opérations de bourse",
            "Ancien régulateur des marchés (1967-2003), fusionné dans l'AMF."),
    "CDGF": ("Conseil de discipline de la gestion financière",
             "Ancienne autorité disciplinaire de la gestion (1989-2003), fusionnée dans l'AMF."),
    "CCSF": ("Comité consultatif du secteur financier",
             "Instance française de concertation entre les établissements financiers et les représentants des clients."),
    "CCLRF": ("Comité consultatif de la législation et de la réglementation financières",
              "Instance française consultée sur les projets de textes relatifs au secteur financier."),
    "H2A": ("Haute Autorité de l'audit",
            "Autorité française qui contrôle les commissaires aux comptes (ancien H3C)."),
    "ANC": ("Autorité des normes comptables",
            "Autorité française qui fixe les règles comptables françaises (plan comptable général)."),
    "INSEE": ("Institut national de la statistique et des études économiques",
              "Organisme public qui publie les statistiques économiques françaises (inflation, croissance, emploi)."),
    "INPI": ("Institut national de la propriété industrielle",
             "Organisme public qui tient notamment le registre des bénéficiaires effectifs des sociétés."),
    "URSSAF": ("Union de recouvrement des cotisations de sécurité sociale et d'allocations familiales",
               "Organisme qui collecte les cotisations sociales."),
    "CDC": ("Caisse des dépôts et consignations",
            "Établissement public qui reçoit notamment les avoirs des comptes inactifs (loi Eckert)."),
    "EMMI": ("European Money Markets Institute — Institut européen des marchés monétaires",
             "Association, à Bruxelles, qui calcule et publie l'Euribor."),
    "OFAC": ("Office of Foreign Assets Control — Bureau de contrôle des avoirs étrangers",
             "Service du Trésor américain qui administre les sanctions financières des États-Unis."),
    "SIPC": ("Securities Investor Protection Corporation",
             "Système américain d'indemnisation des clients en cas de faillite d'un courtier."),
    "ORIAS": ("Organisme pour le registre unique des intermédiaires en assurance, banque et finance",
              "Association qui tient le registre où doivent s'immatriculer les CIF, courtiers en assurance, IOBSP, agents liés…"),
    "AMAFI": ("Association française des marchés financiers",
              "Association professionnelle des acteurs des marchés (banques d'investissement, courtiers)."),
    "AFG": ("Association française de la gestion financière",
            "Association professionnelle des sociétés de gestion ; elle a créé le label ISR, devenu public."),
    "FBF": ("Fédération bancaire française",
            "Association professionnelle des banques installées en France."),
    "ASF": ("Association française des sociétés financières",
            "Association professionnelle des établissements de crédit spécialisés (crédit à la consommation, crédit-bail, affacturage)."),
    "AFTI": ("Association française des professionnels des titres",
             "Association professionnelle des métiers du post-marché (conservation, dépositaires)."),
    "AFEP-MEDEF": ("Association française des entreprises privées — Mouvement des entreprises de France",
                   "Organisations patronales auteures du code de gouvernement d'entreprise suivi par la plupart des sociétés cotées."),
    "ICMA": ("International Capital Market Association — Association internationale des marchés de capitaux",
             "Association professionnelle qui publie notamment les principes des obligations vertes (Green Bond Principles)."),
    "TCFD": ("Task Force on Climate-related Financial Disclosures",
             "Groupe de travail créé par le FSB en 2015 ; ses recommandations sur la publication des risques climatiques ont inspiré les normes actuelles."),
    "FAIR": ("Finance à impact social (association)",
             "Association française de la finance solidaire (ex-Finansol) qui délivre le label Finansol."),
    "MSCI": ("Morgan Stanley Capital International",
             "Société américaine qui calcule des indices boursiers et des notations ESG."),
    "ISS": ("Institutional Shareholder Services",
            "Société américaine de conseil en vote aux assemblées et de notation ESG."),
    "LSEG": ("London Stock Exchange Group",
             "Groupe boursier britannique, propriétaire de la chambre de compensation LCH."),
    "LCH": ("London Clearing House",
            "Chambre de compensation du groupe LSEG ; sa filiale française LCH SA a longtemps compensé les marchés d'Euronext."),
    "CME": ("Chicago Mercantile Exchange",
            "Grand marché américain de produits dérivés (Chicago)."),
    "SBF": ("Société des bourses françaises",
            "Ancienne entreprise de marché de Paris (devenue Euronext Paris) ; le nom survit dans l'indice SBF 120."),
    "CAC": ("indice phare de la Bourse de Paris ; CAC = cotation assistée en continu",
            "Ancien système de cotation de la Bourse de Paris ; le CAC 40 est l'indice des 40 principales valeurs de Paris."),
    "ESBanque": ("École supérieure de la banque",
                 "Centre de formation de la profession bancaire, organisme certifié par l'AMF pour l'examen."),

    # ------------------------------------------------------------- textes européens et normes
    "MIF": ("Marchés d'instruments financiers (directive européenne)",
            "Directive qui encadre les services d'investissement et les marchés ; MIF 2 (2014, applicable depuis 2018) est la version actuelle (MiFID II en anglais)."),
    "MiFIR": ("Markets in Financial Instruments Regulation — règlement sur les marchés d'instruments financiers",
              "Règlement européen qui accompagne MIF 2 : transparence des marchés, déclaration des transactions."),
    "MAR": ("Market Abuse Regulation — règlement sur les abus de marché",
            "Règlement européen de 2014 qui définit et interdit les opérations d'initiés, la divulgation illicite et les manipulations de marché."),
    "MAD": ("Market Abuse Directive — directive sur les abus de marché",
            "Directive qui impose aux États des sanctions pénales contre les abus de marché ; elle complète MAR."),
    "EMIR": ("European Market Infrastructure Regulation — règlement sur les infrastructures de marché",
             "Règlement européen qui impose la compensation centrale et la déclaration des produits dérivés de gré à gré."),
    "CSDR": ("Central Securities Depositories Regulation — règlement sur les dépositaires centraux de titres",
             "Règlement européen qui encadre les dépositaires centraux et la discipline du règlement-livraison."),
    "CSD": ("Central Securities Depository — dépositaire central de titres",
            "Infrastructure qui tient les comptes des titres émis et assure leur règlement-livraison (Euroclear France à Paris)."),
    "SFTR": ("Securities Financing Transactions Regulation — règlement sur les opérations de financement sur titres",
             "Règlement européen sur la transparence des prêts de titres et des pensions."),
    "DORA": ("Digital Operational Resilience Act — règlement sur la résilience opérationnelle numérique",
             "Règlement européen applicable depuis janvier 2025 : sécurité informatique et gestion des incidents dans le secteur financier."),
    "PRIIPS": ("Packaged Retail and Insurance-based Investment Products — produits d'investissement packagés de détail et fondés sur l'assurance",
               "Règlement européen qui impose un document d'informations clés (DIC) standardisé pour ces produits."),
    "PRIIPs": ("Packaged Retail and Insurance-based Investment Products — produits d'investissement packagés de détail et fondés sur l'assurance",
               "Règlement européen qui impose un document d'informations clés (DIC) standardisé pour ces produits."),
    "KID": ("Key Information Document — document d'informations clés",
            "Nom anglais du DIC remis avant la souscription d'un produit PRIIPS."),
    "DIC": ("Document d'informations clés",
            "Document de trois pages, au format européen standardisé, remis avant la souscription d'un produit d'investissement packagé (PRIIPS)."),
    "DICI": ("Document d'informations clés pour l'investisseur",
             "Ancien document de deux pages des OPCVM, remplacé par le DIC PRIIPS depuis 2023."),
    "UCITS": ("Undertakings for Collective Investment in Transferable Securities",
              "Nom anglais des OPCVM et de la directive européenne qui les encadre."),
    "AIFM": ("Alternative Investment Fund Managers — gestionnaires de fonds d'investissement alternatifs",
             "Directive européenne de 2011 qui encadre les gestionnaires de FIA."),
    "ELTIF": ("European Long-Term Investment Fund — fonds européen d'investissement à long terme",
              "Fonds européen investi dans des actifs peu liquides de long terme (infrastructures, PME non cotées)."),
    "MMF": ("Money Market Funds — fonds monétaires",
            "Règlement européen qui encadre les fonds monétaires (types de fonds, actifs éligibles, liquidité)."),
    "MiCA": ("Markets in Crypto-Assets — règlement sur les marchés de crypto-actifs",
             "Règlement européen, pleinement applicable depuis décembre 2024, qui encadre les émetteurs de crypto-actifs et les PSCA."),
    "BRRD": ("Bank Recovery and Resolution Directive — directive sur le redressement et la résolution des banques",
             "Directive européenne qui organise le traitement des banques en difficulté, notamment par le renflouement interne (bail-in)."),
    "CRR": ("Capital Requirements Regulation — règlement sur les exigences de fonds propres",
            "Règlement européen qui applique les accords de Bâle III aux banques (fonds propres, liquidité, levier)."),
    "CRR3": ("Troisième version du règlement CRR",
             "Révision de CRR qui applique la finalisation de Bâle III depuis 2025."),
    "CRD": ("Capital Requirements Directive — directive sur les exigences de fonds propres",
            "Directive européenne qui accompagne CRR (agrément, gouvernance, rémunérations, coussins de fonds propres)."),
    "IFR": ("Investment Firms Regulation — règlement sur les entreprises d'investissement",
            "Règlement européen fixant les exigences de fonds propres des entreprises d'investissement."),
    "IFD": ("Investment Firms Directive — directive sur les entreprises d'investissement",
            "Directive européenne qui accompagne IFR."),
    "MREL": ("Minimum Requirement for own funds and Eligible Liabilities",
             "Exigence minimale de fonds propres et de dettes pouvant absorber des pertes en cas de résolution d'une banque."),
    "LCR": ("Liquidity Coverage Ratio — ratio de liquidité à court terme",
            "Ratio bancaire : les actifs liquides doivent couvrir au moins 100 % des sorties de trésorerie d'une crise de 30 jours."),
    "NSFR": ("Net Stable Funding Ratio — ratio de financement stable net",
             "Ratio bancaire : les ressources stables doivent couvrir au moins 100 % des besoins de financement stable à un an."),
    "CET1": ("Common Equity Tier 1 — fonds propres de base de catégorie 1",
             "Fonds propres de la meilleure qualité (capital et réserves) : au moins 4,5 % des actifs pondérés."),
    "AT1": ("Additional Tier 1 — fonds propres additionnels de catégorie 1",
            "Titres hybrides (comme les CoCos) comptés dans les fonds propres de catégorie 1, en plus du CET1."),
    "RGPD": ("Règlement général sur la protection des données",
             "Règlement européen applicable depuis 2018 qui protège les données personnelles ; contrôlé en France par la CNIL."),
    "DDA": ("Directive sur la distribution d'assurances",
            "Directive européenne qui encadre la vente des contrats d'assurance, dont l'assurance-vie."),
    "SFDR": ("Sustainable Finance Disclosure Regulation — règlement sur la publication d'informations en matière de durabilité",
             "Règlement européen qui classe les fonds (articles 6, 8 et 9) et impose la transparence sur la durabilité."),
    "CSRD": ("Corporate Sustainability Reporting Directive — directive sur la publication d'informations en matière de durabilité des entreprises",
             "Directive européenne qui impose aux grandes entreprises un rapport de durabilité selon les normes ESRS."),
    "CS3D": ("Corporate Sustainability Due Diligence Directive — directive sur le devoir de vigilance",
             "Directive européenne de 2024 qui impose aux très grandes entreprises un devoir de vigilance en matière de droits humains et d'environnement."),
    "ESRS": ("European Sustainability Reporting Standards — normes européennes de reporting de durabilité",
             "Normes que les entreprises soumises à la CSRD appliquent pour leur rapport de durabilité."),
    "DNSH": ("Do No Significant Harm — ne pas causer de préjudice important",
             "Principe de la taxonomie européenne : une activité durable ne doit nuire gravement à aucun autre objectif environnemental."),
    "PAI": ("Principal Adverse Impacts — principales incidences négatives",
            "Effets négatifs des investissements sur l'environnement et la société (émissions, biodiversité, droits humains), au sens de SFDR."),
    "PAB": ("Paris-Aligned Benchmark — indice de référence « accord de Paris »",
            "Indice climatique européen : intensité carbone inférieure d'au moins 50 % à son univers, puis réduite de 7 % par an, avec exclusions."),
    "CTB": ("Climate Transition Benchmark — indice de référence « transition climatique »",
            "Indice climatique européen : intensité carbone inférieure d'au moins 30 % à son univers, puis réduite de 7 % par an."),
    "EuGB": ("European Green Bond — obligation verte européenne",
             "Label européen volontaire (depuis décembre 2024) : au moins 85 % des fonds levés financent des activités alignées sur la taxonomie."),
    "AMLR": ("Anti-Money Laundering Regulation — règlement européen anti-blanchiment",
             "Règlement européen de 2024 qui harmonisera les obligations anti-blanchiment à partir de juillet 2027."),
    "TFR": ("Transfer of Funds Regulation — règlement sur les transferts de fonds",
            "Règlement européen qui impose d'accompagner les virements et transferts de crypto-actifs d'informations sur le donneur d'ordre et le bénéficiaire."),
    "DAC": ("Directive on Administrative Cooperation — directive sur la coopération administrative",
            "Directives européennes d'échange automatique d'informations fiscales entre États membres."),
    "CRS": ("Common Reporting Standard — norme commune de déclaration",
            "Norme de l'OCDE d'échange automatique d'informations sur les comptes financiers des non-résidents (NCD en français)."),
    "NCD": ("Norme commune de déclaration",
            "Nom français de la norme CRS de l'OCDE : échange automatique d'informations sur les comptes financiers."),
    "CARF": ("Crypto-Asset Reporting Framework — cadre de déclaration des crypto-actifs",
             "Norme de l'OCDE d'échange automatique d'informations fiscales sur les crypto-actifs."),
    "FATCA": ("Foreign Account Tax Compliance Act",
              "Loi américaine qui oblige les banques du monde entier à déclarer les comptes des contribuables américains."),
    "RTS": ("Regulatory Technical Standards — normes techniques de réglementation",
            "Textes techniques préparés par les autorités européennes (ESMA, EBA…) puis adoptés par la Commission (niveau 2)."),
    "ITS": ("Implementing Technical Standards — normes techniques d'exécution",
            "Textes techniques d'application préparés par les autorités européennes (niveau 2)."),
    "STS": ("Simple, transparente et standardisée",
            "Label européen des titrisations les plus simples, qui bénéficient d'un traitement prudentiel plus favorable."),
    "IFRS": ("International Financial Reporting Standards — normes internationales d'information financière",
             "Normes comptables de l'IASB, obligatoires pour les comptes consolidés des sociétés cotées européennes."),
    "ESEF": ("European Single Electronic Format — format électronique unique européen",
             "Format informatique obligatoire des rapports financiers annuels des sociétés cotées."),
    "PCG": ("Plan comptable général",
            "Règles comptables françaises applicables aux comptes individuels des entreprises."),
    "MMoU": ("Multilateral Memorandum of Understanding — accord multilatéral d'échange d'informations",
             "Accord de l'OICV (2002) par lequel les régulateurs de marchés s'échangent des informations et s'assistent dans leurs enquêtes."),
    "EMMoU": ("Enhanced Multilateral Memorandum of Understanding — accord multilatéral renforcé",
              "Version renforcée (2016) du MMoU de l'OICV, avec des pouvoirs d'enquête plus étendus."),

    # ------------------------------------------------------------- textes et notions françaises
    "CMF": [
        (r"COB|CDGF|Conseil des marchés", "Conseil des marchés financiers",
         "Ancienne autorité de marché (1996-2003), fusionnée dans l'AMF."),
        (None, "Code monétaire et financier",
         "Code qui rassemble les lois et décrets du secteur financier français (banques, marchés, services d'investissement)."),
    ],
    "RGAMF": ("Règlement général de l'AMF",
              "Règles adoptées par l'AMF et homologuées par le ministre de l'Économie (prestataires, émetteurs, offres publiques, marchés)."),
    "CGI": ("Code général des impôts",
            "Code qui rassemble les règles fiscales françaises."),
    "PACTE": ("Plan d'action pour la croissance et la transformation des entreprises",
              "Loi du 22 mai 2019 (PEA, PER, épargne salariale, sociétés à mission, ICO…)."),
    "CJIP": ("Convention judiciaire d'intérêt public",
             "Accord par lequel une entreprise poursuivie pour corruption ou blanchiment de fraude fiscale paie une amende, sans reconnaissance de culpabilité."),
    "DOC": ("Document (référence de la doctrine de l'AMF)",
            "Préfixe des positions, recommandations et instructions de l'AMF (par exemple DOC-2010-09 pour la certification)."),

    # ------------------------------------------------------------- acteurs et statuts
    "PSI": ("Prestataire de services d'investissement",
            "Banque ou entreprise d'investissement agréée pour fournir des services d'investissement (exécution d'ordres, conseil, gestion…)."),
    "SGP": ("Société de gestion de portefeuille",
            "Société agréée par l'AMF pour gérer des fonds (OPC) ou des mandats de gestion."),
    "CIF": ("Conseiller en investissements financiers",
            "Professionnel indépendant qui fournit du conseil en investissement, membre d'une association agréée par l'AMF et immatriculé à l'ORIAS."),
    "IOBSP": ("Intermédiaire en opérations de banque et en services de paiement",
              "Intermédiaire (courtier en crédit, par exemple) immatriculé à l'ORIAS, qui présente des opérations de banque."),
    "PSAN": ("Prestataire de services sur actifs numériques",
             "Ancien statut français des acteurs des crypto-actifs (loi PACTE), remplacé par le statut européen de PSCA."),
    "PSCA": ("Prestataire de services sur crypto-actifs",
             "Statut européen créé par MiCA (agrément de l'AMF en France), avec passeport européen."),
    "PSFP": ("Prestataire de services de financement participatif",
             "Plateforme de financement participatif (crowdfunding) agréée selon le règlement européen de 2020."),
    "EME": ("Établissement de monnaie électronique",
            "Établissement agréé par l'ACPR pour émettre de la monnaie électronique."),
    "OFS": ("Organisme de financement spécialisé",
            "Fonds qui finance des entreprises par des prêts, des créances ou des titres de créance."),
    "TCC": ("Teneur de compte-conservateur",
            "Établissement qui tient le compte-titres du client et conserve ses titres (opérations sur titres, IFU)."),
    "SVT": ("Spécialiste en valeurs du Trésor",
            "Banque sélectionnée par l'Agence France Trésor pour placer et animer la dette de l'État."),
    "CCP": ("Central Counterparty — contrepartie centrale (chambre de compensation)",
            "Infrastructure qui s'interpose entre l'acheteur et le vendeur et garantit la bonne fin des transactions."),
    "ICSD": ("International Central Securities Depository — dépositaire central international",
             "Euroclear Bank et Clearstream Banking, qui règlent et conservent notamment les euro-obligations."),
    "APA": ("Approved Publication Arrangement — dispositif de publication agréé",
            "Prestataire qui publie les transactions conclues hors plateforme pour le compte des entreprises d'investissement."),
    "ARM": ("Approved Reporting Mechanism — mécanisme de déclaration agréé",
            "Prestataire qui transmet aux autorités les déclarations de transactions pour le compte des prestataires."),
    "CTP": ("Consolidated Tape Provider — fournisseur de système consolidé de publication",
            "Prestataire qui agrège en un flux unique les prix et volumes des différentes plateformes de l'Union."),
    "PSCD": ("Prestataire de services de communication de données",
             "Catégorie regroupant les APA, ARM et CTP prévus par MiFIR."),
    "SMN": ("Système multilatéral de négociation",
            "Plateforme de négociation aux règles non discrétionnaires, gérée par une entreprise de marché ou un PSI (MTF en anglais) : Euronext Growth, par exemple."),
    "MTF": ("Multilateral Trading Facility — système multilatéral de négociation",
            "Nom anglais du SMN."),
    "SON": ("Système organisé de négociation",
            "Plateforme de négociation à exécution discrétionnaire, réservée aux obligations et dérivés (OTF en anglais)."),
    "OTF": ("Organised Trading Facility — système organisé de négociation",
            "Nom anglais du SON."),
    "IS": [
        (r"internalis|exécut|PSI|plateforme|négociation", "Internalisateur systématique",
         "Prestataire qui exécute de façon organisée et fréquente les ordres de ses clients en se portant contrepartie, hors plateforme."),
        (None, "Impôt sur les sociétés",
         "Impôt sur les bénéfices des sociétés, au taux normal de 25 %."),
    ],
    "OTC": ("Over The Counter — de gré à gré",
            "Transaction négociée directement entre deux parties, hors plateforme de négociation."),
    "SRD": ("Service de règlement différé",
            "Service d'Euronext Paris qui permet de différer le paiement ou la livraison des titres à la fin du mois, moyennant une commission."),
    "DvP": ("Delivery versus Payment — livraison contre paiement",
            "Principe de règlement : les titres ne sont livrés que si les espèces sont payées, simultanément."),
    "T2S": ("TARGET2-Securities",
            "Plateforme de règlement-livraison de l'Eurosystème, commune aux dépositaires centraux européens."),
    "TARGET2": ("Trans-European Automated Real-time Gross settlement Express Transfer system (2e génération)",
                "Système de paiement de montant élevé de l'Eurosystème, remplacé en 2023 par T2."),
    "SWIFT": ("Society for Worldwide Interbank Financial Telecommunication",
              "Société coopérative belge qui gère le réseau mondial de messagerie sécurisée entre banques."),
    "SEPA": ("Single Euro Payments Area — espace unique de paiement en euros",
             "Zone où virements et prélèvements en euros obéissent aux mêmes règles."),
    "ISIN": ("International Securities Identification Number",
             "Code de 12 caractères qui identifie un titre (FR0000120271, par exemple)."),
    "LEI": ("Legal Entity Identifier — identifiant d'entité juridique",
            "Code mondial de 20 caractères qui identifie une personne morale ; obligatoire pour passer des ordres soumis à déclaration."),
    "OST": ("Opération sur titres",
            "Événement de la vie d'un titre (dividende, augmentation de capital, division, offre publique) géré par le teneur de compte."),

    # ------------------------------------------------------------- produits et placements
    "OPC": ("Organisme de placement collectif",
            "Fonds qui collecte l'épargne de nombreux investisseurs pour l'investir collectivement (OPCVM et FIA)."),
    "OPCVM": ("Organisme de placement collectif en valeurs mobilières",
              "Fonds coordonné au niveau européen (directive UCITS), aux règles de diversification strictes, commercialisable dans toute l'Union."),
    "OPCI": ("Organisme de placement collectif immobilier",
             "FIA investi en immobilier et en actifs financiers liquides."),
    "FIA": ("Fonds d'investissement alternatif",
            "Tout fonds qui n'est pas un OPCVM (FCPR, SCPI, fonds professionnels…), encadré par la directive AIFM."),
    "FIVG": ("Fonds d'investissement à vocation générale",
             "FIA ouvert aux particuliers, proche d'un OPCVM mais aux règles un peu plus souples."),
    "FCP": ("Fonds commun de placement",
            "OPC sans personnalité morale : copropriété de valeurs mobilières, représentée par la société de gestion."),
    "FCPE": ("Fonds commun de placement d'entreprise",
             "Fonds de l'épargne salariale, qui reçoit les sommes des plans d'épargne d'entreprise."),
    "FCPI": ("Fonds commun de placement dans l'innovation",
             "Fonds de capital-investissement investi dans des PME innovantes, avec réduction d'impôt."),
    "FCPR": ("Fonds commun de placement à risque",
             "Fonds de capital-investissement investi surtout dans des sociétés non cotées."),
    "FIP": ("Fonds d'investissement de proximité",
            "Fonds de capital-investissement investi dans des PME régionales."),
    "FPCI": ("Fonds professionnel de capital-investissement",
             "Fonds de capital-investissement réservé aux investisseurs avertis, aux règles très allégées."),
    "FPS": ("Fonds professionnel spécialisé",
            "FIA réservé aux investisseurs professionnels et avertis, aux règles d'investissement très souples."),
    "SICAV": ("Société d'investissement à capital variable",
              "OPC constitué en société : l'investisseur en devient actionnaire."),
    "SICAF": ("Société d'investissement à capital fixe",
              "Fonds fermé constitué en société, dont le capital ne varie pas au gré des souscriptions."),
    "SICAVAS": ("Société d'investissement à capital variable d'actionnariat salarié",
                "SICAV de l'épargne salariale investie en titres de l'entreprise."),
    "SCPI": ("Société civile de placement immobilier",
             "Fonds immobilier (« pierre-papier ») investi en immobilier locatif ; parts peu liquides."),
    "ETF": ("Exchange-Traded Fund — fonds indiciel coté",
            "Fonds qui réplique un indice et se négocie en bourse en continu, avec des frais faibles."),
    "UC": ("Unité de compte",
           "Support d'un contrat d'assurance-vie dont la valeur fluctue (fonds, titres, SCPI), sans garantie du capital."),
    "VNAV": ("Variable Net Asset Value — valeur liquidative variable",
             "Fonds monétaire dont la valeur liquidative suit le prix de marché de ses actifs (le plus courant en France)."),
    "CNAV": ("Constant Net Asset Value — valeur liquidative constante",
             "Fonds monétaire de dette publique à valeur liquidative constante."),
    "LVNAV": ("Low Volatility Net Asset Value — valeur liquidative à faible volatilité",
              "Fonds monétaire dont la valeur liquidative reste stable dans certaines limites."),
    "VL": ("Valeur liquidative",
           "Valeur d'une part de fonds : actif net divisé par le nombre de parts."),
    "AMC": ("Actively Managed Certificate — certificat à gestion active",
            "Titre de créance dont la performance dépend d'un portefeuille géré activement."),
    "OAT": ("Obligation assimilable du Trésor",
            "Obligation émise par l'État français, à moyen ou long terme."),
    "OATi": ("Obligation assimilable du Trésor indexée sur l'inflation",
             "OAT dont le capital est indexé sur l'inflation française."),
    "BTF": ("Bon du Trésor à taux fixe",
            "Titre de dette à court terme (un an au plus) de l'État français."),
    "TCN": ("Titre de créance négociable",
            "Titre de dette à court ou moyen terme (NEU CP, NEU MTN) négocié de gré à gré."),
    "NEU CP": ("Negotiable European Commercial Paper — titre négociable à court terme",
               "Titre de créance négociable français d'une durée d'un an au plus (ancien certificat de dépôt ou billet de trésorerie)."),
    "NEU MTN": ("Negotiable European Medium Term Note — titre négociable à moyen terme",
                "Titre de créance négociable français d'une durée de plus d'un an (ancien BMTN)."),
    "NEU": ("Negotiable European (NEU CP : Commercial Paper ; NEU MTN : Medium Term Note)",
            "Titres de créances négociables français : NEU CP (un an au plus) et NEU MTN (plus d'un an)."),
    "MTN": ("Medium Term Note — titre à moyen terme",
            "Titre de créance de plus d'un an (NEU MTN, EMTN)."),
    "EMTN": ("Euro Medium Term Note",
             "Programme d'émission d'obligations à moyen terme ; sert notamment à émettre des produits structurés."),
    "OCEANE": ("Obligation convertible ou échangeable en actions nouvelles ou existantes",
               "Obligation que l'émetteur peut rembourser en actions nouvelles ou existantes."),
    "ORA": ("Obligation remboursable en actions",
            "Obligation remboursée obligatoirement en actions à l'échéance."),
    "OBSA": ("Obligation à bons de souscription d'actions",
             "Obligation assortie de bons permettant de souscrire des actions."),
    "TSDI": ("Titre subordonné à durée indéterminée",
             "Titre hybride sans échéance, remboursé après les créanciers ordinaires."),
    "CoCo": ("Contingent Convertible — obligation contingente convertible",
             "Obligation bancaire convertie en actions ou dépréciée si les fonds propres de la banque passent sous un seuil."),
    "BSA": ("Bon de souscription d'actions",
            "Droit de souscrire des actions nouvelles à un prix fixé pendant une période donnée."),
    "DPS": ("Droit préférentiel de souscription",
            "Droit des actionnaires de souscrire en priorité aux actions nouvelles d'une augmentation de capital ; il est négociable."),
    "CFD": ("Contract For Difference — contrat sur différence",
            "Produit à effet de levier qui verse la différence de cours d'un actif ; très risqué, sa publicité électronique est interdite."),
    "CDS": ("Credit Default Swap — dérivé de crédit",
            "Contrat par lequel l'acheteur paie une prime pour être indemnisé en cas de défaut d'un émetteur."),
    "NFT": ("Non-Fungible Token — jeton non fongible",
            "Crypto-actif unique, non interchangeable ; en principe hors du champ de MiCA."),
    "ICO": ("Initial Coin Offering — offre initiale de jetons",
            "Levée de fonds par émission de jetons sur une blockchain."),
    "ART": ("Asset-Referenced Token — jeton se référant à un ou des actifs",
            "Crypto-actif stable adossé à un panier de valeurs (devises, matières premières), au sens de MiCA."),
    "EMT": ("E-Money Token — jeton de monnaie électronique",
            "Crypto-actif stable adossé à une seule monnaie officielle, au sens de MiCA."),
    "IPO": ("Initial Public Offering — introduction en bourse",
            "Première admission des actions d'une société sur un marché, souvent avec une offre au public."),
    "PEA": ("Plan d'épargne en actions",
            "Enveloppe fiscale pour investir en actions européennes : gains exonérés d'impôt sur le revenu après 5 ans."),
    "PEA-PME": ("Plan d'épargne en actions destiné au financement des PME et ETI",
                "PEA dédié aux petites et moyennes entreprises ; plafond commun de 225 000 € avec le PEA."),
    "PEE": ("Plan d'épargne d'entreprise",
            "Plan d'épargne salariale alimenté par l'intéressement, la participation et les versements du salarié."),
    "PER": [
        (r"[Pp]lan|retraite|collectif|PEE|épargne", "Plan d'épargne retraite",
         "Produit d'épargne retraite créé par la loi PACTE (individuel ou d'entreprise)."),
        (None, "Price Earning Ratio — ratio cours / bénéfice",
         "Capitalisation boursière divisée par le résultat net : nombre d'années de bénéfices que « paie » l'acheteur."),
    ],
    "PEL": ("Plan d'épargne logement",
            "Placement réglementé à taux fixe, préalable à un prêt immobilier."),
    "CEL": ("Compte épargne logement",
            "Placement réglementé liquide, préalable à un prêt immobilier."),
    "LEP": ("Livret d'épargne populaire",
            "Livret réglementé réservé aux ménages modestes, au taux supérieur à celui du livret A."),
    "LDDS": ("Livret de développement durable et solidaire",
             "Livret réglementé défiscalisé, plafonné à 12 000 €."),
    "CTO": ("Compte-titres ordinaire",
            "Compte-titres sans avantage fiscal ni limite de versements."),
    "RC": ("Responsabilité civile",
           "Assurance qui couvre les dommages causés à autrui (obligatoire pour les CIF)."),

    # ------------------------------------------------------------- conformité, LCB-FT, clients
    "LCB-FT": ("Lutte contre le blanchiment de capitaux et le financement du terrorisme",
               "Ensemble des obligations de vigilance et de déclaration imposées aux établissements financiers."),
    "PPE": ("Personne politiquement exposée",
            "Personne qui exerce ou a exercé (moins d'un an) une fonction publique importante, ou son proche : vigilance renforcée."),
    "RBE": ("Registre des bénéficiaires effectifs",
            "Registre des personnes qui contrôlent en dernier lieu les sociétés, tenu par l'INPI."),
    "COSI": ("Communication systématique d'informations",
             "Transmission automatique à Tracfin de certaines opérations (versements ou retraits d'espèces importants, transmissions de fonds)."),
    "ERMES": ("Plateforme de déclaration de Tracfin",
              "Plateforme en ligne par laquelle les établissements adressent leurs déclarations de soupçon à Tracfin."),
    "STOR": ("Suspicious Transaction and Order Report — déclaration d'ordres et de transactions suspects",
             "Déclaration que les prestataires adressent sans délai à l'AMF en cas de soupçon d'abus de marché."),
    "PDMR": ("Person Discharging Managerial Responsibilities — personne exerçant des responsabilités dirigeantes",
             "Dirigeant d'un émetteur coté, soumis à la déclaration de ses opérations et à la fenêtre négative."),
    "PMA": ("Pratique de marché admise",
            "Pratique reconnue par l'autorité de marché (contrat de liquidité, par exemple), qui n'est pas une manipulation."),
    "RCCI": ("Responsable de la conformité et du contrôle interne",
             "Responsable de la conformité d'une société de gestion, titulaire d'une carte professionnelle délivrée par l'AMF."),
    "RCSI": ("Responsable de la conformité pour les services d'investissement",
             "Responsable de la conformité d'un PSI (hors sociétés de gestion), titulaire d'une carte professionnelle délivrée par l'AMF."),
    "DPO": ("Data Protection Officer — délégué à la protection des données",
            "Personne chargée de veiller au respect du RGPD dans l'établissement."),
    "RTO": ("Réception et transmission d'ordres",
            "Service d'investissement : recevoir l'ordre d'un client et le transmettre à un autre prestataire pour exécution."),
    "FICP": ("Fichier national des incidents de remboursement des crédits aux particuliers",
             "Fichier de la Banque de France qui recense les incidents de crédit et les dossiers de surendettement."),
    "FGDR": ("Fonds de garantie des dépôts et de résolution",
             "Fonds français qui indemnise les clients en cas de faillite de leur banque : 100 000 € pour les dépôts, 70 000 € pour les titres."),
    "FGAP": ("Fonds de garantie des assurances de personnes",
             "Fonds qui protège les assurés en cas de défaillance d'un assureur vie (70 000 € par assuré et par assureur)."),
    "SRI": ("Synthetic Risk Indicator — indicateur synthétique de risque",
            "Note de risque de 1 à 7 figurant dans le DIC d'un produit PRIIPS."),
    "VaR": ("Value at Risk — valeur en risque",
            "Perte maximale qu'un portefeuille ne devrait pas dépasser sur une période, avec une probabilité donnée (par exemple 95 %)."),

    # ------------------------------------------------------------- finance durable
    "ESG": ("Environnementaux, sociaux et de gouvernance (critères)",
            "Critères extra-financiers d'analyse des entreprises : environnement (E), social (S), gouvernance (G)."),
    "ISR": ("Investissement socialement responsable",
            "Investissement qui intègre les critères ESG ; label d'État français depuis 2016."),
    "RSE": ("Responsabilité sociétale des entreprises",
            "Prise en compte par l'entreprise des enjeux sociaux et environnementaux de son activité."),
    "ESUS": ("Entreprise solidaire d'utilité sociale",
             "Agrément délivré par le préfet aux entreprises de l'ESS poursuivant une utilité sociale ; elles peuvent recevoir l'épargne solidaire."),
    "ESS": ("Économie sociale et solidaire",
            "Associations, coopératives, mutuelles, fondations et sociétés commerciales poursuivant une utilité sociale (loi de 2014)."),
    "DPEF": ("Déclaration de performance extra-financière",
             "Ancien rapport extra-financier des grandes entreprises françaises, remplacé par le rapport de durabilité CSRD."),
    "CapEx": ("Capital Expenditure — dépenses d'investissement",
              "Investissements d'une entreprise ; la taxonomie demande la part « alignée » de ces dépenses."),
    "OpEx": ("Operating Expenditure — dépenses d'exploitation",
             "Dépenses courantes d'une entreprise ; la taxonomie demande la part « alignée » de certaines d'entre elles."),
    "CO2": ("Dioxyde de carbone",
            "Principal gaz à effet de serre issu des activités humaines."),

    # ------------------------------------------------------------- marchés, offres, émissions
    "OPA": ("Offre publique d'achat",
            "Offre de racheter les titres d'une société cotée contre des espèces."),
    "OPE": ("Offre publique d'échange",
            "Offre de racheter les titres d'une société cotée contre d'autres titres."),
    "OPR": ("Offre publique de retrait",
            "Offre permettant aux minoritaires de sortir quand un actionnaire détient au moins 90 % des droits de vote."),
    "OPRA": ("Offre publique de rachat d'actions",
             "Offre d'une société de racheter ses propres actions."),
    "OPF": ("Offre à prix ferme",
            "Procédure d'introduction en bourse : les titres sont offerts au public à un prix fixé à l'avance."),
    "OPM": ("Offre à prix minimal",
            "Procédure d'introduction en bourse : les acheteurs proposent un prix au moins égal à un prix minimal."),
    "OPO": ("Offre à prix ouvert",
            "Procédure d'introduction en bourse la plus courante : le prix est fixé dans une fourchette indicative."),
    "URD": ("Universal Registration Document — document d'enregistrement universel",
            "Document annuel d'une société cotée qui décrit son activité et ses comptes, et facilite ses futurs prospectus."),
    "BALO": ("Bulletin des annonces légales obligatoires",
             "Journal officiel où les sociétés cotées publient certaines informations (convocations aux assemblées…)."),
    "AGO": ("Assemblée générale ordinaire",
            "Assemblée annuelle des actionnaires (approbation des comptes, dividende, nominations)."),
    "AGE": ("Assemblée générale extraordinaire",
            "Assemblée des actionnaires qui modifie les statuts (augmentation de capital, fusion…)."),
    "AG": ("Assemblée générale",
           "Réunion des actionnaires d'une société."),
    "EONIA": ("Euro OverNight Index Average",
              "Ancien taux au jour le jour de la zone euro, remplacé par l'€STR en janvier 2022."),
    "€STR": ("Euro Short-Term Rate — taux à court terme de l'euro",
             "Taux au jour le jour de la zone euro, calculé par la BCE à partir des emprunts non garantis des banques."),
    "STR": ("Short-Term Rate (dans €STR)",
            "Taux à court terme de l'euro, au jour le jour, calculé par la BCE."),
    "GR": ("Gross Return — dividendes bruts réinvestis",
           "Version d'un indice dans laquelle les dividendes sont réinvestis avant impôt."),
    "NR": ("Net Return — dividendes nets réinvestis",
           "Version d'un indice dans laquelle les dividendes sont réinvestis après retenue à la source."),

    # ------------------------------------------------------------- comptabilité, finance, fiscalité
    "BFR": ("Besoin en fonds de roulement",
            "Argent immobilisé par le cycle d'exploitation : stocks + créances clients − dettes fournisseurs."),
    "FR": ("Fonds de roulement",
           "Capitaux permanents moins actif immobilisé : ressources stables disponibles pour financer l'exploitation."),
    "CAF": ("Capacité d'autofinancement",
            "Ressources internes dégagées par l'activité : résultat net + dotations aux amortissements et provisions − reprises."),
    "EBE": ("Excédent brut d'exploitation",
            "Résultat de l'exploitation avant amortissements, frais financiers et impôt (proche de l'EBITDA)."),
    "EBITDA": ("Earnings Before Interest, Taxes, Depreciation and Amortization",
               "Résultat avant intérêts, impôts et amortissements, proche de l'EBE."),
    "EBIT": ("Earnings Before Interest and Taxes",
             "Résultat avant intérêts et impôts, proche du résultat d'exploitation."),
    "CA": ("Chiffre d'affaires",
           "Total des ventes de l'entreprise sur l'exercice."),
    "VE": ("Valeur d'entreprise",
           "Capitalisation boursière + dette nette : valeur de l'outil de production."),
    "BPA": ("Bénéfice par action",
            "Résultat net divisé par le nombre d'actions."),
    "PBR": ("Price to Book Ratio — ratio cours / valeur comptable",
            "Capitalisation boursière divisée par les capitaux propres comptables."),
    "ROE": ("Return On Equity — rentabilité des capitaux propres",
            "Résultat net divisé par les capitaux propres."),
    "ROA": ("Return On Assets — rentabilité de l'actif",
            "Résultat rapporté au total de l'actif ou à l'actif économique."),
    "ROCE": ("Return On Capital Employed — rentabilité des capitaux employés",
             "Résultat d'exploitation après impôt rapporté aux capitaux employés."),
    "VAN": ("Valeur actuelle nette",
            "Somme des flux futurs actualisés moins l'investissement initial : un projet est rentable si elle est positive."),
    "TRI": ("Taux de rendement interne",
            "Taux d'actualisation qui annule la VAN : rendement annuel du projet ou du placement."),
    "DCF": ("Discounted Cash Flows — flux de trésorerie actualisés",
            "Méthode d'évaluation : la valeur d'une entreprise est la somme de ses flux de trésorerie futurs actualisés."),
    "CMPC": ("Coût moyen pondéré du capital",
             "Coût moyen des financements (capitaux propres et dettes) d'une entreprise ; WACC en anglais."),
    "WACC": ("Weighted Average Cost of Capital — coût moyen pondéré du capital",
             "Nom anglais du CMPC, taux d'actualisation de la méthode DCF."),
    "ANR": ("Actif net réévalué",
            "Méthode d'évaluation : actifs réévalués à leur valeur de marché moins les dettes."),
    "MEDAF": ("Modèle d'évaluation des actifs financiers",
              "Modèle qui relie la rentabilité attendue d'un titre à son bêta (CAPM en anglais)."),
    "SIG": ("Soldes intermédiaires de gestion",
            "Étapes de calcul du résultat (marge, valeur ajoutée, EBE, résultat d'exploitation…)."),
    "RFA": ("Rapport financier annuel",
            "Rapport que la société cotée publie dans les quatre mois de la clôture de l'exercice."),
    "RFS": ("Rapport financier semestriel",
            "Rapport que la société cotée publie dans les trois mois de la fin du semestre."),
    "PFU": ("Prélèvement forfaitaire unique",
            "Imposition des revenus du capital (« flat tax ») : 12,8 % d'impôt + prélèvements sociaux (31,4 % au total en 2026)."),
    "TMI": ("Taux marginal d'imposition",
            "Taux de la tranche la plus haute du barème atteinte par le revenu imposable (par part)."),
    "IR": ("Impôt sur le revenu",
           "Impôt sur les revenus des personnes physiques, au barème progressif ou au PFU pour les revenus du capital."),
    "IFI": ("Impôt sur la fortune immobilière",
            "Impôt annuel sur le patrimoine immobilier net supérieur à 1,3 million d'euros (a remplacé l'ISF en 2018)."),
    "ISF": ("Impôt de solidarité sur la fortune",
            "Ancien impôt sur l'ensemble du patrimoine, remplacé par l'IFI en 2018."),
    "IFU": ("Imprimé fiscal unique",
            "Document annuel du teneur de compte récapitulant les revenus et cessions du client pour sa déclaration."),
    "CSG": ("Contribution sociale généralisée",
            "Principal prélèvement social, notamment sur les revenus du capital."),
    "CRDS": ("Contribution au remboursement de la dette sociale",
             "Prélèvement social de 0,5 % sur les revenus."),
    "TTF": ("Taxe sur les transactions financières",
            "Taxe française sur les achats d'actions de grandes sociétés françaises cotées (0,4 % depuis 2025)."),
    "PIB": ("Produit intérieur brut",
            "Valeur de la production d'un pays sur une année."),

    # ------------------------------------------------------------- divers
    "GFI": ("Groupement forestier d'investissement",
            "Société qui investit dans des forêts et offre ses parts au public ; régime proche des SCPI."),
    "ABEIS": ("Assurance Banque Épargne Info Service",
              "Service d'information du public commun à l'AMF et à l'ACPR."),
    "FCC": ("Fichier central des chèques",
            "Fichier de la Banque de France qui recense les incidents de paiement par chèque et les retraits de carte bancaire."),
    "IFP": ("Intermédiaire en financement participatif",
            "Statut national des plateformes de dons et de certains prêts, immatriculé à l'ORIAS."),
    "PACS": ("Pacte civil de solidarité",
             "Contrat d'union entre deux personnes ; le partenaire est exonéré de droits de succession."),
    "CP": ("Commercial Paper (dans NEU CP)",
           "Titre de créance négociable à court terme (un an au plus)."),
    "UE": ("Union européenne", "Union de 27 États membres."),
    "EEE": ("Espace économique européen", "Union européenne plus l'Islande, le Liechtenstein et la Norvège."),
    "PME": ("Petites et moyennes entreprises", "Entreprises de moins de 250 salariés (chiffre d'affaires ≤ 50 M€ ou bilan ≤ 43 M€)."),
    "SA": ("Société anonyme", "Société par actions classique, avec conseil d'administration ou directoire."),
    "SAS": ("Société par actions simplifiée", "Société par actions à l'organisation très libre, fixée par les statuts."),
    "SCA": ("Société en commandite par actions", "Société par actions où les commandités, responsables indéfiniment, dirigent."),
    "EUR": ("Euro (code de devise)", "Code ISO de l'euro."),
    "USD": ("Dollar des États-Unis (code de devise)", "Code ISO du dollar américain."),
    "QCM": ("Questionnaire à choix multiples", "Format de l'examen AMF : 120 questions à trois propositions."),
    "SMS": ("Short Message Service — message texte", "Message court envoyé sur un téléphone portable."),
    "PDF": ("Portable Document Format", "Format de document électronique."),
    "ISO": ("Organisation internationale de normalisation", "Organisme qui publie les normes internationales (codes de devises, ISIN…)."),
}

# Sigles jamais développés automatiquement (trop courants ou purement techniques).
SANS_DEVELOPPEMENT = {"DG", "EUR", "USD", "PDF", "SMS", "QCM", "DOC", "UE", "CO2", "ISO"}


import re  # noqa: E402

MAX_DEVELOPPES = 5  # développements en clair par sigle et par chapitre
_noms = sorted((k for k in SIGLES if k not in SANS_DEVELOPPEMENT), key=len, reverse=True)
RE_SIGLE = re.compile(r"(?<![\w/€.-])(" + "|".join(re.escape(k) for k in _noms) + r")(?![\w-])")
AVEC_NOMBRE = {"CAC", "SBF"}  # « CAC 40 », « SBF 120 » : le nombre fait partie du nom


def cle_sigle(sigle, contexte):
    """Clé du sens retenu (« PER#0 ») et développé, selon le contexte."""
    e = SIGLES[sigle]
    if isinstance(e, tuple):
        return sigle, e[0]
    for i, (motif, dev, _) in enumerate(e):
        if motif is None or re.search(motif, contexte):
            return f"{sigle}#{i}", dev
    return f"{sigle}#{len(e) - 1}", e[-1][1]


VIDES = set("dans pour avec des les une sur par aux est sont qui que ses leur leurs entre".split())


def mots(t):
    return {w for w in re.findall(r"[a-zà-ÿ]{4,}", t.lower()) if w not in VIDES}


def deja_explique(dev, texte):
    """Vrai si le texte voisin reprend déjà des mots du développé."""
    m = mots(dev)
    return len(m & mots(texte)) >= min(2, len(m))


def alias(a, b):
    """Vrai si deux sigles désignent la même chose (« AICA / IAIS », « CSF / FSB »)."""
    texte = lambda k: " ".join(str(x) for x in (SIGLES[k] if isinstance(SIGLES[k], tuple)
                                                else [y for e in SIGLES[k] for y in e[1:]]))
    return re.search(rf"\b{re.escape(b)}\b", texte(a)) or re.search(rf"\b{re.escape(a)}\b", texte(b))


def developper_html(h, compteur=None, developper=True, maximum=MAX_DEVELOPPES,
                    sigle=lambda cle, texte: texte, dev=lambda texte: f" ({texte})"):
    """Développe en clair les premiers emplois des sigles dans un texte balisé (HTML ou ReportLab).

    compteur : développements déjà faits dans le chapitre ({clé: nombre}) ; None = aucun.
    sigle(clé, texte) et dev(texte) fabriquent le rendu du sigle et de son développement.
    Pas de développement dans les titres, ni quand le sens est déjà donné à côté :
    « nom complet (SIGLE) », « SIGLE (nom complet) », « CSF / FSB », « OICV (IOSCO) ».
    Un sigle en fin de passage gras ou italique reçoit son développement après la balise fermante.
    """
    import html
    morceaux = re.split(r"(<[^>]+>)", h)
    origine = list(morceaux)
    textes = [i for i, m in enumerate(morceaux) if not m.startswith("<")]
    brut = lambda idx: html.unescape(" ".join(origine[j] for j in idx))
    apres_balise = {}
    dans_titre = 0
    for i in range(len(morceaux)):
        m = morceaux[i]
        if m.startswith("<"):
            if re.match(r"<h\d", m):
                dans_titre += 1
            elif re.match(r"</h\d", m):
                dans_titre -= 1
            continue
        pos = textes.index(i)
        avant_glob = brut(textes[max(0, pos - 3):pos])
        apres_glob = brut(textes[pos + 1:pos + 4])
        sortie, dernier = [], 0
        for t in RE_SIGLE.finditer(m):
            s = t.group(1)
            fin = t.end()
            if s in AVEC_NOMBRE:
                num = re.match(r"\s\d+", m[fin:])
                fin += num.end() if num else 0
            avant = (avant_glob + " " if avant_glob else "") + html.unescape(m[:t.start()])
            apres = html.unescape(m[fin:]) + " " + apres_glob
            contexte = avant[-160:] + " " + s + " " + apres[:160]
            cle, d = cle_sigle(s, contexte)
            entoure = False
            dans_par = re.match(r"\s*\(([^)]*)\)?", apres)
            if dans_par and deja_explique(d, dans_par.group(1)):
                entoure = True
            prec = re.search(r"([A-Za-z0-9€-]+)\s*\(\s*$", avant)
            if prec and (deja_explique(d, avant[-70:])
                         or prec.group(1) in SIGLES and alias(s, prec.group(1))):
                entoure = True
            paire = re.match(r"\s*/\s*([A-Za-z0-9€-]+)", apres)
            if paire and paire.group(1) in SIGLES and alias(s, paire.group(1)):
                entoure = True
            rendu = sigle(cle, m[t.start():fin])
            if developper and compteur is not None and not dans_titre and not entoure \
                    and compteur.get(cle, 0) < maximum:
                compteur[cle] = compteur.get(cle, 0) + 1
                ajout = dev(html.escape(d, quote=False))
                if not m[fin:].strip() and i + 1 < len(morceaux) and re.match(r"</(b|i|strong|em)>", morceaux[i + 1]):
                    apres_balise[i + 1] = apres_balise.get(i + 1, "") + ajout
                else:
                    rendu += ajout
            sortie += [m[dernier:t.start()], rendu]
            dernier = fin
        morceaux[i] = "".join(sortie) + m[dernier:]
    for j, ajout in apres_balise.items():
        morceaux[j] += ajout
    return "".join(morceaux)


def choisir(sigle, contexte=""):
    """Renvoie (développé, explication) pour ce sigle, selon le contexte s'il est ambigu."""
    import re
    e = SIGLES[sigle]
    if isinstance(e, tuple):
        return e
    for motif, dev, expl in e:
        if motif is None or re.search(motif, contexte):
            return dev, expl
    return e[-1][1], e[-1][2]


# Sigles qui ne figurent pas dans le glossaire (fragments ou doublons d'écriture).
HORS_GLOSSAIRE = (SANS_DEVELOPPEMENT - {"DG"}) | {"STR", "CP", "PRIIPs"}


def entrees():
    """Liste (sigle, clé, développé, explication), une par sens, triée alphabétiquement."""
    lignes = []
    for s, e in SIGLES.items():
        if isinstance(e, tuple):
            lignes.append((s, s, e[0], e[1]))
        else:
            for i, (_, dev, expl) in enumerate(e):
                lignes.append((s, f"{s}#{i}", dev, expl))
    cle = lambda l: (l[0].lower().replace("€", "").replace("-", ""), l[1])
    return sorted(lignes, key=cle)


def maj_glossaire(chemin):
    """Réécrit l'annexe 3 (glossaire des sigles) du fichier des annexes."""
    import re
    texte = open(chemin, encoding="utf-8").read()
    rangs = ["| Sigle | Signification | Ce que c'est |", "|---|---|---|"]
    for s, _, dev, expl in entrees():
        if s not in HORS_GLOSSAIRE:
            rangs.append(f"| **{s}** | {dev} | {expl} |")
    intro = ("Chaque sigle est suivi de sa forme développée (avec le nom anglais d'origine quand le sigle "
             "vient de l'anglais) et d'une phrase qui dit ce que c'est. Dans l'application, touchez un "
             "sigle souligné en pointillé pour afficher cette explication.")
    bloc = "## Annexe 3 — Glossaire des sigles\n\n" + intro + "\n\n" + "\n".join(rangs) + "\n\n"
    nouveau, n = re.subn(r"## Annexe 3 — Glossaire des sigles\n.*?(?=## Annexe 4)", lambda m: bloc,
                         texte, flags=re.S)
    assert n == 1
    open(chemin, "w", encoding="utf-8").write(nouveau)
    return len(rangs) - 2


if __name__ == "__main__":
    import os
    print(maj_glossaire(os.path.join(os.path.dirname(__file__), "chapitres", "16-annexes.txt")), "sigles")
