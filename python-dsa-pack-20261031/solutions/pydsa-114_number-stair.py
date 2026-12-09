# PYDSA-114 — Number staircase
# CC0-1.0: original study-pack exercise
def solve(n):
    return [' '.join(str(j) for j in range(1,i+1)) for i in range(1,n+1)]
