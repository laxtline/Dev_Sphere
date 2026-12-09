# PYDSA-058 — Calendar day difference
# CC0-1.0: original study-pack exercise
def solve(first, second):
    from datetime import date
    return (date.fromisoformat(second)-date.fromisoformat(first)).days
