# PYDSA-122 — Hollow star square
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if (r in (0,height-1) or c in (0,width-1)) else ' ' for c in range(width)).rstrip() for r in range(height)]
