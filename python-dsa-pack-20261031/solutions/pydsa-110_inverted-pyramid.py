# PYDSA-110 — Inverted centered pyramid
# CC0-1.0: original study-pack exercise
def solve(n):
    return [' '*(n-i)+'*'*(2*i-1) for i in range(n,0,-1)]
