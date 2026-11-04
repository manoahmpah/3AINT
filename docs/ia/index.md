# Intelligences artificielles

Le projet propose plusieurs adversaires, du plus simple au plus élaboré.

| IA | Fichier | Principe | Anticipation |
|---|---|---|---|
| StupidBot | `stupidBot.py` | Coup aléatoire parmi les coups licites | Aucune |
| [Glouton](glouton.md) | `glouton.py` | Meilleure position immédiate | 1 coup |
| [MinMax](minmax.md) | `minMax.py` | Exploration de l'arbre avec élagage alpha-bêta | `profondeurMax` coups (6 par défaut) |
| [MCTS](mcts.md) | `MCTS.py` | Simulations aléatoires guidées par UCT | Jusqu'à la fin de la partie (statistique) |

## Notion clé : la mobilité

Plusieurs IA utilisent la **mobilité**, c'est-à-dire le nombre de sauts disponibles pour un joueur. Comme perdre revient à n'avoir plus aucun coup, avoir plus de mobilité que l'adversaire est en général un avantage :

$$
\text{mobilité} = \text{coups}(\text{moi}) - k \times \text{coups}(\text{adversaire})
$$

Le coefficient `k` règle l'agressivité : plus il est grand, plus l'IA cherche à réduire les options de l'adversaire plutôt qu'à préserver les siennes.
