# PYDSA-113 — Hollow star diamond
# CC0-1.0: original study-pack exercise
def solve(n):
    sizes=list(range(1,n+1))+list(range(n-1,0,-1))
    return [' '*(n-i)+('*' if i==1 else '*'+' '*(2*i-3)+'*') for i in sizes]
