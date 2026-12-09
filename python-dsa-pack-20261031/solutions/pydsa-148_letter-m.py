# PYDSA-148 — Block letter M
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = 2*n-1
    height = n
    return [''.join('*' if (c in (0,2*n-2,r,2*n-2-r)) else ' ' for c in range(width)).rstrip() for r in range(height)]
