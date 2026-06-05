import pandas as pd
from analyseur import AnalyseurImage, analyser_dossier

def afficher_rapport(fichier_csv="resultats.csv"):
    df = pd.read_csv(fichier_csv)
    
    print("\n── Rapport d'analyse ──")
    print(f"Nombre d'images    : {len(df)}")
    print(f"Formats présents   : {df['format'].unique().tolist()}")
    print(f"Taille moyenne     : {df['taille_kb'].mean():.1f} KB")
    print(f"Image la plus lourde : {df.loc[df['taille_kb'].idxmax(), 'nom']} ({df['taille_kb'].max()} KB)")
    print(f"Image la plus légère : {df.loc[df['taille_kb'].idxmin(), 'nom']} ({df['taille_kb'].min()} KB)")
    
    print("\n── Détail par image ──")
    for _, row in df.iterrows():
        print(f"{row['nom']} | {row['largeur']}x{row['hauteur']} | {row['taille_kb']} KB | couleur moy: {row['hex']}")

def menu():
    while True:
        print("\n── Analyseur d'Images ──")
        print("1. Analyser toutes les images du dossier")
        print("2. Analyser une image spécifique")
        print("3. Afficher le rapport")
        print("4. Quitter")

        choix = input("\nChoix : ").strip()

        if choix == "1":
            analyser_dossier("images/")
            afficher_rapport()

        elif choix == "2":
            nom = input("Nom du fichier (ex: photo.jpg) : ").strip()
            chemin = f"images/{nom}"
            try:
                a = AnalyseurImage(chemin)
                r = a.analyser()
                print(f"\nNom      : {r['nom']}")
                print(f"Format   : {r['format']} | Mode : {r['mode']}")
                print(f"Taille   : {r['largeur']}x{r['hauteur']} px | {r['taille_kb']} KB")
                print(f"Couleur dominante : {r['hex']} (R:{r['r']} G:{r['g']} B:{r['b']})")
            except FileNotFoundError:
                print(f"Image '{nom}' introuvable dans le dossier images/.")
            except Exception as e:
                print(f"Erreur : {e}")

        elif choix == "3":
            try:
                afficher_rapport()
            except FileNotFoundError:
                print("Aucun rapport trouvé — lance d'abord l'option 1.")

        elif choix == "4":
            print("Au revoir.")
            break

        else:
            print("Choix invalide.")

if __name__ == "__main__":
    menu()