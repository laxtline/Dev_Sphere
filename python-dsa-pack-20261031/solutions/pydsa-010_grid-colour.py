# PYDSA-010 — Checkerboard cell
# CC0-1.0: original study-pack exercise
def solve(row, column):
    return 'light' if (row + column) % 2 == 0 else 'dark'
