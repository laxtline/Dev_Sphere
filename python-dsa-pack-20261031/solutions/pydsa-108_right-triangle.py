# PYDSA-108 — Right-aligned growing triangle
# CC0-1.0: original study-pack exercise
def solve(n):
    return [' '*(n-i)+'*'*i for i in range(1,n+1)]
