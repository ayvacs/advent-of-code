from pathlib import Path

shapes = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
dirs = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
opp = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'} # opposites of each direction, i.e. if i connect to my neighbour on my 'R' side, then that neighbour must connect back on its 'L' side

def solve(input):
    # format grid
    grid = [line for line in input.splitlines()]
    height, width = len(grid), len(grid[0])

# find a set of shapes each non-obstr could be
    candidates = {}
    for row in range(height):
        for column in range(width):
            char = grid[row][column]
            if char == "#":
                # this is an obstruction
                continue
            elif char == ".":
                # damaged traces could be any one of the six shapes
                candidates[(row, column)] = set(shapes)
            else:
                # already a known trace so only one possibility
                candidates[(row, column)] = { char }

    # keep removing impossible shapes, until a full pass removes nothing.
    changed = True
    while changed:
        changed = False
        for (row, col), opts in candidates.items():
            # list(opts) -> make a copy
            for s in list(opts):
                # assume s is possible and find a contradiction
                is_ok = True
                for d, (dr, dc) in dirs.items():
                    n = candidates.get((row+dr, col+dc))
                    if d in shapes[s]:
                        # Neighbour must exist, and be able to connect back
                        if n is None or not any(opp[d] in shapes[t] for t in n):
                            is_ok = False
                            break
                    elif n is not None and not any(opp[d] not in shapes[t] for t in n):
                        # Must not connect
                        # Neighbour is forced to connect towards us
                        is_ok = False
                        break
                if not is_ok:
                    opts.discard(s)
                    changed = True
                    
    total_cost = 0
    for (row, col), opts in candidates.items():
        if len(opts) == 1:
            s = next(iter(opts))
            total_cost += cost[s] * (1 + row + 1000 * col)
    return total_cost


input_file = Path(__file__).resolve().parent / "input.txt"
text = input_file.read_text(encoding="utf-8")
print(solve(text))