# PYDSA-047 — Most frequent values
# CC0-1.0: original study-pack exercise
def solve(values, k):
    from collections import Counter
    counts = Counter(values)
    return sorted(counts, key=lambda x: (-counts[x],x))[:k]
