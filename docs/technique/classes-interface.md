# Classes — interface et orchestration

## `home`

*Fichier : `src/aint3/__init__.py`* — menu d'accueil, lancé par `main()` (commande `3aint`).

| Attribut | Type | Description |
|---|---|---|
| `__game` | `Game \| None` | partie lancée depuis le menu |

| Méthode | Description |
|---|---|
| `run()` | boucle pygame (fenêtre 800 × 600). Page `home` : boutons **1 contre 1** et **Tournoi**. Page `1v1` : deux champs de saisie pour `m` et `n` (chiffres uniquement, 3 caractères max), deux colonnes de sélection des joueurs, boutons **Valider** et **Retour**. Valider vérifie que `m` et `n` sont des entiers strictement positifs puis crée et lance un `Game`. |
| `_draw_button(screen, font, text, bounds)` *(statique)* | dessine un rectangle et centre le texte dedans |

Variables locales importantes de `run()` : `players` (noms des joueurs proposés), `selected_players` (indice choisi pour chaque joueur), `board_sizes` (texte saisi pour `m` et `n`), `page` (page affichée), `notice` (message d'erreur ou d'information).

---

## `Game`

*Fichier : `src/aint3/game.py`* — orchestre une partie 1 contre 1 avec affichage.

| Attribut | Type | Description |
|---|---|---|
| `__game` | `ManicMinelayersGUI` | fenêtre et partie |
| `__possiblesPlayersTypes` | `dict[str, lambda]` | fabrique : nom → constructeur du joueur (chaque joueur reçoit la partie) |
| `__player1`, `__player2` | joueur | instances créées depuis les noms |
| `__playerToPlay` | `int` | numéro du joueur courant |
| `__player` | joueur | instance du joueur courant |

| Méthode | Description |
|---|---|
| `__init__(player1, player2, m=5, n=10)` | crée la fenêtre et les deux joueurs (noms insensibles à la casse) |
| `checkIfGameIsOver()` | délègue à `ManicMinelayers.isOver()` |
| `changeCurrentPlayer()` | relit le joueur courant dans la partie et renvoie l'instance correspondante |
| `run()` | boucle de jeu à 60 images/s : appelle `Humain.getMove()` à chaque clic, interroge l'IA sinon, joue le coup s'il est valide, change de joueur, redessine. En fin de partie, affiche un panneau « PARTIE TERMINÉE » avec le résultat ; **Échap** ou la fermeture de la fenêtre quittent. |

---

## `ManicMinelayersGUI`

*Fichier : `src/aint3/manicMinelayersGUI.py`* — affichage du plateau.

| Attribut | Type | Description |
|---|---|---|
| `__game` | `ManicMinelayers` | partie affichée |
| `__screen` | `pygame.Surface` | fenêtre de `100·n × 100·m` pixels (une case = 100 px) |
| `__clock` | `pygame.time.Clock` | régulation de la fréquence d'affichage |
| `__whiteKnight`, `__blackKnight` | `pygame.Surface` | images des cavaliers, chargées et redimensionnées **une seule fois** à la construction |

| Méthode | Description |
|---|---|
| `__init__(m=5, n=10)` | initialise pygame, la fenêtre, les images et une nouvelle partie |
| `display()` | dessine un damier, le cavalier noir (joueur 1), le blanc (joueur 2) et les obstacles en rouge |
| `getGame`, `getScreen`, `getClock` *(propriétés)* | renvoient la partie, la fenêtre et l'horloge |

---

## `Tournoi`

*Fichier : `src/aint3/tournoi.py`* — voir aussi [Tournoi](../tournoi.md).

| Attribut | Type | Défaut | Description |
|---|---|---|---|
| `__nbParties` | `int` | `10` | parties par confrontation |
| `__m`, `__n` | `int` | `5`, `10` | taille du plateau |
| `__game` | `ManicMinelayersGUI` | — | fenêtre de la partie affichée (recréée pour la première partie de chaque paire) |

| Méthode | Description |
|---|---|
| `run()` | fait jouer chaque paire d'IA `nbParties` fois en alternant qui commence, affiche la première partie de chaque paire, met à jour `stats` et affiche l'écran de résultats. Renvoie `stats`. |
| `obtenir_coup(joueur, jeu)` *(fonction locale)* | interroge l'IA selon son type ; si le coup renvoyé n'est pas licite, joue le premier coup licite |
