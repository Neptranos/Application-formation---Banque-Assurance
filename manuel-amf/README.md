# Manuel de préparation à la certification AMF

- `Manuel-Certification-AMF.pdf` (copie au nom court : `Manuel-AMF.pdf` ; découpage en deux : `Manuel-AMF-partie1.pdf`, pages 1 à 158, et `Manuel-AMF-partie2.pdf`, pages 159 à 316) : le manuel (316 pages, sigles développés en clair à leurs cinq premiers emplois dans chaque chapitre), conforme à la grille officielle de l'AMF (annexe 1 de l'instruction DOC-2010-09, version du 14 septembre 2026) — les 12 thèmes et leurs 51 paragraphes expliqués en profondeur, dont un chapitre complet sur la finance durable (15 questions à l'examen), 678 QCM d'entraînement corrigés et rattachés chacun à son paragraphe officiel, 3 examens blancs de 120 questions respectant exactement le nombre de questions par paragraphe (33 A / 87 C), chiffres clés, confusions classiques, glossaire de 304 sigles (forme développée et explication), table de correspondance avec le programme officiel, sources.
- `chapitres/*.txt` : sources du manuel, dans un balisage léger décrit en tête de `build.py`.
- Régénérer le PDF : `pip install reportlab` puis `python3 manuel-amf/build.py`.

Le script contrôle la cohérence des QCM (paragraphe officiel valide, 3 propositions, une seule ligne de corrigé, pas de doublon, nombre exact de questions par paragraphe dans chaque examen blanc) et refuse de générer le PDF en cas d'erreur. La grille officielle est codée dans `programme.py`.
