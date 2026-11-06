# Structures de données

## Le plateau : matrice d'entiers

```python
self.__board: list[list[int]] = [[0 for _ in range(n)] for _ in range(m)]
```

Le plateau est une **liste de `m` listes de `n` entiers** (matrice ligne par ligne). L'accès à une case `board[i][j]` et sa modification se font en temps constant **O(1)**.

| Code | État de la case |
|---|---|
| `0` | libre |
| `1` | occupée par le pion du joueur 1 |
| `2` | occupée par le pion du joueur 2 |
| `3` | obstacle (case quittée par un pion) |

Exemple (5 × 10, après placement en `(2,0)` / `(2,9)` puis un saut de chaque joueur) :

```
        j=0 1 2 3 4 5 6 7 8 9
i=0   [ 0, 1, 0, 0, 0, 0, 0, 0, 2, 0 ]
i=1   [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
i=2   [ 3, 0, 0, 0, 0, 0, 0, 0, 0, 3 ]
i=3   [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
i=4   [ 0, 0, 0, 0, 0, 0, 0, 0, 0, 0 ]
```

**Pourquoi ce choix ?** Une seule matrice suffit à tester en O(1) si une case est jouable (`== 0`), et la copier coûte O(m·n), ce qui reste petit (50 cases par défaut). Les IA copient le plateau des milliers de fois : une structure plate, sans objets imbriqués, rend ces copies rapides (`[row[:] for row in board]`).

## Les positions des pions : liste de deux tuples

```python
self.__positions: list[tuple[int | None, int | None]] = [(None, None), (None, None)]
```

`positions[p - 1]` contient la case du joueur `p`, ou `(None, None)` tant qu'il n'est pas placé. Cette information est **redondante** avec le plateau, mais elle évite de parcourir les m·n cases pour retrouver un pion : la position est connue en O(1). Les tuples étant immuables, une copie superficielle de la liste (`list(positions)`) suffit lors de `copy()`.

## Les autres compteurs d'état

| Attribut | Type | Rôle |
|---|---|---|
| `__playerToPlay` | `int` | joueur dont c'est le tour (`1` ou `2`) |
| `__nPlayers` | `int` | nombre de pions déjà posés (`0`, `1` ou `2`) ; distingue la phase de placement (`< 2`) de la phase de déplacement |
| `__m`, `__n` | `int` | dimensions du plateau |

L'**état complet** d'une partie tient donc dans : la matrice, les deux positions, le joueur courant et `nPlayers`. C'est exactement ce que `copy()` duplique.

## Coups et listes de coups

- Un coup est un `tuple[int, int]`.
- Les coups licites sont renvoyés sous forme de `list[tuple[int, int]]` (au plus 8 en déplacement, au plus `m` en placement).
- Les 8 sauts du cavalier sont des **vecteurs de déplacement** constants :

```python
SAUTS = [(1, 2), (1, -2), (-1, 2), (-1, -2), (2, 1), (2, -1), (-2, 1), (-2, -1)]
```

Ajouter un vecteur à une position puis vérifier les bornes et la valeur de la case donne les coups licites en temps constant (8 essais).

## Parcours en largeur (heuristique territoire)

| Structure | Type | Rôle |
|---|---|---|
| `file` | `collections.deque` | file FIFO du parcours en largeur : `append` et `popleft` en O(1) (une `list` aurait un `pop(0)` en O(n)) |
| `dist` | `dict[tuple[int,int], int]` | distance minimale (en sauts) de la case de départ à chaque case atteinte ; sert aussi d'ensemble des cases déjà visitées (test `in` en O(1)) |

Les cases atteignables des deux joueurs sont combinées par **union d'ensembles** de clés : `dMoi.keys() | dAdv.keys()`.

## L'arbre de recherche du MCTS

L'arbre est une **structure chaînée récursive** : chaque nœud (`Sommet`) connaît son parent et ses enfants.

```mermaid
flowchart TD
    R["Sommet racine<br/>N=12, U=7"] --> A["coup (1,2)<br/>N=7, U=5"]
    R --> B["coup (3,2)<br/>N=4, U=2"]
    R --> C["coup (0,1)<br/>N=1, U=0"]
    A --> A1["coup (0,7)<br/>N=4"]
    A --> A2["coup (4,7)<br/>N=2"]
```

| Champ du `Sommet` | Type | Rôle |
|---|---|---|
| `__game` | `ManicMinelayers` | copie de la partie dans l'état de ce nœud |
| `__parent` | `Sommet \| None` | lien vers le parent (`None` pour la racine) : utilisé par la rétropropagation |
| `__childrens` | `list[Sommet]` | enfants déjà créés |
| `__unexploredMoves` | `list[tuple[int,int]]` | coups licites pas encore transformés en enfants ; vide ⇒ nœud entièrement déployé |
| `__N` | `int` | nombre de visites |
| `__U` | `float` | score cumulé (1 par victoire, 0,5 par nul) |
| `__move` | `tuple[int,int] \| None` | coup qui mène du parent à ce nœud |
| `__player` | `int` | joueur qui a joué `__move` |

L'arbre est reconstruit **à chaque coup** (nouvelle racine dans `__mcts`), il n'est pas réutilisé d'un coup à l'autre.

## Fabriques de joueurs : dictionnaires de lambdas

`Game` et `Tournoi` associent un nom à une **fonction de construction** :

```python
fabricants = {
    "glouton": lambda joueur, jeu: Glouton(jeu, joueur),
    "MCTS":    lambda joueur, jeu: MCTS(jeu),
    ...
}
```

Le dictionnaire permet de choisir un joueur à partir d'une chaîne (menu, tournoi) sans série de `if`, et la lambda retarde la création jusqu'au moment où l'on connaît le numéro du joueur et la partie.

## Statistiques du tournoi

**Par couple** : une liste de dictionnaires, un par couple (A, B), dans l'ordre où ils sont joués :

```python
statsParPaire: list[dict] = [
    {"ia_a": "MCTS", "ia_b": "StupidBot", "parties": 100,
     "victoires_a": 0, "victoires_b": 0, "nuls": 0,
     "parties_a_commence": 0, "parties_b_commence": 0,
     "victoires_a_en_commencant": 0, "victoires_b_en_commencant": 0,
     "victoires_premier_joueur": 0, "victoires_second_joueur": 0},
    ...
]
```

**Par IA** : un dictionnaire de dictionnaires :

```python
statsParIA: dict[str, dict[str, int]] = {
    "Glouton": {"parties": 0, "victoires": 0, "defaites": 0, "nuls": 0,
                "victoires_en_commencant": 0, "defaites_en_commencant": 0, "nuls_en_commencant": 0,
                "victoires_sans_commencer": 0, "defaites_sans_commencer": 0, "nuls_sans_commencer": 0},
    ...
}
```

Chaque compteur est incrémenté en O(1) à la fin de chaque partie. Ces structures ne contiennent que des chaînes et des entiers : elles s'écrivent directement en JSON avec `json.dump`.
