
from pathlib import Path
from collections import defaultdict


def solve(data):
    graph = defaultdict(set)

    # Parse undirected graph
    for line in data.strip().splitlines():
        node, neighbors = line.split("-")
        node = int(node)

        for neighbor in map(int, neighbors.split(",")):
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    corners = [node for node in graph if len(graph[node]) == 2]
    assert len(corners) == 4

    first = corners[0]
    row = [first]

    current = first
    previous = None

    while True:
        candidates = [
            n for n in graph[current]
            if n != previous and len(graph[n]) < 4
        ]

        if not candidates:
            break

        nxt = candidates[0]
        row.append(nxt)
        previous, current = current, nxt

        if current in corners and current != first:
            break

    size = len(row)
    grid = [row]

    while len(grid) < size:
        previous_row = grid[-2] if len(grid) >= 2 else []
        current_row = grid[-1]

        next_row = []

        for node in current_row:
            candidates = (
                graph[node] - set(current_row) - set(previous_row)
            )

            assert len(candidates) == 1
            next_row.append(candidates.pop())

        grid.append(next_row)

    positions = {}

    for y, row in enumerate(grid):
        for x, node in enumerate(row):
            positions[node] = (x, y)

    targets = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    x1, y1 = positions[1]

    transforms = [
        lambda x, y: ( x,  y),
        lambda x, y: ( x, -y),
        lambda x, y: (-x,  y),
        lambda x, y: (-x, -y),
        lambda x, y: ( y,  x),
        lambda x, y: ( y, -x),
        lambda x, y: (-y,  x),
        lambda x, y: (-y, -x),
    ]

    for transform in transforms:
        tx1, ty1 = transform(x1, y1)

        dx = targets[1][0] - tx1
        dy = targets[1][1] - ty1

        def place(node):
            x, y = transform(*positions[node])
            return x + dx, y + dy

        if all(place(node) == coord
               for node, coord in targets.items()):

            return place(2026)

    raise ValueError("No valid orientation found")


input_file = Path(__file__).resolve().parent / "input.txt"
data = input_file.read_text().strip()
print(solve(data))