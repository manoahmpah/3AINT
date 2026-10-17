from aint3.manicMinelayers import ManicMinelayers

game = ManicMinelayers(5, 10)
def test_put():
    # REGLE 1 : le premier joueur dépose son pion où il veut sur la première colonne.
    game.put(0, 1)
    assert game.getBoard[0][1] == 0
    assert game.getNPlayers == 0
    assert game.getPlayerToPlay == 1

    game.put(0, 0)
    assert game.getBoard[0][0] == 1
    assert game.getNPlayers == 1
    assert game.getPlayerToPlay == 2
    # ==============================================================================
    # REGLE 2 : le second fait de même sur la dernière colonne.
    game.put(1, 4)
    assert game.getBoard[1][4] == 0
    assert game.getNPlayers == 1
    assert game.getPlayerToPlay == 2

    game.put(3, 9)
    assert game.getBoard[3][9] == 2
    assert game.getNPlayers == 2
    assert game.getPlayerToPlay == 1
    # ==============================================================================
def test_move():
    game.move(1, 0)
    assert game.getBoard[1][0] == 0
    assert game.getBoard[0][0] == 1
    assert game.getPlayerToPlay == 1

    game.move(2, 1)
    assert game.getBoard[0][0] == 3
    assert game.getBoard[2][1] == 1
    assert game.getPlayerToPlay == 2

    game.move(1, 8)
    game.move(0, 0)
    assert game.getBoard[0][0] == 3
    assert game.getBoard[2][1] == 1
    assert game.getPlayerToPlay == 1

