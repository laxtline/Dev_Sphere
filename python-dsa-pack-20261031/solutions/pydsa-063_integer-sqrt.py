# PYDSA-063 — Floor square root
# CC0-1.0: original study-pack exercise
def solve(n):
    low, high = 0, n+1
    while low+1 < high:
        middle = (low+high)//2
        if middle*middle <= n: low = middle
        else: high = middle
    return low
