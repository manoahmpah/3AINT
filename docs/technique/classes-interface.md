# Classes — interface et orchestration

## `Home`

*Fichier : `src/aint3/__init__.py`* — menu d'accueil, lancé par `main()` (commande `3aint`). `main()` lance directement le tournoi en ligne de commande si on écrit `3aint tournoi [options]`.

| Attribut | Type | Description |
|---|---|---|
| `__game` | `Game \| None` | partie lancée depuis le menu |

| Méthode | Description |
|---|---|
| `run()` | boucle pygame (fenêtre 800 × 600). Page `home` : boutons **1 contre 1** et **Tournoi**. Page `tournoi` : trois champs de saisie (`m`, `n`, nombre de parties par couple, 100 par défaut), un bouton qui active ou non l'affichage de la première partie de chaque couple, boutons **Lancer** et **Retour** ; Lancer vérifie les valeurs puis crée et lance un `Tournoi`. Page `1v1` : deux champs de saisie pour `m` et `n` (chiffres uniquement, 3 caractères max), deux colonnes de sélection des joueurs, boutons **Valider** et **Retour**. Valider vérifie que `m` et `n` sont des entiers strictement positifs puis crée et lance un `Game`. |
| `__draw_running(screen, font, small_font)` *(statique)* | affiche « Tournoi en cours… » pendant le calcul |
| `__draw_button(screen, font, text, bounds)` *(statique)* | dessine un rectangle et centre le texte dedans |

Variables locales importantes de `run()` : `players` (noms des joueurs proposés), `selected_players` (indice choisi pour chaque joueur), `board_sizes` (texte saisi pour `m` et `n`), `tournoi_fields` (texte saisi pour `m`, `n` et le nombre de parties du tournoi), `show_games` (affichage des parties du tournoi), `page` (page affichée), `notice` (message d'erreur ou d'information).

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
| `__checkIfGameIsOver()` | délègue à `ManicMinelayers.isOver()` |
| `__changeCurrentPlayer()` | relit le joueur courant dans la partie et renvoie l'instance correspondante |
| `run()` | boucle de jeu à 60 images/s : appelle `getMove()` du joueur courant (lors d'un clic pour un `Humain`, à chaque image pour une IA), joue le coup s'il est valide, change de joueur, redessine. En fin de partie, affiche un panneau « PARTIE TERMINÉE » avec le résultat ; **Échap** ou la fermeture de la fenêtre quittent. |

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
| `__nbParties` | `int` | `100` | parties par couple d'IA |
| `__m`, `__n` | `int` | `5`, `10` | taille du plateau |
| `__afficher` | `bool` | `True` | affiche la première partie de chaque couple |
| `__delaiAffichage` | `int` | `300` | pause en ms entre deux coups affichés |
| `__dossierResultats` | `str \| None` | `"resultats"` | dossier du fichier JSON (`None` : pas d'export) |
| `__game` | `ManicMinelayersGUI \| None` | `None` | fenêtre de la partie affichée (recréée pour la première partie de chaque couple) |
| `__interrompu` | `bool` | `False` | vrai si la fenêtre a été fermée pendant le tournoi |
| `__fabricants` | `dict[str, lambda]` | — | nom de l'IA → constructeur `(joueur, jeu) → IA` |
| `__statsParPaire` | `list[dict]` | `[]` | statistiques de chaque couple (voir [Tournoi](../tournoi.md#statistiques-produites)) |
| `__statsParIA` | `dict[str, dict[str, int]]` | `{}` | bilan de chaque IA, en commençant / sans commencer |

| Méthode | Description |
|---|---|
| `run()` | fait jouer chaque couple d'IA `nbParties` fois en alternant qui commence, affiche la progression dans le terminal, exporte les résultats et affiche l'écran final. Renvoie `getStatsParPaire`. |
| `__jouerPartie(premier, second, afficher)` | joue une partie (dans la GUI avec pause entre les coups si `afficher`) ; renvoie le gagnant, ou `None` si la fenêtre est fermée |
| `__obtenirCoup(joueur, jeu)` *(statique)* | demande le coup au joueur via `getMove()` ; lève `RuntimeError` si le coup n'est pas licite |
| `__enregistrerResultat(paire, premier, second, gagnant)` | met à jour les compteurs du couple et des deux IA |
| `__attendre(duree)` | pause en ms en continuant à lire les événements ; `False` si la fenêtre est fermée |
| `resume()` | texte des tableaux de résultats (par couple, par IA, influence du premier joueur) |
| `__exporter()` | écrit `tournoi_<date>.json` (paramètres, statistiques par couple et par IA) |
| `__afficherResultats()` | écran pygame des résultats, jusqu'à la fermeture de la fenêtre |
| `getStatsParPaire`, `getStatsParIA`, `getNbParties`, `getInterrompu` *(propriétés)* | accesseurs (les statistiques sont renvoyées sous forme de copies) |

`lancerDepuisLigneDeCommande(arguments)` *(fonction du module)* lit les options `--parties`, `-m`, `-n`, `--delai` et `--sans-affichage`, puis lance un `Tournoi`.
