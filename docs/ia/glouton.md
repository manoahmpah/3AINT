# Glouton

Le joueur glouton choisit le coup qui donne **la meilleure position juste après l'avoir joué**, sans anticiper la réponse de l'adversaire.

## Algorithme

1. Récupérer tous les coups licites.
2. Pour chacun, copier la partie et jouer le coup.
3. Évaluer la position obtenue.
4. Garder le ou les coups de meilleure valeur ; en cas d'égalité, en tirer un **au hasard** pour varier les parties.

## Fonction d'évaluation

| Situation | Valeur |
|---|---|
| Victoire | `+1000` |
| Défaite | `-1000` |
| Match nul | `0` |
| Partie en cours | `coups(moi) - k × coups(adversaire)` |

## Paramètres

| Paramètre | Défaut | Rôle |
|---|---|---|
| `jeu` | — | Partie en cours (instance de `ManicMinelayers`) |
| `joueur` | — | Numéro du joueur (1 ou 2) |
| `k` | `1` | Poids de la mobilité adverse |

## Exemple

```python
from aint3.manicMinelayers import ManicMinelayers
from aint3.glouton import Glouton

jeu = ManicMinelayers(5, 10)
bots = {1: Glouton(jeu, 1), 2: Glouton(jeu, 2)}
while not jeu.isOver():
    bots[jeu.getPlayerToPlay].jouer()

print(jeu)
print("Gagnant :", jeu.getWinner())
```

## Limites

Le glouton est rapide, mais il tombe facilement dans des pièges qui ne se révèlent qu'après deux coups ou plus.
