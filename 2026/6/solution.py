from pathlib import Path
from collections import defaultdict, deque
from math import isqrt

def solve(data):
    graph = defaultdict(set)

    for line in data.strip().splitlines():
        node, neighbors = line.split("-")
        node = int(node)

        for neighbor in neighbors.split(","):
            neighbor = int(neighbor)
            graph[node].add(neighbor)
            graph[neighbor].add(node)

    n = isqrt(len(graph))
    assert n * n == len(graph), "Grid is not square"

    best_node = None
    best_distance = float("inf")

    for start in graph:
        distances = {start: 0}
        queue = deque([start])

        while queue:
            current = queue.popleft()

            for neighbor in graph[current]:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)

        total_distance = sum(distances.values())

        if total_distance < best_distance:
            best_distance = total_distance
            best_node = start

    return best_node


input_file = Path(__file__).resolve().parent / "input.txt"
data = input_file.read_text().strip()
print(solve(data))