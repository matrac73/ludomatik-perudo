# ludomatik-perudo

Mes bots pour un tournoi de **Perudo** (le jeu de dés menteur, aussi appelé Dudo) entre programmes Python, en octobre 2021.

Chaque participant fournit un fichier `mon_programme.py` exposant une fonction `decision(plateau, tirage, enchere)`. À son tour, le bot voit ses propres dés, le nombre de dés de chaque joueur et l'enchère à battre, et doit répondre par une surenchère `(valeur, quantité)`, un « dudo » (`'d'`, je ne te crois pas) ou un « calza » (`'c'`, c'est exactement ça).

![Mon bot contre le bot de référence](resultats/Mathieu_vs_Gertrude.png)

## Stratégie

Le bot raisonne uniquement en probabilités, sans mémoire des tours précédents :

1. **Loi binomiale sur les dés cachés.** Avec `n` dés en jeu dont `m` sous mon gobelet, le nombre de dés adverses qui montrent une valeur donnée suit une loi binomiale de paramètre 1/3 (la valeur ou un paco, qui sert de joker) ou 1/6 (pour les pacos eux-mêmes, ou en manche « palifico »).
2. **Calza** si la probabilité que l'enchère soit *exactement* juste dépasse un seuil (`X_calza`).
3. **Surenchère** : parmi toutes les enchères légales plus hautes que l'enchère courante, choisir celle qui a la plus grande probabilité d'être vraie, à condition qu'elle dépasse un seuil `X`.
4. **Dudo** sinon.

Les seuils `X` et `X_calza` ont été réglés empiriquement en faisant jouer de nombreuses parties contre les bots de référence ; les courbes sont dans `resultats/`.

## Contenu

| Chemin | Contenu |
|---|---|
| `bots/Mathieu/` | Version finale envoyée au tournoi |
| `bots/versions/` | Versions intermédiaires (V0 à V2), avec options d'affichage des probabilités |
| `bots/Test/`, `bots/Perubot/` | Bancs d'essai et expérimentations |
| `resultats/` | Courbes de taux de victoire selon les seuils, et tableur des confrontations |

Le moteur de jeu et les bots de référence (« Raoul », qui surenchérit toujours de un, et « Gertrude », qui estime les probabilités par tirages aléatoires) étaient fournis par les organisateurs et ne sont pas inclus dans ce dépôt.

## Dépendances

Python 3, `numpy` et `matplotlib`.
