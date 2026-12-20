"""Check the grid in Z_24_25_245.txt: 24 rows, 25 columns, 245 ones, no 3x3 all-ones submatrix.
Then check the 24x24 grids with 240 ones in squares/."""
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


def k33_free(lines):
    """True if no three lines have ones together in three or more places."""
    return all(
        sum(x == y == z == "1" for x, y, z in zip(a, b, c)) <= 2
        for a, b, c in combinations(lines, 3)
    )


def check(path, m, n, expected):
    """Print the count and whether the grid is K33-free. Return True if everything is as expected."""
    rows = path.read_text().split()
    if len(rows) != m or any(len(r) != n for r in rows):
        sys.exit(f"FAILED: {path.name} is not {m}x{n}")
    if set("".join(rows)) - {"0", "1"}:
        sys.exit(f"FAILED: {path.name} has characters other than 0 and 1")
    cols = ["".join(c) for c in zip(*rows)]
    ones = "".join(rows).count("1")
    free = k33_free(cols) and k33_free(rows)
    name = "" if path.parent == HERE else f"  squares/{path.name}"
    print(f"{m}x{n} ones={ones} K33-free={free}{name}")
    return ones == expected and free


ok = check(HERE / "Z_24_25_245.txt", 24, 25, 245)
squares = sorted((HERE / "squares").glob("*.txt"))
ok = all([check(p, 24, 24, 240) for p in squares]) and ok and len(squares) > 0
sys.exit(0 if ok else 1)
