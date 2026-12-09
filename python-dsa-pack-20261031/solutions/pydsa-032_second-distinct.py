# PYDSA-032 — Second distinct largest
# CC0-1.0: original study-pack exercise
def solve(values):
    first = second = None
    for x in values:
        if first is None or x > first: second, first = first, x
        elif x != first and (second is None or x > second): second = x
    return second
