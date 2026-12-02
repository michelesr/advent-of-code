from os import getenv

COLORS = ('r', 'o', 'y', 'g', 'b', 'v')
distances = {}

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

total_distance = 0
current = 'r'

for waypoint in instructions:
    total_distance += get_distance(current, waypoint)
    current = waypoint

print(total_distance)
