from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.humain import Humain
from aint3.MCTS import MCTS
from aint3.minMax import MinMax
from aint3.stupidBot import StupidBot
import pygame


Joueur = Humain | MCTS | MinMax | StupidBot


class Game:
    def __init__(self, player1: str, player2: str, m: int = 5, n: int = 10) -> None:
        self.__game: ManicMinelayersGUI = ManicMinelayersGUI(m, n)
        
        self.__possiblesPlayersTypes = {
            "humain": lambda joueur: Humain(self.__game.getGame),
            "mcts": lambda joueur: MCTS(self.__game.getGame),
            "minmax": lambda joueur: MinMax(self.__game.getGame, joueur),
            "stupidbot": lambda joueur: StupidBot(self.__game.getGame),
        }
        
        self.__player1: Joueur = self.__possiblesPlayersTypes[player1.lower()](1)
        self.__player2: Joueur = self.__possiblesPlayersTypes[player2.lower()](2)
        self.__playerToPlay: int = 1
        self.__player: Joueur = self.__player1
        
    def __checkIfGameIsOver(self) -> bool:
        return self.__game.getGame.isOver()
    
    def __changeCurrentPlayer(self) -> Joueur:
        self.__playerToPlay = self.__game.getGame.getPlayerToPlay
        return (self.__player1, self.__player2)[self.__playerToPlay - 1]
    
    def run(self) -> None:
        running: bool = True
        quitted: bool = False
        x: int | None = None
        y: int | None = None
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    quitted = True
                    
                if event.type == pygame.MOUSEBUTTONDOWN:
                    #humain
                    if (isinstance(self.__player, Humain)):
                        x, y = self.__player.getMove()

            if quitted:
                break

            #ai
            if (isinstance(self.__player, MCTS)):
                x, y = self.__player.play()
            elif (isinstance(self.__player, MinMax)):
                x, y = self.__player.meilleurCoup()
            elif (isinstance(self.__player, StupidBot)):
                x, y = self.__player.getPos
                
            if x is not None and y is not None:
                self.__game.getGame.play(x, y)
                self.__player = self.__changeCurrentPlayer()
                x, y = None, None
                running = not self.__checkIfGameIsOver()
                
            self.__game.tick(60)
            self.__game.display()
            pygame.display.update()
            
        if not quitted:
            gagnant = self.__game.getGame.getWinner()
            print("Match nul !" if gagnant == 0 else f"Le joueur {gagnant} a gagné !")
            fin = pygame.time.get_ticks() + 5000
            while pygame.time.get_ticks() < fin and not any(e.type == pygame.QUIT for e in pygame.event.get()):
                self.__game.tick(30)
        pygame.quit()

if __name__ == "__main__":
    game = Game("minmax", "humain",8,10)
    game.run()
