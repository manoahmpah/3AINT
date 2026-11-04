import pygame
import os
from aint3.manicMinelayers import ManicMinelayers

IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'images')
TAILLE_CASE: int = 100

class ManicMinelayersGUI:
    def __init__(self, m:int = 5, n:int = 10):
        pygame.init()
        pygame.display.set_caption("Manic Minelayers - Manoah Antoine Mathis")
        whiteKnight = pygame.image.load(os.path.join(IMAGES_DIR, 'wn.png'))
        blackKnight = pygame.image.load(os.path.join(IMAGES_DIR, 'bn.png'))
        pygame.display.set_icon(whiteKnight)
        self.__game: ManicMinelayers        = ManicMinelayers(m, n)
        self.__screen: pygame.Surface       = pygame.display.set_mode(((TAILLE_CASE * n) + 300, TAILLE_CASE * m))
        self.__clock: pygame.time.Clock     = pygame.time.Clock()
        self.__whiteKnight: pygame.Surface  = pygame.transform.scale(whiteKnight.convert_alpha(), (TAILLE_CASE, TAILLE_CASE))
        self.__blackKnight: pygame.Surface  = pygame.transform.scale(blackKnight.convert_alpha(), (TAILLE_CASE, TAILLE_CASE))

        self.screen = pygame.display.set_mode(((100 * n), 100 * m))
        self.clock = pygame.time.Clock()
    def display(self):
        self.screen.fill((48, 46, 43))
        COLOR = [(235, 236, 208), (119, 149, 86)]
        plateau = self.__game.getBoard
        t = TAILLE_CASE

        for i in range(self.__game.getM):
            for j in range(self.__game.getN):
                pygame.draw.rect(self.__screen, COLOR[(i + j) % 2], (t*j, t*i, t, t))

                if plateau[i][j] == 1: self.__screen.blit(self.__blackKnight, (t*j, t*i))
                elif plateau[i][j] == 2: self.__screen.blit(self.__whiteKnight, (t*j, t*i))
                elif plateau[i][j] == 3: pygame.draw.rect(self.__screen, (235, 97, 80), (t*j, t*i, t, t))

    def tick(self, fps: int) -> None:
        # limite le nombre d'images par seconde (remplace l'acces direct a l'horloge)
        self.__clock.tick(fps)

    @property
    def getGame(self) -> ManicMinelayers:
        return self.__game
