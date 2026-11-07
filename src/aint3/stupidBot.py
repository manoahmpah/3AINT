from aint3.manicMinelayers import ManicMinelayers
from random import randrange
class StupidBot:
    def __init__(self, game: ManicMinelayers) -> None:
        self.__game: ManicMinelayers = game
    def getMove(self) -> tuple[int, int] | tuple[None, None]:
        legalMove = self.__game.getLegalMoves()
        if not legalMove:
            return (None, None)
        return legalMove[randrange(0, len(legalMove))]

if __name__ == "__main__":
    game = ManicMinelayers(5, 10)
    st = StupidBot(game)
    print(st.getMove())