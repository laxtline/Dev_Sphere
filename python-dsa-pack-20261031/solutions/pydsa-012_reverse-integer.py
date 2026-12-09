# PYDSA-012 — Reverse decimal digits
# CC0-1.0: original study-pack exercise
def solve(n):
    sign, value, answer = (-1 if n < 0 else 1), abs(n), 0
    while value:
        value, digit = divmod(value, 10)
        answer = answer * 10 + digit
    return sign * answer
