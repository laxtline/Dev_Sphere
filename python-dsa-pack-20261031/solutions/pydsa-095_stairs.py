# PYDSA-095 — One- or two-step staircase
# CC0-1.0: original study-pack exercise
def solve(n):
    a,b=1,1
    for _ in range(n): a,b=b,a+b
    return a
