# PYDSA-134 — Plus sign
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = 2*n-1
    height = 2*n-1
    return [''.join('*' if (r==n-1 or c==n-1) else ' ' for c in range(width)).rstrip() for r in range(height)]
