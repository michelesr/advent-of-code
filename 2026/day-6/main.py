from collections import defaultdict, deque
from copy import copy
from math import sqrt
from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    lights = {
        int(l[0]): {int(n) for n in l[1].split(",")}
        for l in [line.strip().split("-") for line in f]
    }

# complete the connection graph
for k, v in copy(lights).items():
    for light in v:
        if light not in lights:
            lights[light] = set()
        lights[light].add(k)

# find the corners (they have only 2 connections)
corners = [k for k, v in lights.items() if len(v) == 2]

# if there are N lights, it's a sqrt(N) * sqrt(N) grid
side_len_float = sqrt(len(lights))
SIDE_LEN = int(side_len_float)

# the sqrt must be integer, otherwise there won't be an unique center
assert side_len_float == SIDE_LEN


def is_in_grid(i, j):
    return 0 <= i < SIDE_LEN and 0 <= j < SIDE_LEN


def part_one():
    # this was part 1 code, redudant now that we build the whole grid

    # the number of min steps to reach the center is sqrt(N) - 1
    max_steps = SIDE_LEN - 1

    # we can look for non intersecting paths of length max_steps from the corners
    # and 4 of them should have reached the center
    queue = deque([(c, 0) for c in corners])
    visited = set()
    # when a path of the right length is found, count how many times
    found = defaultdict(lambda: 0)

    while queue:
        light, steps = queue.popleft()
        if steps >= max_steps:
            found[light] += 1
            if found[light] == 4:
                print(light)
                return
            continue
        elif light in visited:
            continue
        visited.add(light)
        for next in lights[light]:
            queue.append((next, steps + 1))


def part_one_and_two():
    # fill the first row of the grid
    placed = {corners[0]}
    # choose any of corners as the top left
    grid = {(0, 0): corners[0]}
    current = corners[0]

    for j in range(1, SIDE_LEN):
        # find neighbors to place
        neighbors = lights[current] - placed

        # place first neighbors with at most 3 neighbors
        for neighbor in neighbors:
            if len(lights[neighbor]) <= 3:
                placed.add(neighbor)
                grid[(0, j)] = neighbor
                current = neighbor
                break
        else:
            raise ValueError("No valid candidate")

    # fill the rest of the grid
    for i in range(1, SIDE_LEN):
        for j in range(SIDE_LEN):
            # look at the piece on top
            top = grid[(i - 1, j)]

            # find the only left unassigned neighbor
            # (neighbor, ) asserts that there's only one and unpacks the set
            (neighbor,) = lights[top] - placed

            placed.add(neighbor)
            grid[(i, j)] = neighbor

    # print part one result
    center = (SIDE_LEN // 2, SIDE_LEN // 2)
    print(grid[center])

    targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
    final_target = 2026

    if SIDE_LEN == 3:
        targets = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        final_target = 7

    # all the possible grid transformations
    transforms = [
        lambda i, j: (i, j),
        lambda i, j: (i, -j),
        lambda i, j: (-i, j),
        lambda i, j: (-i, -j),
        lambda i, j: (j, i),
        lambda i, j: (j, -i),
        lambda i, j: (-j, i),
        lambda i, j: (-j, -i),
    ]

    # inverted map that gives the position of the lights in the grid
    coords = {light: position for position, light in grid.items()}

    for t in transforms:
        # transform the 1st light coords and calculate the offset to apply to the other lights
        x, y = t(*coords[1])
        dx = targets[1][0] - x
        dy = targets[1][1] - y

        # check if lights 2 and 3 land on their exact targets
        if all(
            (t(*coords[k])[0] + dx, t(*coords[k])[1] + dy) == targets[k] for k in (2, 3)
        ):
            # calculate the translated final target and print it
            tx, ty = t(*coords[final_target])
            print(f"{tx + dx},{ty + dy}")
            return

    raise ValueError("No matching orientation found!")


if __name__ == "__main__":
    part_one_and_two()
