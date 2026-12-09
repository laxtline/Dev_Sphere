# PYDSA-153 — Solid right half diamond
# CC0-1.0: original study-pack exercise
def solve(n):
    return [' '*(n-i)+'*'*i for i in list(range(1,n+1))+list(range(n-1,0,-1))]
