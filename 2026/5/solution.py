from pathlib import Path

def butt(value, button):
    if button == "oct":
        return int(oct(value)[2:])
    if button == "bksp":
        return value // 10
    if button.startswith("*"):
        return value * int(button[1:])
    if button.startswith("/"):
        return value // int(button[1:])
    if "->" in button:
        a, b = map(int, button.split("->"))
        return int(str(value).replace(str(a), str(b)))
    digit = int(button)
    if value == 0:
        return digit
    return value * 10 + digit


def solve(data):
    buttons = data.replace("[", "").replace("]", "").split()
    reachable = {0}

    for _ in range(3):
        new_values = set(reachable)

        for value in reachable:
            for button in buttons:
                new_values.add(butt(value, button))

        reachable = new_values

    return sum(reachable)


input_file = Path(__file__).resolve().parent / "input.txt"
data = input_file.read_text().strip()
print(solve(data))