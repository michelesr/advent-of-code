from collections import deque
from enum import Enum
from os import getenv


class State(Enum):
    BLOCKED = 0
    CONNECTED = 1
    OPEN = 2


with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    grid = [list(line.strip()) for line in f]

ROWS, COLUMNS = len(grid), len(grid[0])

LEFT, RIGHT, UP, DOWN = (0, -1), (0, 1), (-1, 0), (1, 0)
DIRECTIONS = (LEFT, RIGHT, UP, DOWN)


def is_in_grid(i: int, j: int) -> bool:
    return 0 <= i < ROWS and 0 <= j < COLUMNS


def get_state(i: int, j: int, dir: tuple[int, int]) -> State:
    if not is_in_grid(i, j):
        return State.BLOCKED

    match grid[i][j]:
        case "#":
            return State.BLOCKED
        case ".":
            return State.OPEN
        case "|":
            return State.CONNECTED if dir in (UP, DOWN) else State.BLOCKED
        case "-":
            return State.CONNECTED if dir in (LEFT, RIGHT) else State.BLOCKED
        case "F":
            return State.CONNECTED if dir in (LEFT, UP) else State.BLOCKED
        case "7":
            return State.CONNECTED if dir in (RIGHT, UP) else State.BLOCKED
        case "L":
            return State.CONNECTED if dir in (DOWN, LEFT) else State.BLOCKED
        case "J":
            return State.CONNECTED if dir in (DOWN, RIGHT) else State.BLOCKED
        case _:
            raise ValueError(f"Invalid neighbor '{grid[i][j]}'")


def find_unique_fit(i: int, j: int) -> str | None:
    states = [get_state(i + di, j + dj, (di, dj)) for (di, dj) in DIRECTIONS]

    match states:
        # L, R, U, D
        case (
            State.BLOCKED,
            State.BLOCKED,
            State.CONNECTED | State.OPEN,
            State.CONNECTED | State.OPEN,
        ) | (
            State.BLOCKED | State.OPEN,
            State.BLOCKED | State.OPEN,
            State.CONNECTED,
            State.CONNECTED,
        ):
            return "|"
        case (
            State.CONNECTED | State.OPEN,
            State.CONNECTED | State.OPEN,
            State.BLOCKED,
            State.BLOCKED,
        ) | (
            State.CONNECTED,
            State.CONNECTED,
            State.BLOCKED | State.OPEN,
            State.BLOCKED | State.OPEN,
        ):
            return "-"
        case (
            State.BLOCKED,
            State.CONNECTED | State.OPEN,
            State.BLOCKED,
            State.CONNECTED | State.OPEN,
        ) | (
            State.BLOCKED | State.OPEN,
            State.CONNECTED,
            State.BLOCKED | State.OPEN,
            State.CONNECTED,
        ):
            return "F"
        case (
            State.CONNECTED | State.OPEN,
            State.BLOCKED,
            State.BLOCKED,
            State.CONNECTED | State.OPEN,
        ) | (
            State.CONNECTED,
            State.BLOCKED | State.OPEN,
            State.BLOCKED | State.OPEN,
            State.CONNECTED,
        ):
            return "7"
        case (
            State.BLOCKED,
            State.CONNECTED | State.OPEN,
            State.CONNECTED | State.OPEN,
            State.BLOCKED,
        ) | (
            State.BLOCKED | State.OPEN,
            State.CONNECTED,
            State.CONNECTED,
            State.BLOCKED | State.OPEN,
        ):
            return "L"
        case (
            State.CONNECTED | State.OPEN,
            State.BLOCKED,
            State.CONNECTED | State.OPEN,
            State.BLOCKED,
        ) | (
            State.CONNECTED,
            State.BLOCKED | State.OPEN,
            State.CONNECTED,
            State.BLOCKED | State.OPEN,
        ):
            return "J"

    return None


queue = deque()
for i in range(ROWS):
    for j in range(COLUMNS):
        if grid[i][j] == ".":
            fit = find_unique_fit(i, j)
            if fit:
                grid[i][j] = fit
                queue.append((i, j))

while queue:
    i, j = queue.popleft()
    for di, dj in DIRECTIONS:
        ni, nj = i + di, j + dj
        if is_in_grid(ni, nj) and grid[ni][nj] == ".":
            fit = find_unique_fit(ni, nj)
            if fit:
                grid[ni][nj] = fit
                queue.append((ni, nj))

BASE_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

total_microseconds = 0
for i, row in enumerate(grid):
    for j, tile in enumerate(row):
        if tile in BASE_TIMES:
            position_factor = 1 + i + 1000 * j
            total_microseconds += BASE_TIMES[tile] * position_factor

print(total_microseconds)
