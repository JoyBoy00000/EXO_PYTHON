# 1. Fonction calcul_moyenne(liste_notes)
def calcul_moyenne(liste_notes):
    somme = 0
    for note in liste_notes:
        somme += note
    moyenne = somme / len(liste_notes)
    return moyenne


# 2. Fonction mention(moyenne)
def mention(moyenne):
    if moyenne < 10:
        return "Ajourné"
    elif moyenne < 12:
        return "Passable"
    elif moyenne < 14:
        return "Bien"
    else:
        return "Très bien"


# 3. Tests avec plusieurs listes de notes
notes_etudiant1 = [12, 14, 10, 11]
notes_etudiant2 = [8, 19, 17, 10]
notes_etudiant3 = [15, 16, 14, 18]
notes_etudiant4 = [9, 7, 8, 10]
notes_etudiant5 = [13, 12, 14, 15]

moy1 = calcul_moyenne(notes_etudiant1)
moy2 = calcul_moyenne(notes_etudiant2)
moy3 = calcul_moyenne(notes_etudiant3)
moy4 = calcul_moyenne(notes_etudiant4)
moy5 = calcul_moyenne(notes_etudiant5)


print("Étudiant 1 :", moy1, "-", mention(moy1))
print("Étudiant 2 :", moy2, "-", mention(moy2))
print("Étudiant 3 :", moy3, "-", mention(moy3))
print("Étudiant 4 :", moy4, "-", mention(moy4))
print("Étudiant 5 :", moy5, "-", mention(moy5))