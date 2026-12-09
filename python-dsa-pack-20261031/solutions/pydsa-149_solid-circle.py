# PYDSA-149 — Filled integer-grid circle
# CC0-1.0: original study-pack exercise
def solve(n):
    return [''.join('*' if x*x+y*y<=n*n else ' ' for x in range(-n,n+1)).rstrip() for y in range(-n,n+1)]
