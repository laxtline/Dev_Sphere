# PYDSA-069 — Closest sorted pair distance
# CC0-1.0: original study-pack exercise
def solve(values):
    ordered = sorted(values)
    return min(ordered[i]-ordered[i-1] for i in range(1,len(ordered)))
