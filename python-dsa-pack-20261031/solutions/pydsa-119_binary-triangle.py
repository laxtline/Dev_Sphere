# PYDSA-119 — Alternating binary triangle
# CC0-1.0: original study-pack exercise
def solve(n):
    return [' '.join('1' if (i+j)%2==0 else '0' for j in range(i+1)) for i in range(n)]
