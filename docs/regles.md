# Règles du jeu

## Le plateau

Une grille de `m` lignes et `n` colonnes (5 × 10 par défaut). Chaque case peut contenir :

| Valeur | Signification | Symbole console |
|---|---|---|
| `0` | Case libre | (espace) |
| `1` | Pion du joueur 1 | `x` |
| `2` | Pion du joueur 2 | `o` |
| `3` | Obstacle (case déjà visitée) | `/` |

## Phase de placement

1. Le **joueur 1** pose son pion sur une case libre de la **première colonne**.
2. Le **joueur 2** pose son pion sur une case libre de la **dernière colonne**.

## Phase de déplacement

Les joueurs jouent à tour de rôle. Un pion se déplace **comme un cavalier aux échecs** : deux cases dans une direction puis une case perpendiculairement, soit 8 sauts possibles au maximum.

```
. X . X .
X . . . X
. . C . .
X . . . X
. X . X .
```

Un saut n'est valide que si la case d'arrivée est **dans la grille** et **libre**. La case que le pion quitte devient un **obstacle permanent**.

## Fin de partie

La partie est évaluée au moment où un joueur doit jouer :

- s'il a encore au moins un coup, la partie continue ;
- s'il est bloqué mais que son adversaire peut encore jouer, **l'adversaire gagne** ;
- si les deux joueurs sont bloqués, c'est un **match nul**.

Dans le code, `ManicMinelayers.getWinner()` renvoie `None` (partie en cours), `0` (nul), `1` ou `2` (gagnant).
