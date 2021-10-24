import numpy as np
import matplotlib.pyplot as plt

def plushaut(ne,e):
    if ne[0]==e[0] and ne[1]>e[1]:
        return True
    elif e[0]==1:
        if ne[1]>=2*e[1]+1:
            return True
        else:
            return False
    else:
        if (ne[0]>e[0] and ne[1]>=e[1]) or (ne[0]>1 and ne[1]>e[1]):
            return True
        elif ne[0]==1 and ne[1]>=(e[1]+1)//2:
            return True
        return False

def decision(plateau, tirage, enchere, verb_info=False, verb_proba=False, graph_proba=False):

    n = sum(plateau.de) # le nombre de dés en jeu au total
    m = plateau.de[plateau.jec] # le nombre de dés sous notre gobelet

    # Infos à notre portée
    if verb_info:
        print(f"Palteau : {plateau}")
        print(f"liste des pseudos des joueurs de la partie en cours : {plateau.identite}")
        print(f"nombre de joueurs de la partie en cours : {plateau.n}")
        print(f"liste du nombre de dés encore en possession de chacun des joueurs : {plateau.de}")
        print(f"nombre de joueurs possédant encore au moins un dé : {plateau.nbencoreencourse}")
        print(f"numéro (compris entre 0 et plateau.n-1 ) du joueur qui a fait la première enchère de ce tour : {plateau.debtour}")
        print(f"numéro (compris entre 0 et plateau.n-1 ) du joueur à qui c’est au tour de parler : {plateau.jec}")
        print(f"liste de liste, avec pour i entre 0 et plateau.n-1 , le ième élément de cette liste étant la liste des enchères effectuées par le joueur i au cours de ce tour : {plateau.ench}")
        print(f"tirage : {tirage}")
        print(f"enchere : {enchere}\n")
    
    # Calcul de toutes les probabilitées conditionelles
    
    Tableau_proba = []
    Tableau_proba_calza = []
    for l in [1,2,3,4,5,6]:
        sous_Tableau_proba = []
        sous_Tableau_proba_calza = []
        j = tirage.count(l)
        for occurence in range (1,n+1):
            if l == 1 or 1 in plateau.de: # on mise en paco ou on est en palifico
                try:
                    liste_proba = [(5**(n-m-i))/(6**(n-m))*(np.math.factorial(n-m)/np.math.factorial(i)/np.math.factorial(n-m-i)) for i in range(occurence-j,n-m+1)]
                    proba = sum(liste_proba)
                    if verb_proba:
                        print(f"probabilité que le jeu contienne {occurence} dés du type {l} : {round(proba,3)}")
                    sous_Tableau_proba.append(round(proba,3))
                except:
                    sous_Tableau_proba.append(1)
                try:
                    liste_proba = [(5**(n-m-i))/(6**(n-m))*(np.math.factorial(n-m)/np.math.factorial(i)/np.math.factorial(n-m-i)) for i in range(occurence-j,n-m+1)]
                    proba_calza = liste_proba[0]
                    sous_Tableau_proba_calza.append(round(proba_calza,3))
                except:
                    sous_Tableau_proba_calza.append(0)
            elif l != 1: # on est dans le cas standard
                try:
                    liste_proba = [(2**(n-m-i))/(3**(n-m))*(np.math.factorial(n-m)/np.math.factorial(i)/np.math.factorial(n-m-i)) for i in range(occurence-j,n-m+1)]
                    proba = sum(liste_proba)
                    if verb_proba:
                        print(f"probabilité que le jeu contienne {occurence} dés du type {l} ou 1 : {round(proba,3)}")
                    sous_Tableau_proba.append(round(proba,3))
                except:
                    sous_Tableau_proba.append(1)
                try:
                    liste_proba = [(2**(n-m-i))/(3**(n-m))*(np.math.factorial(n-m)/np.math.factorial(i)/np.math.factorial(n-m-i)) for i in range(occurence-j,n-m+1)]
                    proba_calza = liste_proba[0]
                    sous_Tableau_proba_calza.append(round(proba_calza,3))
                except:
                    sous_Tableau_proba_calza.append(0)
        Tableau_proba.append(sous_Tableau_proba)
        Tableau_proba_calza.append(sous_Tableau_proba_calza)
    # print(Tableau_proba_calza)

    Tableau_proba = np.array(Tableau_proba, dtype=object)
    Tableau_proba_calza = np.array(Tableau_proba_calza, dtype=object)
    if verb_proba:
        print("\nTableau_proba :")
        print(Tableau_proba)

    if graph_proba:
        # Affichage des probabilités conditionelles
        fig = plt.figure(figsize=(8, 12), dpi=80) # regler la taille de la fenetre
        fig.suptitle(f"Probabilités conditionelles avec le tirage : {tirage}", fontsize=16)
        for i in range(len(Tableau_proba)):
            plt.ylim((0,1)) # echelle
            plt.ylabel(str(i)) # numéro du dé
            plt.subplot(6, 1, i+1) # division du plot
            plt.plot([ii+1 for ii in range(len(Tableau_proba[i]))],Tableau_proba[i]) # plot des graphs
            plt.plot([ii+1 for ii in range(len(Tableau_proba_calza[i]))],Tableau_proba_calza[i]) # plot des graphs
        plt.show()

    # Strategie
    # Trouver la probabilité maximale jouable inferieur à X

    X = 0.3
    X_calza = 0.85

    i_max = -1
    j_max = -1
    proba_max = 0
    for i in range(6):
        for j in range(n):
            if plushaut((i+1,j+1),enchere) and Tableau_proba[i][j] >= proba_max and Tableau_proba[i][j] > X:
                proba_max = Tableau_proba[i][j]
                i_max = i+1
                j_max = j+1

    if Tableau_proba_calza[enchere[0]-1][enchere[1]-1] > X_calza:
        return 'c'
    elif i_max == -1:
        if verb_proba:
            print(f"Il n'existe pas d'enchère plausible avec une probabilité d'occurence superieure à {X}")
            print(f"Dudo !")
        return 'd'
    else:
        if verb_proba:
            print(f"L'enchère plausible avec une probabilité d'occurence superieure à {X} la plus probable est {j_max} dés de type {i_max}")
            print(f"Cette probabilité d'occurence est : {proba_max}")
        return (i_max,j_max)