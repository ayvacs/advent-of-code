from pathlib import Path


def solve(input):
    colors = "roygbv"
    position = 0
    distance = 0

    for instruction in input:
        target = colors.index(instruction)
        step = (target - position) % 6

        if step == 0:
            step = 6

        distance += step
        position = target

    return distance


script_dir = Path(__file__).resolve().parent
file_path = script_dir / "input.txt"
input = Path(file_path).read_text(encoding="utf-8").strip()
print(solve(input))