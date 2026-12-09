# PYDSA-026 — Rotate text right
# CC0-1.0: original study-pack exercise
def solve(text, k):
    if not text: return text
    k %= len(text)
    return text[-k:] + text[:-k] if k else text
