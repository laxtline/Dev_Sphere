# PYDSA-020 — Prime factor list
# CC0-1.0: original study-pack exercise
def solve(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1: factors.append(n)
    return factors
