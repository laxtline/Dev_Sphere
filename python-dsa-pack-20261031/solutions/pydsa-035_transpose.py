# PYDSA-035 — Rectangular matrix transpose
# CC0-1.0: original study-pack exercise
def solve(matrix):
    return [list(column) for column in zip(*matrix)] if matrix else []
