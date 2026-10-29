from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.humain import Humain
from aint3.MCTS import MCTS
from aint3.minMax import MinMax
from time import sleep
import pygame

class Tournoi:
    def __init__(self):
        pass
        

    def run(self):
        fabricants = {
            "minMax1": lambda: MinMax(1),
            "minMax2": lambda: MinMax(2),
            "MCTS": MCTS,
            "stupideBot": lambda: None,
        }
        stats = {nom: {"victoires": 0, "defaites": 0, "nulles": 0,
                   "victoires_en_commencant": 0,
                   "defaites_en_commencant": 0,
                   "nulles_en_commencant": 0,
                   "victoires_sans_commencer": 0,
                   "defaites_sans_commencer": 0,
                   "nulles_sans_commencer": 0}
                 for nom in fabricants}

        def obtenir_coup(joueur, jeu):
            cases = [(i, j) for i, ligne in enumerate(jeu.getBoard)
                     for j, valeur in enumerate(ligne) if valeur == 0]
            if not cases:
                return None
            if joueur is None:
                return cases[0]
            if isinstance(joueur, MinMax):
                coup = joueur.meilleurCoup(jeu)
            else:
                coup = joueur.jouer()
            return tuple(coup) if coup is not None and tuple(coup) in cases else cases[0]

        def resultat(jeu):
            for nom in ("getWinner", "getGagnant", "winner", "gagnant"):
                valeur = getattr(jeu, nom, None)
                valeur = valeur() if callable(valeur) else valeur
                if valeur in (1, 2):
                    return valeur
            return None

        noms = list(fabricants)
        for indice, nom_a in enumerate(noms):
            for nom_b in noms[indice + 1:]:
                for partie in range(100):
                    self.game = ManicMinelayersGUI()
                    joueurs = [fabricants[nom_a](), fabricants[nom_b]()]
                    joueur = partie % 2
                    gagnant = None
                    jeu = self.game.getGame

                    for _ in range(jeu.getM * jeu.getN):
                        for evenement in pygame.event.get():
                            if evenement.type == pygame.QUIT:
                                return stats
                        coup = obtenir_coup(joueurs[joueur], jeu)
                        if coup is None:
                            break
                        jeu.play(*coup)
                        gagnant = resultat(jeu)
                        self.game.display()
                        pygame.display.update()
                        if gagnant in (1, 2):
                            break
                        joueur = 1 - joueur
                        self.game.clock.tick(60)

                    if gagnant in (1, 2):
                        vainqueur = (nom_a, nom_b)[gagnant - 1]
                        perdant = nom_b if vainqueur == nom_a else nom_a
                        stats[vainqueur]["victoires"] += 1
                        stats[perdant]["defaites"] += 1
                        if gagnant - 1 == partie % 2:
                            stats[vainqueur]["victoires_en_commencant"] += 1
                            stats[perdant]["defaites_sans_commencer"] += 1
                        else:
                            stats[vainqueur]["victoires_sans_commencer"] += 1
                            stats[perdant]["defaites_en_commencant"] += 1
                    else:
                        stats[nom_a]["nulles"] += 1
                        stats[nom_b]["nulles"] += 1
                        commencant = (nom_a, nom_b)[partie % 2]
                        autre = nom_b if commencant == nom_a else nom_a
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
            police = titre if indice in (0, 5) else texte
            rendu = police.render(ligne, True, (255, 255, 255))
            ecran.blit(rendu, (20, y))
            y += 42 if indice in (0, 5) else 30
        pygame.display.flip()

        return stats
    