# PYDSA-030 — Longest distinct-character window
# CC0-1.0: original study-pack exercise
def solve(text):
    last, left, best = {}, 0, 0
    for right, c in enumerate(text):
        left = max(left, last.get(c, -1) + 1)
        last[c] = right
        best = max(best, right - left + 1)
    return best
