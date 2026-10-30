from aint3.manicMinelayers import ManicMinelayers
import pygame

class Humain:
    def getClickedPos(self):
            y, x = pygame.mouse.get_pos()
            return (x, y)
    def getTileClicked(self):
        x, y = self.getClickedPos()
        return (x // 100, y // 100)
                    
