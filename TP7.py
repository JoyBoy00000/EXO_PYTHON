
# 1. Classe Etudiant

class Etudiant:
    def __init__(self, nom, matricule, notes):
        """
        Constructeur de la classe Etudiant
        :param nom: Nom de l'étudiant (str)
        :param matricule: Identifiant unique (str)
        :param notes: Liste de notes (list de float)
        """
        self.nom = nom
        self.matricule = matricule
        self.notes = notes  # liste de notes

    def calculer_moyenne(self):
        """
        Calcule la moyenne des notes de l'étudiant
        :return: moyenne (float)
        """
        if not self.notes:
            return 0
        return sum(self.notes) / len(self.notes)

    def afficher_infos(self):

        #Affiche les informations complètes de l'étudiant
        
        print(f"Nom : {self.nom}")
        print(f"Matricule : {self.matricule}")
        print(f"Notes : {self.notes}")
        print(f"Moyenne : {self.calculer_moyenne():.2f}\n")

# 2. Création des objets Etudiant

etudiant1 = Etudiant("Abalo", "ETU001", [12, 14, 10])
etudiant2 = Etudiant("Koko", "ETU002", [8, 9, 11])
etudiant3 = Etudiant("Guetto", "ETU003", [15, 16, 14, 18])
etudiant4 = Etudiant("Koffi", "ETU004", [13, 12, 15])  

# 3. Affichage des informations

etudiant1.afficher_infos()
etudiant2.afficher_infos()
etudiant3.afficher_infos()
etudiant4.afficher_infos()