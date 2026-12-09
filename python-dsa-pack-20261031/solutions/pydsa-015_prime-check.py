# PYDSA-015 — Primality check
# CC0-1.0: original study-pack exercise
def solve(n):
    if n < 2: return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0: return False
        divisor += 1
    return True
