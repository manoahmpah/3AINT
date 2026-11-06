# Documentation technique

Cette partie décrit l'implémentation interne du projet : les **structures de données**, les **attributs et méthodes** de chaque classe et le **fonctionnement des algorithmes**. Les **heuristiques** et le **joueur glouton** (sous-partie 2.7) sont détaillés dans des pages dédiées.

| Page | Contenu |
|---|---|
| [Structures de données](structures.md) | Représentation du plateau, des coups, des positions, de l'arbre MCTS et des statistiques du tournoi. |
| [Classes — moteur](classes-moteur.md) | `ManicMinelayers`. |
| [Classes — joueurs](classes-joueurs.md) | `Humain`, `StupidBot`, `Glouton`, `MinMax`, `MCTS`, `Sommet`. |
| [Classes — interface et orchestration](classes-interface.md) | `Home`, `Game`, `ManicMinelayersGUI`, `Tournoi`. |
| [Algorithmes](algorithmes.md) | Génération des coups, détection de fin, MinMax alpha-bêta, MCTS, tournoi. |
| [Heuristiques](heuristiques.md) | Utilité, mobilité, territoire, mixte : définitions, justification et coût. |
| [2.7 — Joueur glouton](glouton.md) | Principe, pseudo-code, exemple déroulé, complexité, expériences et limites. |

## Conventions communes

- Un **joueur** est identifié par l'entier `1` ou `2`. L'adversaire de `p` est `(p % 2) + 1`.
- Une **case** est un tuple `(i, j)` : `i` est la ligne (de `0` à `m-1`), `j` la colonne (de `0` à `n-1`).
- Un **coup** est une case : la case où l'on pose le pion (placement) ou celle où l'on saute (déplacement).
- Les attributs sont **privés** (préfixe `__`, renommés par Python en `_Classe__attribut`) et exposés par des accesseurs `getX` / `setX`. Dans `ManicMinelayers`, `ManicMinelayersGUI`, `MinMax`, `MCTS` et `Humain`, les accesseurs sont des **propriétés** : on écrit `jeu.getBoard` sans parenthèses.
- Le résultat d'une partie suit toujours le même codage : `None` = en cours, `0` = nul, `1` / `2` = gagnant.
