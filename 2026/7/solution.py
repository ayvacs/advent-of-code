import re
from pathlib import Path
from parse import parse

data = {}

def pass1(d):
    result = parse("{:w} is at {:d},{:d}", d)
    if result:
        node, x, y = result.fixed
        data[node] = (x, y)

def pass2(d):
    result = parse("{:w} is {:+d},{:+d} from {:w}", d)
    if result:
        node, dx, dy, origin = result.fixed
        #data[node] = (dx, dy, origin)
        if origin in data:
            data[node] = (data[origin][0] + dx, data[origin][1] + dy)

def pass3(d):
    result = parse("{:w} is between {:w} and {:w}", d)
    if result:
        node, origin1, origin2 = result.fixed
        if origin1 in data and origin2 in data:
            x1 = data[origin1][0]
            y1 = data[origin1][1]
            x2 = data[origin2][0]
            y2 = data[origin2][1]
            x3 = (x1+x2)/2
            y3 = (y1+y2)/2
            data[node] = (x3, y3)



input_file = Path(__file__).resolve().parent / "input.txt"
lines = input_file.read_text(encoding="utf-8").splitlines()

for d in lines:
    pass1(d)

while True:
    before = len(data)

    for d in lines:
        pass2(d)
    for d in lines:
        pass3(d)

    if len(data) == before:
        break

x = data["SHOVEL"][0]
y = data["SHOVEL"][1]
print(f"{x:g},{y:g}")