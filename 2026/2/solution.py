from pathlib import Path
from collections import Counter


def solve(input):
    colors = "roygbv"
    remaining = Counter(input)
    position = 0
    distance = 0

    while remaining:
        # find the color that gives the largest distance
        best_color = None
        best_step = -1

        for color in colors:
            if remaining[color] > 0:
                target = colors.index(color)
                step = (target - position) % 6

                if step == 0:
                    step = 6

                if step > best_step:
                    best_step = step
                    best_color = color

        # use that instruction
        distance += best_step
        position = colors.index(best_color)
        remaining[best_color] -= 1

        if remaining[best_color] == 0:
            del remaining[best_color]

    return distance


script_dir = Path(__file__).resolve().parent
file_path = script_dir / "input.txt"
input = Path(file_path).read_text(encoding="utf-8").strip()
print(solve(input))