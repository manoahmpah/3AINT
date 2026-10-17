class ManicMinelayers:
    # == private method == # 
    def __init__(self, m:int , n:int):
        self.__board: list[list[int]]                           = [[0 for _ in range(n)] for _ in range(m)]
        self.__playerToPlay: int                                = 1 # Le joueur qui doit jouer (soit 1 soit 2)
        self.__nPlayers: int                                    = 0 # nombre de joueur.euse.s sur le __board actuellement
        self.__m: int                                           = m # nombre de ligne
        self.__n: int                                           = n # nombre de column
        self.__positions: list[tuple[int | None, int | None]]   = [(None, None), (None, None)] # Traker des positions de chaque joueurs
    def __str__(self):
        board = ""
        for i in range(self.__m):
            board += f"{chr(ord('A')+i)} |"
            for j in range(self.__n):
                if self.__board[i][j] == 0:
                    board += " |"
                elif self.__board[i][j] == 1:
                    board += "x|"
                elif self.__board[i][j] == 2:
                    board += "o|"
                elif self.__board[i][j] == 3:
                    board += "/|"
            board += f"\n"
        board += "  "
        board += " -"*(self.__n) + f"\n"
        board += "  "
        for i in range(self.__n): board += f" {i + 1}"
        return board
    def __allPosibilities(self) -> list[tuple[int, int]]:
        possibilities = []
        iPlayer = self.__playerToPlay - 1
        x, y = self.__positions[iPlayer]
        if x is None or y is None: return possibilities

        for pos in [(1, -2), (2, -1), (1, 2), (2, 1)]:
            rX, rY = pos
            symX, symY = tuple(-x for x in pos)
            if 0 <= x - rX < self.__m and 0 <= y - rY < self.__n:
                possibilities += [(x-rX, y-rY)]

            if 0 <= x - symX < self.__m and 0 <= y - symY < self.__n:
                possibilities += [(x-symX, y-symY)]


        return possibilities
    def __isPossibleToMove(self, i, j) -> bool:
        if self.__nPlayers != 2: return False
        elif (i, j) in self.__allPosibilities(): return True 
        return False

    # == public method == # 
    def put(self, i:int, j:int) -> tuple[bool, str]:
            if self.__nPlayers == 0 and j == 0:
                self.__nPlayers += 1
                self.__board[i][j] = self.__playerToPlay
                self.__positions[0] = (i, j)
                self.__playerToPlay = (self.__playerToPlay%2)+1
                return True, "_"
    
            elif self.__nPlayers == 1 and j == (self.__n - 1):
                self.__nPlayers += 1
                self.__board[i][j] = self.__playerToPlay
                self.__positions[1] = (i, j)
                self.__playerToPlay = (self.__playerToPlay%2)+1
                return True, "_"
            
            return False, "Vous ne pouvez pas placer votre pion ici !"   
    def move(self, i:int, j:int):
        if self.__board[i][j] == 3:
            return

        if self.__isPossibleToMove(i, j):
            iPlayer = self.__playerToPlay - 1
            x, y = self.__positions[iPlayer]

            if x is not None and y is not None: self.__board[x][y] = 3 
            else: return False
            
            self.__board[i][j] = self.__playerToPlay
            self.__positions[iPlayer] = (i, j)
            self.__playerToPlay = (self.__playerToPlay%2) + 1

    # == Getter == #
    @property
    def getBoard(self):
        return self.__board
    @property
    def getPlayerToPlay(self):
        return self.__playerToPlay
    @property
    def getNPlayers(self):
        return self.__nPlayers
    @property
    def getM(self):
        return self.__m
    @property
    def getN(self):
        return self.__n
    @property
    def getPositions(self):
        return self.__positions

    # == Setter == #
    def setBoard(self, newBoard:list[list[int]]):
        self.__board = newBoard
    def setPlayerToPlay(self, newPlayer: int):
        self.__playerToPlay = newPlayer
    def setNPlayer(self, newNPlayer: int):
        self.__nPlayers = newNPlayer
    def setM(self, newM:int):
        self.__m = newM
    def setN(self, newN:int):
        self.__n = newN
    def setPosiotns(self, newPositions: list[tuple[int | None, int | None]]):
        self.__positions = newPositions

if __name__ == "__main__":
    manicMinelayers = ManicMinelayers(5, 10)
    manicMinelayers.put(0, 0)
    manicMinelayers.put(0, 9)
    manicMinelayers.move(2, 1)
    manicMinelayers.move(2, 8)
    manicMinelayers.move(0, 2)
    manicMinelayers.move(4, 7)
    print(manicMinelayers)