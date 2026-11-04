import pygame

from aint3.manicMinelayers import ManicMinelayers
from aint3.manicMinelayersGUI import TAILLE_CASE


class Humain:
    def __init__(self, game: ManicMinelayers) -> None:
        self.__game: ManicMinelayers = game

    def __getClickedPos(self) -> tuple[int, int]:
        y, x = pygame.mouse.get_pos()
        return (x, y)

    def __getTileClicked(self) -> tuple[int, int]:
        x, y = self.__getClickedPos()
        return (x // TAILLE_CASE, y // TAILLE_CASE)

    def getMove(self) -> tuple[int, int] | tuple[None, None]:
        # retourne la case cliquee si c'est un coup licite, sinon (None, None)
        coup = self.__getTileClicked()
        return coup if coup in self.__game.getLegalMoves() else (None, None)

    # == Getter == #
    @property
    def getGame(self) -> ManicMinelayers:
        return self.__game

    # == Setter == #
    def setGame(self, game: ManicMinelayers) -> None:
        self.__game = game
