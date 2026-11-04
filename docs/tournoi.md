# Tournoi

Le mode tournoi (`tournoi.py`) fait s'affronter toutes les IA deux à deux, pour comparer leur force et mesurer l'**avantage du premier joueur**.

## Participants

| Nom dans le tournoi | IA |
|---|---|
| `MCTS` | MCTS (paramètres par défaut) |
| `stupideBot` | Coup aléatoire |
| `glouton` | Glouton |
| `minMax_mobilite` | MinMax, heuristique mobilité |
| `minMax_territoire` | MinMax, heuristique territoire |

## Déroulement

- Chaque paire d'IA joue `nbParties` parties (10 par défaut) sur un plateau `m × n` (5 × 10 par défaut).
- L'ordre est **alterné** à chaque partie : chaque IA commence la moitié du temps.
- La **première partie** de chaque confrontation est affichée à l'écran, les suivantes sont jouées sans affichage pour aller plus vite.
- Si une IA renvoie un coup invalide, le premier coup licite est joué à sa place.

## Statistiques

Pour chaque IA, le tournoi compte les victoires, défaites et nuls, au total et selon qu'elle a commencé ou non. L'écran final affiche :

1. les **scores** de chaque IA ;
2. pour chaque IA, une ligne *avantage du premier joueur* : `oui` si elle gagne plus souvent en commençant, `non` dans le cas contraire, `neutre` en cas d'égalité.

## Lancer un tournoi

Depuis le menu (`uv run 3aint` → **Tournoi**), ou en Python :

```python
from aint3.tournoi import Tournoi

stats = Tournoi(nbParties=20, m=5, n=10).run()
print(stats["glouton"])
```
