# PYDSA-125 — Hollow growing left triangle
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if (c <= r and (c==0 or c==r or r==n-1)) else ' ' for c in range(width)).rstrip() for r in range(height)]
