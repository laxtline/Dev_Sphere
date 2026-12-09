# PYDSA-146 — Open-bottom triangular roof
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = 2*n-1
    height = n
    return [''.join('*' if (c==n-1-r or c==n-1+r) else ' ' for c in range(width)).rstrip() for r in range(height)]
