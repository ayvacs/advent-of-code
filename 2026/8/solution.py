from pathlib import Path
from parse import parse


values = {}
def populate_values(lines):
    for line in lines:
        result = (parse("{}: {:d}", line) or parse("{}: {}", line))
        if result:
            key, val = result.fixed
            values[key] = val


def recurse(N=1, key=None):    
    if key is None:
        key = values["Seed"]

    start = values["Password start"]
    length = values["Password length"]

    if len(key) >= start + length:
        return key[start-1:start-1+length]

    letters = key[N-1:N-1+N]
    key += letters[::-1]

    return recurse(N+1, key)



input_file = Path(__file__).resolve().parent / "input.txt"
lines = input_file.read_text(encoding="utf-8").splitlines()
populate_values(lines)
print(recurse())