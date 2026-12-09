from pathlib import Path


def solve(input):
    grid = input.splitlines()
    height = len(grid)
    width = len(grid[0])
    trees = { (x, y) for y in range(height) for x in range(width) if grid[y][x] == "#" }

    squares = 0
    for x, y in trees:
        for dx in range(-width, width):
            for dy in range(-height, height):

                if dx == 0 and dy == 0:
                    continue

                # check both rotation directions.
                for sign in (1, -1):
                    vx = -dy * sign
                    vy = dx * sign

                    # avoid duplicate side-vector orderings.
                    if (dx, dy) >= (vx, vy):
                        continue

                    corners = (
                        (x, y),
                        (x + dx, y + dy),
                        (x + vx, y + vy),
                        (x + dx + vx, y + dy + vy)
                    )

                    # count each square from one corner only.
                    if (x, y) != min(corners):
                        continue

                    if all(corner in trees for corner in corners):
                        squares += 1

    return squares


script_dir = Path(__file__).resolve().parent
file_path = script_dir / "input.txt"
input = Path(file_path).read_text(encoding="utf-8").strip()
print(solve(input))