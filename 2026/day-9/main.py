from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    grid = [list(line.strip()) for line in f if line.strip()]

ROWS = len(grid)
COLS = len(grid[0])

UP, DOWN, LEFT, RIGHT = 0, 1, 2, 3
DIRECTIONS = {UP: (-1, 0), DOWN: (1, 0), LEFT: (0, -1), RIGHT: (0, 1)}
OPPOSITE_DIR = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}

T, F = True, False
# map pipes to ports (up, down, left, right)
PIPE_TO_PORTS = {
    "|": (T, T, F, F),
    "-": (F, F, T, T),
    "F": (F, T, F, T),
    "7": (F, T, T, F),
    "L": (T, F, F, T),
    "J": (T, F, T, F),
}
# invert the map
PORTS_TO_PIPE = {ports: pipe for pipe, ports in PIPE_TO_PORTS.items()}

# print times for the print time calculation
BASE_PRINT_TIMES = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

def is_in_grid(i: int, j: int):
    return 0 <= i < ROWS and 0 <= j < COLS


def calculate_print_time() -> int:
    """Calculate total microseconds to print all known trace tiles on the board."""
    total_microseconds = 0
    for row_idx, row in enumerate(grid):
        for col_idx, tile in enumerate(row):
            if tile in BASE_PRINT_TIMES:
                position_factor = 1 + row_idx + (1000 * col_idx)
                total_microseconds += BASE_PRINT_TIMES[tile] * position_factor
    return total_microseconds


def does_connect(i: int, j: int, dir_index: int) -> bool | None:
    """
    Does neighbor (i, j) connect by providing a port compatible with dir:
    When None is returned, it is not yet possible to determine.
    """
    if not is_in_grid(i, j) or grid[i][j] == "#":
        return False

    pipe = grid[i][j]
    if pipe != ".":
        return PIPE_TO_PORTS[pipe][dir_index]
    return None


def get_compatible_pipes(i: int, j: int) -> list[str]:
    """Return all valid pipe characters for (i, j) given its current neighbors."""
    connections = {
        k: does_connect(i + di, j + dj, OPPOSITE_DIR[k])
        for k, (di, dj) in DIRECTIONS.items()
    }
    return [
        pipe
        for pipe, conn in PIPE_TO_PORTS.items()
        if all(
            connections[d] is None or connections[d] == conn[d]
            for d in DIRECTIONS
        )
    ]


def solve_part_one() -> None:
    cont = True
    while cont:
        cont = False
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == ".":
                    compatible_pipes = get_compatible_pipes(i, j)
                    if len(compatible_pipes) == 1:
                        grid[i][j] = compatible_pipes[0]
                        cont = True


def solve_part_two() -> None:
    expected_loop_len = sum(tile != "#" for row in grid for tile in row)
    damaged_tiles = [
        (i, j) for i in range(ROWS) for j in range(COLS) if grid[i][j] == "."
    ]
    if not damaged_tiles:
        return

    def has_premature_loop(si: int, sj: int) -> bool:
        """
        Check if placing a pipe at (si, sj) created a closed loop
        shorter than expected_loop_len.
        """
        prev = None
        curr = (si, sj)
        steps = 0

        while True:
            i, j = curr
            pipe = grid[i][j]
            if pipe == ".":
                return False

            steps += 1

            # get the two pipe ends
            up, down, left, right = PIPE_TO_PORTS[pipe]
            pipe_ends = [
                n
                for is_conn, n in (
                    (up, (i - 1, j)),
                    (down, (i + 1, j)),
                    (left, (i, j - 1)),
                    (right, (i, j + 1)),
                )
                if is_conn
            ]

            # the pipe connects two end, pick the unvisited one
            # when prev == None, we pick the first end, as if it's a loop
            # it can be traversed in both directions and still be detected
            next = pipe_ends[1] if pipe_ends[0] == prev else pipe_ends[0]

            if next == (si, sj):
                # closed a loop, valid only if it covers every trace tile on the board
                return steps != expected_loop_len

            prev, curr = curr, next

    def propagate_from(seeds: list[tuple[int, int]]) -> list[tuple[int, int]] | None:
        """
        Propagate forced deductions after a guess.
        Returns list of (i, j) filled so they can be undone on backtrack, or None on contradiction.
        """
        filled: list[tuple[int, int]] = []
        stack = list(seeds)

        # if propagate_from fails, it rolls back immediately
        def rollback():
            for fi, fj in filled:
                grid[fi][fj] = "."

        while stack:
            ci, cj = stack.pop()
            for di, dj in DIRECTIONS.values():
                ni, nj = ci + di, cj + dj
                if is_in_grid(ni, nj) and grid[ni][nj] == ".":
                    compatible = get_compatible_pipes(ni, nj)
                    if not compatible:
                        rollback()
                        return None
                    if len(compatible) == 1:
                        grid[ni][nj] = compatible[0]
                        filled.append((ni, nj))
                        if has_premature_loop(ni, nj):
                            rollback()
                            return None
                        stack.append((ni, nj))

        # if we didn't rollback, we pass the filled pieces back so that they
        # can eventually be rolled back in the future if necessary
        return filled

    def next_unresolved_index(start_idx: int) -> int:
        while start_idx < len(damaged_tiles):
            i, j = damaged_tiles[start_idx]
            if grid[i][j] == ".":
                return start_idx
            start_idx += 1
        return start_idx

    # Each stack frame: [tile_index, remaining_candidate_pipes, cells_modified_by_current_guess]
    stack: list[tuple[int, list[str], list[tuple[int, int]]]] = [
        (0, get_compatible_pipes(*damaged_tiles[0]), [])
    ]

    while stack:
        idx, candidates, modified = stack[-1]
        i, j = damaged_tiles[idx]

        # Undo changes from the previous candidate tried at this stack level
        for mi, mj in modified:
            grid[mi][mj] = "."
        modified.clear()

        if not candidates:
            # we only remove from the stack after we tested all the candidates
            stack.pop()
            continue

        # Try the next candidate pipe for (i, j)
        pipe = candidates.pop()
        grid[i][j] = pipe
        modified.append((i, j))

        if has_premature_loop(i, j):
            continue

        forced = propagate_from([(i, j)])
        # configuration is invalid, so move on
        if forced is None:
            continue
        # keep track of the propagated pieces so we can roll them back
        # when we try another candidate from the same stack entry
        modified.extend(forced)

        next_idx = next_unresolved_index(idx + 1)
        # if there are no more tiles to solve
        if next_idx == len(damaged_tiles):
            # grid is solved
            return  

        ni, nj = damaged_tiles[next_idx]
        next_candidates = get_compatible_pipes(ni, nj)
        if next_candidates:
            stack.append((next_idx, next_candidates, []))

    raise ValueError("No valid single-loop configuration found.")


if __name__ == "__main__":
    solve_part_one()
    print(calculate_print_time())
    solve_part_two()
    print(calculate_print_time())
