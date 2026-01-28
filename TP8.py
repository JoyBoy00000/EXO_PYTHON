import time

# le Tri à bulles 
def tri_bulles(liste):
    for i in range(len(liste)):
        for j in range(0, len(liste)-i-1):
            if liste[j] > liste[j+1]:
                liste[j], liste[j+1] = liste[j+1], liste[j]
    return liste

# la  Recherche linéaire 
def recherche_lineaire(liste, valeur):
    for i in range(len(liste)):
        if liste[i] == valeur:
            return i
    return -1

#  Liste de test 
liste = [5,3,8,1,9,2,7,4,6]
valeur = 9

# Tri à bulles 
liste_tri = liste.copy()
start = time.time()
tri_bulles(liste_tri)
end = time.time()
print("Tri à bulles :", liste_tri, "| Temps :", end - start)

# Tri Python 
start = time.time()
liste_tri_python = sorted(liste)
end = time.time()
print("Tri Python :", liste_tri_python, "| Temps :", end - start)

# Recherche linéaire
start = time.time()
index = recherche_lineaire(liste, valeur)
end = time.time()
print("Recherche linéaire : valeur", valeur, "à l'indice", index, "| Temps :", end - start)

# Recherche Python 
start = time.time()
index_python = liste.index(valeur)
end = time.time()
print("Recherche Python : valeur", valeur, "à l'indice", index_python, "| Temps :", end - start)