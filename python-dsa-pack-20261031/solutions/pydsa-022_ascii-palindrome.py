# PYDSA-022 — ASCII phrase palindrome
# CC0-1.0: original study-pack exercise
def solve(text):
    cleaned = ''.join(c.lower() for c in text if c.isascii() and c.isalnum())
    return cleaned == cleaned[::-1]
