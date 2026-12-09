# PYDSA-028 — All overlapping matches
# CC0-1.0: original study-pack exercise
def solve(text, pattern):
    return [i for i in range(len(text) - len(pattern) + 1) if text.startswith(pattern, i)]
