# PYDSA-014 — Least common multiple
# CC0-1.0: original study-pack exercise
def solve(a, b):
    from math import gcd
    return abs(a // gcd(a, b) * b) if a and b else 0
