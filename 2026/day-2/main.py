from collections import Counter
from os import getenv

COLORS = ('r', 'o', 'y', 'g', 'b', 'v')
distances = {}

BEST_COLORS = {
    'r': ('r', 'v', 'b', 'g', 'y', 'o'),
    'o': ('o', 'r', 'v', 'b', 'g', 'y'),
    'y': ('y', 'o', 'r', 'v', 'b', 'g'),
    'g': ('g', 'y', 'o', 'r', 'v', 'b'),
    'b': ('b', 'g', 'y', 'o', 'r', 'v'),
    'v': ('v', 'b', 'g', 'y', 'o', 'r'),
}

def find_best_color(current, available_colors):
    candidates = BEST_COLORS[current]
    for candidate in candidates:
        if candidate in available_colors:
            return candidate
    raise ValueError(f"Cannot find best color for {current} in {available_colors}")
        

def get_distance(a, b):
    waypoints = (a, b)
    if waypoints in distances:
        return distances[waypoints]

    if a == b:
        distance = 6
    else:
        distance = COLORS.index(b) - COLORS.index(a)
        if distance <= 0:
            distance += 6
    distances[waypoints] = distance
    return distance


with open(getenv("AOC_INPUT", "example_input.txt"), "r") as f:
    instructions = tuple(f.read().strip())

# part 1
total_distance = 0
current = 'r'

for waypoint in instructions:
    total_distance += get_distance(current, waypoint)
    current = waypoint

print(total_distance)

# part 2
total_distance = 0

counts = Counter(instructions)
colors = set(instructions)
current = 'r'

while colors:
    best = find_best_color(current, colors)
    total_distance += get_distance(current, best) + 6 * (counts[best] - 1)
    colors -= {best}
    current = best

print(total_distance)
