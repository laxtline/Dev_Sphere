# PYDSA-027 — Common prefix
# CC0-1.0: original study-pack exercise
def solve(words):
    if not words: return ''
    prefix = words[0]
    for word in words[1:]:
        i = 0
        while i < min(len(prefix), len(word)) and prefix[i] == word[i]: i += 1
        prefix = prefix[:i]
        if not prefix: break
    return prefix
