# PYDSA-034 — Inclusive range totals
# CC0-1.0: original study-pack exercise
def solve(values, queries):
    prefix = [0]
    for value in values: prefix.append(prefix[-1] + value)
    return [prefix[r+1]-prefix[l] for l,r in queries]
