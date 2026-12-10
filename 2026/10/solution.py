from pathlib import Path
from collections import deque


def solve_region(grid):
    R, C = len(grid), len(grid[0])

    robots = []
    shelters = []

    for r in range(R):
        for c in range(C):
            if grid[r][c] == '@':
                robots.append((r, c))
            elif grid[r][c] == 'S':
                shelters.append((r, c))

    n = len(robots)
    costs = []

    for start in robots:
        dist = {start: 0}
        queue = deque([start])

        while queue:
            r, c = queue.popleft()

            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                pos = (nr, nc)

                if not (0 <= nr < R and 0 <= nc < C):
                    continue

                if grid[nr][nc] not in '.@S':
                    continue

                if pos not in dist:
                    dist[pos] = dist[(r, c)] + 1
                    queue.append(pos)

        costs.append([dist.get(s, float('inf')) for s in shelters])

    dp = {0: 0}
    for i in range(n):
        new_dp = {}

        for mask, cost in dp.items():
            for j in range(n):
                if mask & (1 << j):
                    continue

                new_mask = mask | (1 << j)
                new_cost = cost + costs[i][j]

                if new_cost < new_dp.get(new_mask, float('inf')):
                    new_dp[new_mask] = new_cost

        dp = new_dp

    return dp[(1 << n) - 1]


def solve(data):
    regions = [block.splitlines() for block in data.strip().split('\n\n')]

    product = 1
    for i, grid in enumerate(regions, 1):
        product *= solve_region(grid)

    return product



input_file = Path(__file__).resolve().parent / "input.txt"
data = input_file.read_text(encoding="utf-8")
print(solve(data))