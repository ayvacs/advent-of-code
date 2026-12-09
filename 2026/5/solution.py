from pathlib import Path
from collections import deque
import re

MAX_VALUE = 9999

def butt(value, button):
    if button == "oct":
        result = int(oct(value)[2:] or "0")
    elif button == "bksp":
        result = value // 10
    elif button.startswith("*"):
        result = value * int(button[1:])
    elif button.startswith("/"):
        result = value // int(button[1:])
    elif "->" in button:
        a, b = map(int, button.split("->"))
        result = int(str(value).replace(str(a), str(b)))
    else:
        digit = int(button)
        result = int(str(value) + str(digit)) if value else digit
    return result if result <= MAX_VALUE else value


def solve(data):
    buttons = re.findall(r"\[([^\]]+)\]", data)
    reachable = {0}
    queue = deque([0])

    while queue:
        value = queue.popleft()

        for button in buttons:
            new_value = butt(value, button)

            if new_value not in reachable:
                reachable.add(new_value)
                queue.append(new_value)

    return sum(reachable)


input_file = Path(__file__).resolve().parent / "input.txt"
data = input_file.read_text().strip()
print(solve(data))