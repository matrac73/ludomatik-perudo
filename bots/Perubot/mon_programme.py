import numpy as np
import matplotlib.pyplot as plt
import marshal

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

def winner(sous_partie):
    return 1

def decision(plateau, tirage, enchere):

    chemin='C:/Users/Mathieu/Documents/Code/Python/ludomatik' # à remplacer par le bon chemin
    historique = marshal.load(open(chemin+"/historique", 'rb'))
    print(np.array(historique[len(historique)-1][3]))

    if enchere[1]==30:
        return 'd'
    else:
        return (enchere[0],enchere[1]+1)