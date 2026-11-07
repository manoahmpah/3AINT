<div align="center">

---

## Aperçu


https://github.com/user-attachments/assets/195296e0-680d-49eb-94c3-ca8ec39f76c1


Si la vidéo ne s'affiche pas : [voir image/README/1794066544967.mp4](image/README/1794066544967.mp4).

## Le jeu

Deux joueurs contrôlent chacun un pion qui se déplace **comme un cavalier aux échecs** sur une grille de `m × n` cases (5 × 10 par défaut).

1. Le joueur 1 place son pion dans la **première colonne**, le joueur 2 dans la **dernière**.
2. Chacun joue à son tour. La case quittée devient un **obstacle permanent** (une mine).
3. Un joueur qui ne peut plus bouger alors que son adversaire peut encore jouer **perd**. Si les deux sont bloqués, c'est un **match nul**.

Règles détaillées : [docs/regles.md](docs/regles.md).

## Les IA

| IA                  | Principe                                                                                                             |
| ------------------- | -------------------------------------------------------------------------------------------------------------------- |
| **MinMax**    | Recherche à profondeur 6 avec élagage alpha-bêta, trois heuristiques : *mobilité*, *territoire* et *mixte* |
| **MCTS**      | Monte-Carlo Tree Search (1000 itérations)                                                                           |
| **Glouton**   | Choisit le coup qui donne la meilleure position immédiate                                                           |
| **StupidBot** | Joue un coup au hasard, sert de référence                                                                          |

Explications et choix techniques : [docs/ia/](docs/ia/index.md).

## Résultats du tournoi

Les 6 IA s'affrontent deux à deux, sur 100 parties par couple, sur un plateau 5 × 10. L'IA qui commence alterne à chaque partie. Le classement se fait aux points : 1 par victoire, 0,5 par nul.

| Rang | IA                | Victoires | Nuls | Défaites | Points |
| :--: | ----------------- | :-------: | :--: | :-------: | :----: |
|  1  | MCTS              |    325    | 107 |    68    | 378,5 |
|  2  | MinMax mixte      |    321    |  91  |    88    | 366,5 |
|  3  | MinMax territoire |    302    | 112 |    86    |  358  |
|  4  | MinMax mobilité  |    150    | 166 |    184    |  233  |
|  5  | Glouton           |    88    |  83  |    329    | 129,5 |
|  6  | StupidBot         |    22    |  25  |    453    |  34,5  |

Méthode et statistiques détaillées : [docs/tournoi.md](docs/tournoi.md).

## Jouer sans installer Python

Sous Windows, téléchargez **`3AINT.exe`** depuis la [dernière release](https://github.com/manoahmpah/3AINT/releases/latest) et double-cliquez dessus.

L'exécutable n'est pas signé. Si Windows SmartScreen affiche un avertissement, cliquez sur **Informations complémentaires**, puis **Exécuter quand même**.

## Installation depuis les sources

Le projet utilise [uv](https://docs.astral.sh/uv/) et Python 3.13 (3.12 minimum).

**1. Installer uv** s'il n'est pas déjà présent (`uv --version`) :

```powershell
# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**2. Installer Python et les dépendances**, depuis la racine du projet :

```bash
uv python install 3.13
uv sync
```

## Utilisation

```bash
uv run 3aint
```

Le menu propose deux modes :

- **1 contre 1** : choisissez chaque joueur (humain ou IA) et la taille du plateau.
- **Tournoi** : toutes les IA s'affrontent automatiquement.

Pour lancer un tournoi sans interface graphique :

```bash
uv run 3aint tournoi --parties 100 --sans-affichage
```

| Option               | Défaut       | Rôle                                                   |
| -------------------- | ------------- | ------------------------------------------------------- |
| `--parties`        | `100`       | parties par couple d'IA                                 |
| `-m`, `-n`       | `5`, `10` | taille du plateau                                       |
| `--delai`          | `300`       | pause en ms entre deux coups affichés                  |
| `--sans-affichage` | —            | pas de fenêtre, résultats dans le terminal et en JSON |

Les résultats sont enregistrés dans `resultats/tournoi_<date>.json`.

## Tests

```bash
uv run pytest
```

## Structure du projet

```
3AINT/
├── src/aint3/
│   ├── __init__.py             # menu principal et point d'entrée (commande 3aint)
│   ├── manicMinelayers.py      # moteur et règles du jeu
│   ├── manicMinelayersGUI.py   # affichage pygame du plateau
│   ├── game.py                 # déroulement d'une partie
│   ├── humain.py               # joueur humain
│   ├── stupidBot.py            # IA aléatoire
│   ├── glouton.py              # IA gloutonne
│   ├── minMax.py               # IA MinMax et ses heuristiques
│   ├── MCTS.py                 # IA Monte-Carlo Tree Search
│   ├── sommet.py               # nœud de l'arbre MCTS
│   ├── tournoi.py              # tournoi entre IA
│   └── images/                 # sprites des cavaliers
├── tests/                      # tests pytest
├── docs/                       # documentation MkDocs (publiée sur GitHub Pages)
├── resultats/                  # résultats des tournois (JSON)
├── .github/workflows/docs.yml  # déploiement de la documentation
├── mkdocs.yml                  # configuration de la documentation
├── pyproject.toml              # dépendances et commande 3aint
└── uv.lock                     # versions figées des dépendances
```

## Auteurs

**Manoah**, **Antoine** et **Mathis**
