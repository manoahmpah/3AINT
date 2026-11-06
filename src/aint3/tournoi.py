import argparse
import json
import os
import time
from datetime import datetime

import pygame

from aint3.manicMinelayers import ManicMinelayers
from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.MCTS import MCTS
from aint3.minMax import MinMax
from aint3.stupidBot import StupidBot
from aint3.glouton import Glouton


class Tournoi:
    """Fait s'affronter chaque couple d'IA sur nbParties parties et établit les statistiques (partie 2.8).

    - nbParties        : nombre de parties par couple d'IA (l'IA qui commence alterne à chaque partie)
    - m, n             : taille du plateau
    - afficher         : affiche la première partie de chaque couple dans la GUI (les autres sont jouées sans affichage) ;
                         l'écran des résultats s'affiche dès qu'une fenêtre pygame est ouverte
    - delaiAffichage   : pause (en ms) entre deux coups de la partie affichée, pour suivre l'enchaînement des coups
    - dossierResultats : dossier où est enregistré le fichier JSON des résultats (None = pas d'export)
    """
    def __init__(self, nbParties: int = 100, m: int = 5, n: int = 10, afficher: bool = True,
                 delaiAffichage: int = 300, dossierResultats: str | None = "resultats"):
        if nbParties <= 0:
            raise ValueError("nbParties doit être strictement positif")
        self.__nbParties: int                   = nbParties
        self.__m: int                           = m
        self.__n: int                           = n
        self.__afficher: bool                   = afficher
        self.__delaiAffichage: int              = delaiAffichage
        self.__dossierResultats: str | None     = dossierResultats
        self.__game: ManicMinelayersGUI | None  = None
        self.__interrompu: bool                 = False
        # nom de l'IA -> fonction (numero du joueur, partie) -> instance du joueur
        self.__fabricants = {
            "MCTS":              lambda joueur, jeu: MCTS(jeu),
            "StupidBot":         lambda joueur, jeu: StupidBot(jeu),
            "Glouton":           lambda joueur, jeu: Glouton(jeu, joueur),
            "MinMax_mobilite":   lambda joueur, jeu: MinMax(jeu, joueur, typeHeuristique="mobilite"),
            "MinMax_territoire": lambda joueur, jeu: MinMax(jeu, joueur, typeHeuristique="territoire"),
            "MinMax_mixte":      lambda joueur, jeu: MinMax(jeu, joueur, typeHeuristique="mixte"),
        }
        self.__statsParPaire: list[dict] = []
        self.__statsParIA: dict[str, dict[str, int]] = {}

    # == Déroulement d'une partie == #
    @staticmethod
    def __obtenirCoup(joueur, jeu: ManicMinelayers) -> tuple[int, int]:
        if isinstance(joueur, (MinMax, Glouton)):
            coup = joueur.meilleurCoup()
        elif isinstance(joueur, MCTS):
            coup = joueur.play()
        else:
            coup = joueur.getPos
        if tuple(coup) not in jeu.getLegalMoves():
            # on ne masque pas l'erreur : un coup illégal fausserait les statistiques
            raise RuntimeError(f"{type(joueur).__name__} a proposé un coup illégal : {coup}")
        return tuple(coup)

    def __attendre(self, duree: int) -> bool:
        # pause de duree ms en continuant à lire les événements ; False si la fenêtre est fermée
        fin = pygame.time.get_ticks() + duree
        while True:
            for evenement in pygame.event.get():
                if evenement.type == pygame.QUIT:
                    return False
            if pygame.time.get_ticks() >= fin:
                return True
            pygame.time.wait(10)

    @staticmethod
    def __fenetreOuverte() -> bool:
        return pygame.display.get_init() and pygame.display.get_surface() is not None

    def __jouerPartie(self, premier: str, second: str, afficher: bool) -> int | None:
        # renvoie le gagnant (0 nul, 1 premier joueur, 2 second joueur) ou None si la fenêtre est fermée
        if not afficher and self.__fenetreOuverte():
            # partie sans affichage mais fenêtre ouverte (lancement depuis le menu) : elle doit rester réactive
            if pygame.event.get(pygame.QUIT):
                return None
            pygame.event.pump()
        if afficher:
            self.__game = ManicMinelayersGUI(self.__m, self.__n)
            pygame.display.set_caption(f"Tournoi : {premier} (noir) contre {second} (blanc)")
            jeu = self.__game.getGame
            self.__game.display()
            pygame.display.update()
        else:
            jeu = ManicMinelayers(self.__m, self.__n)

        joueurs = (self.__fabricants[premier](1, jeu), self.__fabricants[second](2, jeu))
        while not jeu.isOver():
            jeu.play(*self.__obtenirCoup(joueurs[jeu.getPlayerToPlay - 1], jeu))
            if afficher:
                self.__game.display()
                pygame.display.update()
                if not self.__attendre(self.__delaiAffichage):
                    return None
        if afficher and not self.__attendre(4 * self.__delaiAffichage):
            return None
        return jeu.getWinner()

    # == Statistiques == #
    def __nouvellesStatsIA(self) -> dict[str, int]:
        return {"parties": 0, "victoires": 0, "defaites": 0, "nuls": 0,
                "victoires_en_commencant": 0, "defaites_en_commencant": 0, "nuls_en_commencant": 0,
                "victoires_sans_commencer": 0, "defaites_sans_commencer": 0, "nuls_sans_commencer": 0}

    def __enregistrerResultat(self, paire: dict, premier: str, second: str, gagnant: int) -> None:
        a = paire["ia_a"]
        paire["parties"] += 1
        paire["parties_a_commence" if premier == a else "parties_b_commence"] += 1
        for nom in (premier, second):
            self.__statsParIA[nom]["parties"] += 1
        if gagnant == 0:
            paire["nuls"] += 1
            for nom, rang in ((premier, "en_commencant"), (second, "sans_commencer")):
                self.__statsParIA[nom]["nuls"] += 1
                self.__statsParIA[nom][f"nuls_{rang}"] += 1
            return
        vainqueur, perdant = (premier, second) if gagnant == 1 else (second, premier)
        paire["victoires_a" if vainqueur == a else "victoires_b"] += 1
        paire["victoires_premier_joueur" if gagnant == 1 else "victoires_second_joueur"] += 1
        if gagnant == 1:
            paire["victoires_a_en_commencant" if vainqueur == a else "victoires_b_en_commencant"] += 1
        rangVainqueur = "en_commencant" if gagnant == 1 else "sans_commencer"
        rangPerdant = "sans_commencer" if gagnant == 1 else "en_commencant"
        self.__statsParIA[vainqueur]["victoires"] += 1
        self.__statsParIA[vainqueur][f"victoires_{rangVainqueur}"] += 1
        self.__statsParIA[perdant]["defaites"] += 1
        self.__statsParIA[perdant][f"defaites_{rangPerdant}"] += 1

    # == Lancement == #
    def run(self) -> list[dict]:
        noms = list(self.__fabricants)
        paires = [(a, b) for i, a in enumerate(noms) for b in noms[i + 1:]]
        self.__statsParIA = {nom: self.__nouvellesStatsIA() for nom in noms}
        self.__statsParPaire = []
        self.__interrompu = False
        debutTournoi = time.perf_counter()

        print(f"Tournoi : {len(paires)} couples x {self.__nbParties} parties sur un plateau {self.__m}x{self.__n}")
        for numero, (a, b) in enumerate(paires, start=1):
            paire = {"ia_a": a, "ia_b": b, "parties": 0, "victoires_a": 0, "victoires_b": 0, "nuls": 0,
                     "parties_a_commence": 0, "parties_b_commence": 0,
                     "victoires_a_en_commencant": 0, "victoires_b_en_commencant": 0,
                     "victoires_premier_joueur": 0, "victoires_second_joueur": 0}
            self.__statsParPaire.append(paire)
            debut = time.perf_counter()
            for partie in range(self.__nbParties):
                # on alterne l'IA qui commence pour étudier l'influence du premier joueur
                premier, second = (a, b) if partie % 2 == 0 else (b, a)
                gagnant = self.__jouerPartie(premier, second, self.__afficher and partie == 0)
                if gagnant is None:
                    self.__interrompu = True
                    break
                self.__enregistrerResultat(paire, premier, second, gagnant)
            print(f"  [{numero:>2}/{len(paires)}] {a} contre {b} : {a} {paire['victoires_a']} - "
                  f"{paire['victoires_b']} {b}, {paire['nuls']} nul(s)  ({time.perf_counter() - debut:.1f} s)")
            if self.__interrompu:
                print("Tournoi interrompu : fenêtre fermée, résultats partiels.")
                break

        print(f"Durée totale : {time.perf_counter() - debutTournoi:.1f} s\n")
        print(self.resume())
        if self.__dossierResultats is not None:
            self.__exporter()
        if self.__fenetreOuverte() and not self.__interrompu:
            self.__afficherResultats()
        return self.getStatsParPaire

    # == Sorties == #
    @staticmethod
    def __pourcentage(valeur: int, total: int) -> str:
        return f"{100 * valeur / total:.0f}%" if total else "-"

    def resume(self) -> str:
        lignes = ["Résultats par couple d'IA (A contre B)",
                  f"{'A':<18} {'B':<18} {'V(A)':>5} {'V(B)':>5} {'Nuls':>5}   {'1er joueur gagne':>16} {'2nd joueur gagne':>16}"]
        for p in self.__statsParPaire:
            lignes.append(f"{p['ia_a']:<18} {p['ia_b']:<18} {p['victoires_a']:>5} {p['victoires_b']:>5} {p['nuls']:>5}   "
                          f"{self.__pourcentage(p['victoires_premier_joueur'], p['parties']):>16} "
                          f"{self.__pourcentage(p['victoires_second_joueur'], p['parties']):>16}")
        lignes += ["", "Bilan par IA",
                   f"{'IA':<18} {'Parties':>7} {'V':>5} {'D':>5} {'N':>5}   {'V en commençant':>15} {'V sans commencer':>16}"]
        for nom, s in sorted(self.__statsParIA.items(), key=lambda e: -e[1]["victoires"]):
            lignes.append(f"{nom:<18} {s['parties']:>7} {s['victoires']:>5} {s['defaites']:>5} {s['nuls']:>5}   "
                          f"{s['victoires_en_commencant']:>15} {s['victoires_sans_commencer']:>16}")
        total = sum(p["parties"] for p in self.__statsParPaire)
        premier = sum(p["victoires_premier_joueur"] for p in self.__statsParPaire)
        second = sum(p["victoires_second_joueur"] for p in self.__statsParPaire)
        lignes += ["", f"Influence du premier joueur (toutes parties) : le 1er gagne {self.__pourcentage(premier, total)}, "
                       f"le 2nd gagne {self.__pourcentage(second, total)}, nuls {self.__pourcentage(total - premier - second, total)}"]
        return "\n".join(lignes)

    def __exporter(self) -> None:
        os.makedirs(self.__dossierResultats, exist_ok=True)
        chemin = os.path.join(self.__dossierResultats, f"tournoi_{datetime.now():%Y%m%d_%H%M%S}.json")
        with open(chemin, "w", encoding="utf-8") as f:
            json.dump({"parametres": {"nbParties": self.__nbParties, "m": self.__m, "n": self.__n},
                       "interrompu": self.__interrompu,
                       "paires": self.__statsParPaire, "ia": self.__statsParIA}, f, ensure_ascii=False, indent=2)
        print(f"\nRésultats enregistrés : {chemin}")

    def __afficherResultats(self) -> None:
        ecran = pygame.display.set_mode((1150, 720))
        pygame.display.set_caption("Tournoi : résultats")
        titre, texte = pygame.font.Font(None, 34), pygame.font.SysFont("consolas", 16)
        ecran.fill((25, 25, 25))
        y = 15
        for ligne in self.resume().split("\n"):
            estTitre = ligne in ("Résultats par couple d'IA (A contre B)", "Bilan par IA")
            rendu = (titre if estTitre else texte).render(ligne, True, (255, 220, 100) if estTitre else (255, 255, 255))
            ecran.blit(rendu, (20, y))
            y += 34 if estTitre else 21
        pygame.display.flip()
        while self.__attendre(100):
            pass

    # == Getter == #
    @property
    def getStatsParPaire(self) -> list[dict]:
        return [dict(p) for p in self.__statsParPaire]
    @property
    def getStatsParIA(self) -> dict[str, dict[str, int]]:
        return {nom: dict(s) for nom, s in self.__statsParIA.items()}
    @property
    def getNbParties(self) -> int:
        return self.__nbParties
    @property
    def getInterrompu(self) -> bool:
        return self.__interrompu


def lancerDepuisLigneDeCommande(arguments: list[str] | None = None) -> None:
    # ex. : 3aint tournoi --parties 100 --sans-affichage
    parseur = argparse.ArgumentParser(prog="3aint tournoi", description="Tournoi entre toutes les IA de Manic Minelayers")
    parseur.add_argument("--parties", type=int, default=100, help="parties par couple d'IA (défaut 100)")
    parseur.add_argument("-m", type=int, default=5, help="nombre de lignes (défaut 5)")
    parseur.add_argument("-n", type=int, default=10, help="nombre de colonnes (défaut 10)")
    parseur.add_argument("--delai", type=int, default=300, help="pause en ms entre deux coups affichés (défaut 300)")
    parseur.add_argument("--sans-affichage", action="store_true", help="désactive la GUI, résultats seulement")
    args = parseur.parse_args(arguments)
    if not args.sans_affichage:
        pygame.init()
    Tournoi(args.parties, args.m, args.n, afficher=not args.sans_affichage, delaiAffichage=args.delai).run()
    pygame.quit()


if __name__ == "__main__":
    lancerDepuisLigneDeCommande()
