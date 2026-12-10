from pathlib import Path
from collections import deque
from heapq import heappush, heappop
from functools import lru_cache


def solve_region(grid):
    R, C = len(grid), len(grid[0])

    robots = []
    shelters = set()

    for r in range(R):
        for c in range(C):
            if grid[r][c] == '@':
                robots.append((r, c))
            elif grid[r][c] == 'S':
                shelters.add((r, c))

    start = tuple(sorted(robots))
    shelters = tuple(shelters)
    n = len(robots)

    directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
    dist_maps = []

    for shelter in shelters:
        dist = {shelter: 0}
        queue = deque([shelter])

        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                pos = (nr, nc)

                if (0 <= nr < R and 0 <= nc < C and grid[nr][nc] in '.@S' and pos not in dist):
                    dist[pos] = dist[(r, c)] + 1
                    queue.append(pos)

        dist_maps.append(dist)

    @lru_cache(maxsize=None)
    def heuristic(positions):
        distances = [[dist.get(pos, float('inf')) for dist in dist_maps] for pos in positions]
        thresholds = sorted({d for row in distances for d in row if d != float('inf')})

        def can_match(limit):
            matched = [-1] * n
            def augment(i, seen):
                for j in range(n):
                    if distances[i][j] > limit or j in seen:
                        continue
                    seen.add(j)
                    if matched[j] == -1 or augment(matched[j], seen):
                        matched[j] = i
                        return True
                return False
            return all(augment(i, set()) for i in range(n))

        lo, hi = 0, len(thresholds) - 1
        answer = float('inf')

        while lo <= hi:
            mid = (lo + hi) // 2

            if can_match(thresholds[mid]):
                answer = thresholds[mid]
                hi = mid - 1
            else:
                lo = mid + 1

        return answer

    queue = []
    heappush(queue, (heuristic(start), 0, start))
    best = {start: 0}
    while queue:
        f, steps, positions = heappop(queue)
        if best.get(positions) != steps:
            continue
        if all(pos in shelters for pos in positions):
            return steps
        occupied = {pos: i for i, pos in enumerate(positions)}

        for dr, dc in directions:
            targets = [(r + dr, c + dc) for r, c in positions]
            moving = [0 <= r < R and 0 <= c < C and grid[r][c] in '.@S' for r, c in targets]

            changed = True
            while changed:
                changed = False

                for i in range(n):
                    if not moving[i]:
                        continue

                    j = occupied.get(targets[i])
                    if j is not None and not moving[j]:
                        moving[i] = False
                        changed = True

            new_positions = tuple(sorted(targets[i] if moving[i] else positions[i] for i in range(n)))
            if len(set(new_positions)) != n:
                continue

            new_steps = steps + 1
            if new_steps >= best.get(new_positions, float('inf')):
                continue

            best[new_positions] = new_steps
            h = heuristic(new_positions)
            if h != float('inf'):
                heappush(queue, (new_steps + h, new_steps, new_positions))

    return float('inf')


def solve(data):
    regions = [block.splitlines() for block in data.strip().split('\n\n')]

    product = 1
    for i, grid in enumerate(regions, 1):
        res = solve_region(grid)
        print(f"{i}: {res}")
        product *= res

    return product


input_file = Path(__file__).resolve().parent / "input.txt"
data = input_file.read_text(encoding="utf-8")
print(solve(data))