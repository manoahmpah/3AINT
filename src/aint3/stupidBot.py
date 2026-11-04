from aint3.manicMinelayers import ManicMinelayers
from random import randrange
class StupidBot:
    def __init__(self, game: ManicMinelayers) -> None:
        self.__game: ManicMinelayers = game

    @property
    def getPos(self) -> tuple[int, int]:
        legalMove = self.__game.getLegalMoves()
        return (legalMove[randrange(0, len(legalMove))])

    # == Getter == #
    @property
    def getGame(self) -> ManicMinelayers:
        return self.__game

    # == Setter == #
    def setGame(self, game: ManicMinelayers) -> None:
        self.__game = game

if __name__ == "__main__":
    game = ManicMinelayers(5, 10)
    st = StupidBot(game)
    print(st.getPos)
