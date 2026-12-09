# PYDSA-018 — Integer exponentiation
# CC0-1.0: original study-pack exercise
def solve(base, exponent):
    result = 1
    while exponent:
        if exponent & 1: result *= base
        base *= base
        exponent //= 2
    return result
