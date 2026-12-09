# PYDSA-029 — ASCII Caesar shift
# CC0-1.0: original study-pack exercise
def solve(text, k):
    result = []
    for c in text:
        if 'a' <= c <= 'z': result.append(chr((ord(c)-97+k)%26+97))
        elif 'A' <= c <= 'Z': result.append(chr((ord(c)-65+k)%26+65))
        else: result.append(c)
    return ''.join(result)
