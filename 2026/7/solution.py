import re
from pathlib import Path
from parse import parse
import sympy as sp

input_file = Path(__file__).resolve().parent / "input.txt"
lines = input_file.read_text(encoding="utf-8").splitlines()

nodes = set()

for d in lines:
    result = parse("{:w} is at {:d},{:d}", d)
    if result:
        nodes.add(result.fixed[0])
        continue

    result = parse("{:w} is {:+d},{:+d} from {:w}", d)
    if result:
        node, dx, dy, origin = result.fixed
        nodes.update((node, origin))
        continue

    result = parse("{:w} is between {:w} and {:w}", d)
    if result:
        node, origin1, origin2 = result.fixed
        nodes.update((node, origin1, origin2))

coords = { node: sp.symbols(f"x_{node} y_{node}") for node in nodes }

equations = []

for d in lines:
    result = parse("{:w} is at {:d},{:d}", d)
    if result:
        node, x, y = result.fixed
        nx, ny = coords[node]
        equations.extend([ nx - x, ny - y ])
        continue

    result = parse("{:w} is {:+d},{:+d} from {:w}", d)
    if result:
        node, dx, dy, origin = result.fixed
        nx, ny = coords[node]
        ox, oy = coords[origin]
        equations.extend([ nx - ox - dx, ny - oy - dy ])
        continue

    result = parse("{:w} is between {:w} and {:w}", d)
    if result:
        node, origin1, origin2 = result.fixed
        nx, ny = coords[node]
        x1, y1 = coords[origin1]
        x2, y2 = coords[origin2]
        equations.extend([ 2 * nx - x1 - x2, 2 * ny - y1 - y2 ])


variables = [ coordinate for pair in coords.values() for coordinate in pair ]
solution = sp.linsolve(equations, variables)

result = next(iter(solution))
values = dict(zip(variables, result))

sx, sy = coords["SHOVEL"]
print(f"SHOVEL: {values[sx]},{values[sy]}")

x, y = coords["X"]
x_value = values[x]
y_value = values[y]

print(f"X: {x_value},{y_value}")