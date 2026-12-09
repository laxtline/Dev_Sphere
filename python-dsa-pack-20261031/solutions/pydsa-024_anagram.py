# PYDSA-024 — Case-sensitive anagrams
# CC0-1.0: original study-pack exercise
def solve(first, second):
    from collections import Counter
    return Counter(first) == Counter(second)
