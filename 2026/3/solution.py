from pathlib import Path


def solve(input):
    grid = input.splitlines()
    height = len(grid)
    width = len(grid[0])

    squares = 0
    for top in range(height):
        for bottom in range(top + 1, height):
            side = bottom - top

            for left in range(width - side):
                right = left + side

                if (grid[top][left] == "#"
                    and grid[top][right] == "#"
                    and grid[bottom][left] == "#"
                    and grid[bottom][right] == "#"):
                    squares += 1

    return squares


script_dir = Path(__file__).resolve().parent
file_path = script_dir / "input.txt"
input = Path(file_path).read_text(encoding="utf-8").strip()
print(solve(input))