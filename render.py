from board_state import BoardState

ALIVE_CELL = "\u2588" * 2
DEAD_CELL = "  "

CLEAR_SCREEN = "\033[2J"
CURSOR_HOME = "\033[H"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
ERASE_LINE_END = "\033[K"


def clear_screen() -> None:
    print(CLEAR_SCREEN, end="")


def hide_cursor() -> None:
    print(HIDE_CURSOR, end="")


def show_cursor() -> None:
    print(SHOW_CURSOR, end="", flush=True)


def render(board_state: BoardState, generation: int = 0) -> None:
    lines = [
        "".join(ALIVE_CELL if cell == 1 else DEAD_CELL for cell in row)
        for row in board_state.board
    ]
    lines.append(f"Generation: {generation}{ERASE_LINE_END}")
    print(CURSOR_HOME + "\n".join(lines), flush=True)
