import math
import random

from aint3.manicMinelayers import ManicMinelayers


class Sommet:
    """Modélise un sommet de l'arborescence de recherche du MCTS, et donc toute
    l'arborescence grâce à sa définition récursive (chaque sommet connaît son
    parent et ses enfants).
    """
    def __init__(self, game: ManicMinelayers, move: tuple[int, int] | None = None, parent: "Sommet | None" = None):
        self.__game: ManicMinelayers                 = game
        self.__parent: Sommet | None                = parent
        #attention : pas enfants=[] en valeur par defaut sinon tous les sommets partagent la meme liste
        self.__childrens: list[Sommet]                = []
        self.__N: int                               = 0
        self.__U: float                             = 0
        self.__move: tuple[int, int] | None         = move 
        #le joueur qui a joue le coup menant ici = celui qui ne doit plus jouer
        self.__player: int                          = (game.getPlayerToPlay % 2) + 1
        #coups licites pas encore deployes en enfants
        self.__unexploredMoves: list[tuple[int, int]]  = game.getLegalMoves()

    # == Getter == #
    def get_jeu(self) -> ManicMinelayers:
        return self.__game

    def getParent(self) -> "Sommet | None":
        return self.__parent

    def getChildrens(self) -> list["Sommet"]:
        #copie de la liste pour ne pas casser l'encapsulation
        return list(self.__childrens)

    def getN(self) -> int:
        return self.__N

    def getU(self) -> float:
        return self.__U

    def getMove(self) -> tuple[int, int] | None:
        return self.__move 

    def getPlayer(self) -> int:
        return self.__player

    def getWinner(self) -> int | None:
        # None : partie en cours, 0 : match nul, 1 ou 2 : gagnant
        return self.__game.getWinner()

    def isFinished(self) -> bool:
        return self.__game.isOver()

    def isFullyDeployed(self) -> bool:
        # un sommet est completement deploye si tous ses enfants sont crees
        return len(self.__unexploredMoves) == 0

    #Modification de l'arborescence
    def __addChild(self, child: "Sommet") -> None:
        move = child.getMove()
        if move is not None and move in self.__unexploredMoves:
            self.__unexploredMoves.remove(move)
        self.__childrens.append(child)


    def deploy(self) -> "Sommet":
        if not self.__unexploredMoves:
            raise RuntimeError("Aucun coup à explorer")

        while self.__unexploredMoves:
            index = random.randrange(len(self.__unexploredMoves))
            coup = self.__unexploredMoves[index]

            jeuEnfant = self.__game.copy()

            if jeuEnfant.play(*coup):
                enfant = Sommet(jeuEnfant, coup, self)
                self.__addChild(enfant)
                return enfant

            # Discard an invalid move to avoid retrying it forever.
            self.__unexploredMoves.pop(index)

        raise RuntimeError("Aucun coup légal disponible pour l'expansion")


    def updateStatistics(self, gagnant: int) -> None:
        # gagnant = resultat de la simulation (0 nul, 1 ou 2 le gagnant)
        self.__N += 1
        if gagnant == self.__player:
            self.__U += 1
        elif gagnant == 0:
            self.__U += 0.5

    # Selection 
    def __ucb(self, temperature: float) -> float:
        # U(x)/N(x) + c * sqrt(ln(N(parent)) / N(x))
        if self.__N == 0 or self.__parent is None:
            return math.inf
        return self.__U / self.__N + temperature * math.sqrt(math.log(self.__parent.getN()) / self.__N)

    def bestChild(self, temperature: float) -> "Sommet":
        # temperature = 0 -> exploitation pure (choix du coup final)
        return max(self.__childrens, key=lambda enfant: enfant.__ucb(temperature))
