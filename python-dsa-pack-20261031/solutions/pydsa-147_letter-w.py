# PYDSA-147 — Block letter W
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = 4*n-3
    height = n
    return [''.join('*' if (c in (r,2*n-2-r,2*n-2+r,4*n-4-r)) else ' ' for c in range(width)).rstrip() for r in range(height)]
