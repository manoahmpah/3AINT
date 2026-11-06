# Classes — moteur

## `ManicMinelayers`

*Fichier : `src/aint3/manicMinelayers.py`*

Représente une partie : le plateau, les pions, le joueur dont c'est le tour, et applique les règles. Elle ne dépend ni de pygame ni des joueurs, ce qui permet aux IA de la copier et de simuler des coups librement.

### Attributs

| Attribut | Type | Valeur initiale | Description |
|---|---|---|---|
| `__board` | `list[list[int]]` | matrice de `0` | plateau `m × n` (voir [codage](structures.md#le-plateau-matrice-dentiers)) |
| `__playerToPlay` | `int` | `1` | joueur qui doit jouer |
| `__nPlayers` | `int` | `0` | nombre de pions posés |
| `__m` | `int` | `m` | nombre de lignes |
| `__n` | `int` | `n` | nombre de colonnes |
| `__positions` | `list[tuple]` | `[(None, None), (None, None)]` | position de chaque pion |

### Méthodes privées

| Méthode | Retour | Description |
|---|---|---|
| `__init__(m, n)` | — | crée un plateau vide de `m` lignes et `n` colonnes |
| `__str__()` | `str` | affichage console : lignes `A`, `B`… , colonnes `1`…`n`, symboles `x`, `o`, `/` |
| `__movesOf(player)` | `list[tuple]` | sauts de cavalier du joueur `player` qui restent dans la grille et arrivent sur une case libre ; `[]` si le pion n'est pas posé |

### Méthodes publiques

| Méthode | Retour | Description |
|---|---|---|
| `put(i, j)` | `tuple[bool, str]` | **placement** : pose le pion du joueur courant en `(i, j)`. Valide seulement si moins de 2 pions sont posés, si `j` est la colonne attendue (`0` pour le premier, `n-1` pour le second) et si la case est libre. Renvoie `(False, message)` sinon. |
| `move(i, j)` | `bool` | **déplacement** : vérifie que `(i, j)` est un saut licite, marque l'ancienne case à `3`, déplace le pion et passe la main. |
| `play(i, j)` | `bool` | point d'entrée unique : appelle `put` en phase de placement, `move` ensuite. C'est la méthode utilisée par toutes les IA. |
| `getLegalMoves()` | `list[tuple]` | coups du joueur courant : `[]` si la partie est finie, cases libres de la bonne colonne en placement, sauts licites sinon. |
| `getStartingMoves()` | `list[tuple]` | cases libres de la colonne de placement du joueur courant. |
| `getMovesOf(player)` | `list[tuple]` | sauts licites d'un joueur quelconque (pas forcément celui qui doit jouer) ; utilisé par les heuristiques pour mesurer l'adversaire. |
| `doesThePlayerHaveAMove(player)` | `bool` | `True` si `player` a au moins un saut. |
| `getWinner()` | `int \| None` | `None` en cours, `0` nul, `1`/`2` gagnant (voir [algorithme](algorithmes.md#detection-de-fin-de-partie)). |
| `isOver()` | `bool` | `getWinner() is not None`. |
| `copy()` | `ManicMinelayers` | copie indépendante de l'état (voir ci-dessous). |

### Accesseurs (propriétés)

`getBoard`, `getPlayerToPlay`, `getNPlayers`, `getM`, `getN`, `getPositions` renvoient l'attribut correspondant. Ce sont des `@property` : on les lit sans parenthèses (`jeu.getPlayerToPlay`).

!!! note "Copie, pas référence"
    `getBoard` et `getPositions` renvoient une **copie profonde** (`copy.deepcopy`) des listes internes. Modifier la valeur renvoyée ne change donc pas la partie : seules `put`, `move` et `play` peuvent modifier le plateau, ce qui garantit l'encapsulation. Contrepartie : chaque appel coûte **O(m·n)**, il vaut mieux lire `getBoard` une fois et garder le résultat dans une variable locale.

### Détail de `copy()`

```python
new = ManicMinelayers.__new__(ManicMinelayers)   # pas d'appel à __init__
new.__board = [row[:] for row in self.__board]   # copie de chaque ligne
new.__positions = list(self.__positions)         # tuples immuables : copie superficielle suffisante
```

`__new__` évite de recréer un plateau vide qui serait aussitôt écrasé. Copier chaque ligne (et pas seulement la liste externe) est indispensable : sinon la copie et l'original partageraient les mêmes lignes et une simulation modifierait la vraie partie. Coût : **O(m·n)**.
