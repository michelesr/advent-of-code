from os import getenv

import sympy

with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    lines = [line.strip() for line in f]

equations = []

for line in lines:
    if " is at " in line:
        a, raw_pos = line.split(" is at ")
        x, y = (int(x) for x in raw_pos.split(","))
        sx, sy = sympy.symbols(f"{a}_x {a}_y")
        equations.append(sx - x)
        equations.append(sy - y)

    elif " from " in line:
        chunks = line.split(" ")
        a = chunks[0]
        raw_pos = chunks[2]
        dx, dy = tuple(int(x) for x in raw_pos.split(","))
        b = chunks[4]

        ax, bx, ay, by = sympy.symbols(f"{a}_x {b}_x {a}_y {b}_y")
        equations.append(bx + dx - ax)
        equations.append(by + dy - ay)

    elif " is between " in line:
        chunks = line.split(" ")
        a = chunks[0]
        b = chunks[3]
        c = chunks[5]

        ax, bx, cx, ay, by, cy = sympy.symbols(f"{a}_x {b}_x {c}_x {a}_y {b}_y {c}_y")
        equations.append(bx + cx - (2 * ax))
        equations.append(by + cy - (2 * ay))

sx, sy, xx, xy = sympy.symbols("SHOVEL_x SHOVEL_y X_x X_y")
res = sympy.solve(equations)

print(f"{res[sx]},{res[sy]}")
if len(lines) > 10:
    print(f"{res[xx]},{res[xy]}")
