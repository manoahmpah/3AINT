import pygame

from aint3.manicMinelayers import ManicMinelayers


class Humain:
    def __init__(self, jeu: ManicMinelayers) -> None:
        self.__jeu: ManicMinelayers = jeu

    def getClickedPos(self) -> tuple[int, int]:
        y, x = pygame.mouse.get_pos()
        return (x, y)

    def getTileClicked(self) -> tuple[int, int] | tuple[None, None]:
        x, y = self.getClickedPos()
        case = (x // 100, y // 100)
        return case if case in self.__jeu.getLegalMoves() else (None, None)
