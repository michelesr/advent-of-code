import heapq
import re
from os import getenv


def parse_input(text):
    """Parses the puzzle input into a dictionary of room definitions."""
    rooms = {}
    blocks = re.split(r"\n\s*\n", text.strip())
    i = 0
    while i < len(blocks):
        header = blocks[i].strip()
        if header.startswith('Room "'):
            name = header.split('"')[1]
            rec_grid = [
                list(line.strip()) for line in blocks[i + 1].strip().splitlines()
            ]
            mun_grid = [
                list(line.strip()) for line in blocks[i + 2].strip().splitlines()
            ]
            rooms[name] = {"rec": rec_grid, "mun": mun_grid}
            i += 3
        else:
            i += 1
    return rooms


def solve_mundane_room(grid):
    """
    Base case (Level 0): Computes all-pairs shortest paths between the 4 outer
    doorways ('U', 'D', 'L', 'R') of a mundane room grid using BFS.
    """
    N = len(grid)
    doors = {}

    # Locate the single doorway on each outer wall
    for c in range(N):
        if grid[0][c] == ".":
            doors["U"] = (0, c)
        if grid[N - 1][c] == ".":
            doors["D"] = (N - 1, c)
    for r in range(N):
        if grid[r][0] == ".":
            doors["L"] = (r, 0)
        if grid[r][N - 1] == ".":
            doors["R"] = (r, N - 1)

    dists = {}
    for d_start, start_pos in doors.items():
        # Standard BFS from start_pos
        queue = [(start_pos[0], start_pos[1], 0)]
        visited = {start_pos}
        pos_dist = {start_pos: 0}

        head = 0
        while head < len(queue):
            r, c, d = queue[head]
            head += 1
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < N
                    and 0 <= nc < N
                    and grid[nr][nc] == "."
                    and (nr, nc) not in visited
                ):
                    visited.add((nr, nc))
                    pos_dist[(nr, nc)] = d + 1
                    queue.append((nr, nc, d + 1))

        for d_end, end_pos in doors.items():
            if end_pos in pos_dist:
                dists[(d_start, d_end)] = pos_dist[end_pos]

    return dists


def contract_recursive_room(rec_grid, prev_level_dists):
    """
    Inductive step: Given a recursive layout of rooms and the 4-doorway shortest-path
    dictionaries from level k-1, builds a contracted graph of the N x N sub-rooms
    and computes all-pairs shortest paths between the macro-room's 4 outer doorways.
    """
    N = len(rec_grid)
    adj = {}

    def add_edge(u, v, w):
        adj.setdefault(u, []).append((v, w))

    # 1. Internal edges: traversals across each sub-room (r, c)
    for r in range(N):
        for c in range(N):
            room_type = rec_grid[r][c]
            room_dists = prev_level_dists[room_type]
            for (d1, d2), w in room_dists.items():
                add_edge((r, c, d1), (r, c, d2), w)

    # 2. Boundary edges: stepping between adjacent sub-rooms (cost = 1 step)
    for r in range(N):
        for c in range(N):
            if r + 1 < N:
                add_edge((r, c, "D"), (r + 1, c, "U"), 1)
                add_edge((r + 1, c, "U"), (r, c, "D"), 1)
            if c + 1 < N:
                add_edge((r, c, "R"), (r, c + 1, "L"), 1)
                add_edge((r, c + 1, "L"), (r, c, "R"), 1)

    # 3. Identify the 4 macro-doorways on the perimeter of this N x N grid.
    # Because every sub-grid has a doorway on each outer edge, the macro-doorway
    # on a given side is simply the one reachable from the opposite side (or the unique
    # connected opening along that outer wall).
    macro_doors = {"U": [], "D": [], "L": [], "R": []}
    for i in range(N):
        macro_doors["U"].append((0, i, "U"))
        macro_doors["D"].append((N - 1, i, "D"))
        macro_doors["L"].append((i, 0, "L"))
        macro_doors["R"].append((i, N - 1, "R"))

    # Run Dijkstra from all candidate perimeter ports to find exact macro-doorway pairs
    new_dists = {}
    for side_start, start_nodes in macro_doors.items():
        pq = [(0, node) for node in start_nodes]
        heapq.heapify(pq)
        best = {node: 0 for node in start_nodes}

        while pq:
            d, u = heapq.heappop(pq)
            if d > best.get(u, float("inf")):
                continue
            for v, w in adj.get(u, []):
                nd = d + w
                if nd < best.get(v, float("inf")):
                    best[v] = nd
                    heapq.heappush(pq, (nd, v))

        for side_end, end_nodes in macro_doors.items():
            min_d = min(
                (best.get(node, float("inf")) for node in end_nodes),
                default=float("inf"),
            )
            if min_d < float("inf"):
                new_dists[(side_start, side_end)] = min_d

    return new_dists


def solve(puzzle_input, expansions=8):
    rooms = parse_input(puzzle_input)

    # Level 0: Mundane deployment of every room type
    current_dists = {
        name: solve_mundane_room(data["mun"]) for name, data in rooms.items()
    }

    # Perform `expansions` recursive steps (8 expansions + 1 initial T = 9 recursive layers)
    total_layers = expansions + 1
    for _ in range(total_layers):
        next_dists = {}
        for name, data in rooms.items():
            next_dists[name] = contract_recursive_room(data["rec"], current_dists)
        current_dists = next_dists

    # The final answer is the shortest path from Left ('L') to Right ('R') of room 'T'
    return current_dists["T"][("L", "R")]


with open(getenv("AOC_INPUT", "example_input.txt")) as f:
    data = f.read()

print(solve(data, expansions=8))
