import csv

# 1. Classe Etudiant
class Etudiant:
    def __init__(self, nom, matricule, notes):
        self.nom = nom
        self.matricule = matricule
        self.notes = notes

    def moyenne(self):
        if not self.notes:
            return 0
        return sum(self.notes) / len(self.notes)

# 2. Fonctions simples

def ajouter_etudiant(liste):
    nom = input("Nom : ")
    matricule = input("Matricule : ")
    notes = input("Notes (séparées par des virgules) : ")
    notes = [float(n) for n in notes.split(",")]
    liste.append(Etudiant(nom, matricule, notes))

def enregistrer(liste, fichier="etudiants.csv"):
    with open(fichier, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Nom", "Matricule", "Notes"])
        for e in liste:
            writer.writerow([e.nom, e.matricule, ";".join(map(str, e.notes))])
    print("Fichier enregistré.")

def lire(fichier="etudiants.csv"):
    liste = []
    try:
        with open(fichier, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for ligne in reader:
                notes = [float(n) for n in ligne["Notes"].split(";")]
                liste.append(Etudiant(ligne["Nom"], ligne["Matricule"], notes))
    except FileNotFoundError:
        print("Fichier non trouvé, la liste sera vide.")
    return liste

def afficher_stats(liste):
    if not liste:
        print("Aucun étudiant.")
        return
    for e in liste:
        print(f"{e.nom} ({e.matricule}) -> Moyenne : {e.moyenne():.2f}")
    moyenne_classe = sum(e.moyenne() for e in liste) / len(liste)
    print(f"Moyenne générale de la classe : {moyenne_classe:.2f}")

# 3. Menu simple

def menu():
    liste = lire()
    while True:
        print("\n1. Ajouter étudiant")
        print("2. Afficher statistiques")
        print("3. Enregistrer")
        print("4. Quitter")
        choix = input("Choix : ")
        if choix == "1":
            ajouter_etudiant(liste)
        elif choix == "2":
            afficher_stats(liste)
        elif choix == "3":
            enregistrer(liste)
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide")

# 4. Lancer l'application

if __name__ == "__main__":
    menu()