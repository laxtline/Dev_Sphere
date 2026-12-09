# PYDSA-013 — Greatest common divisor
# CC0-1.0: original study-pack exercise
def solve(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a
