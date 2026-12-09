# PYDSA-143 — Block letter L
# CC0-1.0: original study-pack exercise
def solve(n):
    if n == 0: return []
    width = n
    height = n
    return [''.join('*' if (c==0 or r==n-1) else ' ' for c in range(width)).rstrip() for r in range(height)]
