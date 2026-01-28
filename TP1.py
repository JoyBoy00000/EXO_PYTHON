# 1. le nom et l'âge de l'utilisateur
nom = input("Entrez votre nom : ")
age = int(input("Entrez votre âge : "))

# 2. vérification de la majorité
if age >= 18:
    print(nom, "vous êtes majeur.")
else:
    print(nom, "vous êtes mineur.")

# 3. Afficher tous les nombres pairs entre 1 et 100
print("Les nombres pairs entre 1 et 100 sont :")

for i in range(1, 101):
    if i % 2 == 0:
        print(i)