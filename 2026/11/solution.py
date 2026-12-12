import re
from pathlib import Path

pattern = re.compile(
    r"acc\s*=\s*(?:acc\s*\+\s*(-?\d+)|(-?\d+)\s*-\s*acc)"
    r"(?:\s+if\s+acc\s*([<>])\s*(-?\d+))?"
)


def matches(line):
    m = pattern.fullmatch(line.strip())
    if not m:
        return None

    add, sub, cmp, limit = m.groups()
    return int(add or 0), int(sub) if sub else None, cmp, int(limit or 0)


def reverse(intervals, instruction):
    add, sub, cmp, limit = instruction
    result = []

    for lo, hi in intervals:
        a, b = (lo - add, hi - add) if sub is None else (sub - hi, sub - lo)

        if cmp == "<":
            b = min(b, limit - 1)
            if a <= b: result.append((a, b))
            a = max(lo, limit)
            if a <= hi: result.append((a, hi))

        elif cmp == ">":
            a = max(a, limit + 1)
            if a <= b: result.append((a, b))
            b = min(hi, limit)
            if lo <= b: result.append((lo, b))

        else:
            result.append((a, b))

    result.sort()
    merged = []

    for lo, hi in result:
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))

    return merged


path = Path(__file__).resolve().parent / "input.txt"
instructions = [matches(line) for line in path.read_text().splitlines()]

intervals = [(2026, 2026)]

for instruction in reversed(instructions):
    intervals = reverse(intervals, instruction)

print(sum(hi - lo + 1 for lo, hi in intervals))