import pygame
import os
from aint3.manicMinelayers import ManicMinelayers

class ManicMinelayersGUI:
    def __init__(self, m:int, n:int):
        pygame.init()
        pygame.display.set_caption("Manic Minemayer - Manoah Antoine Mathis")
        whiteKnight = pygame.image.load(os.path.join('src/aint3/images', 'wn.png'))
        pygame.display.set_icon(whiteKnight)
        self.game = ManicMinelayers(m, n)

        self.screen = pygame.display.set_mode(((100 * n) + 300, 100 * m))
        self.clock = pygame.time.Clock()      
    def display(self):
        self.screen.fill((48, 46, 43))
        COLOR = [(119, 149, 86), (235, 236, 208)]
        iCOLOR = 1
        blackKnight = pygame.image.load(os.path.join('src/aint3/images', 'bn.png'))
        blackKnight = pygame.transform.scale(blackKnight, (100, 100))

        whiteKnight = pygame.image.load(os.path.join('src/aint3/images', 'wn.png'))
        whiteKnight = pygame.transform.scale(whiteKnight, (100, 100))

        for i in range(self.game.getM):
            for j in range(self.game.getN):
                pygame.draw.rect(self.screen, COLOR[iCOLOR], (100*j, 100*i, 100, 100))
                iCOLOR = (iCOLOR%2) - 1

                if self.game.getBoard[i][j] == 1: self.screen.blit(blackKnight, (100*j, 100*i))
                elif self.game.getBoard[i][j] == 2: self.screen.blit(whiteKnight, (100*j, 100*i))
                elif self.game.getBoard[i][j] == 3: pygame.draw.rect(self.screen, (235, 97, 80), (100*j, 100*i, 100, 100))

            
            if self.game.getN % 2 == 0:
                iCOLOR = (iCOLOR%2) - 1
    def handleClick(self, x:int, y:int):
        if self.game.getNPlayers < 2:
            self.game.put(x, y)
        else:
            self.game.move(x, y)
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    y, x = pygame.mouse.get_pos()
                    self.handleClick(x//100, y//100)
            self.clock.tick(60)
            
            self.display()
            pygame.display.update()

if __name__ == "__main__":
    game = ManicMinelayersGUI(5, 10)
    game.run()
