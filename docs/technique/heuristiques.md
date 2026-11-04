# Heuristiques

Une heuristique estime la qualité d'une position **non terminale**, quand l'IA ne peut pas calculer jusqu'à la fin de la partie. Toutes les évaluations sont données **du point de vue du joueur de l'IA** (`moi`) : plus la valeur est grande, meilleure est la position pour lui.

## Pourquoi la mobilité est le bon indicateur

Dans *Manic Minelayers*, on perd exactement quand on n'a **plus aucun coup** alors que l'adversaire en a encore. Le nombre de coups disponibles est donc directement lié à la condition de défaite :

- un joueur avec beaucoup de sauts possibles est loin d'être bloqué ;
- un adversaire avec 1 ou 2 sauts est proche de l'être ;
- chaque coup ajoute un obstacle, donc la mobilité totale ne fait que diminuer au cours de la partie.

## 1. Utilité (positions terminales)

Utilisée dès que la partie est finie, avant toute heuristique.

| Résultat | Glouton | MinMax |
|---|---|---|
| Victoire | `+1000` | `1000 + profondeur` |
| Nul | `0` | `0` |
| Défaite | `-1000` | `-1000 - profondeur` |

**Pourquoi 1000 ?** Aucune heuristique ne peut atteindre cette valeur (au plus 8 sauts, au plus m·n cases de territoire) : une victoire certaine est donc toujours préférée à une simple « bonne position », et une défaite toujours évitée.

**Pourquoi ajouter la profondeur (MinMax) ?** `profondeur` est la profondeur *restante*. Une victoire trouvée tôt dans l'arbre (profondeur restante grande) vaut plus qu'une victoire lointaine : l'IA gagne le plus vite possible. Pour une défaite, `-1000 - profondeur` rend une défaite rapide plus mauvaise qu'une défaite tardive : l'IA résiste le plus longtemps possible, ce qui laisse à l'adversaire l'occasion de se tromper.

## 2. Mobilité

$$
h_{\text{mob}} = |\text{coups}(\text{moi})| - k \cdot |\text{coups}(\text{adv})|
$$

- Utilisée par le **Glouton** (`k = 1` par défaut) et par **MinMax** en mode `"mobilite"` (`k = 2` par défaut).
- `k` règle l'équilibre **défense / attaque** : `k < 1` privilégie ses propres options, `k > 1` privilégie la réduction des options adverses.
- Valeurs possibles : de `-8k` à `+8`.
- **Coût : O(1)**, deux appels à `getMovesOf`, d'où sa rapidité.
- **Limite** : elle ne regarde qu'un saut plus loin. Une case avec 4 sauts possibles peut mener dans une zone fermée, ce que la mobilité ne voit pas.

## 3. Territoire

On calcule, pour chaque joueur, la distance en sauts de cavalier vers toutes les cases libres atteignables par un **parcours en largeur (BFS)**, puis on compte qui arrive le premier :

$$
h_{\text{terr}} = \sum_{c \,\in\, \text{cases atteignables}} \begin{cases} +1 & \text{si } d_{\text{moi}}(c) < d_{\text{adv}}(c) \\ -1 & \text{si } d_{\text{adv}}(c) < d_{\text{moi}}(c) \\ 0 & \text{sinon} \end{cases}
$$

Une case inatteignable pour un joueur a une distance infinie (`math.inf`). Les cases des deux pions sont exclues.

```text
fonction distances(depart):
    dist ← {depart: 0} ; file ← [depart]
    tant que file non vide :
        (x, y) ← défiler
        pour chaque saut (dx, dy) :
            (i, j) ← (x+dx, y+dy)
            si (i, j) dans la grille, libre et non visité :
                dist[(i, j)] ← dist[(x, y)] + 1 ; enfiler (i, j)
    renvoyer dist
```

- **Idée** : une case que j'atteins avant l'adversaire est une case que je pourrai occuper ; c'est une estimation de l'**espace vital** de chacun. En fin de partie, quand les deux joueurs sont séparés par les obstacles, celui qui a le plus grand territoire survit le plus longtemps et gagne.
- Le BFS garantit des distances **minimales** : le premier passage sur une case se fait par le plus court chemin.
- **Coût : O(m·n)** par appel (chaque case est visitée au plus une fois, 8 voisins chacune), deux BFS par évaluation.
- **Limite** : plus coûteuse que la mobilité, donc moins de nœuds explorés à temps égal ; et elle ignore que les cases deviennent des obstacles une fois traversées.

## 4. Mixte

$$
h_{\text{mixte}} = w_{\text{mob}} \cdot h_{\text{mob}} + w_{\text{terr}} \cdot h_{\text{terr}} \qquad (w_{\text{mob}} = 1,\; w_{\text{terr}} = 2)
$$

Combine la vision **locale et immédiate** de la mobilité (éviter d'être bloqué au prochain coup) et la vision **globale** du territoire (contrôler l'espace). Le territoire a un poids plus fort car il reflète mieux l'issue en fin de partie. C'est l'heuristique par défaut de `MinMax`.

## Récapitulatif

| Heuristique | Utilisée par | Coût | Voit | Ne voit pas |
|---|---|---|---|---|
| Utilité | toutes | O(1) | victoire / défaite / nul | — |
| Mobilité | Glouton, MinMax `mobilite` | O(1) | risque de blocage immédiat | zones fermées, long terme |
| Territoire | MinMax `territoire` | O(m·n) | répartition de l'espace | cases consommées en route |
| Mixte | MinMax `mixte` (défaut) | O(m·n) | les deux | coût double par feuille |

Le MCTS n'utilise **pas** d'heuristique : il remplace l'évaluation par des simulations aléatoires jusqu'à la fin de la partie.
