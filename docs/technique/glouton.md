# 2.7 — Joueur glouton

*Fichier : `src/aint3/glouton.py` — classe `Glouton`.*

## Principe

Un algorithme **glouton** construit une solution en faisant, à chaque étape, le choix qui paraît le meilleur **sur le moment**, sans jamais revenir en arrière ni anticiper la suite.

Appliqué au jeu : à chaque tour, le joueur glouton

1. essaie **chacun** de ses coups licites sur une copie de la partie ;
2. **évalue** la position obtenue juste après ce coup ;
3. joue le coup dont l'évaluation est la **plus grande**.

Il ne regarde **qu'un seul coup** : le sien. Il ne simule pas la réponse de l'adversaire. C'est l'équivalent d'un MinMax de profondeur 1.

## Fonction d'évaluation

L'évaluation est faite **après** notre coup, donc quand c'est à l'adversaire de jouer :

$$
\text{évaluer}(p) = \begin{cases}
+1000 & \text{si nous avons gagné} \\
-1000 & \text{si nous avons perdu} \\
0 & \text{si match nul} \\
|\text{coups}(\text{moi})| - k \cdot |\text{coups}(\text{adv})| & \text{sinon}
\end{cases}
$$

- **Terme `coups(moi)`** : on veut garder de la liberté pour ne pas être bloqué au tour suivant.
- **Terme `-k · coups(adv)`** : on veut réduire les options de l'adversaire. En occupant une case libre, notre pion peut retirer à l'adversaire un saut qui y menait. La case quittée était déjà occupée par notre pion : elle n'était pas accessible à l'adversaire et ne l'est toujours pas une fois devenue obstacle.
- **Victoire immédiate** : si notre coup laisse l'adversaire sans saut alors que nous en avons encore, `getWinner()` renvoie notre numéro et le coup vaut `+1000`. Le glouton ne rate donc **jamais une victoire en un coup**.
- **Suicide évité** : un coup qui nous laisse sans saut alors que l'adversaire en a vaut `-1000` (sauf s'il n'existe aucun autre coup).

Le choix de cette mesure est justifié dans [Heuristiques — mobilité](heuristiques.md#2-mobilite).

## Pseudo-code

```text
fonction meilleurCoup():            # jeu = la partie mémorisée par le joueur
    coups ← jeu.getLegalMoves()
    si coups = [] : renvoyer (None, None)
    meilleurs ← [] ; valeurMax ← aucune
    pour chaque coup dans coups :
        copie ← jeu.copy()
        copie.play(coup)
        v ← évaluer(copie)
        si valeurMax est aucune ou v > valeurMax :
            meilleurs ← [coup] ; valeurMax ← v
        sinon si v = valeurMax :
            ajouter coup à meilleurs
    renvoyer un élément de meilleurs tiré au hasard
```

Code correspondant :

```python
def meilleurCoup(self):
    coups = self.__game.getLegalMoves()
    if not coups: return None, None
    meilleurs, valeurMaxi = [], None
    for coup in coups:
        jeuNouveau = self.__game.copy()
        jeuNouveau.play(*coup)
        valeur = self.__evaluer(jeuNouveau)
        if valeurMaxi is None or valeur > valeurMaxi:
            meilleurs, valeurMaxi = [coup], valeur
        elif valeur == valeurMaxi:
            meilleurs.append(coup)
    return random.choice(meilleurs)
```

### Choix techniques

| Choix | Raison |
|---|---|
| Simulation sur `jeu.copy()` | la vraie partie n'est jamais modifiée pendant la réflexion ; pas besoin d'écrire une fonction d'annulation de coup |
| Liste `meilleurs` + `random.choice` | en cas d'égalité, le glouton ne joue pas toujours le premier coup de la liste : les parties varient, ce qui rend les statistiques du tournoi plus représentatives et le joueur moins prévisible |
| Constantes `VICTOIRE` / `DEFAITE` à ±1000 | toujours au-dessus de toute valeur heuristique (au plus ±8k) |
| Paramètre `k` | permet de régler le comportement (défensif ou agressif) sans changer le code |
| Méthode `jouer()` | raccourci qui calcule et joue le coup, pratique pour faire s'affronter des gloutons dans une boucle |

## Exemple déroulé

Plateau 5 × 10. Les deux joueurs se sont placés en `C1` et `C10`, puis ont sauté en `A2` et `A9` (les cases de départ sont devenues des obstacles `/`). C'est au **joueur 1 (`x`)** de jouer, avec `k = 1` :

```
A | |x| | | | | | |o| |
B | | | | | | | | | | |
C |/| | | | | | | | |/|
D | | | | | | | | | | |
E | | | | | | | | | | |
   1 2 3 4 5 6 7 8 9 10
```

Depuis `A2` = `(0, 1)`, seuls deux sauts sont licites. Le glouton simule chacun :

| Coup | Sauts de `x` après le coup | Sauts de `o` après le coup | Évaluation `moi - 1 × adv` |
|---|---|---|---|
| `(1, 3)` = B4 | 5 | 2 | **3** |
| `(2, 2)` = C3 | 7 | 2 | **5** ✅ |

Le glouton joue **C3** : depuis le centre du plateau, son cavalier garde 7 sauts possibles contre 5 sur le bord. *(Valeurs obtenues en exécutant la classe `Glouton` du projet.)*

### Phase de placement

Les mêmes règles s'appliquent au placement. L'adversaire n'étant pas encore posé, `coups(adv) = 0` et l'évaluation vaut simplement le nombre de sauts depuis la case choisie. Sur 5 lignes, depuis la colonne de départ : 2 sauts en ligne A ou E, 3 en ligne B ou D, **4 en ligne C**. Le glouton se place donc toujours au **milieu de sa colonne**, ce qui est aussi le choix le plus sûr.

## Complexité

Soit `b` le nombre de coups licites (`b ≤ 8` en déplacement, `b ≤ m` en placement).

| Étape | Coût par coup candidat |
|---|---|
| `copy()` | O(m·n) |
| `play()` | O(1) |
| `__evaluer()` (`getWinner` + 2 × `getMovesOf`) | O(1) |

**Total par décision : O(b · m·n)**, soit au plus 8 copies de 50 cases par défaut. Mesuré : environ **0,02 ms par coup**. C'est de très loin l'IA la plus rapide du projet, quelle que soit la taille du plateau.

**Mémoire : O(m·n)**, une seule copie vivante à la fois.

## Expériences

Parties jouées sur 5 × 10 avec le code du projet, **400 parties par confrontation**, en alternant qui commence :

| Confrontation | Victoires A | Victoires B | Nuls |
|---|---|---|---|
| Glouton (k=1) vs StupidBot | **320** (80 %) | 45 | 35 |
| Glouton (k=0) vs Glouton (k=1) | 146 | 169 | 85 |
| Glouton (k=0,5) vs Glouton (k=1) | 165 | 140 | 95 |
| Glouton (k=2) vs Glouton (k=1) | 157 | 145 | 98 |
| Glouton (k=3) vs Glouton (k=1) | 122 | **170** | 108 |

Lecture :

- Le glouton bat le joueur aléatoire dans **80 %** des parties : un seul coup d'anticipation suffit déjà à éviter la plupart des blocages.
- Entre `k = 0,5` et `k = 2`, les écarts restent dans la marge du hasard sur 400 parties : le comportement est **peu sensible** à `k` dans cette plage, ce qui justifie la valeur par défaut `k = 1`.
- Les extrêmes sont moins bons : `k = 0` ignore totalement l'adversaire, `k = 3` sacrifie sa propre mobilité pour gêner l'autre et finit plus souvent bloqué.
- Glouton contre glouton (`k = 1`, 400 parties), le **second joueur** gagne plus souvent : 199 victoires contre 121 au premier, et 80 nuls.

## Limites

- **Aucune anticipation** : le glouton ne voit pas qu'un coup attractif mène, deux ou trois tours plus tard, à une zone fermée où il sera bloqué. MinMax et MCTS corrigent ce défaut en explorant plus loin.
- **Évaluation locale** : la mobilité ne compte que les sauts immédiats et ignore la taille des zones atteignables, que mesure l'heuristique [territoire](heuristiques.md#3-territoire).
- **Exploitable** : un adversaire qui anticipe peut lui tendre des pièges, puisque le glouton maximise toujours le même critère à court terme.

En contrepartie, il est **instantané**, **simple à vérifier** et constitue une très bonne référence intermédiaire entre le joueur aléatoire et les IA de recherche.
