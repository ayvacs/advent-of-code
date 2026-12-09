from pathlib import Path

def run(barcode):
    n = len(barcode)

    for p in range(1, n + 1):
        pattern = {}

        valid = True
        for i, color in enumerate(barcode):
            if color == '?':
                continue

            pos = i % p

            if pos in pattern and pattern[pos] != color:
                valid = False
                break

            pattern[pos] = color

        if valid:
            return p

    return n



input = Path(__file__).resolve().parent / "input.txt"
barcodes = [ line.strip() for line in input.read_text().splitlines() if line.strip() ]
answer = sum(run(b) for b in barcodes)
print(answer)