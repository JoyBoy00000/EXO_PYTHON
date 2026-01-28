import csv

# 1. Lire le fichier CSV et organiser les salaires par département 
salaires = {}  # dictionnaire : departement -> liste de salaires

with open("employes.csv", "r", encoding="utf-8") as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        dept = ligne["departement"]
        salaire = float(ligne["salaire"])
        if dept not in salaires:
            salaires[dept] = []
        salaires[dept].append(salaire)

# 2. Calculer le salaire moyen par département 
moyennes = {}
for dept, liste in salaires.items():
    moyennes[dept] = sum(liste) / len(liste)

# 3. Générer un rapport simple dans un fichier texte 
with open("rapport.txt", "w", encoding="utf-8") as f:
    f.write("RAPPORT DES SALAIRES PAR DÉPARTEMENT\n")
    f.write("----------------------------------\n")
    for dept, moyenne in moyennes.items():
        f.write(f"{dept} : salaire moyen = {moyenne:.2f}\n")

print("Rapport généré dans 'rapport.txt'")