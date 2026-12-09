# PYDSA-126 — Hollow shrinking left triangle
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if (c < n-r and (r==0 or c==0 or c==n-r-1)) else ' ' for c in range(width)).rstrip() for r in range(height)]
