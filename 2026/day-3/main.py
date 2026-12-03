from os import getenv

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    grid = [list(line.strip()) for line in f]

ROWS, COLUMNS = len(grid), len(grid[0])


def is_in_grid(i, j):
    return 0 <= i < ROWS and 0 <= j < COLUMNS


def run(grid, part_two=False):
    start = ((0, 0), (0, 1), (1, 0), (1, 1))
    visited = set()
    stack = [start]
    res = 0

    while stack:
        current = stack.pop()
        if current in visited:
            continue
        visited.add(current)

        a, b, c, d = current
        if (
            grid[a[0]][a[1]]
            == grid[b[0]][b[1]]
            == grid[c[0]][c[1]]
            == grid[d[0]][d[1]]
            == "#"
        ):
            res += 1

        # same square dimension: right
        na = (a[0], a[1] + 1)
        nb = (b[0], b[1] + 1)
        nc = (c[0], c[1] + 1)
        nd = (d[0], d[1] + 1)
        next = (na, nb, nc, nd)

        if all(is_in_grid(*x) for x in next):
            stack.append(next)

        # same square dimension: down
        na = (a[0] + 1, a[1])
        nb = (b[0] + 1, b[1])
        nc = (c[0] + 1, c[1])
        nd = (d[0] + 1, d[1])
        next = (na, nb, nc, nd)

        if all(is_in_grid(*x) for x in next):
            stack.append(next)

        # rotate square clockwise
        na = (a[0], a[1] + 1)
        nb = (b[0] + 1, b[1])
        nc = (c[0] - 1, c[1])
        nd = (d[0], d[1] - 1)
        next = (na, nb, nc, nd)

        # optimize by removing redundant squares, making sure that na is the top most corner
        if (
            part_two
            and all(is_in_grid(*x) for x in next)
            and na[0] <= nb[0]
            and na[1] < nb[1]
        ):
            stack.append(next)

        # expand square area
        na = a
        nb = (b[0], b[1] + 1)
        nc = (c[0] + 1, c[1])
        nd = (d[0] + 1, d[1] + 1)
        next = (na, nb, nc, nd)

        if all(is_in_grid(*x) for x in next):
            stack.append(next)

    return res


if __name__ == "__main__":
    print(run(grid, part_two=False))
    print(run(grid, part_two=True))
