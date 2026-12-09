# PYDSA-157 — Filled upward arrow
# CC0-1.0: original study-pack exercise
def solve(n):
    return [' '*(n-i)+'*'*(2*i-1) for i in range(1,n+1)]+[' '*(n-1)+'*' for _ in range(max(0,n-1))]
