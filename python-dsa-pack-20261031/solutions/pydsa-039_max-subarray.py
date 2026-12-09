# PYDSA-039 — Maximum nonempty subarray sum
# CC0-1.0: original study-pack exercise
def solve(values):
    current = best = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best
