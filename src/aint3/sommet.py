import math
import random

from aint3.manicMinelayers import ManicMinelayers


class Sommet:
    """Modélise un sommet de l'arborescence de recherche du MCTS, et donc toute
    l'arborescence grâce à sa définition récursive (chaque sommet connaît son
    parent et ses enfants).
    """
    def __init__(self, jeu: ManicMinelayers, coup: tuple[int, int] | None = None, parent: "Sommet | None" = None):
        self.__jeu: ManicMinelayers                 = jeu
        self.__parent: Sommet | None                = parent
        #attention : pas enfants=[] en valeur par defaut sinon tous les sommets partagent la meme liste
        self.__enfants: list[Sommet]                = []
        self.__N: int                               = 0
        self.__U: float                             = 0
        self.__coup: tuple[int, int] | None         = coup 
        #le joueur qui a joue le coup menant ici = celui qui ne doit plus jouer
        self.__joueur: int                          = (jeu.getPlayerToPlay % 2) + 1
        #coups licites pas encore deployes en enfants
        self.__coupsNonExplores: list[tuple[int, int]]  = jeu.getLegalMoves()

    # == Getter == #
    def get_jeu(self) -> ManicMinelayers:
        return self.__jeu

    def get_parent(self) -> "Sommet | None":
        return self.__parent

    def get_enfants(self) -> list["Sommet"]:
        #copie de la liste pour ne pas casser l'encapsulation
        return list(self.__enfants)

    def get_N(self) -> int:
        return self.__N

    def get_U(self) -> float:
        return self.__U

    def get_coup(self) -> tuple[int, int] | None:
        return self.__coup 

    def get_joueur(self) -> int:
        return self.__joueur

    def get_gagnant(self) -> int | None:
        # None : partie en cours, 0 : match nul, 1 ou 2 : gagnant
        return self.__jeu.getWinner()

    #Etat du sommet
    def est_terminal(self) -> bool:
        return self.__jeu.isOver()

    def est_completement_deploye(self) -> bool:
        # un sommet est completement deploye si tous ses enfants sont crees
        return len(self.__coupsNonExplores) == 0

    #Modification de l'arborescence
    def ajouter_enfant(self, enfant: "Sommet") -> None:
        if enfant.get_coup() in self.__coupsNonExplores:
            self.__coupsNonExplores.remove(enfant.get_coup())
        self.__enfants.append(enfant)

    def deployer(self) -> "Sommet":
        # cree un enfant a partir d'un coup non encore explore (etape d'expansion du MCTS)
        coup = self.__coupsNonExplores[random.randrange(len(self.__coupsNonExplores))]
        jeuEnfant = self.__jeu.copy()
        jeuEnfant.play(*coup)
        enfant = Sommet(jeuEnfant, coup, self)
        self.ajouter_enfant(enfant)
        return enfant

    def mettre_a_jour_statistiques(self, gagnant: int) -> None:
        # gagnant = resultat de la simulation (0 nul, 1 ou 2 le gagnant)
        self.__N += 1
        if gagnant == self.__joueur:
            self.__U += 1
        elif gagnant == 0:
            self.__U += 0.5

    # Selection 
    def ucb(self, temperature: float) -> float:
        # U(x)/N(x) + c * sqrt(ln(N(parent)) / N(x))
        if self.__N == 0 or self.__parent is None:
            return math.inf
        return self.__U / self.__N + temperature * math.sqrt(math.log(self.__parent.get_N()) / self.__N)

    def meilleur_enfant(self, temperature: float) -> "Sommet":
        # temperature = 0 -> exploitation pure (choix du coup final)
        return max(self.__enfants, key=lambda enfant: enfant.ucb(temperature))
