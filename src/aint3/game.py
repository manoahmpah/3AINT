from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.humain import Humain
from aint3.MCTS import MCTS
from aint3.minMax import MinMax
from time import sleep
import pygame


class Game:
    def __init__(self, player1: str, player2: str, m: int = 5, n: int = 10) -> None:
        self.game = ManicMinelayersGUI(m, n)
        
        self.possiblesPlayersTypes = {
            "humain": Humain(),
            "mcts": MCTS(self.game.getGame),
            "minmax": MinMax(1)
        }
        
        self.player1 = self.possiblesPlayersTypes[player1.lower()]
        self.player2 = self.possiblesPlayersTypes[player2.lower()]
        self.playerToPlay: int = 2
        self.currentPlayerHasPossiblesMoves: bool = True
        
    def run(self):
        running = True
        x, y = None, None
        while running:
            if not self.currentPlayerHasPossiblesMoves:
                if self.game.getGame.doesThePlayerHaveAMove(self.playerToPlay):
                    running = False
                else:
                    self.currentPlayerHasPossiblesMoves = True
                    
            if not running:
                print(f"Le joueur {3 - self.playerToPlay} a gagné !")
                sleep(5)
                pygame.quit()
                
             
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if (type((self.player1, self.player2)[self.playerToPlay - 1])) == Humain:
                        x, y = (self.player1, self.player2)[self.playerToPlay - 1].getTileClicked(event) if (x, y) in self.game.getGame.getLegalMoves() else (None, None)

            #ai
            if (type((self.player1, self.player2)[self.playerToPlay - 1])) == MCTS:
                x, y = (self.player1, self.player2)[self.playerToPlay - 1].play()
                
            if (type((self.player1, self.player2)[self.playerToPlay - 1])) == MinMax:
                x, y = (self.player1, self.player2)[self.playerToPlay - 1].meilleurCoup(self.game.getGame)
            
            if x is not None and y is not None:
                self.game.getGame.play(x, y)
                self.playerToPlay = 3 - self.playerToPlay
                self.currentPlayerHasPossiblesMoves = True
                x, y = None, None
                
                    
            
            self.game.clock.tick(60)
            self.game.display()
            pygame.display.update()

if __name__ == "__main__":
    game = Game("minmax", "mcts",10, 10)
    game.run()

