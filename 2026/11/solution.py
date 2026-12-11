import re
from pathlib import Path

pi_index = 2026
pattern = re.compile(
    r"^\s*(?:"
    r"(?P<add>acc\s*=\s*acc\s*\+\s*.+?)"
    r"|"
    r"(?P<subtract>acc\s*=\s*.+?\s*-\s*acc)"
    r")"
    r"(?:\s+if\s+acc\s*(?P<comparison>[<>])\s*(?P<limit>.+))?"
    r"\s*$"
)


def matches(line):
    m = pattern.match(line)
    if not m:
        return None

    return {
        "add": m.group("add"),
        "subtract": m.group("subtract"),
        "comparison": m.group("comparison"),
        "limit": m.group("limit"),
    }


def run(acc, text):
    mat = matches(text)

    if mat["comparison"] == "<" and not acc < int(mat["limit"]):
        return acc
    if mat["comparison"] == ">" and not acc > int(mat["limit"]):
        return acc

    if mat["add"]:
        x = int(re.search(r"\+\s*(-?\d+)", mat["add"]).group(1))
        acc += x
    elif mat["subtract"]:
        x = int(re.search(r"=\s*(-?\d+)\s+-\s+acc", mat["subtract"]).group(1))
        acc = x - acc

    return acc


input_file = Path(__file__).resolve().parent / "input.txt"
texts = input_file.read_text(encoding="utf-8").splitlines()

acc = pi_index
for text in texts:
    acc = run(acc, text)

print(acc)