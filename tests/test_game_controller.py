from board_state import BoardState
from game_controller import count_alive_neighbours, next_board_state


def make_state(width, height, alive_cells):
    state = BoardState.dead(width, height)
    for row, col in alive_cells:
        state.board[row][col] = 1
    return state


def alive_set(board):
    return {(r, c) for r, row in enumerate(board) for c, cell in enumerate(row) if cell}


def test_count_alive_neighbours_ignores_the_cell_itself():
    state = make_state(3, 3, [(1, 1), (0, 0), (2, 2)])
    assert count_alive_neighbours(state, 1, 1) == 2


def test_count_alive_neighbours_in_corner_handles_edges():
    state = make_state(3, 3, [(0, 1), (1, 0), (1, 1)])
    assert count_alive_neighbours(state, 0, 0) == 3


def test_lonely_cell_dies():
    state = make_state(5, 5, [(2, 2)])
    assert alive_set(next_board_state(state)) == set()


def test_block_is_stable():
    block = [(1, 1), (1, 2), (2, 1), (2, 2)]
    state = make_state(4, 4, block)
    assert alive_set(next_board_state(state)) == set(block)


def test_blinker_flips():
    state = make_state(5, 5, [(2, 1), (2, 2), (2, 3)])
    assert alive_set(next_board_state(state)) == {(1, 2), (2, 2), (3, 2)}


def test_glider_moves_diagonally_after_four_generations():
    state = BoardState.glider(6, 6)
    start = alive_set(state.board)
    for _ in range(4):
        state.board = next_board_state(state)
    assert alive_set(state.board) == {(r + 1, c + 1) for r, c in start}


def test_next_board_state_does_not_modify_input():
    state = make_state(5, 5, [(2, 1), (2, 2), (2, 3)])
    before = [row[:] for row in state.board]
    next_board_state(state)
    assert state.board == before
