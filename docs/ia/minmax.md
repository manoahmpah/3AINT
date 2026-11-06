# MinMax

L'IA MinMax explore l'arbre des coups jusqu'à une profondeur donnée, en supposant que l'adversaire joue toujours au mieux. Elle utilise l'**élagage alpha-bêta** pour ne pas explorer les branches qui ne peuvent pas changer la décision.

## Algorithme

- Aux nœuds où c'est à **l'IA** de jouer, on garde la valeur **maximale**.
- Aux nœuds où c'est à **l'adversaire**, on garde la valeur **minimale**.
- On s'arrête quand la partie est finie (**utilité**) ou quand la profondeur atteint 0 (**heuristique**).
- `alpha` / `beta` bornent les valeurs déjà garanties : dès qu'une branche dépasse la borne, on la coupe.

## Utilité (positions terminales)

| Résultat | Valeur |
|---|---|
| Victoire | `1000 + profondeur` |
| Nul | `0` |
| Défaite | `-1000 - profondeur` |

L'ajout de la profondeur restante fait préférer **les victoires rapides** et **les défaites tardives**.

## Heuristiques

Choisies avec le paramètre `typeHeuristique` :

=== "mobilite"

    `coups(moi) - k × coups(adversaire)`

=== "territoire"

    Un parcours en largeur (BFS) calcule, pour chaque joueur, le nombre de sauts nécessaires pour atteindre chaque case libre. Une case compte `+1` si l'IA y arrive strictement plus vite, `-1` si c'est l'adversaire. Le score est la somme.

=== "mixte"

    `poidsMobilite × mobilité + poidsTerritoire × territoire`

## Paramètres

| Paramètre | Défaut | Rôle |
|---|---|---|
| `jeu` | — | Partie en cours (instance de `ManicMinelayers`) |
| `joueur` | — | Numéro du joueur (1 ou 2) |
| `profondeurMax` | `6` | Profondeur de recherche |
| `typeHeuristique` | `"mixte"` | `"mobilite"`, `"territoire"` ou `"mixte"` |
| `poidsMobilite` | `1` | Poids de la mobilité (mode mixte) |
| `poidsTerritoire` | `2` | Poids du territoire (mode mixte) |
| `k` | `2` | Poids de la mobilité adverse |

## Exemple

```python
from aint3.manicMinelayers import ManicMinelayers
from aint3.minMax import MinMax

jeu = ManicMinelayers(5, 10)
ia = MinMax(jeu, joueur=1, profondeurMax=4, typeHeuristique="territoire")
i, j = ia.meilleurCoup()
jeu.play(i, j)
```
