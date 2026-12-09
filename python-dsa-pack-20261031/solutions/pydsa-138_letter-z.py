# PYDSA-138 — Block letter Z
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if (r in (0,n-1) or r+c==n-1) else ' ' for c in range(width)).rstrip() for r in range(height)]
