from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.humain import Humain
import pygame


class Game:
    def __init__(self, player1, player2) -> None:
        self.game = ManicMinelayersGUI(5, 10)
        if isinstance(player1, Humain):
            self.player1 = Humain(self.game.getGame)
        else:
            self.player1 = 


    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    y, x = pygame.mouse.get_pos()
                    self.game.handleClick(x//100, y//100)
            self.game.clock.tick(60)
            
            self.game.display()
            pygame.display.update()

if __name__ == "__main__":
    game = Game()
    game.run()