class ManicMinelayers:
    def __init__(self, m:int , n:int):
        self.__board                                            = [[0 for _ in range(n)] for _ in range(m)]
        self.__playerToPlay: int                                = 1
        self.__nPlayers: int                                    = 0 # nombre de joueur.euse.s sur le __board actuellement
        self.__m: int                                           = m # nombre de ligne
        self.__n: int                                           = n # nombre de column
        self.__positions: list[tuple[int | None, int | None]]   = [(None, None), (None, None)]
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
            board += f"\n"
        board += "  "
        board += " -"*(self.__n) + f"\n"
        board += "  "
        for i in range(self.__n): board += f" {i + 1}"
        return board
    def put(self, i, j) -> tuple[bool, str]:
        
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
    def isPossibleToMove(self, i, j) -> bool:
        return False


if __name__ == "__main__":
    manicMinelayers = ManicMinelayers(5, 10)
    manicMinelayers.put(0, 0)
    manicMinelayers.put(0, 9)
    print(manicMinelayers)