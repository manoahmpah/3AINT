import pygame

from aint3.manicMinelayers import ManicMinelayers


class Humain:
    """Joueur humain : le coup est choisi en cliquant sur une case de la GUI.

    - jeu         : la partie en cours (instance de ManicMinelayers)
    - tailleCase  : taille d'une case en pixels (100 dans ManicMinelayersGUI)
    """
    def __init__(self, jeu: ManicMinelayers, tailleCase: int = 100):
        self.__game: ManicMinelayers    = jeu
        self.__tailleCase: int          = tailleCase

    def getClickedPos(self) -> tuple[int, int]:
        y, x = pygame.mouse.get_pos()
        return (x, y)

    def getTileClicked(self) -> tuple[int, int]:
        x, y = self.getClickedPos()
        return (x // self.__tailleCase, y // self.__tailleCase)

    def getMove(self) -> tuple[int, int] | tuple[None, None]:
        case = self.getTileClicked()
        return case if case in self.__game.getLegalMoves() else (None, None)

    @property
    def getGame(self) -> ManicMinelayers:
        return self.__game
    @property
    def getTailleCase(self) -> int:
        return self.__tailleCase

    def setGame(self, newGame: ManicMinelayers):
        self.__game = newGame
