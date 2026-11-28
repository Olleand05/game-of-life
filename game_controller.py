from board_state import Board, BoardState

NEIGHBOUR_OFFSETS = [
    (dy, dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy, dx) != (0, 0)
]


def count_alive_neighbours(board_state: BoardState, row: int, col: int) -> int:
    count = 0
    for dy, dx in NEIGHBOUR_OFFSETS:
        y, x = row + dy, col + dx
        if 0 <= y < board_state.height and 0 <= x < board_state.width:
            count += board_state.board[y][x]
    return count


def next_board_state(board_state: BoardState) -> Board:
    new_board: Board = [[0] * board_state.width for _ in range(board_state.height)]

    for row in range(board_state.height):
        for col in range(board_state.width):
            alive_neighbours = count_alive_neighbours(board_state, row, col)
            is_alive = board_state.board[row][col] == 1
            new_board[row][col] = int(
                alive_neighbours == 3 or (is_alive and alive_neighbours == 2)
            )

    return new_board
