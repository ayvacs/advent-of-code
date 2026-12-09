from pathlib import Path
from parse import parse
from math import isqrt


values = {}
def populate_values(lines):
    for line in lines:
        result = (parse("{}: {:d}", line) or parse("{}: {}", line))
        if result:
            key, val = result.fixed
            values[key] = val


def char_at(seed, index):
    seed_length = len(seed)

    while index >= seed_length:
        x = index - seed_length
        N = (isqrt(1 + 8 * x) - 1) // 2 + 1
        previous_length = seed_length + N * (N - 1) // 2
        offset = index - previous_length
        index = 2 * N - 2 - offset

    return seed[index]


input_file = Path(__file__).resolve().parent / "input.txt"
lines = input_file.read_text(encoding="utf-8").splitlines()
populate_values(lines)
seed = values["Seed"]
start = values["Password start"] + 100000000000000
length = values["Password length"]
print("".join(char_at(seed, i) for i in range(start - 1, start - 1 + length)))