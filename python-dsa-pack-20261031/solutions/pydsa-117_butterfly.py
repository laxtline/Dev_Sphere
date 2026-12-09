# PYDSA-117 — Star butterfly
# CC0-1.0: original study-pack exercise
def solve(n):
    sizes=list(range(1,n+1))+list(range(n-1,0,-1))
    return ['*'*i+' '*(2*(n-i))+'*'*i for i in sizes]
