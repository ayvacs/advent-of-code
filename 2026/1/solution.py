
import re
import sys
from collections import Counter
from pathlib import Path


def find_top_three_ids(file_path):
    # read the text file
    text = Path(file_path).read_text(encoding="utf-8")

    # extract all integer IDs
    ids = re.findall(r'\b\d+\b', text)

    if len(ids) < 3:
        print("fewer than three ids in this file")
        return

    # get the three most/least common IDs
    counts = Counter(map(int, ids))
    top_three = counts.most_common(3)
    bottom_three = counts.most_common()[:-3-1:-1]

    result_top = 1
    result_bottom = 1

    print("\nTOP")
    for id_number, frequency in top_three:
        print(f"id: {id_number}, occurrences: {frequency}")
        result_top *= id_number

    print(f"\nproduct of the three IDs: {result_top}")

    print("\nBOTTOM")
    for id_number, frequency in bottom_three:
        print(f"id: {id_number}, occurrences: {frequency}")
        result_bottom *= id_number

    print(f"\nproduct of the three IDs: {result_bottom}")


if __name__ == "__main__":
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / "input.txt"

    try:
        find_top_three_ids(file_path)
    except FileNotFoundError:
        print("Error: File not found.")
    except PermissionError:
        print("Error: Permission denied.")
    except Exception as e:
        print(f"Error: {e}")
