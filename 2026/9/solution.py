from pathlib import Path
import sys

sys.setrecursionlimit(1000000) # Since pythons default recursion limit is 1,000 and this code is dogshit, raise that limit to 1,000,000.

shapes = {'|': 'UD', '-': 'LR', 'F': 'DR', '7': 'DL', 'L': 'UR', 'J': 'UL'}
cost = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
dirs = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}
opp = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'} # opposites of each direction, i.e. if i connect to my neighbour on my 'R' side, then that neighbour must connect back on its 'L' side

def propagate(candidates):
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
            if not opts:
                return False
    return True

def has_premature_loop(candidates):
    # a loop made only of already-decided tiles has to cover every tile in order to not be a dead end.
    seen = set()
    for start, opts in candidates.items():
        if len(opts) != 1 or start in seen:
            continue
        
        size = 0
        closed = True
        stack = [start]
        seen.add(start)
        while stack:
            pos = stack.pop()
            size += 1
            s = next(iter(candidates[pos]))
            for d in shapes[s]:
                dr, dc = dirs[d]
                n = (pos[0]+dr, pos[1]+dc)
                if len(candidates[n]) != 1:
                    closed = False
                elif n not in seen:
                    seen.add(n)
                    stack.append(n)
        if closed and size != len(candidates):
            return True
    return False

def search(candidates):
    if has_premature_loop(candidates):
        return None

    pick = next((p for p in candidates if len(candidates[p]) > 1), None)
    if pick is None:
        start = next(iter(candidates))
        pos, came, count = start, None, 0
        while True:
            s = next(iter(candidates[pos]))
            go = next(d for d in shapes[s] if d != came)
            dr, dc = dirs[go]
            pos = (pos[0]+dr, pos[1]+dc)
            came = opp[go]
            count += 1
            if pos == start:
                break
        return candidates if count == len(candidates) else None

    for s in sorted(candidates[pick]):
        trial = {p: set(o) for p, o in candidates.items()}
        trial[pick] = {s}
        if propagate(trial):
            result = search(trial)
            if result is not None:
                return result
    return None

def solve(input):
    # format grid
    grid = [line for line in input.splitlines()]
    height, width = len(grid), len(grid[0])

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

    if not propagate(candidates):
        raise ValueError("no valid repair")
    candidates = search(candidates)
    if candidates is None:
        raise ValueError("no single-loop solution found")

    total_cost = 0
    for (row, col), opts in candidates.items():
        if len(opts) == 1:
            s = next(iter(opts))
            total_cost += cost[s] * (1 + row + 1000 * col)
    return total_cost


input_file = Path(__file__).resolve().parent / "input.txt"
text = input_file.read_text(encoding="utf-8")
print(solve(text))