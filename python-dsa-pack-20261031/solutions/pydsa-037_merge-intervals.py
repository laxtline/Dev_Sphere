# PYDSA-037 — Merge touching intervals
# CC0-1.0: original study-pack exercise
def solve(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]: merged[-1][1] = max(merged[-1][1], end)
        else: merged.append([start, end])
    return merged
