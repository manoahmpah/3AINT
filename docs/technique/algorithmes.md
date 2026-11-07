# Algorithmes

Notations : `m × n` taille du plateau, `b` facteur de branchement (nombre de coups licites, `b ≤ 8` en déplacement, `b ≤ m` en placement), `d` profondeur de recherche.

## Génération des coups

`__movesOf(player)` essaie les 8 vecteurs du cavalier depuis la position du joueur et garde les cases qui sont **dans la grille** et **libres** (`board[i][j] == 0`).

```text
fonction coupsDe(joueur):
    (x, y) ← position du joueur
    si non placé : renvoyer []
    renvoyer [(x+dx, y+dy) pour (dx, dy) dans SAUTS
              si 0 ≤ x+dx < m et 0 ≤ y+dy < n et board[x+dx][y+dy] = 0]
```

Coût : **O(1)** (8 essais), grâce à la position mémorisée dans `__positions`.

En phase de placement, `getStartingMoves()` parcourt la colonne de placement : **O(m)**.

## Jouer un coup

```text
fonction play(i, j):
    si nPlayers < 2 : put(i, j)        # placement
    sinon            : move(i, j)       # déplacement

fonction move(i, j):
    si (i, j) ∉ coupsDe(joueurCourant) : renvoyer Faux
    board[ancienne position] ← 3        # obstacle permanent
    board[i][j] ← joueurCourant
    position[joueurCourant] ← (i, j)
    joueurCourant ← adversaire
```

Coût : **O(1)**. Le plateau n'est jamais « annulé » : pour explorer, les IA travaillent sur des copies.

## Détection de fin de partie

```text
fonction getWinner():
    si nPlayers < 2 : renvoyer None
    si coupsDe(courant) ≠ [] : renvoyer None      # la partie continue
    si coupsDe(adversaire) ≠ [] : renvoyer adversaire
    renvoyer 0                                     # les deux sont bloqués
```

Cette fonction applique exactement la règle : le joueur bloqué perd **si son adversaire peut encore jouer**, sinon c'est nul. Coût : **O(1)**.

## MinMax avec élagage alpha-bêta

### Principe

MinMax construit l'arbre des parties possibles sur `d` demi-coups. Aux nœuds où joue l'IA (**Max**) on remonte la valeur maximale de ses enfants, aux nœuds de l'adversaire (**Min**) la valeur minimale. On suppose donc que l'adversaire joue toujours le coup le pire pour nous.

### Élagage alpha-bêta

- `α` : meilleure valeur déjà garantie pour Max sur le chemin courant.
- `β` : meilleure valeur déjà garantie pour Min.
- Dans un nœud Max, si une valeur `≥ β`, Min ne laissera jamais la partie arriver ici : on arrête d'explorer les frères (**coupure β**).
- Symétriquement dans un nœud Min avec `≤ α` (**coupure α**).

```text
fonction minMax(jeu, profondeur, α, β):
    si jeu terminé       : renvoyer utilite(jeu, profondeur), aucun
    si profondeur = 0    : renvoyer heuristique(jeu), aucun
    si c'est à moi de jouer :
        meilleur ← -∞
        pour chaque coup :
            v ← minMax(copie après coup, profondeur-1, α, β)
            si v > meilleur : meilleur, coupMax ← v, coup ; α ← max(α, v)
            si v ≥ β : renvoyer meilleur, coupMax        # coupure
        renvoyer meilleur, coupMax
    sinon : symétrique avec min et β
```

L'appel initial est `minMax(jeu, profondeurMax, -∞, +∞)`.

### Complexité

| | Temps | Mémoire |
|---|---|---|
| MinMax seul | O(b^d) nœuds | O(d · m·n) (une copie par niveau) |
| Avec alpha-bêta, meilleur cas | O(b^(d/2)) | idem |

Avec `b ≤ 8` et `d = 6` par défaut : au plus 8⁶ ≈ 262 000 feuilles sans élagage ; en pratique beaucoup moins, car les obstacles réduisent vite `b`.

Les heuristiques utilisées aux feuilles sont détaillées dans [Heuristiques](heuristiques.md).

## MCTS

### Principe

Plutôt qu'une heuristique, le MCTS estime la valeur d'un coup par la **proportion de victoires** obtenues dans des parties jouées au hasard, en concentrant progressivement les simulations sur les coups prometteurs.

### Une itération

```text
fonction mcts():
    racine ← Sommet(copie du jeu)
    tant que itérations < max (et temps < tempsMax) :
        s ← racine
        tant que s non terminal et entièrement déployé :      # 1. sélection
            s ← enfant de s maximisant UCT
        si s non terminal : s ← s.deploy()                    # 2. expansion
        r ← partie aléatoire depuis s jusqu'à la fin          # 3. simulation
        pour chaque nœud de s à la racine :                   # 4. rétropropagation
            N += 1 ; U += 1 si r = joueur du nœud, 0.5 si nul
    renvoyer coup de l'enfant de la racine ayant le plus grand N
```

### Formule de sélection UCT

$$
\text{UCT}(x) = \underbrace{\frac{U(x)}{N(x)}}_{\text{exploitation}} + c\,\underbrace{\sqrt{\frac{\ln N(\text{parent})}{N(x)}}}_{\text{exploration}}, \quad c = 1{,}4
$$

Le taux de victoire seul ferait toujours rejouer le même coup ; le second terme grandit pour les coups peu visités et garantit qu'ils seront réessayés. `c ≈ √2` est la valeur classique.

### Point clé : à qui appartient le score ?

Chaque nœud compte les victoires du **joueur qui a joué le coup menant à ce nœud** (`__player`). Ainsi, lors de la sélection, chaque joueur choisit l'enfant le plus favorable *pour lui*, ce qui reproduit l'alternance Max/Min sans changer de signe.

### Choix final

Le coup joué est celui de l'enfant **le plus visité**, et non celui de meilleur taux : un enfant visité 3 fois avec 3 victoires est moins fiable qu'un enfant visité 400 fois à 70 %.

### Complexité

Chaque itération coûte O(profondeur de l'arbre + longueur d'une partie × m·n pour la copie). Le temps total est contrôlé directement par `iterations_max` ou `temps_max`.

## Tournoi

```text
pour chaque couple (A, B) d'IA :
    pour partie de 0 à nbParties-1 :
        (premier, second) ← (A, B) si partie paire, sinon (B, A)    # alternance du premier joueur
        gagnant ← jouer la partie (affichée avec pause entre les coups si partie = 0)
        statistiques du couple : victoires de A / de B / nuls,
                                 victoires du premier joueur / du second joueur
        statistiques de A et de B : en commençant / sans commencer
afficher les tableaux (terminal + écran), exporter en JSON
```

Avec `k` IA, il y a `k(k-1)/2` couples, soit 15 pour les 6 IA et 1 500 parties avec `nbParties = 100`. Comme chaque IA d'un couple commence exactement la moitié des parties, comparer `victoires_premier_joueur` et `victoires_second_joueur` mesure l'influence du premier joueur indépendamment de la force des IA.
