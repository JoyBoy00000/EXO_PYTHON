# 1. Stocker la liste des étudiants
etudiants = [
    {"nom": "Kokou", "age": 20, "moyenne": 12.5},
    {"nom": "Kodjo", "age": 18, "moyenne": 9.0},
    {"nom": "Ama", "age": 22, "moyenne": 15.2},
    {"nom": "Abalo", "age": 19, "moyenne": 10.0}
]

# 2. Afficher les étudiants admis (moyenne >= 10)
print("Étudiants admis :")
for etudiant in etudiants:
    if etudiant["moyenne"] >= 10:
        print("-", etudiant["nom"], "| Moyenne :", etudiant["moyenne"])

# 3. Calculer la moyenne générale de la classe
somme_moyennes = 0

for etudiant in etudiants:
    somme_moyennes += etudiant["moyenne"]

moyenne_classe = somme_moyennes / len(etudiants)

print("Moyenne générale de la classe :", moyenne_classe)