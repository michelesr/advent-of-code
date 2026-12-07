from os import getenv

import z3

with open(getenv("AOC_INPUT", "example_input.txt")) as f:
    lines = [line.strip() for line in f if line.strip()]

solver = z3.Solver()

for line in lines:
    if " is at " in line:
        a, raw_pos = line.split(" is at ")
        x, y = (int(v) for v in raw_pos.split(","))
        ax, ay = z3.Reals(f"{a}_x {a}_y")
        solver.add(ax == x, ay == y)

    elif " from " in line:
        chunks = line.split(" ")
        a, raw_pos, b = chunks[0], chunks[2], chunks[4]
        dx, dy = (int(v) for v in raw_pos.split(","))
        ax, bx, ay, by = z3.Reals(f"{a}_x {b}_x {a}_y {b}_y")
        solver.add(ax == bx + dx, ay == by + dy)

    elif " is between " in line:
        chunks = line.split(" ")
        a, b, c = chunks[0], chunks[3], chunks[5]
        ax, bx, cx, ay, by, cy = z3.Reals(f"{a}_x {b}_x {c}_x {a}_y {b}_y {c}_y")
        solver.add(2 * ax == (bx + cx), 2 * ay == (by + cy))

solver.check()
m = solver.model()

sx, sy, xx, xy = z3.Reals("SHOVEL_x SHOVEL_y X_x X_y")
print(f"{m[sx]},{m[sy]}")
print(f"{m[xx]},{m[xy]}")
