# PYDSA-011 — Decimal digit sum
# CC0-1.0: original study-pack exercise
def solve(n):
    n = abs(n)
    result = 0
    while n:
        n, digit = divmod(n, 10)
        result += digit
    return result
