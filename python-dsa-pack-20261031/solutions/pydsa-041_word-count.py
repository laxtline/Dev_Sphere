# PYDSA-041 — Whitespace word counts
# CC0-1.0: original study-pack exercise
def solve(text):
    from collections import Counter
    return dict(Counter(text.split()))
