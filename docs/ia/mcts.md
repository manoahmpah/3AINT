# MCTS — Monte Carlo Tree Search

Le MCTS construit progressivement un arbre de recherche en jouant de nombreuses **parties aléatoires** et en concentrant ses efforts sur les coups les plus prometteurs.

Chaque nœud de l'arbre est un `Sommet` (`sommet.py`), qui stocke un état de la partie, le coup qui y mène, le nombre de visites `N` et le score cumulé `U`.

## Les quatre étapes d'une itération

```mermaid
flowchart LR
    A[Sélection] --> B[Expansion] --> C[Simulation] --> D[Rétropropagation] --> A
```

1. **Sélection** : depuis la racine, on descend tant que le nœud est entièrement déployé, en choisissant l'enfant de meilleur score UCT.
2. **Expansion** : on ajoute un enfant correspondant à un coup encore inexploré, tiré au hasard.
3. **Simulation** : depuis ce nouvel enfant, on joue la partie au hasard jusqu'à la fin.
4. **Rétropropagation** : on remonte jusqu'à la racine en mettant à jour `N` et `U`. Un nœud gagne `1` si le joueur qui a joué le coup menant à ce nœud gagne, `0,5` en cas de nul.

Après toutes les itérations, le coup joué est celui de **l'enfant le plus visité** de la racine.

## Formule UCT

$$
\text{UCT}(x) = \frac{U(x)}{N(x)} + c \sqrt{\frac{\ln N(\text{parent})}{N(x)}}
$$

Le premier terme favorise l'**exploitation** (coups qui gagnent souvent), le second l'**exploration** (coups peu visités). `c` correspond au paramètre `temperature`.

## Paramètres

| Paramètre | Défaut | Rôle |
|---|---|---|
| `jeu` | — | La partie en cours (`ManicMinelayers`) |
| `iterations_max` | `1000` | Nombre maximal d'itérations par coup |
| `temperature` | `1.4` | Constante d'exploration `c` |
| `temps_max` | `None` | Temps maximal de réflexion en secondes (`None` = illimité) |

## Exemple

```python
from aint3.manicMinelayers import ManicMinelayers
from aint3.MCTS import MCTS

jeu = ManicMinelayers(5, 10)
ia = MCTS(jeu, iterations_max=2000, temps_max=1.0)
i, j = ia.getMove()
jeu.play(i, j)
```

!!! note
    `MCTS.getMove()` renvoie le coup choisi sans le jouer : c'est à l'appelant d'appeler `jeu.play(i, j)`.
