# PYDSA-141 — Block letter I
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if (r in (0,n-1) or c==n//2) else ' ' for c in range(width)).rstrip() for r in range(height)]
