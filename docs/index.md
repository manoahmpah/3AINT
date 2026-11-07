# Manic Minelayers

**3AINT** est un projet Python qui implémente *Manic Minelayers*, un jeu de stratégie à deux joueurs, ainsi que plusieurs intelligences artificielles capables d'y jouer et de s'affronter en tournoi.

## Le jeu en bref

Deux joueurs contrôlent chacun un pion qui se déplace **comme un cavalier aux échecs** sur une grille (par défaut 5 × 10).

- Le joueur 1 se place sur la **première colonne**, le joueur 2 sur la **dernière**.
- À chaque déplacement, la case quittée devient un **obstacle permanent**.
- Le premier joueur qui **bloque complètement son adversaire** tout en ayant encore un coup possible gagne. Sinon, c'est un match nul.

Les règles détaillées sont dans [Règles du jeu](regles.md).

## Ce que contient le projet

| Élément | Description |
|---|---|
| Moteur de jeu | La classe [`ManicMinelayers`](reference/manicMinelayers.md) gère le plateau, les coups licites et la détection de fin de partie. |
| Interface graphique | Un menu et un plateau en **pygame** pour jouer à la souris. |
| IA | [Glouton](ia/glouton.md), [MinMax](ia/minmax.md) avec élagage alpha-bêta, [MCTS](ia/mcts.md) et un bot aléatoire. |
| Tournoi | Un [mode tournoi](tournoi.md) où toutes les IA s'affrontent, avec des statistiques par couple d'IA et sur l'influence du premier joueur, affichées à l'écran et dans le terminal, et exportées en JSON. |

## Démarrage rapide

```bash
uv sync
uv run 3aint
```

Voir [Installation](installation.md) pour le détail.

## Auteurs

Manoah, Antoine et Mathis.
