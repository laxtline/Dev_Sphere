# PYDSA-159 — Star checkerboard
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if ((r+c)%2==0) else ' ' for c in range(width)).rstrip() for r in range(height)]
