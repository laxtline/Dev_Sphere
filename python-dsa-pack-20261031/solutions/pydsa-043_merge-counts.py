# PYDSA-043 — Combine inventory counts
# CC0-1.0: original study-pack exercise
def solve(first, second):
    result = dict(first)
    for key, value in second.items(): result[key] = result.get(key, 0) + value
    return result
