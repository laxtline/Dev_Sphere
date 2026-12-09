# PYDSA-130 — Solid slanted rhombus
# CC0-1.0: original study-pack exercise
def solve(n):
    return [' '*(n-1-r)+'*'*n for r in range(n)]
