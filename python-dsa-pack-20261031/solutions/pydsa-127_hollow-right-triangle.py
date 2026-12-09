# PYDSA-127 — Hollow growing right triangle
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if (c >= n-r-1 and (c==n-1 or c==n-r-1 or r==n-1)) else ' ' for c in range(width)).rstrip() for r in range(height)]
