from PIL import Image  # Pillow - lecture et manipulation d'images
import numpy as np     # calcul sur les pixels
import os
import csv
from datetime import datetime

class AnalyseurImage:
    def __init__(self, chemin):
        self.chemin   = chemin
        self.nom      = os.path.basename(chemin)  # nom du fichier seul
        self.image    = Image.open(chemin)         # charge l'image en mémoire

    def metadonnees(self):
        # retourne les infos de base de l'image
        largeur, hauteur = self.image.size
        return {
            "nom":        self.nom,
            "format":     self.image.format,       # JPEG, PNG, etc.
            "mode":       self.image.mode,          # RGB, RGBA, L (grayscale)
            "largeur":    largeur,
            "hauteur":    hauteur,
            "pixels":     largeur * hauteur,
            "taille_kb":  round(os.path.getsize(self.chemin) / 1024, 2),
            "date_analyse": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

    def couleur_dominante(self):
        # convertit en RGB si nécessaire (ex: PNG en RGBA)
        img_rgb = self.image.convert("RGB")
        
        # transforme l'image en tableau numpy : [hauteur, largeur, 3 canaux RGB]
        pixels = np.array(img_rgb)
        
        # reshape en liste de pixels : [[R,G,B], [R,G,B], ...]
        pixels_flat = pixels.reshape(-1, 3)
        
        # calcule la moyenne de chaque canal
        moyenne = pixels_flat.mean(axis=0)
        r, g, b = int(moyenne[0]), int(moyenne[1]), int(moyenne[2])
        
        return {
            "r": r,
            "g": g,
            "b": b,
            "hex": f"#{r:02x}{g:02x}{b:02x}"  # format couleur hex
        }

    def analyser(self):
        # combine métadonnées + couleur dominante
        meta    = self.metadonnees()
        couleur = self.couleur_dominante()
        return {**meta, **couleur}  # fusionne les deux dicts


def analyser_dossier(dossier, fichier_csv="resultats.csv"):
    extensions = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    resultats  = []

    for fichier in os.listdir(dossier):
        ext = os.path.splitext(fichier)[1].lower()
        if ext not in extensions:
            continue
        chemin = os.path.join(dossier, fichier)
        try:
            a = AnalyseurImage(chemin)
            resultats.append(a.analyser())
            print(f"✓ {fichier} analysé")
        except Exception as e:
            print(f"✗ {fichier} — erreur : {e}")

    if not resultats:
        print("Aucune image trouvée.")
        return

    # sauvegarde en CSV
    with open(fichier_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=resultats[0].keys())
        writer.writeheader()
        writer.writerows(resultats)

    print(f"\n{len(resultats)} image(s) analysée(s) → {fichier_csv}")
    return resultats