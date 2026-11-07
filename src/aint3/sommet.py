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
        self.__childrens: list[Sommet]                = []
        self.__N: int                               = 0
        self.__U: float                             = 0
        self.__move: tuple[int, int] | None         = move 
        self.__player: int                          = (game.getPlayerToPlay % 2) + 1
        self.__unexploredMoves: list[tuple[int, int]]  = game.getLegalMoves()

    def get_jeu(self) -> ManicMinelayers:
        return self.__game

    def getParent(self) -> "Sommet | None":
        return self.__parent

    def getChildrens(self) -> list["Sommet"]:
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
        return self.__game.getWinner()

    def isFinished(self) -> bool:
        return self.__game.isOver()

    def isFullyDeployed(self) -> bool:
        return len(self.__unexploredMoves) == 0

    def __addChild(self, child: "Sommet") -> None:
        move = child.getMove()
        if move is not None and move in self.__unexploredMoves:
            self.__unexploredMoves.remove(move)
        self.__childrens.append(child)


    def deploy(self) -> "Sommet":
        if not self.__unexploredMoves:
            raise RuntimeError("Aucun coup à explorer")

        coup = self.__unexploredMoves[random.randrange(len(self.__unexploredMoves))]
        jeuEnfant = self.__game.copy()
        if not jeuEnfant.play(*coup):
            raise RuntimeError(f"Coup illégal pendant l'expansion : {coup}")
        enfant = Sommet(jeuEnfant, coup, self)
        self.__addChild(enfant)
        return enfant


    def updateStatistics(self, gagnant: int) -> None:
        self.__N += 1
        if gagnant == self.__player:
            self.__U += 1
        elif gagnant == 0:
            self.__U += 0.5

    def __ucb(self, temperature: float) -> float:
        if self.__N == 0 or self.__parent is None:
            return math.inf
        return self.__U / self.__N + temperature * math.sqrt(math.log(self.__parent.getN()) / self.__N)

    def bestChild(self, temperature: float) -> "Sommet":
        return max(self.__childrens, key=lambda enfant: enfant.__ucb(temperature))
