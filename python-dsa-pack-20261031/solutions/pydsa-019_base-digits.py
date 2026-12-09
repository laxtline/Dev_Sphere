# PYDSA-019 — Base conversion
# CC0-1.0: original study-pack exercise
def solve(n, base):
    digits = '0123456789ABCDEF'
    if n == 0: return '0'
    result = []
    while n:
        n, rem = divmod(n, base)
        result.append(digits[rem])
    return ''.join(reversed(result))
