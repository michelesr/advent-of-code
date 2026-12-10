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
        if element == '@':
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
        if grid[i][j] == 'S':
            return steps
        for di, dj in DIRECTIONS:
            ni, nj = i + di, j + dj
            if is_in_grid(grid, ni, nj) and grid[ni][nj] != '#':
                queue.append(((ni, nj), steps + 1))
    return 0

grids : list[Grid] = []
open = False
for line in lines:
    i = -1
    if line == '':
        continue
    elif all(x == '#' for x in line):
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
