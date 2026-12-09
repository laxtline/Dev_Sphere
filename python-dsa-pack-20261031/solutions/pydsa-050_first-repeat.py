# PYDSA-050 — First value repeated during a scan
# CC0-1.0: original study-pack exercise
def solve(values):
    seen = set()
    for value in values:
        if value in seen: return value
        seen.add(value)
    return None
