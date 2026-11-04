# Architecture

Tout le code se trouve dans le paquet `src/aint3/`.

```mermaid
flowchart TD
    main["__init__.py<br/>menu (home) + main()"] --> game["game.py<br/>Game : partie 1 contre 1"]
    main --> tournoi["tournoi.py<br/>Tournoi"]
    game --> gui["manicMinelayersGUI.py<br/>affichage pygame"]
    tournoi --> gui
    gui --> moteur["manicMinelayers.py<br/>ManicMinelayers : règles"]
    game --> joueurs
    tournoi --> joueurs
    subgraph joueurs [Joueurs]
        humain["humain.py"]
        stupid["stupidBot.py"]
        glouton["glouton.py"]
        minmax["minMax.py"]
        mcts["MCTS.py"] --> sommet["sommet.py"]
    end
    joueurs --> moteur
```

## Modules

| Fichier | Rôle |
|---|---|
| `__init__.py` | Point d'entrée `main()` (commande `3aint`) et menu d'accueil pygame. |
| `game.py` | Classe `Game` : orchestre une partie entre deux joueurs choisis par leur nom et affiche l'écran de fin. |
| `manicMinelayers.py` | Classe `ManicMinelayers` : plateau, coups licites, fin de partie, copie. Indépendante de pygame. |
| `manicMinelayersGUI.py` | Affichage du plateau avec pygame. |
| `humain.py` | Joueur humain (clics souris). |
| `stupidBot.py` | Bot qui joue un coup au hasard. |
| `glouton.py` | IA gloutonne (un coup d'avance). |
| `minMax.py` | IA MinMax avec élagage alpha-bêta et trois heuristiques. |
| `MCTS.py`, `sommet.py` | IA Monte Carlo Tree Search et nœuds de son arbre. |
| `tournoi.py` | Tournoi « toutes contre toutes » entre les IA. |

## Principe de séparation

Le moteur `ManicMinelayers` ne connaît ni pygame ni les joueurs. Les IA reçoivent une partie, la **copient** (`copy()`) pour simuler des coups sans modifier l'original, puis renvoient le coup choisi sous la forme d'un tuple `(ligne, colonne)`.

## Noms des joueurs

Dans `Game` et dans le menu, chaque joueur est désigné par une chaîne :

`humain`, `stupidbot`, `glouton`, `minmax_mobilite`, `minmax_territoire`, `mcts`.
