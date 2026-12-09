# PYDSA-145 — Block letter V
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = 2*n-1
    height = n
    return [''.join('*' if (c==r or c==2*n-2-r) else ' ' for c in range(width)).rstrip() for r in range(height)]
