# PYDSA-135 — X sign
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if (r==c or r+c==n-1) else ' ' for c in range(width)).rstrip() for r in range(height)]
