# Game of Life

Conway's Game of Life in the terminal, written in plain Python (3.10+).

## Run

```bash
python main.py
python main.py --pattern glider --width 40 --height 20 --fps 10
```

Options: `--width`, `--height`, `--fps` (frames per second), `--pattern` (`random`, `glider`, or `pulsar`).
Press Ctrl+C to stop. The game also stops when the board is empty or no longer changes.

## Test

```bash
pip install pytest
python -m pytest
```

Run this from the project folder so the tests can import the modules.

## Files

- `board_state.py`: the board and its starting patterns
- `game_controller.py`: the rules (next generation)
- `render.py`: drawing the board in the terminal
- `main.py`: command-line entry point and game loop
- `tests/`: unit tests for the rules
