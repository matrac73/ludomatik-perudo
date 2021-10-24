import numpy as np
import random as rd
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

def decision(A,tir,enchereabattre):

    # Calcul des probabilités (mathieu)
    n = sum(A.de)
    m = A.de[A.jec]
    Tableau_proba = []
    for l in [1,2,3,4,5,6]:
        sous_Tableau_proba = []
        j = tir.count(l)
        for occurence in range (1,n+1):
            if l == 1 or 1 in A.de:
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

    # Calcul des probabilités (damien)
    nbtot=sum(A.de)
    tab=np.zeros((7,31))
    Nech=10000
    for exp in range(Nech):
        l=1*tir
        for k in range(nbtot-len(tir)):
            l.append(rd.randint(1,6))
        nb1,nb2,nb3,nb4,nb5,nb6=0,0,0,0,0,0
        for e in l:
            if e==1:
                nb1+=1
                nb2+=1
                nb3+=1
                nb4+=1
                nb5+=1
                nb6+=1
            elif e==2:
                nb2+=1
            elif e==3:
                nb3+=1
            elif e==4:
                nb4+=1
            elif e==5:
                nb5+=1
            else:
                nb6+=1
        tab[1,nb1]+=1/Nech
        tab[2,nb2]+=1/Nech
        tab[3,nb3]+=1/Nech
        tab[4,nb4]+=1/Nech
        tab[5,nb5]+=1/Nech
        tab[6,nb6]+=1/Nech


    # Affichage
    # print(f"tab : \n{np.round(np.array(tab[1:,:10]),3)}")
    # print(f"Tableau_proba : \n{np.round(np.array(Tableau_proba),3)}")

    
    # Affichage des probabilités conditionelles
    # fig = plt.figure(figsize=(8, 12), dpi=80) # regler la taille de la fenetre
    # fig.suptitle(f"Probabilités conditionelles avec le tirage : {tir}", fontsize=16)
    # for i in range(len(Tableau_proba)):
    #     plt.ylim((0,1)) # echelle
    #     plt.ylabel(str(i)) # numéro du dé
    #     plt.subplot(6, 1, i+1) # division du plot
    #     plt.plot([ii+1 for ii in range(len(Tableau_proba[i]))],Tableau_proba[i]) # plot des graphs
    #     plt.plot([ii+1 for ii in range(len(tab[1:,:10][i]))],tab[1:,:10][i]) # plot des graphs
    # plt.show()



    # Strategie
    nd=A.de[A.jec]
    encheremax='c'
    if nd==5:
        valeurmax=5/nbtot*tab[enchereabattre[0],enchereabattre[1]]+4/(nbtot-1)*(1-tab[enchereabattre[0],enchereabattre[1]])
        # print(f"tab : {tab}")
        # print(f"valeurmax : {valeurmax}")
    else:
        valeurmax=(nd+1)/(nbtot+1)*tab[enchereabattre[0],enchereabattre[1]]+(nd-1)/(nbtot-1)*(1-tab[enchereabattre[0],enchereabattre[1]])
        # print(f"tab : {tab}")
        # print(f"valeurmax : {valeurmax}")
    enchere='d'
    valeur=nd/(nbtot-1)*sum(tab[enchereabattre[0],0:enchereabattre[1]])+(nd-1)/(nbtot-1)*(1-sum(tab[enchereabattre[0],0:enchereabattre[1]]))
    # print(valeur)
    if valeur>valeurmax:
        valeurmax=valeur
        encheremax=enchere
    for i in range(1,7):
        for j in range(1,nbtot):
            if plushaut((i,j),enchereabattre):
                s=0
                for k in range(j+1,min(A.n,nbtot+1)):
                    s+=sum(tab[i,0:k])
                valeur=(nd-1)/(nbtot-1)*sum(tab[i,0:j])+nd/(nbtot-1)*(1-sum(tab[i,0:j]))+nd/(nbtot-1)*s
                if valeur>valeurmax:
                    valeurmax=valeur
                    encheremax=(i,j)
    return encheremax
