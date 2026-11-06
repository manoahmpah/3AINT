from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.MCTS import MCTS
from aint3.minMax import MinMax
from aint3.stupidBot import StupidBot
from aint3.glouton import Glouton
from aint3.manicMinelayers import ManicMinelayers
import pygame

class Tournoi:
    def __init__(self, nbParties: int = 10, m: int = 5, n: int = 10):
        self.__nbParties = nbParties
        self.__m = m
        self.__n = n
        self.__game = ManicMinelayersGUI(self.__m, self.__n)

    def run(self):
        fabricants = {
        "MCTS": lambda joueur, jeu: MCTS(jeu),
        "stupideBot": lambda joueur, jeu: StupidBot(jeu),
        "glouton": lambda joueur, jeu: Glouton(jeu, joueur),
        "minMax_mobilite": lambda joueur, jeu: MinMax(
            jeu,
            joueur,
            typeHeuristique="mobilite"
        ),
        "minMax_territoire": lambda joueur, jeu: MinMax(
            jeu,
            joueur,
            typeHeuristique="territoire"
        ),
        }
        stats = {nom: {"victoires": 0, "defaites": 0, "nulles": 0,
                   "victoires_en_commencant": 0,
                   "defaites_en_commencant": 0,
                   "nulles_en_commencant": 0,
                   "victoires_sans_commencer": 0,
                   "defaites_sans_commencer": 0,
                   "nulles_sans_commencer": 0}
                 for nom in fabricants}

        def obtenir_coup(joueur, jeu) -> tuple[int, int] | None:
            coups = jeu.getLegalMoves()
            if not coups:
                return None
            if isinstance(joueur, MinMax):
                coup = joueur.meilleurCoup()
            elif isinstance(joueur, MCTS):
                coup = joueur.play()
            elif isinstance(joueur, Glouton):
                coup = joueur.meilleurCoup()
            else:
                coup = joueur.getPos
            coup_tuple = tuple(coup)
            if len(coup_tuple) == 2:
                i, j = coup_tuple
                if isinstance(i, int) and isinstance(j, int) and (i, j) in coups:
                    return i, j
            return coups[0]

        noms = list(fabricants)
        for indice, nom_a in enumerate(noms):
            for nom_b in noms[indice + 1:]:
                for partie in range(self.__nbParties):
                    afficher = partie == 0

                    if afficher:
                        # nouvelle partie affichee pour chaque paire, sinon on reprendrait une partie deja finie
                        self.__game = ManicMinelayersGUI(self.__m, self.__n)
                        jeu = self.__game.getGame
                    else:
                        jeu = ManicMinelayers(self.__m, self.__n)

                    ordre = (nom_a, nom_b) if partie % 2 == 0 else (nom_b, nom_a)
                    joueurs = [fabricants[ordre[0]](1, jeu), fabricants[ordre[1]](2, jeu)]

                    while not jeu.isOver():
                        if afficher:
                            for evenement in pygame.event.get():
                                if evenement.type == pygame.QUIT:
                                    return stats

                        coup = obtenir_coup(joueurs[jeu.getPlayerToPlay - 1], jeu)

                        if coup is None:
                            break

                        jeu.play(*coup)

                        if afficher:
                            self.__game.display()
                            pygame.display.update()
                            self.__game.getClock.tick(60)

                    gagnant = jeu.getWinner()
                    if gagnant in (1, 2):
                        vainqueur = ordre[gagnant - 1]
                        perdant = ordre[2 - gagnant]
                        stats[vainqueur]["victoires"] += 1
                        stats[perdant]["defaites"] += 1
                        if gagnant == 1:
                            stats[vainqueur]["victoires_en_commencant"] += 1
                            stats[perdant]["defaites_sans_commencer"] += 1
                        else:
                            stats[vainqueur]["victoires_sans_commencer"] += 1
                            stats[perdant]["defaites_en_commencant"] += 1
                    else:
                        stats[nom_a]["nulles"] += 1
                        stats[nom_b]["nulles"] += 1
                        commencant, autre = ordre
                        stats[commencant]["nulles_en_commencant"] += 1
                        stats[autre]["nulles_sans_commencer"] += 1

        ecran = pygame.display.get_surface()
        if ecran is None:
            return stats

        lignes = ["Scores du tournoi"]
        for nom, score in stats.items():
            lignes.append(
                f"{nom}: {score['victoires']} victoires, "
                f"{score['defaites']} défaites, {score['nulles']} nulles"
            )

        titres = {0, len(lignes) + 1}
        lignes.extend(("", "Avantage du premier joueur"))
        for nom, score in stats.items():
            victoires_en_commencant = score["victoires_en_commencant"]
            victoires_sans_commencer = score["victoires_sans_commencer"]
            if victoires_en_commencant > victoires_sans_commencer:
                avantage = "oui"
            elif victoires_en_commencant < victoires_sans_commencer:
                avantage = "non"
            else:
                avantage = "neutre"
            lignes.append(
                f"{nom}: en commençant {victoires_en_commencant} victoire(s), "
                f"sans commencer {victoires_sans_commencer} victoire(s) "
                f"-> avantage: {avantage}"
            )

        ecran.fill((25, 25, 25))
        titre = pygame.font.Font(None, 36)
        texte = pygame.font.Font(None, 26)
        y = 20
        for indice, ligne in enumerate(lignes):
            police = titre if indice in titres else texte
            rendu = police.render(ligne, True, (255, 255, 255))
            ecran.blit(rendu, (20, y))
            y += 42 if indice in titres else 30
        pygame.display.flip()

        attente = True
        while attente:
            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    attente = False
            self.__game.getClock.tick(30)

        return stats
