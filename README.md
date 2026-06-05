# Analyseur d'Images

Script Python en ligne de commande pour analyser des images en lot. Extrait les métadonnées (format, dimensions, poids) et calcule la couleur moyenne de chaque image. Les résultats sont exportés en CSV.

Projet réalisé dans le cadre de mon apprentissage Python — orienté data engineering.

---

## Fonctionnalités

- Analyser toutes les images d'un dossier en une seule commande
- Extraire les métadonnées : format, mode colorimétrique, dimensions, poids en KB
- Calculer la couleur dominante moyenne (valeurs RGB + code hex)
- Analyser une image spécifique à la demande
- Export automatique des résultats en CSV
- Rapport de synthèse : taille moyenne, image la plus lourde/légère

---

## Structure du projet

```
Analyseur_Images/
├── analyseur.py      # Classe AnalyseurImage + fonction analyser_dossier
├── main.py           # Interface utilisateur CLI + rapport pandas
├── images/           # Dossier des images à analyser (non versionné)
├── requirements.txt  # Dépendances
└── .gitignore
```

---

## Prérequis

- Python 3.10 ou supérieur

```
Pillow
numpy
pandas
```

---

## Installation

```bash
git clone https://github.com/Meadohm/analyseur-images-python.git
cd analyseur-images-python

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## Utilisation

Place tes images (JPG, PNG, BMP, WEBP) dans le dossier `images/`, puis :

```bash
python3 main.py
```

```
── Analyseur d'Images ──
1. Analyser toutes les images du dossier
2. Analyser une image spécifique
3. Afficher le rapport
4. Quitter
```

---

## Exemple de rapport

```
── Rapport d'analyse ──
Nombre d'images    : 5
Formats présents   : ['JPEG']
Taille moyenne     : 1902.0 KB
Image la plus lourde : photo_25.jpg (2525.03 KB)
Image la plus légère : photo_20.jpg (1275.26 KB)

── Détail par image ──
photo_25.jpg | 3024x4032 | 2525.03 KB | couleur moy: #915b5a
photo_20.jpg | 3024x4032 | 1275.26 KB | couleur moy: #848484
```

---

## Format du CSV exporté

| nom | format | mode | largeur | hauteur | pixels | taille_kb | date_analyse | r | g | b | hex |
|-----|--------|------|---------|---------|--------|-----------|--------------|---|---|---|-----|
| photo.jpg | JPEG | RGB | 3024 | 4032 | 12192768 | 1989.78 | 2026-06-04 | 119 | 90 | 84 | #775a54 |

---

## Note sur le format HEIC

Les images iPhone en `.heic` doivent être converties avant analyse. Sur macOS :

```bash
for f in images/*.heic; do
    sips -s format jpeg "$f" --out "${f%.*}.jpg"
done
```

---

## Concepts Python utilisés

- Programmation orientée objet (classes, méthodes)
- Manipulation d'images avec Pillow
- Calcul vectoriel avec NumPy (reshape, mean)
- Analyse de données avec pandas
- Export CSV avec le module standard `csv`

---

## Auteur

Mohamed — Ingénieur en transition vers le Data Engineering  
Abidjan, Côte d'Ivoire
