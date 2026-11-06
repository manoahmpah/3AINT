import pygame
import os
from aint3.manicMinelayers import ManicMinelayers

IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')

class ManicMinelayersGUI:
    def __init__(self, m:int = 5, n:int = 10):
        pygame.init()
        pygame.display.set_caption("Manic Minelayers - Manoah Antoine Mathis")
        whiteKnight = pygame.image.load(os.path.join(IMAGES_DIR, 'wn.png'))
        blackKnight = pygame.image.load(os.path.join(IMAGES_DIR, 'bn.png'))
        pygame.display.set_icon(whiteKnight)
        self.__game = ManicMinelayers(m, n)

        self.__screen = pygame.display.set_mode(((100 * n), 100 * m))
        self.__clock = pygame.time.Clock()
        # LMAO c'était chargé 60 fois par seconde avant, là c'est juste une fois
        self.__whiteKnight = pygame.transform.scale(whiteKnight.convert_alpha(), (100, 100))
        self.__blackKnight = pygame.transform.scale(blackKnight.convert_alpha(), (100, 100))
    def display(self):
        self.__screen.fill((48, 46, 43))
        COLOR = [(235, 236, 208), (119, 149, 86)]

        for i in range(self.__game.getM):
            for j in range(self.__game.getN):
                pygame.draw.rect(self.__screen, COLOR[(i + j) % 2], (100*j, 100*i, 100, 100))

                eltBoard = self.__game.getBoard[i][j]
                if eltBoard == 1: self.__screen.blit(self.__blackKnight, (100*j, 100*i))
                elif eltBoard == 2: self.__screen.blit(self.__whiteKnight, (100*j, 100*i))
                elif eltBoard == 3: pygame.draw.rect(self.__screen, (235, 97, 80), (100*j, 100*i, 100, 100))

    @property
    def getGame(self):
        return self.__game
    @property
    def getScreen(self):
        return self.__screen
    @property
    def getClock(self):
        return self.__clock