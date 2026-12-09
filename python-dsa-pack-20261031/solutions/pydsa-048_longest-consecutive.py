# PYDSA-048 — Longest consecutive-value run
# CC0-1.0: original study-pack exercise
def solve(values):
    seen, best = set(values), 0
    for start in seen:
        if start-1 not in seen:
            end = start
            while end in seen: end += 1
            best = max(best, end-start)
    return best
