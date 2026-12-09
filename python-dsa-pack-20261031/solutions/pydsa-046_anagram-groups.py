# PYDSA-046 — Group character-equivalent words
# CC0-1.0: original study-pack exercise
def solve(words):
    groups = {}
    for word in words: groups.setdefault(''.join(sorted(word)), []).append(word)
    return list(groups.values())
