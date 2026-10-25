import pygame
from aint3.manicMinelayers import ManicMinelayers

class Humain:
    def __init__(self, pygameInstance, game: ManicMinelayers):
        self.pygame = pygameInstance
        self.game = game
    def handleEvent(self, event):
        if event.type == self.pygame.MOUSEBUTTONDOWN:
            y, x = self.pygame.mouse.get_pos()
            return (x, y)
        return None