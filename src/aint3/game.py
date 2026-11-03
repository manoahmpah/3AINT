from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.humain import Humain
from aint3.MCTS import MCTS
from aint3.minMax import MinMax
from aint3.stupidBot import StupidBot
import pygame


class Game:
    def __init__(self, player1: str, player2: str, m: int = 5, n: int = 10) -> None:
        self.game = ManicMinelayersGUI(m, n)
        
        self.possiblesPlayersTypes = {
            "humain": lambda joueur: Humain(),
            "mcts": lambda joueur: MCTS(self.game.getGame),
            "minmax": lambda joueur: MinMax(joueur),
            "stupidbot": lambda joueur: StupidBot(self.game.getGame),
        }
        
        self.player1 = self.possiblesPlayersTypes[player1.lower()](1)
        self.player2 = self.possiblesPlayersTypes[player2.lower()](2)
        self.playerToPlay: int = 1
        self.player = self.player1
        
    def checkIfGameIsOver(self) -> bool:
        return self.game.getGame.isOver()
    
    def changeCurrentPlayer(self):
        self.playerToPlay = self.game.getGame.getPlayerToPlay
        return (self.player1, self.player2)[self.playerToPlay - 1]
    
    def run(self):
        running = True
        quitted = False
        x, y = None, None
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    quitted = True
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    #humain
                    if (isinstance(self.player, Humain)):
                        x, y = self.player.getTileClicked() 
                        x, y = (x, y) if (x, y) in self.game.getGame.getLegalMoves() else (None, None)

            if quitted:
                break

            #ai
            if (isinstance(self.player, MCTS)):
                x, y = self.player.play()
            elif (isinstance(self.player, MinMax)):
                x, y = self.player.meilleurCoup(self.game.getGame)
            elif (isinstance(self.player, StupidBot)):
                x, y = self.player.getPos
                
            if x is not None and y is not None:
                self.game.getGame.play(x, y)
                self.player = self.changeCurrentPlayer()
                x, y = None, None
                running = not self.checkIfGameIsOver()
                
            self.game.clock.tick(60)
            self.game.display()
            pygame.display.update()
            
        if not quitted:
            gagnant = self.game.getGame.getWinner()
            print("Match nul !" if gagnant == 0 else f"Le joueur {gagnant} a gagné !")
            fin = pygame.time.get_ticks() + 5000
            while pygame.time.get_ticks() < fin and not any(e.type == pygame.QUIT for e in pygame.event.get()):
                self.game.clock.tick(30)
        pygame.quit()

if __name__ == "__main__":
    game = Game("minmax", "humain",8,10)
    game.run()
