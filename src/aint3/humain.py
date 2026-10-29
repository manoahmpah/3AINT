from aint3.manicMinelayers import ManicMinelayers
import pygame

class Humain:
    def __init__(self, game: ManicMinelayers):
        self.game = game
    def handleEvent(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            y, x = pygame.mouse.get_pos()
            return (x, y)
        return -1, -1