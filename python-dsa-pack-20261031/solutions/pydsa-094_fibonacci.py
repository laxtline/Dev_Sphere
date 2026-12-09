# PYDSA-094 — Fibonacci with constant state
# CC0-1.0: original study-pack exercise
def solve(n):
    a,b=0,1
    for _ in range(n): a,b=b,a+b
    return a
