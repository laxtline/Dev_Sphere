# PYDSA-045 — Pair with a target sum
# CC0-1.0: original study-pack exercise
def solve(values, target):
    earliest = {}
    for j, value in enumerate(values):
        if target-value in earliest: return [earliest[target-value],j]
        earliest.setdefault(value,j)
    return []
