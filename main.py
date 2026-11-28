import argparse
import os
import time

from board_state import BoardState
from game_controller import next_board_state
from render import clear_screen, hide_cursor, render, show_cursor

PATTERNS = {
    "random": BoardState.random_board,
    "glider": BoardState.glider,
    "pulsar": BoardState.pulsar,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Conway's Game of Life")
    parser.add_argument("--width", type=int, default=30, help="board width in cells")
    parser.add_argument("--height", type=int, default=20, help="board height in cells")
    parser.add_argument("--fps", type=float, default=10, help="frames per second")
    parser.add_argument("--pattern", choices=PATTERNS, default="random")
    args = parser.parse_args()

    if args.width < 3 or args.height < 3:
        parser.error("--width and --height must be at least 3")
    if args.fps <= 0:
        parser.error("--fps must be greater than zero")
    return args


def main() -> None:
    args = parse_args()
    state = PATTERNS[args.pattern](args.width, args.height)
    generation = 0
    message = "Stopped."
    frame_delay = 1/args.fps

    if os.name == "nt":
        os.system("")  # enables ANSI escape codes in older Windows consoles

    try:
        clear_screen()
        hide_cursor()
        while True:
            render(state, generation)
            if state.is_empty():
                message = "Everything died."
                break
            new_board = next_board_state(state)
            if new_board == state.board:
                message = "The board is stable."
                break
            state.board = new_board
            generation += 1
            time.sleep(frame_delay)
    except KeyboardInterrupt:
        pass
    finally:
        show_cursor()

    print(message)


if __name__ == "__main__":
    main()
