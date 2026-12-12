from pathlib import Path

import re
import heapq
from collections import deque
from math import inf


SIZE = 19
EXPANSIONS = 8+1


def parse_input(filename):
    path = Path(__file__).resolve().parent / filename
    text = path.read_text()
    rooms = {}

    matches = list(re.finditer(
        r'^Room "([^"]+)":\s*$',
        text,
        re.MULTILINE
    ))

    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        lines = [line.strip() for line in text[match.end():end].splitlines() if line.strip()]

        recursive = lines[:SIZE]
        mundane = lines[SIZE:SIZE * 2]

        assert len(recursive) == SIZE, match.group(1)
        assert len(mundane) == SIZE, match.group(1)
        assert all(len(row) == SIZE for row in recursive)
        assert all(len(row) == SIZE for row in mundane)

        rooms[match.group(1)] = (recursive, mundane)

    return rooms


# Find every doorway along the edges
def get_portals(grid):
    portals = []

    for x in range(SIZE):
        if grid[0][x] == '.':
            portals.append(('T', x))
        if grid[SIZE - 1][x] == '.':
            portals.append(('B', x))

    for y in range(SIZE):
        if grid[y][0] == '.':
            portals.append(('L', y))
        if grid[y][SIZE - 1] == '.':
            portals.append(('R', y))

    return portals


# Convert a doorway into grid coordinates
def portal_position(portal):
    side, offset = portal

    if side == 'T':
        return 0, offset
    if side == 'B':
        return SIZE - 1, offset
    if side == 'L':
        return offset, 0
    if side == 'R':
        return offset, SIZE - 1



# calculate shortest paths between doorways in a mundane room
# I use BFS for this, adapted an algorithm from a classroom textbook.
def mundane_distances(grid, portals):
    P = len(portals)
    result = [[inf] * P for _ in range(P)]

    for i, portal in enumerate(portals):
        start = portal_position(portal)

        distances = {start: 0}
        queue = deque([start])

        while queue:
            y, x = queue.popleft()
            d = distances[(y, x)]

            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                ny, nx = y + dy, x + dx

                if not (0 <= ny < SIZE and 0 <= nx < SIZE):
                    continue
                if grid[ny][nx] != '.':
                    continue
                pos = (ny, nx)
                if pos in distances:
                    continue

                distances[pos] = d + 1
                queue.append(pos)

        for j, other in enumerate(portals):
            result[i][j] = distances.get(portal_position(other), inf)

    return result


# Implementation of Dijkstra to find shortest paths
# Again, adapted an algorithm from a classroom textbook (i don't fully understand how it works still unfortunately.)
def recursive_distances(recursive, child_dist, portals):
    P = len(portals)
    N = SIZE * SIZE

    portal_index = {portal: i for i, portal in enumerate(portals)}
    child_matrices = [child_dist[recursive[y][x]] for y in range(SIZE) for x in range(SIZE)]
    crossings = [[] for _ in range(N * P)]

    for y in range(SIZE):
        for x in range(SIZE):
            cell = y * SIZE + x

            # Uh oh this sucks
            for i, (side, offset) in enumerate(portals):
                if side == 'R' and x + 1 < SIZE:
                    other = portal_index.get(('L', offset))
                    if other is not None:
                        nxt = cell + 1
                        crossings[cell * P + i].append((nxt * P + other, 1))
                elif side == 'L' and x > 0:
                    other = portal_index.get(('R', offset))
                    if other is not None:
                        nxt = cell - 1
                        crossings[cell * P + i].append((nxt * P + other, 1))
                elif side == 'B' and y + 1 < SIZE:
                    other = portal_index.get(('T', offset))
                    if other is not None:
                        nxt = cell + SIZE
                        crossings[cell * P + i].append((nxt * P + other, 1))
                elif side == 'T' and y > 0:
                    other = portal_index.get(('B', offset))
                    if other is not None:
                        nxt = cell - SIZE
                        crossings[cell * P + i].append((nxt * P + other, 1))

    outer_states = []
    for side, offset in portals:
        if side == 'T':     cell = offset
        elif side == 'B':   cell = (SIZE - 1) * SIZE + offset
        elif side == 'L':   cell = offset * SIZE
        else:               cell = offset * SIZE + SIZE - 1
        outer_states.append(cell * P + portal_index[(side, offset)])

    result = [[inf] * P for _ in range(P)]
    for source_index, source in enumerate(outer_states):
        dist = [inf] * (N * P)
        dist[source] = 0
        queue = [(0, source)]
        while queue:
            d, node = heapq.heappop(queue)
            if d != dist[node]:
                continue

            cell, entry = divmod(node, P)
            matrix = child_matrices[cell]
            for exit_portal, cost in enumerate(matrix[entry]):
                if cost == inf:
                    continue

                nxt = cell * P + exit_portal
                nd = d + cost

                if nd < dist[nxt]:
                    dist[nxt] = nd
                    heapq.heappush(queue, (nd, nxt))

            for nxt, cost in crossings[node]:
                nd = d + cost
                if nd < dist[nxt]:
                    dist[nxt] = nd
                    heapq.heappush(queue, (nd, nxt))

        for j, target in enumerate(outer_states):
            result[source_index][j] = dist[target]

    return result


def solve(filename="input.txt"):
    rooms = parse_input(filename)

    first = next(iter(rooms.values()))
    portals = get_portals(first[1])

    P = len(portals)
    distances = {name: mundane_distances(mundane, portals)for name, (_, mundane) in rooms.items()}

    for level in range(1, EXPANSIONS + 1):
        previous = distances
        distances = {
            name: recursive_distances(
                recursive,
                previous,
                portals
            )
            for name, (recursive, _) in rooms.items()
        }

    left  = [i for i, (side, _) in enumerate(portals) if side == 'L']
    right = [i for i, (side, _) in enumerate(portals) if side == 'R']
    return min(distances['T'][i][j] for i in left for j in right)


print(solve())