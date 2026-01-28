try:
    # 1. Demander deux nombres à l'utilisateur
    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le deuxième nombre : "))

    # 2. Effectuer la division et afficher le résultat
    resultat = a / b

    print("Résultat :", resultat)

except ZeroDivisionError:
    print("Erreur : division par zéro impossible.")

except ValueError:
    print("Erreur : veuillez entrer des nombres valides.")

finally:
    print("Fin du programme.")