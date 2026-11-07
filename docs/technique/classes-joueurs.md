# Classes — joueurs

Tous les joueurs produisent un coup `(i, j)` pour la partie en cours. Comme l'exige le sujet, **chaque joueur contient une instance de `ManicMinelayers`** (attribut privé `__game`, donnée au constructeur) : la méthode qui choisit le coup lit l'état courant de cette partie et ne prend donc pas la partie en paramètre. Tous exposent la même méthode `getMove()`, qui renvoie le coup `(i, j)` choisi, ou `(None, None)` s'il n'y en a pas : `Game` et `Tournoi` interrogent donc tous les joueurs de la même façon (seul `Humain` n'est appelé que lors d'un clic).

| Classe | Construction |
|---|---|
| `Humain` | `Humain(jeu)` |
| `StupidBot` | `StupidBot(jeu)` |
| `Glouton` | `Glouton(jeu, joueur)` (ou `jouer()` qui joue directement le coup) |
| `MinMax` | `MinMax(jeu, joueur, ...)` |
| `MCTS` | `MCTS(jeu, ...)` |

Aucun de ces coups n'est joué automatiquement : `Game` et `Tournoi` appellent ensuite `jeu.play(i, j)` (sauf `Glouton.jouer()`). Les recherches (`MinMax`, `Glouton`, `MCTS`) travaillent sur des copies (`copy()`) : la partie mémorisée n'est jamais modifiée pendant la réflexion.

---

## `Humain`

*Fichier : `src/aint3/humain.py`*

| Attribut | Type | Défaut | Description |
|---|---|---|---|
| `__game` | `ManicMinelayers` | — | partie en cours |
| `__tailleCase` | `int` | `100` | taille d'une case en pixels (celle de `ManicMinelayersGUI`) |

| Méthode | Retour | Description |
|---|---|---|
| `__init__(jeu, tailleCase=100)` | — | mémorise la partie et la taille des cases |
| `getClickedPos()` | `tuple[int, int]` | position de la souris en pixels, inversée en `(y_pixel, x_pixel)` pour correspondre à l'ordre `(ligne, colonne)` |
| `getTileClicked()` | `tuple[int, int]` | case cliquée : division entière par `tailleCase` |
| `getMove()` | `tuple[int,int] \| (None, None)` | coup choisi à la souris : la case cliquée si elle fait partie des coups licites de la partie, sinon `(None, None)` |
| `getGame`, `getTailleCase` *(propriétés)*, `setGame(jeu)` | | accesseurs et mutateur |

`Game` appelle `getMove()` à chaque clic et ne joue que si un coup licite est renvoyé.

---

## `StupidBot`

*Fichier : `src/aint3/stupidBot.py`*

| Attribut | Type | Description |
|---|---|---|
| `__game` | `ManicMinelayers` | partie observée |

| Méthode | Retour | Description |
|---|---|---|
| `__init__(game)` | — | mémorise la partie |
| `getMove()` | `tuple[int, int] \| tuple[None, None]` | un coup licite tiré uniformément au hasard (`randrange`) ; `(None, None)` s'il n'y en a aucun |

Sert de référence minimale : toute IA doit le battre nettement.

---

## `Glouton`

*Fichier : `src/aint3/glouton.py`* — détaillé dans [2.7 — Joueur glouton](glouton.md).

| Attribut | Type | Défaut | Description |
|---|---|---|---|
| `VICTOIRE` *(classe)* | `int` | `1000` | valeur d'une position gagnée |
| `DEFAITE` *(classe)* | `int` | `-1000` | valeur d'une position perdue |
| `NUL` *(classe)* | `int` | `0` | valeur d'un nul |
| `__game` | `ManicMinelayers` | — | partie en cours |
| `__joueur` | `int` | — | numéro du joueur contrôlé |
| `__k` | `float` | `1` | poids de la mobilité adverse |

| Méthode | Retour | Description |
|---|---|---|
| `__init__(jeu, joueur, k=1)` | — | mémorise la partie, le joueur et le coefficient |
| `__evaluer(jeu)` | `float` | évalue une copie de la position **après** notre coup : ±1000 / 0 si la partie est finie, sinon `coups(moi) - k × coups(adv)` |
| `getMove()` | `tuple[int,int] \| (None, None)` | simule chaque coup licite de la partie sur une copie, garde ceux de meilleure évaluation et en tire un au hasard ; `(None, None)` s'il n'y a aucun coup |
| `jouer()` | `bool` | joue directement `getMove()` sur la partie ; `False` si aucun coup |
| `getGame()`, `getJoueur()`, `getK()` | | accesseurs (méthodes, avec parenthèses) |
| `setGame(jeu)`, `setJoueur(n)`, `setK(k)` | | mutateurs |

---

## `MinMax`

*Fichier : `src/aint3/minMax.py`* — algorithme dans [Algorithmes](algorithmes.md#minmax-avec-elagage-alpha-beta), heuristiques dans [Heuristiques](heuristiques.md).

| Attribut | Type | Défaut | Description |
|---|---|---|---|
| `VICTOIRE` / `DEFAITE` / `NUL` *(classe)* | `int` | `1000` / `-1000` / `0` | bornes de l'utilité |
| `HEURISTIQUES` *(classe)* | `tuple[str, ...]` | `("mobilite", "territoire", "mixte")` | heuristiques autorisées |
| `__game` | `ManicMinelayers` | — | partie réelle (jamais modifiée : la recherche part d'une copie) |
| `__joueur` | `int` | — | joueur maximisant |
| `__profondeurMax` | `int` | `6` | profondeur de recherche |
| `__typeHeuristique` | `str` | `"mixte"` | heuristique utilisée aux feuilles |
| `__poidsMobilite` | `float` | `1` | poids de la mobilité (mode mixte) |
| `__poidsTerritoire` | `float` | `2` | poids du territoire (mode mixte) |
| `__k` | `float` | `2` | poids de la mobilité adverse |

Le constructeur et `setTypeHeuristique` lèvent `ValueError` si l'heuristique n'est pas dans `HEURISTIQUES`.

| Méthode | Retour | Description |
|---|---|---|
| `__utilite(jeu, profondeur)` | `int` | valeur d'une position terminale, corrigée par la profondeur restante |
| `__mobilite(jeu)` | `float` | `coups(moi) - k × coups(adv)` |
| `__distances(jeu, depart)` | `dict` | parcours en largeur : distance en sauts depuis `depart` vers chaque case libre atteignable |
| `__territory(jeu)` | `int` | cases strictement plus proches de moi − cases strictement plus proches de l'adversaire |
| `__heuristics(jeu)` | `float` | aiguillage vers l'heuristique choisie |
| `__minMax(jeu, profondeur, alpha, beta)` | `(valeur, coup)` | recherche récursive avec élagage |
| `getMove()` | `tuple` | lance `__minMax` à `profondeurMax` sur une copie de la partie ; `(None, None)` si la partie est finie |
| `getGame`, `getJoueur`, `getProfondeurMax`, `getTypeHeuristique` | | propriétés |
| `setGame`, `setJoueur`, `setProfondeurMax`, `setTypeHeuristique` | | mutateurs |

---

## `MCTS`

*Fichier : `src/aint3/MCTS.py`* — algorithme dans [Algorithmes](algorithmes.md#mcts).

| Attribut | Type | Défaut | Description |
|---|---|---|---|
| `__game` | `ManicMinelayers` | — | partie réelle (jamais modifiée par la recherche) |
| `__maxIterations` | `int` | `1000` | itérations maximales par coup |
| `__temperature` | `float` | `1.4` | constante d'exploration `c` d'UCT |
| `__maxTime` | `float \| None` | `None` | limite de temps par coup (secondes) |
| `__root` | `Sommet \| None` | `None` | racine de l'arbre du coup en cours |
| `__iterations` | `int` | `0` | itérations effectuées au dernier coup |

| Méthode | Retour | Description |
|---|---|---|
| `__selection()` | `Sommet` | descend depuis la racine via `bestChild` tant que le nœud est entièrement déployé et non terminal |
| `__expansion(sommet)` | `Sommet` | crée un enfant (`deploy`) ou renvoie le nœud s'il est terminal |
| `__simulation(sommet)` | `int` | partie aléatoire jusqu'à la fin sur une copie ; renvoie le gagnant |
| `__backpropagation(sommet, resultat)` | — | met à jour `N`/`U` du nœud jusqu'à la racine |
| `__bestMove()` | `tuple` | coup de l'enfant de la racine le plus visité |
| `__mcts()` | `tuple` | boucle principale (itérations ou temps) |
| `getMove()` | `tuple` | coup choisi, `(None, None)` si la partie est finie ; **ne joue pas** le coup |
| accesseurs | | `getGame`, `getMaxIterations`, `getTemperature`, `getMaxTime`, `getIterations` (propriétés) et les `set…` correspondants |

---

## `Sommet`

*Fichier : `src/aint3/sommet.py`* — nœud de l'arbre MCTS (champs décrits dans [Structures de données](structures.md#larbre-de-recherche-du-mcts)).

| Méthode | Retour | Description |
|---|---|---|
| `__init__(game, move=None, parent=None)` | — | calcule `__player` (celui qui vient de jouer) et la liste des coups inexplorés |
| `get_jeu()`, `getParent()`, `getN()`, `getU()`, `getMove()`, `getPlayer()` | | accesseurs |
| `getChildrens()` | `list[Sommet]` | **copie** de la liste des enfants (protège l'encapsulation) |
| `getWinner()` / `isFinished()` | | délèguent à la partie du nœud |
| `isFullyDeployed()` | `bool` | plus aucun coup inexploré |
| `__addChild(child)` | — | ajoute l'enfant et retire son coup des inexplorés |
| `deploy()` | `Sommet` | tire un coup inexploré au hasard, le joue sur une copie, crée et renvoie l'enfant |
| `updateStatistics(gagnant)` | — | `N += 1` ; `U += 1` si `gagnant == __player`, `+0.5` si nul |
| `__ucb(temperature)` | `float` | `U/N + c·√(ln N_parent / N)` ; `+∞` si jamais visité |
| `bestChild(temperature)` | `Sommet` | enfant de score UCT maximal |
