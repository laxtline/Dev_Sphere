# PYDSA-033 — Stable zero relocation
# CC0-1.0: original study-pack exercise
def solve(values):
    nonzero = [x for x in values if x != 0]
    return nonzero + [0] * (len(values) - len(nonzero))
