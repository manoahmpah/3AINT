# Tournoi

Le mode tournoi (`tournoi.py`) répond à la partie **2.8 — Concours** du sujet. Il fait s'affronter **chaque couple d'IA** sur un grand nombre de parties (100 par défaut), établit les statistiques de chaque affrontement et mesure l'**influence du joueur qui commence**.

## Participants

| Nom dans le tournoi | IA |
|---|---|
| `MCTS` | MCTS (1000 itérations, température 1,4) |
| `StupidBot` | Coup aléatoire |
| `Glouton` | Glouton (partie 2.7) |
| `MinMax_mobilite` | MinMax, profondeur 6, heuristique mobilité (première heuristique) |
| `MinMax_territoire` | MinMax, profondeur 6, heuristique territoire (seconde heuristique) |
| `MinMax_mixte` | MinMax, profondeur 6, heuristique mixte (bonus : heuristique supplémentaire) |

Avec 6 IA, il y a 6 × 5 / 2 = **15 couples**, ce qui couvre toutes les confrontations demandées par le sujet (MinMax h1 contre Stupid Bot, Stupid Bot contre Glouton, MCTS contre MinMax h2, etc.).

## Déroulement

- Chaque couple (A, B) joue `nbParties` parties sur un plateau `m × n` (5 × 10 par défaut).
- L'IA qui commence **alterne** à chaque partie : A commence les parties paires, B les impaires. Chaque IA commence donc la moitié des parties, ce qui permet de séparer la force d'une IA de l'avantage (ou du désavantage) de commencer.
- Si l'affichage est activé, la **première partie** de chaque couple est montrée dans la GUI avec une pause entre deux coups (300 ms par défaut), pour suivre l'enchaînement des coups. Le titre de la fenêtre indique qui joue les noirs (le joueur 1, qui commence) et les blancs. Les autres parties sont jouées sans affichage pour aller vite.
- Si une IA propose un coup illégal, le tournoi s'arrête avec une erreur plutôt que de jouer un coup à sa place, ce qui fausserait les statistiques.
- Fermer la fenêtre pendant une partie affichée interrompt le tournoi : les résultats partiels sont quand même affichés et enregistrés (`"interrompu": true` dans le JSON).

## Statistiques produites

**Par couple d'IA** (A contre B) :

| Champ | Signification |
|---|---|
| `victoires_a`, `victoires_b`, `nuls` | bilan de l'affrontement |
| `parties_a_commence`, `parties_b_commence` | nombre de parties où chaque IA a commencé |
| `victoires_a_en_commencant`, `victoires_b_en_commencant` | victoires obtenues en jouant en premier |
| `victoires_premier_joueur`, `victoires_second_joueur` | victoires du joueur qui commence / de celui qui joue en second, quelle que soit l'IA |

**Par IA** (tous adversaires confondus) : parties, victoires, défaites et nuls, au total et séparés en « en commençant » et « sans commencer ».

**Influence du premier joueur** : sur l'ensemble des parties, pourcentage de victoires du joueur qui commence, du second joueur et de nuls.

Ces résultats sont :

1. affichés dans le **terminal** au fur et à mesure (une ligne par couple, avec la durée) puis sous forme de tableaux ;
2. enregistrés dans le dossier `resultats/`, dans un fichier `tournoi_<date>.json` qui contient les paramètres, les statistiques par couple (`paires`) et par IA (`ia`) ;
3. affichés dans un **écran de résultats** pygame à la fin, quand une fenêtre est ouverte.

!!! note "MinMax contre MinMax"
    MinMax est déterministe : à position égale il joue toujours le même coup. Deux MinMax qui s'affrontent rejouent donc les deux mêmes parties (une par IA qui commence), et un 0 % / 100 % sur ce couple traduit l'avantage d'une ouverture précise plutôt qu'une statistique. Les couples impliquant `StupidBot`, `Glouton` (départage aléatoire) ou `MCTS` (simulations aléatoires) varient d'une partie à l'autre.

## Durée

Mesurée sur un plateau 5 × 10 : une partie dure de quelques millisecondes (Glouton contre StupidBot) à environ 1,5 s (MCTS contre MinMax). Les 15 couples × 100 parties prennent environ **15 minutes**. Pour un essai rapide, utiliser `--parties 10`.

## Lancer un tournoi

**Depuis le menu** : `uv run 3aint` → **Tournoi**. La page de réglages permet de choisir `m`, `n`, le nombre de parties par couple et d'activer ou non l'affichage de la première partie de chaque couple. Pendant le calcul, la progression s'affiche dans le terminal.

**En ligne de commande**, sans interface graphique (recommandé pour les 100 parties) :

```bash
uv run 3aint tournoi --parties 100 --sans-affichage
```

| Option | Défaut | Rôle |
|---|---|---|
| `--parties` | `100` | parties par couple d'IA |
| `-m`, `-n` | `5`, `10` | taille du plateau |
| `--delai` | `300` | pause en ms entre deux coups affichés |
| `--sans-affichage` | — | aucune fenêtre, résultats dans le terminal et les fichiers |

**En Python** :

```python
from aint3.tournoi import Tournoi

tournoi = Tournoi(nbParties=100, m=5, n=10, afficher=False)
tournoi.run()
print(tournoi.resume())                 # tableaux texte
paires = tournoi.getStatsParPaire       # liste de dictionnaires, un par couple
bilan = tournoi.getStatsParIA           # dictionnaire IA -> compteurs
```
