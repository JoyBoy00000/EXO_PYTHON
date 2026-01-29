# 🐍 Projet Python – Exercices et Mini-Applications

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Status](https://img.shields.io/badge/Status-Completed-green)
![CSV](https://img.shields.io/badge/Data-CSV-orange)

Ce projet regroupe plusieurs exercices et mini-applications en Python, couvrant différents concepts fondamentaux et intermédiaires :  

- 🔹 Entrées utilisateurs et conditions  
- 🔹 Boucles et calculs  
- 🔹 Listes et dictionnaires  
- 🔹 Fonctions et méthodes  
- 🔹 Gestion des fichiers texte et CSV  
- 🔹 Programmation orientée objet (POO)  
- 🔹 Algorithmes classiques (tri, recherche)  

---

## 📚 Table des matières

1. [Exercice 1 – Vérification de la majorité et nombres pairs](#exercice-1)  
2. [Exercice 2 – Calcul de moyenne et mention](#exercice-2)  
3. [Exercice 3 – Étudiants admis et moyenne de classe](#exercice-3)  
4. [Exercice 4 – Analyse d’une phrase](#exercice-4)  
5. [Exercice 5 – Lecture et écriture de notes](#exercice-5)  
6. [Exercice 6 – Gestion des exceptions](#exercice-6)  
7. [Exercice 7 – Classe Etudiant (POO)](#exercice-7)  
8. [Exercice 8 – Algorithmes : tri et recherche](#exercice-8)  
9. [Exercice 9 – Gestion des salaires CSV](#exercice-9)  
10. [Exercice 10 – Mini application gestion des étudiants CSV](#exercice-10)  

---

## 📝 Exercice 1 – Vérification de la majorité et nombres pairs

- Demande le nom et l’âge de l’utilisateur  
- Affiche si l’utilisateur est majeur ou mineur  
- Affiche tous les nombres pairs de 1 à 100  

---

## 📝 Exercice 2 – Calcul de moyenne et mention

- Fonction `calcul_moyenne(liste_notes)`  
- Fonction `mention(moyenne)` : Ajourné, Passable, Bien, Très bien  
- Tests avec plusieurs listes de notes  

---

## 📝 Exercice 3 – Étudiants admis et moyenne de classe

- Stockage des étudiants dans un dictionnaire (`nom`, `age`, `moyenne`)  
- Affichage des étudiants admis (moyenne ≥ 10)  
- Calcul de la moyenne générale de la classe  

---

## 📝 Exercice 4 – Analyse d’une phrase

- Compte le nombre de mots  
- Trouve le mot le plus long  
- Vérifie si la phrase est un palindrome (ignore espaces et majuscules)  

---

## 📝 Exercice 5 – Lecture et écriture de notes

- Lecture d’un fichier `notes.txt`  
- Calcul de la moyenne  
- Écriture du résultat dans `resultat.txt`  

**Exemple `notes.txt` :**
12.5
17
9.5
14
15
10

**Résultat attendu :**
La moyenne des notes est : 13.0


---

## 📝 Exercice 6 – Gestion des exceptions

- Division de deux nombres  
- Gestion des erreurs : `ZeroDivisionError`, `ValueError`  
- Bloc `finally` pour indiquer la fin  

---

## 📝 Exercice 7 – Classe `Etudiant` (POO)

- Attributs : nom, matricule, notes  
- Méthodes : `calculer_moyenne()`, `afficher_infos()`  
- Création et affichage de plusieurs objets `Etudiant`  

---

## 📝 Exercice 8 – Algorithmes : tri et recherche

- Tri à bulles (`tri_bulles(liste)`) vs tri Python (`sorted()`)  
- Recherche linéaire (`recherche_lineaire(liste, valeur)`) vs Python (`list.index()`)  
- Mesure du temps d’exécution avec `time`  

---

## 📝 Exercice 9 – Gestion des salaires CSV

- Lecture du fichier `employes.csv`  
- Calcul du salaire moyen par département  
- Génération du rapport `rapport.txt`  

**Exemple `employes.csv` :**
```csv
nom,departement,salaire
Kodjo,Informatique,3500
Affi,Marketing,3000
Tchila,Informatique,4200
Farid,Marketing,2900
Assana,RessourcesHumaines,3200

Exemple rapport.txt généré :
RAPPORT DES SALAIRES PAR DÉPARTEMENT
----------------------------------
Informatique : salaire moyen = 3850.00
Marketing : salaire moyen = 2950.00
RessourcesHumaines : salaire moyen = 3200.00

## 📝 TP10 – Mini application gestion des étudiants CSV

### Objectif

Créer une petite application Python permettant de gérer une liste d’étudiants, avec :

- Classe `Etudiant` avec calcul de moyenne  
- Ajout, lecture, affichage et enregistrement des étudiants  
- Gestion des notes au format CSV  
- Menu interactif pour naviguer dans l’application  

---

### 📌 Fonctionnalités

1. **Ajouter un étudiant**  
   - Demande le nom, le matricule et les notes (séparées par des virgules)  
   - Crée un objet `Etudiant` et l’ajoute à la liste  

2. **Afficher les statistiques**  
   - Affiche chaque étudiant avec son matricule et sa moyenne  
   - Calcule et affiche la moyenne générale de la classe  

3. **Enregistrer les étudiants dans un fichier CSV**  
   - Fichier par défaut : `etudiants.csv`  
   - Colonnes : Nom, Matricule, Notes (séparées par `;`)  

4. **Lire la liste depuis un fichier CSV**  
   - Permet de récupérer les étudiants déjà enregistrés  
   - Si le fichier n’existe pas, la liste sera vide  

5. **Quitter l’application**  

---

### 💻 Exemple de fichier CSV (`etudiants.csv`)

```csv
Nom,Matricule,Notes
kokou,ETU001,12.0;15.0;14.0
Affi,ETU002,12.0;10.0;15.0
Ama,ETU003,20.0;5.0;9.0

                          
