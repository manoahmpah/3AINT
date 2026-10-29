from aint3.manicMinelayersGUI import ManicMinelayersGUI
from aint3.humain import Humain
from aint3.MCTS import MCTS
from aint3.minMax import MinMax
from time import sleep
import pygame


class Game:
    def __init__(self, player1: str, player2: str) -> None:
        self.game = ManicMinelayersGUI(10, 10)

        if player1.lower() == "humain":
            self.player1 = Humain(self.game.getGame)
        elif  player1.lower() == "mcts":
            self.player1 = MCTS(self.game.getGame)
        elif  player1.lower() == "minmax":
            self.player1 = MinMax(1)

        if  player2.lower() == "humain":
            self.player2 = Humain(self.game.getGame)
        elif player2.lower() == "mcts":
            self.player2 = MCTS(self.game.getGame)
        elif player2.lower() == "minmax":
            self.player2 = MinMax(1)
        self.playerToPlay: int = 2
    def run(self):
        running = True
        x, y = None, None
        while running:
            move_played = False 
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if self.playerToPlay % 2 == 0 and isinstance(self.player1, Humain):
                    x, y = self.player1.handleEvent(event)
                    x, y = x//100, y//100
                    if (x, y) in self.game.getGame.getLegalMoves():
                        if x != -1 and y != -1: 
                            move_played = True
                if self.playerToPlay % 2 != 0 and isinstance(self.player2, Humain):
                    x, y = self.player2.handleEvent(event)
                    x, y = x//100, y//100
                    if (x, y) in self.game.getGame.getLegalMoves():
                        if x != -1 and y != -1: 
                            move_played = True


            if self.playerToPlay % 2 != 0 and isinstance(self.player2, MCTS):
                move = self.player2.jouer()
                x, y = move if move is not None else (None, None)
                move_played = True
            elif self.playerToPlay % 2 == 0 and isinstance(self.player1, MCTS):
                move = self.player1.jouer()
                x, y = move if move is not None else (None, None)
                move_played = True
            elif self.playerToPlay % 2 != 0 and isinstance(self.player2, MinMax) and self.player2 != None:
                move = self.player2.meilleurCoup(self.game.getGame)
                x, y = move if move is not None else (None, None)
                move_played = True
            elif self.playerToPlay % 2 == 0 and isinstance(self.player1, MinMax) and self.player1 != None:
                move = self.player1.meilleurCoup(self.game.getGame)
                x, y = move if move is not None else (None, None)
                move_played = True

            if move_played: 
                if x is None or y is None:
                    running = False
                    print(f"joueur gagnant : {self.playerToPlay}")
                    sleep(5)
                else:
                    self.game.getGame.play(x, y)
                    self.playerToPlay = (self.playerToPlay%2) + 1
            
            self.game.clock.tick(60)
            self.game.display()
            pygame.display.update()

if __name__ == "__main__":
    game = Game("minmax", "minmax")
    game.run()

