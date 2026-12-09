# PYDSA-131 — Hollow slanted rhombus
# CC0-1.0: original study-pack exercise
def solve(n):
    return [' '*(n-1-r)+('*'*n if r in (0,n-1) or n<2 else '*'+' '*(n-2)+'*') for r in range(n)]
