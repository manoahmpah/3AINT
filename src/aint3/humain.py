from aint3.manicMinelayers import ManicMinelayers
import pygame

class Humain:
    def getClickedPos(self, event):
            y, x = pygame.mouse.get_pos()
            return (x, y)
    def getTileClicked(self, event):
        x, y = self.getClickedPos(event)
        return (x // 100, y // 100)
                    
