# PYDSA-133 — Hollow star hourglass
# CC0-1.0: original study-pack exercise
def solve(n):
    if not n: return []
    sizes=list(range(n,0,-1))+list(range(2,n+1))
    return [' '*(n-i)+('*'*(2*i-1) if i==n else '*' if i==1 else '*'+' '*(2*i-3)+'*') for i in sizes]
