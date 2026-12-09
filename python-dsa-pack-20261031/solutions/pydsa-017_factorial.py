# PYDSA-017 — Iterative factorial
# CC0-1.0: original study-pack exercise
def solve(n):
    result = 1
    for i in range(2, n + 1): result *= i
    return result
