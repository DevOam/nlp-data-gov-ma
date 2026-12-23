# TP NLP — Data.gov.ma

Master IAA | FSAO — Université Ibn Zohr  
Mohamed Reda Lakouas | Pr. Mohamed Benaddy | Année 2026–2027

## Contenu

Trois notebooks sur 760 fiches réelles de [data.gov.ma](https://data.gov.ma/) :

1. [Extraction](Tuto_1_Data_extraction.ipynb) : API, PDF, Word, JSON, HTML, regex, chaînes, scraping.
2. [Exploration et nettoyage](Tuto_2_Data_exploring.ipynb) : 10 recettes de prétraitement.
3. [Conversion en vecteurs](Tuto_3_Converting_Features.ipynb) : One-hot, CountVectorizer, n-grammes, cooccurrence, hachage, TF-IDF, Word2Vec et FastText.

Les 31 cellules ont été exécutées ; les sorties et graphiques sont dans les notebooks et dans `results/`.

## Installation

Python 3.12 conseillé.

```bash
pip install -r requirements.txt
```

Ouvrir les notebooks dans Jupyter ou VS Code et les exécuter dans l'ordre. Le premier récupère les documents du portail si nécessaire. Le corpus de 760 fiches est déjà dans `data/catalogue.json`. Pour une nouvelle interrogation de l'API, définir `NLP_REFRESH=1`.

## Rapport

- [PDF](rapport/Rapport_TP_NLP_Mohamed_Reda_Lakouas.pdf)
- [Source LaTeX](rapport/Rapport_TP_NLP_Mohamed_Reda_Lakouas.tex)

## Sources

- [Portail Open Data du Maroc et API CKAN](https://data.gov.ma/fr/guide-api)
- [Programme de développement régional Marrakech-Safi (PDF)](https://data.gov.ma/data/fr/dataset/1972d4df-531f-45b6-82cb-6cc45c280c68)
- [Guide des musées du Maroc (Word)](https://data.gov.ma/data/fr/dataset/58999b09-b27c-4a7e-af5a-817ca91589d4)
- [Licence des données ODbL](data/LICENSE-DATA.md)
- Tutoriels du cours : *Natural Language Processing Recipes* (2019), chapitres 1–3.

Travail préparé avec une assistance IA ; les résultats proviennent de calculs réellement exécutés.
