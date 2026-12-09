# PYDSA-044 — Set operation report
# CC0-1.0: original study-pack exercise
def solve(a, b):
    a, b = set(a), set(b)
    return {'union':sorted(a|b), 'intersection':sorted(a&b), 'only_a':sorted(a-b)}
