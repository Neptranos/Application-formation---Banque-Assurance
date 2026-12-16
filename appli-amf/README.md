# Certif AMF — application Android d'entraînement

`Certif-AMF.apk` : application Android (Android 7 et plus), entièrement hors ligne, tirée du
manuel `manuel-amf/` : cours complet, 678 QCM d'entraînement, 3 examens blancs, 461 fiches (dont 304 sigles). Les sigles sont développés en clair dans le cours (5 premières apparitions par chapitre) et touchables partout pour afficher leur explication.

## Installation sur le téléphone

1. Télécharger `Certif-AMF.apk` sur le téléphone.
2. L'ouvrir ; Android demande d'autoriser l'installation d'applications depuis cette source
   (navigateur ou gestionnaire de fichiers) : accepter.
3. Lancer « Certif AMF ».

## Méthodes d'apprentissage intégrées

- **Pratique de récupération** : QCM dès le début, y compris juste après chaque section du cours.
- **Répétition espacée** (variante de SM-2) : chaque question revient au moment où l'oubli commence.
- **Entrelacement** : jamais deux questions de suite du même thème.
- **Calibration de la confiance** : réponse « sûr » ou « j'hésite » ; les erreurs commises en étant
  sûr (idées fausses) sont traitées en priorité.
- **Priorités de l'examen** : nouvelles questions tirées selon le poids de chaque paragraphe de la
  grille officielle, bonus pour la catégorie A et les points faibles.
- **Examens blancs** chronométrés (2 h, sans correction avant la fin) et examens aléatoires
  respectant exactement la grille officielle ; mini-examens de 30 questions.
- **Fiches** (chiffres clés, confusions classiques, sigles) avec auto-évaluation.
- Estimation du score en catégories A et C, suivi par thème, rappel quotidien, mode sombre,
  export et import de la progression.

## Construire l'APK

```
python3 appli-amf/tools/extraire.py          # contenu du manuel -> web/data, web/fig
appli-amf/tools/construire-apk.sh            # extraction + copie dans android/ + Gradle
```

Prérequis : JDK 17+, Gradle 8.13+, SDK Android (platform 35, build-tools 35) déclaré dans
`android/local.properties` (`sdk.dir=...`), et la clé de signature fournie par
`CERTIFAMF_KEYSTORE` et `CERTIFAMF_KEYSTORE_PASSWORD` (la clé n'est pas versionnée).

`web/` peut aussi être servi tel quel par n'importe quel serveur web statique.
