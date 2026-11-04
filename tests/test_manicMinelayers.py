import random

import pytest

from aint3.manicMinelayers import ManicMinelayers
from aint3.minMax import MinMax


@pytest.fixture
def game() -> ManicMinelayers:
    return ManicMinelayers(5, 10)


@pytest.fixture
def placedGame(game: ManicMinelayers) -> ManicMinelayers:
    game.put(0, 0)
    game.put(3, 9)
    return game


def test_put(game: ManicMinelayers) -> None:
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
def test_move(placedGame: ManicMinelayers) -> None:
    game = placedGame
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


def test_copy_is_independent(placedGame: ManicMinelayers) -> None:
    clone = placedGame.copy()
    clone.play(2, 1)
    assert placedGame.getBoard[0][0] == 1
    assert placedGame.getBoard[2][1] == 0
    assert placedGame.getPositions[0] == (0, 0)
    assert placedGame.getPlayerToPlay == 1


def test_copy_has_all_attributes(placedGame: ManicMinelayers) -> None:
    clone = placedGame.copy()
    assert vars(clone) == vars(placedGame)
    for name, value in vars(placedGame).items():
        if isinstance(value, list):
            assert vars(clone)[name] is not value


def test_random_games_end_with_a_result() -> None:
    for _ in range(50):
        game = ManicMinelayers(5, 10)
        while not game.isOver():
            assert game.play(*random.choice(game.getLegalMoves()))
        assert game.getWinner() in (0, 1, 2)


def test_minmax_returns_legal_move(placedGame: ManicMinelayers) -> None:
    coup = MinMax(placedGame, 1, profondeurMax=3).meilleurCoup()
    assert coup in placedGame.getLegalMoves()


def test_board_and_positions_are_encapsulated(placedGame: ManicMinelayers) -> None:
    plateau = placedGame.getBoard
    plateau[0][0] = 3
    positions = placedGame.getPositions
    positions[0] = (4, 4)
    assert placedGame.getBoard[0][0] == 1
    assert placedGame.getCell(0, 0) == 1
    assert placedGame.getPositions[0] == (0, 0)

def test_board_too_small_is_refused() -> None:
    for m, n in [(0, 10), (5, 1), (1, 1), (-1, 3)]:
        with pytest.raises(ValueError):
            ManicMinelayers(m, n)
    game = ManicMinelayers(1, 2)
    assert game.play(0, 0)
    assert game.play(0, 1)
    assert game.getWinner() == 0
