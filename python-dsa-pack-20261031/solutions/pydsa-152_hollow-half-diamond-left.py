# PYDSA-152 — Hollow left half diamond
# CC0-1.0: original study-pack exercise
def solve(n):
    sizes=list(range(1,n+1))+list(range(n-1,0,-1))
    return ['*' if i==1 else '*'+' '*(i-2)+'*' for i in sizes]
