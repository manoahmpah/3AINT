class ManicMinelayers:
    # == private method == # 
    def __init__(self, m:int , n:int):
        if m < 1 or n < 2: # sinon ça se finit jamais
            raise ValueError(f"Plateau {m}x{n} invalide : il faut m >= 1 et n >= 2")
        self.__board: list[list[int]]                           = [[0 for _ in range(n)] for _ in range(m)]
        self.__playerToPlay: int                                = 1 # Le joueur qui doit jouer (soit 1 soit 2)
        self.__nPlayers: int                                    = 0 # nombre de joueur.euse.s sur le __board actuellement
        self.__m: int                                           = m # nombre de ligne
        self.__n: int                                           = n # nombre de column
        self.__positions: list[tuple[int, int] | tuple[None, None]] = [(None, None), (None, None)] # Traker des positions de chaque joueurs
    def __str__(self) -> str:
        symbols = {0: " ", 1: "x", 2: "o", 3: "/"}
        board = ""
        for i in range(self.__m):
            board += f"{chr(ord('A')+i)} |"
            for j in range(self.__n):
                board += f"{symbols[self.__board[i][j]]}|"
            board += f"\n"
        board += "  "
        board += " -"*(self.__n) + f"\n"
        board += "  "
        for i in range(self.__n): board += f" {i + 1}"
        return board
    def __movesOf(self, player: int) -> list[tuple[int, int]]:
        x, y = self.__positions[player - 1]
        if x is None or y is None:
            return []
        directions = [
            (1, 2), (1, -2), (-1, 2), (-1, -2),
            (2, 1), (2, -1), (-2, 1), (-2, -1)
        ]
        return [
            (i, j)
            for dx, dy in directions
            if 0 <= (i := x + dx) < self.__m
            and 0 <= (j := y + dy) < self.__n
            and self.__board[i][j] == 0
        ]
        
    def doesThePlayerHaveAMove (self, player: int) -> bool:
        return len(self.__movesOf(player)) > 0


    # == public method == # 
    def put(self, i:int, j:int) -> tuple[bool, str]:
        col = 0 if self.__nPlayers == 0 else self.__n - 1
        if self.__nPlayers >= 2 or j != col or not 0 <= i < self.__m or self.__board[i][j] != 0:
            return False, "Vous ne pouvez pas placer votre pion ici !"
        self.__board[i][j] = self.__playerToPlay
        self.__positions[self.__nPlayers] = (i, j)
        self.__nPlayers += 1
        self.__playerToPlay = (self.__playerToPlay%2) + 1
        return True, ""

    def move(self, i:int, j:int) -> bool:
        if self.__nPlayers != 2 or (i, j) not in self.__movesOf(self.__playerToPlay):
            return False

        iPlayer = self.__playerToPlay - 1
        x, y = self.__positions[iPlayer]
        if x is None or y is None:
            return False

        self.__board[x][y] = 3
        self.__board[i][j] = self.__playerToPlay
        self.__positions[iPlayer] = (i, j)
        self.__playerToPlay = (self.__playerToPlay%2) + 1
        return True



    def getLegalMoves(self) -> list[tuple[int, int]]:
        if self.isOver():
            return []

        if self.__nPlayers < 2:
            return self.getStartingMoves()

        return self.__movesOf(self.__playerToPlay)


    def getStartingMoves(self) -> list[tuple[int, int]]:
        if self.__nPlayers == 0:
            col = 0
        elif self.__nPlayers == 1:
            col = self.__n - 1
        else:
            return []

        return [
            (i, col)
            for i in range(self.__m)
            if self.__board[i][col] == 0
        ]

    def getMovesOf(self, player:int) -> list[tuple[int, int]]:
        # Coups licites d'un joueur donné (utile aux heuristiques pour evaluer l'adversaire)
        return self.__movesOf(player)

    def play(self, i: int, j: int) -> bool:
        if self.__nPlayers < 2:
            return self.put(i, j)[0]
        return self.move(i, j)

    
    def getWinner(self) -> int | None:
        # None : partie en cours, 0 : match nul, 1 ou 2 : gagnant
        if self.__nPlayers < 2: return None
        current = self.__playerToPlay
        other = (current%2) + 1
        currentCanMove = len(self.__movesOf(current)) > 0
        otherCanMove = len(self.__movesOf(other)) > 0
        if currentCanMove and otherCanMove: return None
        if currentCanMove: return current
        if otherCanMove: return other
        return 0
    def isOver(self) -> bool:
        return self.getWinner() is not None
    def copy(self) -> "ManicMinelayers":
        new = ManicMinelayers.__new__(ManicMinelayers)
        new.__board = [row[:] for row in self.__board]
        new.__playerToPlay = self.__playerToPlay
        new.__nPlayers = self.__nPlayers
        new.__m = self.__m
        new.__n = self.__n
        new.__positions = list(self.__positions)
        return new

    # == Getter == #
    @property
    def getBoard(self) -> list[list[int]]:
        # sinon ça passe depuis l'extérieur
        return [row[:] for row in self.__board]
    def getCell(self, i: int, j: int) -> int:
        return self.__board[i][j]
    @property
    def getPlayerToPlay(self) -> int:
        return self.__playerToPlay
    @property
    def getNPlayers(self) -> int:
        return self.__nPlayers
    @property
    def getM(self) -> int:
        return self.__m
    @property
    def getN(self) -> int:
        return self.__n
    @property
    def getPositions(self) -> list[tuple[int, int] | tuple[None, None]]:
        return list(self.__positions)

if __name__ == "__main__":
    manicMinelayers = ManicMinelayers(5, 10)
    manicMinelayers.put(0, 0)
    manicMinelayers.put(3, 9)

    
    print(manicMinelayers)