import heapq
from collections import deque
from math import prod
from os import getenv

type Grid = list[list[str]]
type Point = tuple[int, int]

LEFT, RIGHT, UP, DOWN = (0, -1), (0, 1), (-1, 0), (1, 0)
DIRECTIONS = (LEFT, RIGHT, UP, DOWN)

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    lines = [line.strip() for line in f]


def is_in_grid(grid: Grid, i: int, j: int) -> bool:
    return 0 <= i < len(grid) and 0 <= j < len(grid[0])


def count_instructions(grid: Grid) -> int:
    return sum(count_robot_instructions(grid, robot) for robot in find_robots(grid))


def find_robots(grid: Grid) -> list[Point]:
    robots = []
    for j, element in enumerate(grid[0]):
        if element == "@":
            robots.append((0, j))
    return robots


def count_robot_instructions(grid: Grid, start: Point) -> int:
    queue = deque([(start, 0)])
    visited = set()
    while queue:
        current, steps = queue.popleft()
        if current in visited:
            continue
        visited.add(current)
        i, j = current
        if grid[i][j] == "S":
            return steps
        for di, dj in DIRECTIONS:
            ni, nj = i + di, j + dj
            if is_in_grid(grid, ni, nj) and grid[ni][nj] != "#":
                queue.append(((ni, nj), steps + 1))
    return 0


def get_distances(grid: Grid) -> dict[Point, int]:
    rows, cols = len(grid), len(grid[0])

    # BFS to find distances to nearest 'S'
    dist: dict[Point, int] = {}
    queue = deque()
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == "S":
                dist[(i, j)] = 0
                queue.append((i, j))
    while queue:
        i, j = queue.popleft()
        d = dist[(i, j)] + 1
        for di, dj in DIRECTIONS:
            ni, nj = i + di, j + dj
            if (
                is_in_grid(grid, ni, nj)
                and grid[ni][nj] != "#"
                and (ni, nj) not in dist
            ):
                dist[(ni, nj)] = d
                queue.append((ni, nj))

    return dist


def get_moves(
    distances: dict[Point, int],
) -> dict[Point, tuple[Point, Point, Point, Point]]:
    # map of possible moves from points
    moves = {}
    for i, j in distances:
        local_moves = []
        for di, dj in DIRECTIONS:
            ni, nj = i + di, j + dj
            if (ni, nj) in distances:
                # valid move
                local_moves.append((ni, nj))
            else:
                # invalid move, stay in place
                local_moves.append((i, j))
        moves[(i, j)] = tuple(local_moves)

    return moves


def count_robot_bcast_instructions(grid: Grid, starts: list[Point]) -> int:
    distances = get_distances(grid)
    moves = get_moves(distances)

    start_state = tuple(starts)
    max_dist = max(distances[p] for p in start_state)

    # the heapqueue is going to be sorted based on the min number of steps required
    # to find the solution, that is given by the current taken steps plus the max distance
    # of the robots to their nearest S

    # so the queue will track
    #   A: taken steps + max dist to nearest S of the state
    #   B: current steps
    #   C: states (aka robot positions)

    pq = [(max_dist + 0, 0, start_state)]
    # the best number of steps to reach a state seen so far
    best_steps = {start_state: 0}

    while pq:
        # A is only used to sort the pq, not used when processing an item
        _, steps, current = heapq.heappop(pq)

        ns = steps + 1

        # each point has a move per direction
        for i, _ in enumerate(DIRECTIONS):
            next_state = tuple(moves[p][i] for p in current)

            max_dist = max(distances[p] for p in next_state)
            if max_dist == 0:
                return ns

            # if we reached the next_state in the best (minimum) number of steps
            if next_state not in best_steps or ns < best_steps[next_state]:
                best_steps[next_state] = ns
                heapq.heappush(pq, (ns + max_dist, ns, next_state))

    raise ValueError("Robots didn't reach target")


grids: list[Grid] = []
open = False
for line in lines:
    i = -1
    if line == "":
        continue
    elif all(x == "#" for x in line):
        if open:
            open = False
            continue
        open = True
        i += 1
        grids.append([])
    else:
        grids[i].append(list(line))

res = prod(count_instructions(grid) for grid in grids)
print(res)

res = prod(count_robot_bcast_instructions(grid, find_robots(grid)) for grid in grids)
print(res)
