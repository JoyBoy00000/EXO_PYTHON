# 1. Lire le fichier notes.txt
fichier = open("notes.txt", "r")

notes = []
for ligne in fichier:
    notes.append(float(ligne.strip()))

fichier.close()

# 2. Calculer la moyenne
somme = 0
for note in notes:
    somme += note

moyenne = somme / len(notes)

# 3. Écrire le résultat dans resultat.txt
resultat = open("resultat.txt", "w")
resultat.write("La moyenne des notes est : " + str(moyenne))
resultat.close()

print("Moyenne calculée et enregistrée dans resultat.txt")