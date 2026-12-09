# PYDSA-118 — Solid star hourglass
# CC0-1.0: original study-pack exercise
def solve(n):
    if n==0: return []
    sizes=list(range(n,0,-1))+list(range(2,n+1))
    return [' '*(n-i)+'*'*(2*i-1) for i in sizes]
