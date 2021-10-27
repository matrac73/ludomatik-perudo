import numpy as np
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
def decision(plateau, tirage, enchere):
    n = sum(plateau.de)
    m = plateau.de[plateau.jec]
    ## Calza
    X_calza = 0.85
    # if len(plateau.de) > 3:
    #     X_calza = 0.85
    # elif len(plateau.de) > 2:
    #     X_calza = 0.75
    # elif len(plateau.de) > 1:
    #     X_calza = 0.65
    # else :
    #     X_calza = 0.6
    k = enchere[1]
    j = tirage.count(enchere[0])
    if enchere[0] == 1 or 1 in plateau.de :
        try:
            proba_calza = (5**(n-m-(k-j)))/(6**(n-m))*(np.math.factorial(n-m)/np.math.factorial(k-j)/np.math.factorial(n-m-(k-j)))
        except:
            pass
    else:
        try:
            proba_calza = (2**(n-m-(k-j)))/(3**(n-m))*(np.math.factorial(n-m)/np.math.factorial(k-j)/np.math.factorial(n-m-(k-j)))
        except:
            pass
    try:
        if proba_calza > X_calza:
            print(X_calza)
            return 'c'
    except:
        pass
    Tableau_proba = []
    for l in [1,2,3,4,5,6]:
        sous_Tableau_proba = []
        j = tirage.count(l)
        for occurence in range (1,n+1):
            if l == 1 or 1 in plateau.de:
                try:
                    proba = sum([(5**(n-m-i))/(6**(n-m))*(np.math.factorial(n-m)/np.math.factorial(i)/np.math.factorial(n-m-i)) for i in range(occurence-j,n-m+1)])
                    sous_Tableau_proba.append(proba)
                except:
                    sous_Tableau_proba.append(1)
            elif l != 1:
                try:
                    proba = sum([(2**(n-m-i))/(3**(n-m))*(np.math.factorial(n-m)/np.math.factorial(i)/np.math.factorial(n-m-i)) for i in range(occurence-j,n-m+1)])
                    sous_Tableau_proba.append(proba)
                except:
                    sous_Tableau_proba.append(1)
        Tableau_proba.append(sous_Tableau_proba)
    X = 0.3
    i_max = -1
    j_max = -1
    proba_max = 0
    for i in range(6):
        for j in range(n):
            if len(plateau.de) > 3:
                if plushaut((i+1,j+1),enchere) and Tableau_proba[i][j] >= proba_max and Tableau_proba[i][j] > X:
                    proba_max = Tableau_proba[i][j]
                    i_max = i+1
                    j_max = j+1
            else :
                if plushaut((i+1,j+1),enchere) and Tableau_proba[i][j] > proba_max and Tableau_proba[i][j] > X:
                    proba_max = Tableau_proba[i][j]
                    i_max = i+1
                    j_max = j+1
    if i_max == -1:
        return 'd'
    else:
        return (i_max,j_max)