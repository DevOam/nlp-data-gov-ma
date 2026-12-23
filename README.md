# TP NLP — Extraction, exploration et conversion des données
Master Intelligence Artificielle et Applications (IAA) — FSAO, Université Ibn Zohr  
Étudiant : Mohamed Reda Lakouas | Enseignant : Pr. Mohamed Benaddy | Décembre 2026

Projet basé sur le portail obligatoire [data.gov.ma](https://data.gov.ma/), adapté des trois tutoriels du module.

## Exécuter
Python 3.12 conseillé. Depuis la racine du dépôt :
```bash
python -m venv .venv
source .venv/bin/activate   # macOS/Linux
pip install -r requirements.txt
python -m ipykernel install --user --name nlp-tp
```
Ouvrir les notebooks dans Jupyter ou VS Code avec cet environnement et exécuter les cellules dans l'ordre :
1. [Tuto 1 : extraction](Tuto_1_Data_extraction.ipynb) — 8 recettes.
2. [Tuto 2 : exploration et prétraitement](Tuto_2_Data_exploring.ipynb) — 10 recettes.
3. [Tuto 3 : caractéristiques du texte](Tuto_3_Converting_Features.ipynb) — 8 recettes.

Les 31 cellules de code ont été exécutées et leurs sorties enregistrées. Le notebook 1 récupère le PDF, le DOCX et le HTML si les fichiers ne sont pas déjà en cache. Pour interroger le catalogue actuel, utiliser la variable d'environnement `NLP_REFRESH=1` avant le lancement du notebook; le snapshot du rapport reste inchangé. Les résultats et graphiques sont dans `results/`. Les modèles sont sauvegardés localement pendant l'exécution. Le corpus nettoyé est également conservé pour permettre d'exécuter directement le tuto 3.

## Données réelles et licence
- [API CKAN officielle](https://data.gov.ma/fr/guide-api) ; [requête du snapshot](https://data.gov.ma/data/api/3/action/package_search?rows=760&sort=name%20asc). Snapshot obtenu le 23/12/2026, 760 fiches avec titres, descriptions et métadonnées publiques. Seuls les champs utiles sont conservés, sans les contacts. 
- [Programme de développement régional Marrakech-Safi](https://data.gov.ma/data/fr/dataset/1972d4df-531f-45b6-82cb-6cc45c280c68) — Région Marrakech-Safi, 40 pages.
- [Guide des musées du Maroc](https://data.gov.ma/data/fr/dataset/58999b09-b27c-4a7e-af5a-817ca91589d4) — Fondation Nationale des Musées, 739 paragraphes non vides.
- [Page HTML du catalogue](https://data.gov.ma/data/fr/dataset/) — 20 titres visibles lors de la collecte.
- Les jeux de données sont indiqués sous [Open Data Commons Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/) sur le portail. Le snapshot et les bases dérivées sont distribués sous ODbL 1.0 avec attribution aux producteurs et à data.gov.ma. Les documents sources ne sont pas redistribués ; les notebooks les téléchargent depuis leurs URL d'origine.

## Rapport
[Rapport PDF](rapport/Rapport_TP_NLP_Mohamed_Reda_Lakouas.pdf) · [Source LaTeX](rapport/Rapport_TP_NLP_Mohamed_Reda_Lakouas.tex)
Compiler depuis `rapport/` avec pdflatex (deux passes) ou Tectonic.

Les versions de bibliothèques sont celles utilisées lors des exécutions du 23 décembre 2026. Les trois documents du cours sont les chapitres 1–3 de *Natural Language Processing Recipes*, Akshay Kulkarni et Adarsha Shivananda (2019). Les techniques sont adaptées au corpus français du portail marocain. ChatGPT a aidé à préparer, exécuter et vérifier ce projet de travail ; le code utilise des sources réelles et produit les résultats mesurés. 
