# PYDSA-025 — First unique character index
# CC0-1.0: original study-pack exercise
def solve(text):
    from collections import Counter
    counts = Counter(text)
    return next((i for i, c in enumerate(text) if counts[c] == 1), -1)
