import random

Board = list[list[int]]

INITIAL_DEAD_CHANCE = 0.5

# Alive cells are represented by "#" and dead cells are represented by "."
GLIDER = [
    ".#.",
    "..#",
    "###",
]

PULSAR = [
    "..###...###..",
    ".............",
    "#....#.#....#",
    "#....#.#....#",
    "#....#.#....#",
    "..###...###..",
    ".............",
    "..###...###..",
    "#....#.#....#",
    "#....#.#....#",
    "#....#.#....#",
    ".............",
    "..###...###..",
]


class BoardState:
    def __init__(self, width: int, height: int, board: Board | None = None) -> None:
        self.width = width
        self.height = height
        self.board: Board = (
            board if board is not None else [[0] * width for _ in range(height)]
        )
        
    @classmethod
    def random_board(cls, width: int, height: int) -> "BoardState":
        """Randomized board where every cell has a chance to be dead or alive, 
        chance is determined by INITIAl_DEAD_CHANCE"""
        board = [
            [1 if random.random() > INITIAL_DEAD_CHANCE else 0 for _ in range(width)]
            for _ in range(height)
        ]
        return cls(width, height, board)

    @classmethod
    def from_pattern(
        cls,
        width: int,
        height: int,
        pattern: list[str],
        margin: int = 0,
        centered: bool = True,
    ) -> "BoardState":
        """Place a text pattern ("#" = alive) on a new board."""
        pattern_height = len(pattern)
        pattern_width = len(pattern[0])
        needed_width = pattern_width + 2 * margin
        needed_height = pattern_height + 2 * margin
        if width < needed_width or height < needed_height:
            raise ValueError(
                f"This pattern needs a board of at least {needed_width}x{needed_height}."
            )

        top = (height - pattern_height) // 2 if centered else 0
        left = (width - pattern_width) // 2 if centered else 0

        state = cls(width, height)
        for row, line in enumerate(pattern):
            for col, char in enumerate(line):
                if char == "#":
                    state.board[top + row][left + col] = 1
        return state

    @classmethod
    def pulsar(cls, width: int, height: int) -> "BoardState":
        """Pulsar: repeats every 3 generations. Needs at least 15x15."""
        return cls.from_pattern(width, height, PULSAR, margin=1)

    @classmethod
    def glider(cls, width: int, height: int) -> "BoardState":
        """Glider: small cluster gliding from top left to bottom right."""
        return cls.from_pattern(width, height, GLIDER, centered=False)

    def is_empty(self) -> bool:
        """Returns true if no cells are alive"""
        return not any(any(row) for row in self.board)
