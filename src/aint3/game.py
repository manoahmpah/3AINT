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
        self.playerToPlay: int = 1
        
    def checkIfGameIsOver(self) -> bool:
            if self.game.getGame.doesThePlayerHaveAMove(self.playerToPlay):
                return True
            else:
                return False
    
    def changeCurrentPlayer(self) -> int:
        self.playerToPlay = 3 - self.playerToPlay
        return (self.player1, self.player2)[self.playerToPlay - 1]
    
    def run(self):
        running = True
        x, y = None, None
        player = self.changeCurrentPlayer()
        print(f"player: {isinstance(player, Humain)}")
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    #humain
                    if (isinstance(player, Humain)):
                        x, y = player.getTileClicked() 
                        x, y = (x, y) if (x, y) in self.game.getGame.getLegalMoves() else (None, None)

            #ai
            if (isinstance(player, MCTS)):
                x, y = player.play()
            elif (isinstance(player, MinMax)):
                x, y = player.meilleurCoup(self.game.getGame)
                
            if x is not None and y is not None:
                self.game.getGame.play(x, y)
                self.changeCurrentPlayer()
                x, y = None, None
                running = self.checkIfGameIsOver()
                
            self.game.clock.tick(60)
            self.game.display()
            pygame.display.update()
            
        print(f"Le joueur {3 - self.playerToPlay} a gagné !")
        sleep(5)
        pygame.quit()

if __name__ == "__main__":
    game = Game("minmax", "humain",8,10)
    game.run()
