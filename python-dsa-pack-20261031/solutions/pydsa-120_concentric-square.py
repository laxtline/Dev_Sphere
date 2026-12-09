# PYDSA-120 — Concentric numbered square
# CC0-1.0: original study-pack exercise
def solve(n):
    width=2*n-1
    return [' '.join(str(n-min(r,c,width-1-r,width-1-c)) for c in range(width)) for r in range(width)]
